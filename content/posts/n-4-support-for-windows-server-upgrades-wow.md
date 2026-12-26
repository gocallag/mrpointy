---
title: "N-4 support for Windows Server Upgrades - Wow?"
date: "2026-06-05T17:08:00"
slug: "n-4-support-for-windows-server-upgrades-wow"
draft: false
aliases:
  - "/2026/06/05/n-4-support-for-windows-server-upgrades-wow/"
categories:
  - "Windows"
---

<!-- wp:paragraph -->
<p>Windows Server 2025 is well and truly here, and Microsoft is pushing hard to convince you that this is the smoothest upgrade cycle in years. They’re not wrong but is it the whole story. If you’re running 2012 R2, 2016, 2019, or 2022, the new <strong>N‑4 in‑place upgrade support</strong> means you <em>can</em> jump straight to 2025 in one hop. That’s a big deal. But whether you really can do this is a different question.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you’re still on 2012 R2, this is your last lifeline.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Media‑Based Upgrade: The Official Story vs Reality</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Microsoft claims the ISO‑based upgrade takes “under an hour per server.” Sure, in a lab. With clean images. And no vendor agents. And no ancient NIC drivers. And no weird backup software from 2014. I was able to easily do it under these ideal conditions.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In the real world, which is often quite messy (today's understatement), expect:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li><strong>Several hours</strong> for typical servers - some of these old physical servers take 15 minutes to boot.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Longer</strong> for anything with third‑party agents, monitoring hooks, or legacy storage drivers</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Rollback time</strong> if something breaks (and something always breaks). Do you have a rollback plan for your in-place upgrade?  Does your backup actually work?</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Still, the process is quite straightforward: mount ISO ---&gt; run setup ---&gt; choose “Keep files, settings, and apps” ---&gt; Ok, some form of conversation with a deity may help here.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Virtual Machines: The Easy Path (Mostly)</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>If you’re on <strong>Hyper‑V</strong>, Microsoft is right: upgrades are usually painless. Hyper‑V integration components update automatically during setup.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you’re on VMware, Nutanix, Proxmox, or anything else, Microsoft’s advice is blunt but correct:</p>
<!-- /wp:paragraph -->

<!-- wp:quote -->
<blockquote class="wp-block-quote"><!-- wp:paragraph -->
<p><strong>Update your guest drivers first. Outdated virtualization drivers are the #1 cause of upgrade failures.</strong> </p>
<!-- /wp:paragraph --></blockquote>
<!-- /wp:quote -->

<!-- wp:paragraph -->
<p>Ignore this and you’ll be staring at a recovery console and re-considering your life choices.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Physical Servers: Where Things Get Messy</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Microsoft politely hints that your 2012 R2 hardware is “about 15 years old.” Translation: <strong>Your server is a fossil. Don’t expect miracles.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You must validate:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>NIC drivers</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>HBAs</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>RAID/storage controllers</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>PCIe cards</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Out‑of‑band management firmware</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>If any of these lack 2025‑compatible drivers, you’re choosing between:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Buying new hardware</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Virtualizing the workload</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Moving it to the cloud</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Or hoping</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Planning: The Part Everyone Skips Until It’s Too Late</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Microsoft’s checklist is great, but incomplete. But really put some thought into these as well ...</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li><strong>Uninstall old antivirus/EDR agents</strong> as they break upgrades constantly</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Disable third‑party disk encryption</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Remove legacy monitoring agents</strong> (SolarWinds, SCOM, etc.)</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Disconnect from SANs you don’t need during upgrade</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Expect to reboot multiple times</strong> even after the upgrade completes</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>The main missing step: <strong>Fix whatever broke. Something always breaks.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:quote -->
<blockquote class="wp-block-quote"><!-- wp:paragraph -->
<p><strong>You cannot in‑place upgrade domain controllers.</strong> Don't even bother trying, let me help you here - no, stop, don't, you can thank me later</p>
<!-- /wp:paragraph --></blockquote>
<!-- /wp:quote -->

<!-- wp:paragraph -->
<p>The process for Active Directory upgrades remains the same as it has been for 20 years: Deploy new DC, Replicate, Demote / Promote, Raise Functional Levels.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Licensing: The Part Everyone Forgets</strong> - I say everyone, but it was me - I forgot.</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>If you have <strong>Software Assurance</strong>, you’re fine. If you rely on <strong>KMS</strong>, make sure it’s updated — 2025 requires new keys.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>If the Upgrade Fails</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Microsoft recommends:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Checking logs in <code>C:\Windows\Panther</code></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Running <strong>SetupDiag</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Restoring from backup</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Final Thoughts</strong></h2>
<!-- /wp:heading -->

<!-- wp:quote -->
<blockquote class="wp-block-quote"><!-- wp:paragraph -->
<p><strong>If you didn’t test the upgrade on a clone first, you’re already headed for disaster - think of your future self.</strong></p>
<!-- /wp:paragraph --></blockquote>
<!-- /wp:quote -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You can find more details at <a href="https://techcommunity.microsoft.com/blog/windowsservernewsandbestpractices/upgrading-to-windows-server-2025-from-windows-server-2012-r2-2016-2019-or-2022-u/4456406">Upgrading to Windows Server 2025 from Windows Server 2012 R2, 2016, 2019, or 2022 using Media (ISO) | Microsoft Community Hub</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><img alt="" src="blob:https://madeforcloud.com/9aaba871-001a-48b2-97be-83883710a38c"></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
