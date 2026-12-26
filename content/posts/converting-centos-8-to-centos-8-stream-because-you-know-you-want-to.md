---
title: "Converting Centos 8 to Centos 8 Stream - because you know you want to!"
date: "2021-01-27T20:21:41"
slug: "converting-centos-8-to-centos-8-stream-because-you-know-you-want-to"
draft: false
aliases:
  - "/2021/01/27/converting-centos-8-to-centos-8-stream-because-you-know-you-want-to/"
categories:
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>This is more so I can remember, but it's basically 3 steps.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Apply all the latest patches to your Centos 8 systems</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>dnf update -y
reboot</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then install the Centos 8 stream repo's</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>dnf install -y centos-release-stream</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then swap from Centos Linux repo's to Centos stream repo's</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>dnf swap -y centos-{linux,stream}-repos</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then do a distro sync to get everything back in sync</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>dnf distro-sync -y
reboot</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>You should be golden at this point</p>
<!-- /wp:paragraph -->
