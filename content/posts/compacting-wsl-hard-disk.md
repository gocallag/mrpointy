---
title: "Compacting WSL hard disk"
date: "2024-12-24T16:03:54"
slug: "compacting-wsl-hard-disk"
draft: false
aliases:
  - "/2024/12/24/compacting-wsl-hard-disk/"
categories:
  - "Windows"
  - "WSL"
---

<!-- wp:paragraph -->
<p>Like many people I am an extensive user of WSL and Linux under Windows in general. It's the only real option I have at work and it's quite a reasonable proposition.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That being said though, the WSL vhdx files can grow as you're doing Linux work and while you can (and should) clean up side the Linux environment it's not reflected back to windows as free space.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>So how do you compact your WSL file?</p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true} -->
<ol class="wp-block-list"><!-- wp:list-item -->
<li>Shutdown your WSL system.<br><br><code>wsl.exe --list --verbose   # note the verbose is required to get the state</code> <br><img class="wp-image-235" style="width: 600px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-163339.png" alt="Output from wsl.exe to show running WSL environment"><br><br><code>wsl.exe --terminate Ubuntu-24.04</code><br><img class="wp-image-238" style="width: 600px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-163855.png" alt="This shows the output of the wsl command with the instance being terminated"><br></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Shrink the disk using <strong>diskpart</strong><br><br><code>diskpart</code><br><br><img class="wp-image-239" style="width: 600px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-164232.png" alt="The diskpart dialogue is displayed"><br><br>You need to <strong>select</strong> the vhdx file for your WSL instance.  The VHDX file is typically found in your <strong>AppData</strong> folder. In my case it was this.<br><br><img class="wp-image-240" style="width: 800px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-164716.png" alt="Windows explorer show the location of my VHDX file"><br><br>I copy the VHDX file location as a path.<br><br><img class="wp-image-241" style="width: 800px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-164903.png" alt="The easiest way to get the full filename + path is to use explorer to copy as path"><br><br>DISKPART> <code>select vdisk file="C:\Users\geoff\AppData\Local\Packages\CanonicalGroupLimited.Ubuntu24.04LTS_79rhkp1fndgsc\LocalState\ext4.vhdx"</code><br><br><img class="wp-image-242" style="width: 800px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-165237.png" alt="Output from selecting the vdisk in diskpart
"><br></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Compact the vdisk<br><br>DISKPART> <code>compact vdisk</code><br><br><img class="wp-image-243" style="width: 800px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-165742.png" alt="output of diskpart compact "><br></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>The results.<br><br>BEFORE<br><br><img class="wp-image-240" style="width: 800px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-164716.png" alt="Explorer vhdx filesize before compact"><br><br>AFTER<br><br><img class="wp-image-244" style="width: 800px;" src="/wp-content/uploads/2024/12/Screenshot-2024-12-24-165909.png" alt="Explorer vhdx file size after compact"><br><br>As you can see, i've freed up nearly 6Gb.<br></li>
<!-- /wp:list-item --></ol>
<!-- /wp:list -->
