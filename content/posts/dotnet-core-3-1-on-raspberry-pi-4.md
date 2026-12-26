---
title: "Dotnet core 3.1 on Raspberry Pi 4"
date: "2020-03-29T15:33:16"
slug: "dotnet-core-3-1-on-raspberry-pi-4"
draft: false
aliases:
  - "/2020/03/29/dotnet-core-3-1-on-raspberry-pi-4/"
categories:
  - "dotnet"
  - "RPI"
---

<!-- wp:paragraph -->
<p>Don't believe sites telling you it's hard to install Dotnet core on a Raspberry Pi 4 - it isn't and hopefully I haven't tempted fate by showing how simple it is  :-) </p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>pi@raspberrypi:~ $ lsb_release -a
No LSB modules are available.
Distributor ID: Raspbian
Description:    Raspbian GNU/Linux 10.3 (buster)
Release:        10.3
Codename:       buster</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Wander over to <a href="https://dotnet.microsoft.com/download/dotnet-core/scripts">https://dotnet.microsoft.com/download/dotnet-core/scripts</a> and you'll find the installation script.    You can download the bash script and execute it.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>pi@raspberrypi:~ $ bash dotnet-install.sh
dotnet_install: Warning: Unable to locate zlib. Probable prerequisite missing; install zlib.
dotnet-install: Downloading link: https://dotnetcli.azureedge.net/dotnet/Sdk/3.1.201/dotnet-sdk-3.1.201-linux-arm.tar.gz
dotnet-install: Extracting zip from https://dotnetcli.azureedge.net/dotnet/Sdk/3.1.201/dotnet-sdk-3.1.201-linux-arm.tar.gz
dotnet-install: Adding to current process PATH: `/home/pi/.dotnet`. Note: This change will be visible only when sourcing script.
dotnet-install: Installation finished successfully.</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then it's just a simple case of adding <strong>/home/pi/.dotnet  </strong>to your system PATH variable.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>pi@raspberrypi:~ $ dotnet --version
3.1.201</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Wondering about the missing pre-requisite for zlib - so was I.  The installer is looking for zlib via a ldconfig command.  It seems package zlib1g-dev installs it as libz so the check fails.   I'll update this post if I run into any actual problems.</p>
<!-- /wp:paragraph -->
