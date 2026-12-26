---
title: "Microsoft Edge on Almalinux 9"
date: "2025-02-14T13:18:15"
slug: "microsoft-edge-on-almalinux-9"
draft: false
aliases:
  - "/2025/02/14/microsoft-edge-on-almalinux-9/"
categories:
  - "AlmaLinux"
---

<!-- wp:paragraph -->
<p>Step 1. Import the key</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Step 2. Add the repos</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
sudo dnf config-manager --add-repo https://packages.microsoft.com/yumrepos/edge
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Step 3. Refresh the yum meta data</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
sudo dnf update --refresh
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Step 4. Install Edge</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
sudo dnf install microsoft-edge-stable
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Microsoft Edge should now be available for you to use either via the CLI or the Gnome Deskop</p>
<!-- /wp:paragraph -->
