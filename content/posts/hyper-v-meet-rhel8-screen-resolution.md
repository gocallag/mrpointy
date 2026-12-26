---
title: "Hyper-V meet RHEL8 - screen resolution"
date: "2019-10-31T10:44:29"
slug: "hyper-v-meet-rhel8-screen-resolution"
draft: false
aliases:
  - "/2019/10/31/hyper-v-meet-rhel8-screen-resolution/"
categories:
  - "Hyper-V"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>I'm running Hyper-V on my laptop and I'm also doing work with RHEL 8 desktops.  Alas,  the default screen resolution you get is the rather odd 1152x864.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In order to make this more reasonable, such as the 1920x1080 full screen resolution on my laptop you have to set the hyper-v framebuffer at boot time.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo grubby --update-kernel=ALL --args="video=hyperv_fb:1920x1080"</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>You'll likely need to do this after each kernel update.  </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>May the full screen be with you.</p>
<!-- /wp:paragraph -->
