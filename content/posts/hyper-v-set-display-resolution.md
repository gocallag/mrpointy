---
title: "Hyper-V set display resolution"
date: "2024-05-18T14:54:16"
slug: "hyper-v-set-display-resolution"
draft: false
aliases:
  - "/2024/05/18/hyper-v-set-display-resolution/"
categories:
  - "Hyper-V"
---

<!-- wp:paragraph -->
<p>With all the migration from VMware to other sources, Hyper-V is making quite a comeback. Hyper-V is a lot better than the good (aka bad) old days, but you still need to know how to handle certain quirks.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In this case I needed to change the resolution of my Hyper-V windows guest to something higher as it was stuck on the default 1152x864.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>It's simple to fix, just shutdown your VM in the Hyper-V manager (or use powershell) and when the system is down, open a powershell window and use.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>Set-VMVideo -VMName "&lt;Name of VM in Manager>" -HorizontalResolution 1920 -VerticalResolution 1080 -ResolutionType Single</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then when you power the VM back on and access via the Hyper-V display option you will have a VM with the larger screen resolution.</p>
<!-- /wp:paragraph -->
