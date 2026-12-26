#!/usr/bin/env python3
"""Import WordPress WXR posts, pages, and uploads into a Hugo site."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
SITE_HOST = "madeforcloud.com"
MAX_MEDIA_BYTES = 32 * 1024 * 1024
NS = {
    "wp": "http://wordpress.org/export/1.2/",
    "content": "http://purl.org/rss/1.0/modules/content/",
    "excerpt": "http://wordpress.org/export/1.2/excerpt/",
}


class SameSiteRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, file, code, message, headers, new_url):
        parsed = urllib.parse.urlsplit(new_url)
        if parsed.scheme != "https" or parsed.hostname != SITE_HOST:
            raise urllib.error.URLError(f"Refusing off-site media redirect to {new_url}")
        return super().redirect_request(request, file, code, message, headers, new_url)


def text(element: ET.Element, path: str, default: str = "") -> str:
    return element.findtext(path, default=default, namespaces=NS).strip()


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-")


def media_location(url: str) -> tuple[str, str]:
    parsed = urllib.parse.urlsplit(html.unescape(url))
    if parsed.hostname != SITE_HOST or parsed.scheme not in ("http", "https"):
        raise ValueError(f"Media URL is not on {SITE_HOST}: {url}")
    decoded_path = urllib.parse.unquote(parsed.path)
    parts = PurePosixPath(decoded_path).parts
    if not decoded_path.startswith("/wp-content/uploads/") or any(
        part in (".", "..") for part in parts
    ):
        raise ValueError(f"Unexpected WordPress media path: {url}")
    url_path = urllib.parse.quote(decoded_path, safe="/-_.~")
    return url_path, "https://" + SITE_HOST + url_path


def media_urls(items: list[ET.Element]) -> dict[str, str]:
    urls: dict[str, str] = {}
    pattern = re.compile(
        r"""https?://madeforcloud\.com/wp-content/uploads/[^\s"'<>]+""",
        re.IGNORECASE,
    )
    for item in items:
        if text(item, "wp:post_type") == "attachment":
            url = text(item, "wp:attachment_url")
            if url:
                path, source = media_location(url)
                urls[path] = source
        body = text(item, "content:encoded")
        for match in pattern.findall(html.unescape(body)):
            candidate = match.rstrip(").,;")
            path, source = media_location(candidate)
            urls[path] = source
    return urls


def taxonomy_terms(item: ET.Element, domain: str) -> list[str]:
    return sorted(
        {
            (term.text or "").strip()
            for term in item.findall("category")
            if term.attrib.get("domain") == domain and (term.text or "").strip()
        },
        key=str.casefold,
    )


def page_alias(item: ET.Element) -> str | None:
    link = text(item, "link")
    parsed = urllib.parse.urlsplit(link)
    if parsed.hostname != SITE_HOST or not parsed.path or parsed.path == "/":
        return None
    return parsed.path if parsed.path.endswith("/") else parsed.path + "/"


def front_matter(record: dict[str, object]) -> str:
    lines = ["---"]
    for key in ("title", "date", "slug"):
        lines.append(f"{key}: {json.dumps(record[key], ensure_ascii=False)}")
    lines.append(f"draft: {'true' if record['draft'] else 'false'}")
    if record["aliases"]:
        lines.append("aliases:")
        lines.extend(f"  - {json.dumps(alias)}" for alias in record["aliases"])
    if record["categories"]:
        lines.append("categories:")
        lines.extend(
            f"  - {json.dumps(value, ensure_ascii=False)}"
            for value in record["categories"]
        )
    if record["featured_image"]:
        lines.append(f"featured_image: {json.dumps(record['featured_image'])}")
    lines.append("---")
    return "\n".join(lines)


