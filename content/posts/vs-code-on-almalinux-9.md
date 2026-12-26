---
title: "VS Code on Almalinux 9"
date: "2025-02-14T13:23:46"
slug: "vs-code-on-almalinux-9"
draft: false
aliases:
  - "/2025/02/14/vs-code-on-almalinux-9/"
categories:
  - "AlmaLinux"
---

<!-- wp:paragraph -->
<p>Step 1. Add the signing key</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Step 2. Add the repository</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
echo -e  "&#91;vscode]\nname=packages.microsoft.com\nbaseurl=https://packages.microsoft.com/yumrepos/vscode/\nenabled=1\ngpgcheck=1\nrepo_gpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc\nmetadata_expire=1h" | sudo tee -a /etc/yum.repos.d/vscode.repo
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Step 3. Refresh the yum meta data</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
sudo dnf update -y
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Step 4. Install vscode</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
sudo dnf install code -y
</code></pre>
<!-- /wp:code -->
