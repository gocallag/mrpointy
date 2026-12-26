---
title: "Milestone 0.1.5 for Hyper-V ansible collection"
date: "2024-06-10T11:53:51"
slug: "milestone-0-1-5-for-hyper-v-ansible-collection"
draft: false
aliases:
  - "/2024/06/10/milestone-0-1-5-for-hyper-v-ansible-collection/"
categories:
  - "Ansible"
  - "Hyper-V"
---

<!-- wp:paragraph -->
<p>Milestone 0.1.5 has been achieved for the gocallag.hyperv collection which you can find in ansible galaxy at <a href="https://galaxy.ansible.com/ui/repo/published/gocallag/hyperv/">Ansible Galaxy - gocallag.hyperv</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Release notes for 0.1.5 can be found over at github at <a href="https://github.com/gocallag/hyperv/releases/tag/0.1.5">Release Milestone 0.1.5 · gocallag/hyperv (github.com)</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Further information on upcoming milestones and their associated features can be found at <a href="https://github.com/gocallag/hyperv/milestones">Milestones - gocallag/hyperv (github.com)</a></p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What's Changed</h2>
<!-- /wp:heading -->

<!-- wp:list -->
<ul><!-- wp:list-item -->
<li>Added Feature to vm_info to provide search capability by Name </li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Closed Issue 2 - Feature to allow vm info to search by power state and names </li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>BugFIX: Use the convertto-json , convertfrom-json to avoid loop in Exit-Json (limiting depth) </li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Closed Test Issue: Added verifier for vm_info module checks and cleanups</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Closed Test Issue: Added basic asserts for switch_info testing via molecule</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Closed Test Issue: Added verifier asserts for switch module as part of molecule testing </li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Closed Test Issue: Added assert based testing for vm module as part of molecule</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>BugFIX, Issue 12: bug vm info fails molecule verifier on running vm check </li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Feedback / Requests welcome.</p>
<!-- /wp:paragraph -->
