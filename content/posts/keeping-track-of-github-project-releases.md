---
title: "Keeping track of GitHub Project releases"
date: "2023-06-03T13:55:52"
slug: "keeping-track-of-github-project-releases"
draft: false
aliases:
  - "/2023/06/03/keeping-track-of-github-project-releases/"
categories:
  - "General"
  - "Github"
  - "govmomi"
  - "Outlook"
---

<!-- wp:paragraph -->
<p>As part of my work and personal life, I need to keep track of project releases and activities for certain projects. While you can easily 'watch' a project, this doesn't always work for how I want to be notified.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>So, for releases, I choose to track via the RSS feeds that github maintains for each project.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Github provides several 'ATOM' feeds for projects that can be consumed. As an example, I track releases for the <strong>govmomi</strong> project at <a href="https://github.com/vmware/govmomi/releases" data-type="URL" data-id="https://github.com/vmware/govmomi/releases">https://github.com/vmware/govmomi/releases</a>. The url for the RSS feed is in the format</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>https:&#47;&#47;github.com/:owner/:repo/releases.atom
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Which in my case would translate to :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>https:&#47;&#47;github.com/vmware/govmomi/releases.atom</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Now that I have the data, how do I consume it?  Well I also use Outlook for home and work, so a common approach that works for me is to utilise the 'RSS Feeds' section in outlook.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":151,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="/wp-content/uploads/2023/06/Screenshot-2023-06-03-134351.png" alt="" class="wp-image-151"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>A simple, right-click on the RSS Feeds brings up the following dialogue to add the RSS feed URL.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":152,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="/wp-content/uploads/2023/06/Screenshot-2023-06-03-134529.png" alt="" class="wp-image-152"/></figure>
<!-- /wp:image -->

<!-- wp:image {"id":153,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="/wp-content/uploads/2023/06/Screenshot-2023-06-03-134752.png" alt="" class="wp-image-153"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>And hey presto, you get the feed presented in the same format you come to expect from your email. </p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":154,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2023/06/Screenshot-2023-06-03-134956-1024x555.png" alt="" class="wp-image-154"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Of course, there are other RSS feed readers, but this makes keeping track of releases trivial for me, perhaps it will be useful for you.</p>
<!-- /wp:paragraph -->
