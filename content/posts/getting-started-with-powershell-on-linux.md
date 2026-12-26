---
title: "Getting started with Powershell on Linux"
date: "2021-11-26T17:16:12"
slug: "getting-started-with-powershell-on-linux"
draft: false
aliases:
  - "/2021/11/26/getting-started-with-powershell-on-linux/"
categories:
  - "Powershell"
  - "Red Hat"
  - "Ubuntu"
---

<!-- wp:paragraph -->
<p>First of all, simply don't believe anyone who says that it's hard to install Powershell on Linux.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2>Installing on a Red Hat clone (eg. Centos 8)</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>This wont take long.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>curl https://packages.microsoft.com/config/rhel/7/prod.repo | sudo tee /etc/yum.repos.d/microsoft.repo
sudo yum install -y powershell</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>That's it</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2>Installing on Ubuntu 20.04 and above</h2>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo snap install powershell --classic</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Again, that's it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In both cases you can then launch the shell  via :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>$ pwsh
PowerShell 7.2.0
Copyright (c) Microsoft Corporation.

https:&#47;&#47;aka.ms/powershell
Type 'help' to get help.

PS /home/gocallag> </code></pre>
<!-- /wp:code -->
