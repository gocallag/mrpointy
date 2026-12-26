---
title: "Getting WSL2 just right"
date: "2024-06-30T14:03:35"
slug: "getting-wsl2-just-right"
draft: false
aliases:
  - "/2024/06/30/getting-wsl2-just-right/"
categories:
  - "Hyper-V"
  - "Windows"
  - "WSL"
---

<!-- wp:paragraph -->
<p>Recent changes to WSL2 by Microsoft have made using Linux on Windows even more comfortable. I'll describe some of the options and their use below.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Firstly, do you have WSL2 installed?  If not, then this will help <a href="https://learn.microsoft.com/en-us/windows/wsl/install-manual#step-1---enable-the-windows-subsystem-for-linux">https://learn.microsoft.com/en-us/windows/wsl/install-manual#step-1---enable-the-windows-subsystem-for-linux</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In order to best use WSL, you of course need to have a distribution installed. Ubuntu is one of the easiest and most common to install.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>wsl --list --online           #check what distros are available
wsl --install -d Ubuntu-24.04 #latest at the time of writing</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Now that you have a distro installed, we have something to configure. There are 2 configuration files that customise the distribution experience under WSL2.  <strong>wsl.conf and .wslconfig</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>wsl.conf </strong>contains per-distribution settings, whereas<strong> .wslconfig</strong> configures global settings for the WSL2 environment.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>wsl.conf</strong> is stored in the /etc directory within the distribution.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>.wslconfig</strong> is stored in your %UserProfile% folder.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">.wslconfig</h1>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The .wslconfig file is in .ini format with the GA features found under section <strong>[wsl2]</strong>. There is also an <strong>[experimental]</strong> section for unreleased options. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Note: </strong>All options may not be available to you as they are Windows OS and WSL version dependent. You can reasonably assume if you are running Windows 11, 22H2 or higher that most of the options described below are available to you. This is not the complete list, just the one's I have found to be quite useful</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">GA features that I find useful</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Accessible via the <strong>[wsl2] </strong>section of the .wslconfig file</p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table><tbody><tr><td>Key</td><td>Value</td><td>Notes</td></tr><tr><td>memory</td><td>memory size (Mb, Gb)</td><td>Default is 50% of the windows memory. <strong>I find it useful to constrain the memory (in conjunction with the experimental memory release features below)</strong></td></tr><tr><td>processors</td><td>number</td><td>Default is the same as present in windows</td></tr><tr><td>localhostForwarding</td><td>true/false</td><td>Default is true, this allows your WSL2 application to be accessible via localhost:port</td></tr><tr><td>nestedVirtualization</td><td>true/false</td><td>Allow nesting inside WSL2, Windows 11+</td></tr><tr><td>networkingMode</td><td>string, NAT, mirrored</td><td>The default is NAT, mirrored turns on mirrored networking mode. <strong>Mirrored mode is a great addition for many of my use cases.</strong></td></tr><tr><td>firewall</td><td>true / false</td><td>Hyper-V firewall can filter WSL network traffic</td></tr><tr><td>dnsTunneling</td><td>false</td><td>see the experimental section</td></tr><tr><td></td><td></td><td></td></tr></tbody></table><figcaption class="wp-element-caption">Some of the GA features</figcaption></figure>
<!-- /wp:table -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Experimental (though very useful) features</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Accessible via <strong>[experimental]</strong> section of the .wslconfig file.</p>
<!-- /wp:paragraph -->

<!-- wp:table -->
<figure class="wp-block-table"><table><tbody><tr><td>Key</td><td>Value</td><td>Notes</td></tr><tr><td>autoMemoryReclaim</td><td>disabled</td><td>Default is disabled, but options list gradual and dropcache can dramatically return memory outside wsl2. <strong>I default to gradual.</strong></td></tr><tr><td>sparseVHD</td><td>false</td><td>When set to true new VHD's are created as sparse saving considerable disk with all the overprovisioning issues. <strong>By default, i'm using sparse, but then again i've been using sparse filesystems for many years</strong></td></tr><tr><td>useWindowsDnsCache</td><td>false</td><td>If you have dnsTunneling turned on then this option allows you to use or ignore what windows dns may've cached</td></tr><tr><td>hostAddressLoopback</td><td>false</td><td>if networkingMode is set to mirrored then the loopback 127.0.0.1 address can be used to access the host and the container depending on where the listening resource may be running - windows or wsl2. <strong>This is a great option if you want better sharing between windows and wsl2 distro. For example, i've had a mongo client on windows and mongo in wsl2 ubuntu</strong>. </td></tr></tbody></table><figcaption class="wp-element-caption">Some of the Experimental features</figcaption></figure>
<!-- /wp:table -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">wsl.conf</h1>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>As I mentioned above the <strong>/etc/wsl.conf</strong> within the distribution controls some interesting behaviours, especially on distro launch.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">[boot]</h2>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>systemd=true</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Solves the problem where you're reliant on systemd resources within your WSL2 distro.<strong> I normally have it turned on.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">[automount]</h2>
<!-- /wp:heading -->

<!-- wp:table -->
<figure class="wp-block-table"><table><tbody><tr><td>Key</td><td>Value</td><td>Notes</td></tr><tr><td>enabled</td><td>true / false</td><td>Allows windows fixed drives to be automatically mounted under /mnt (or where the root key points). <strong>I have this enabled by default</strong></td></tr><tr><td>root</td><td>/mnt</td><td>Where the mounts occur for auto mounted systems</td></tr><tr><td>mountFsTab</td><td>true/false</td><td>Allow the /etc/fstab to be processed at WSL distro boot time. Great to get those SMB/NFS mounts going. <strong>I have this set to true as I use a lot of NFS in my test environment.</strong></td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:paragraph -->
<p>Some things to note.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Windows disks are mounted using Drvfs and are by default case sensitive. You can override this behaviour for all or single drives. More information is available at <a href="https://devblogs.microsoft.com/commandline/per-directory-case-sensitivity-and-wsl/">Per-directory case sensitivity and WSL - Windows Command Line (microsoft.com)</a></p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">[network]</h2>
<!-- /wp:heading -->

<!-- wp:table -->
<figure class="wp-block-table"><table><tbody><tr><td>Key</td><td>Value</td><td>Notes</td></tr><tr><td>generateHosts</td><td>true/false</td><td>wsl will generate an appropriate /etc/hosts file based on the windows environment.<strong> I generally set this to true (the default).</strong></td></tr><tr><td>generateResolvConf</td><td>true/false</td><td>wsl will generate an appropriate list of dns resolvers. <strong>I generally set this to true (the default).</strong></td></tr><tr><td>hostname</td><td>string</td><td>This sets the hostname to be used within the distro. <strong>The default is the windows hostname, but this is useful if you run multiple WSL instances.</strong></td></tr></tbody></table></figure>
<!-- /wp:table -->