def build_records(
    items: list[ET.Element], attachment_paths: dict[str, str]
) -> list[tuple[Path, str]]:
    records: list[tuple[Path, str]] = []
    used_slugs: set[str] = set()
    for item in items:
        post_type = text(item, "wp:post_type")
        status = text(item, "wp:status")
        if post_type not in ("post", "page") or status not in ("publish", "draft"):
            continue

        title = text(item, "title") or "Untitled"
        slug = text(item, "wp:post_name") or slugify(title) or "untitled"
        base_slug = slug
        suffix = 2
        while slug in used_slugs:
            slug = f"{base_slug}-{suffix}"
            suffix += 1
        used_slugs.add(slug)

        date = text(item, "wp:post_date") or text(item, "wp:post_date_gmt")
        date = date.replace(" ", "T")
        aliases = []
        old_path = page_alias(item)
        if old_path and old_path != f"/{slug}/":
            aliases.append(old_path)

        featured_image = ""
        for metadata in item.findall("wp:postmeta", NS):
            if text(metadata, "wp:meta_key") == "_thumbnail_id":
                featured_image = attachment_paths.get(text(metadata, "wp:meta_value"), "")
                break

        body = text(item, "content:encoded")
        body = body.replace(
            f"https://{SITE_HOST}/wp-content/uploads/", "/wp-content/uploads/"
        ).replace(f"http://{SITE_HOST}/wp-content/uploads/", "/wp-content/uploads/")

        categories = taxonomy_terms(item, "category")
        category_keys = {category.casefold() for category in categories}
        for tag in taxonomy_terms(item, "post_tag"):
            if tag.casefold() not in category_keys:
                categories.append(tag)
                category_keys.add(tag.casefold())
        categories.sort(key=str.casefold)

        record: dict[str, object] = {
            "title": title,
            "date": date,
            "slug": slug,
            "draft": status != "publish",
            "aliases": aliases,
            "categories": categories,
            "featured_image": featured_image,
        }
        section = "posts" if post_type == "post" else "pages"
        destination = ROOT / "content" / section / f"{slug}.md"
        records.append((destination, front_matter(record) + "\n\n" + body.rstrip() + "\n"))
    return records


def download_media(media: dict[str, str], overwrite: bool) -> list[str]:
    opener = urllib.request.build_opener(SameSiteRedirectHandler())
    missing: list[str] = []
    for url_path, source_url in sorted(media.items()):
        destination = ROOT / "static" / urllib.parse.unquote(url_path.lstrip("/"))
        destination.parent.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(
            source_url, headers={"User-Agent": "MadeForCloud-Hugo-Migration/1.0"}
        )
        try:
            with opener.open(request, timeout=30) as response:
                length = response.headers.get("Content-Length")
                if length and int(length) > MAX_MEDIA_BYTES:
                    raise ValueError(f"Media file exceeds the 32 MiB limit: {source_url}")
                data = response.read(MAX_MEDIA_BYTES + 1)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                print(
                    f"Media unavailable (HTTP 404), not copied: {source_url}",
                    file=sys.stderr,
                )
                missing.append(url_path)
                continue
            raise ValueError(
                f"Could not download media (HTTP {error.code}): {source_url}"
            ) from error
        if len(data) > MAX_MEDIA_BYTES:
            raise ValueError(f"Media file exceeds the 32 MiB limit: {source_url}")
        destination.write_bytes(data)
        print(f"Downloaded {url_path}")
    return missing


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="WordPress WXR XML export")
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="replace existing imported content and media files",
    )
    args = parser.parse_args()

    try:
        root = ET.parse(args.export).getroot()
        items = root.findall("./channel/item")
        attachment_paths: dict[str, str] = {}
        for item in items:
            if text(item, "wp:post_type") == "attachment":
                attachment_id = text(item, "wp:post_id")
                url = text(item, "wp:attachment_url")
                if attachment_id and url:
                    attachment_paths[attachment_id] = media_location(url)[0]
        media = media_urls(items)
        records = build_records(items, attachment_paths)

        outputs = [path for path, _ in records]
        outputs.extend(
            ROOT / "static" / urllib.parse.unquote(path.lstrip("/"))
            for path in media
        )
        if not args.overwrite:
            existing = [path for path in outputs if path.exists()]
            if existing:
                raise FileExistsError(
                    "Import would overwrite existing files; use --overwrite to proceed: "
                    + ", ".join(str(path.relative_to(ROOT)) for path in existing[:5])
                )

        missing = download_media(media, args.overwrite)
        for destination, content in records:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")
        print(
            f"Imported {len(records)} posts/pages and downloaded "
            f"{len(media) - len(missing)} of {len(media)} media files."
        )
        if missing:
            print(
                f"{len(missing)} referenced media file(s) returned 404; "
                "restore them from a WordPress backup to avoid broken images.",
                file=sys.stderr,
            )
    except (ET.ParseError, OSError, ValueError, urllib.error.URLError) as error:
        print(f"WordPress import failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
