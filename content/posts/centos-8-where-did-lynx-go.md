---
title: "Centos 8 - where did Lynx go ?"
date: "2019-11-04T10:55:04"
slug: "centos-8-where-did-lynx-go"
draft: false
aliases:
  - "/2019/11/04/centos-8-where-did-lynx-go/"
categories:
  - "Linux"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>It's always fun when you build a system at a new OS level and things have moved around.  But having Lynx disappear made me a #sadpanda.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Fortunately, it wasn't far away - it's been moved to the PowerTools repository which you can enable with a quick:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>dnf config-manager --set-enabled PowerTools</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p> Then you can install my favourite  little text based web browser again.</p>
<!-- /wp:paragraph -->
