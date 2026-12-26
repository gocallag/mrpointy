---
title: "Permanently mount a CIFS share on Linux"
date: "2025-03-27T10:28:52"
slug: "permanently-mount-a-cifs-share-on-linux"
draft: false
aliases:
  - "/2025/03/27/permanently-mount-a-cifs-share-on-linux/"
categories:
  - "Linux"
---

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading"></h4>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><span style="text-decoration: underline;">Install the required packages</span></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You will need to install the cifs-utils package to mount a network drive on an Ubuntu Linux system. </p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo apt-get install -y cifs-utils</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>For a Red Hat based system you will also need the cifs-utils package, installed by <strong>dnf</strong></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo dnf install -y cifs-utils</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p><span style="text-decoration: underline;">Create a mount point</span></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Create a mount point for the CIFS share.  eg.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo mkdir /srv/cifs/&lt;share>      # where '&lt;share>' is the name of the share you want mounted</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><span style="text-decoration: underline;">Create a credentials file</span></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo vim /etc/credentials.&lt;share>   # where '&lt;share>' is the name of the share you want mounted</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Add the following contents to the credentials file, updating with your userid/password details to access your share.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>username=&lt;shareuser>
password=&lt;sharepassword></code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Make sure the credentials file is only visible to root</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo chown root:root /etc/credentials.&lt;share>      # where '&lt;share>' is the name of the share you want mounted
sudo chmod 600 /etc/credentials.&lt;share></code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p><span style="text-decoration: underline;">Add the mount to /etc/fstab</span></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>To mount the network drive permanently, you need to add an entry to the /etc/fstab file to ensure the share is mounted automatically when the system boots.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Open the /etc/fstab file in a text editor and add the following line:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>//&lt;ip address of your cifs server>/&lt;share> /srv/cifs/&lt;share> cifs credentials=/etc/credentials.&lt;share> 0 0</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p><span style="text-decoration: underline;">Testing the mount</span></p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>sudo mount -a
df -h
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p><br>This should show the CIFS share mounted at the specified mount point.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
