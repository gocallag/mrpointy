---
title: "AlmaLinux 10 - Install docker-ce"
date: "2025-10-19T09:13:25"
slug: "almalinux-10-install-docker-ce"
draft: false
aliases:
  - "/2025/10/19/almalinux-10-install-docker-ce/"
categories:
  - "AlmaLinux"
  - "Docker"
---

<!-- wp:paragraph -->
<p>You can read lots of blogs about this. This is the simple minimal version :-)</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Assuming you're doing everything as root, but if you aren't then prefix these commands with sudo as appropriate for your environment.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
dnf install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl enable --now docker</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>That's it. Done.  Now if you want to allow non-root users to use docker.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code> usermod -aG docker user   # user is the non-root user you want to be able to use docker</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
