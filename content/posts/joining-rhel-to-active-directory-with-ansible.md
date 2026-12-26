---
title: "Joining RHEL to Active Directory with Ansible"
date: "2026-06-06T14:30:51"
slug: "joining-rhel-to-active-directory-with-ansible"
draft: true
categories:
  - "Ansible"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>Most guides on joining Linux hosts to Active Directory read like a ritual incantation - install 12 packages, edit 4 config files, pray to SSSD, and hope Kerberos doesn’t gaslight you. You have a sequence of commands and file edits that scream <em>“please automate me”</em>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Let’s fix that.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This post breaks down the AD‑join process and reframes it as <strong>Ansible‑first automation</strong>, because if you’re managing more than one host, doing this by hand is a waste of your weekend. Yes, i'm writing this on the weekend, please don't judge me.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading"><strong>Why AD Integration Matters (and Why You Should Automate It)</strong></h4>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Local users everywhere? A nightmare.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Shared accounts? Even worse, logging becomes useless.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>HR never telling IT when someone leaves? Universal pain.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>The fix is quite effective - <strong>Use AD + SSSD + RBAC groups</strong> so Linux machines inherit the same lifecycle automation already managed in AD.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you're doing it using the 'M' word (manual) you have to do the following.</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Install packages</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Drop CA chains</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Write SSSD configs</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Write sudoers files</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Join the domain</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Enable services</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Configure authselect</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>I was thinking that’s fine for a lab and that it’s unacceptable for production, but in reality, it's not fine anywhere.</p>
<!-- /wp:paragraph -->
