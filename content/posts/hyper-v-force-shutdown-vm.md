---
title: "Hyper-V force shutdown VM"
date: "2024-05-18T15:05:10"
slug: "hyper-v-force-shutdown-vm"
draft: false
aliases:
  - "/2024/05/18/hyper-v-force-shutdown-vm/"
categories:
  - "Hyper-V"
---

<!-- wp:paragraph -->
<p>Let's face it, sometimes a Hyper-V gets stuck in a funny state and you can't shut it down from the UI. Fear not, you can easily force it down using powershell.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Firstly, get the guid of the VM.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>$VMID = (Get-VM '&lt;name of the VM from the hyper-v manager (or Get-VM)').id</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then, find the process that's running that VM.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>$VMProcess = (Get-WMIObject Win32_Process | ? {$_.Name -match 'VMWP' -and $_.CommandLine -match $VMID})</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then you can force stop that process.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>Stop-Process ($VMProcess.ProcessId) –Force</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Hey presto, the VM should be down.</p>
<!-- /wp:paragraph -->
