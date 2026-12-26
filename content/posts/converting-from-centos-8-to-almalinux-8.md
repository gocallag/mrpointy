---
title: "Converting from CentOS 8 to AlmaLinux 8"
date: "2022-07-12T15:06:15"
slug: "converting-from-centos-8-to-almalinux-8"
draft: false
aliases:
  - "/2022/07/12/converting-from-centos-8-to-almalinux-8/"
categories:
  - "AlmaLinux"
  - "Linux"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>This is more so that I can remember.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You need to get to the latest update level on the CentOS systems.  If the systems have been unloved you will likely find that they can no longer access the repos servers.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Change the baseurl to http://vault.centos.org/, comment out the mirrorlist as per this image.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":144,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="http://168.138.6.194/wp-content/uploads/2022/07/Screenshot-2022-07-12-144956-1024x387.png" alt="" class="wp-image-144"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>You'll need to do this in at least :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>/etc/yum.repos.d/CentOS-Linux-BaseOS.repo
/etc/yum.repos.d/CentOS-Linux-AppStream.repo</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then you can perform the required upgrade :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>dnf update
dnf upgrade</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then I suggest re-booting and you can then perform the AlmaLinux migration by :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>curl -O https://raw.githubusercontent.com/AlmaLinux/almalinux-deploy/master/almalinux-deploy.sh
bash almalinux-deploy.sh
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then the following should show that you've converted OK</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>cat /etc/os-release</code></pre>
<!-- /wp:code -->

<!-- wp:code -->
<pre class="wp-block-code"><code>cat /etc/os-release
NAME="AlmaLinux"
VERSION="8.6 (Sky Tiger)"
ID="almalinux"
ID_LIKE="rhel centos fedora"
VERSION_ID="8.6"
PLATFORM_ID="platform:el8"
PRETTY_NAME="AlmaLinux 8.6 (Sky Tiger)"
ANSI_COLOR="0;34"
LOGO="fedora-logo-icon"
CPE_NAME="cpe:/o:almalinux:almalinux:8::baseos"
HOME_URL="https://almalinux.org/"
DOCUMENTATION_URL="https://wiki.almalinux.org/"
BUG_REPORT_URL="https://bugs.almalinux.org/"

ALMALINUX_MANTISBT_PROJECT="AlmaLinux-8"
ALMALINUX_MANTISBT_PROJECT_VERSION="8.6"
REDHAT_SUPPORT_PRODUCT="AlmaLinux"
REDHAT_SUPPORT_PRODUCT_VERSION="8.6"</code></pre>
<!-- /wp:code -->
