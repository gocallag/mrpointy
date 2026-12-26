---
title: "Ansible Data Manipulation with Modules"
date: "2026-06-06T11:45:00"
slug: "ansible-data-manipulation-with-a-module"
draft: false
aliases:
  - "/2026/06/06/ansible-data-manipulation-with-a-module/"
categories:
  - "Ansible"
  - "Proxmox"
---

<!-- wp:paragraph -->
<p>Ansible loves to pretend that YAML is a programming language. It isn’t. And every engineer who has ever tried to munge data inside a playbook knows the pain. You have filters everywhere, Jinja spaghetti, and tasks that look like they were written during a period of sleep deprivation. How do I know, guilty as charged.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>Just to be clear, what i'm saying is YAML and Jinja are not intended to be a Data‑Processing stack</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The usual Ansible talking point is that “Ansible is declarative, not imperative”. Sure. But then I immediately need to write imperative logic in Jinja because the playbook layer simply isn’t built for data transformation. I do it, you do it, we've all done it.  It's usually quick, and depending on the use case, relatively painless, but at some point, you've taken it too far. I know I have, so I'm talking about it now. Automation should be declarative, but you need imperative to achieve declarative - stuff needs to be queried and computed to achieve a desired state. Ansible provides all the batteries needed to achieve this.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The pain points you run into are real, you end up with:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Complex list/dict transformations</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Conditional logic that becomes unreadable in YAML</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Repeated filter chains that break the moment your data shape changes</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Playbooks that become untestable because the logic is embedded in templates</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p><strong>Fundamentally</strong>, <strong>if you’re doing anything non‑trivial with data, YAML based tasks and Jinja are the wrong tool.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Ansible does have a s<strong>olution: Move the logic into a module</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><strong>Stop abusing filters, YAML, Jinja. Write a module.</strong> <strong>If your playbook contains more than two chained filters, or chains of set_facts, or complex jinja, you probably should have written a module.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>I've written my fair share of modules, they aren't that difficult, but my mindset has always gone to the convoluted set_fact, conditional, filter, jinja fiasco - because somehow it seems easier at the time. Perhaps it is when you're trying to capture that initial thought process. But at some point, you need to give yourself a reality check, and maybe it's just simpler to start with modules than convert later. That's the thought experiment i'd like you to consider. A module gives you:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Real programming constructs</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Real error handling</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Real testability</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Real maintainability</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Real version control and reuse</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>Why is this a better Pattern</strong>?</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><strong>Input validation - YAML doesn’t. Playbooks don't, (don't say assert to me as i've abused that as well).  Jinja definitely doesn’t.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Modules let you validate input before you do your thing with it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Modules are testable</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You can unit test a module. You cannot unit test a Jinja filter chain inside a task, and when your processing is a sequence of knitted tasks full of set_facts and recursive playbook calls, you've crossed the line into prayer-based testing.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Modules are reusable across roles and playbooks</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Copy‑pasting filter chains, or jinja compute, or those wonderful blocks of set_facts and conditionals is how outages happen.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Modules reduce cognitive load</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A 20‑line Python function is easier to understand than a 20‑line set_fact, conditional, jinja monstrosity.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The summary is <strong>Playbooks orchestrate.</strong> <strong>Modules compute.</strong> This is how Ansible should always have been used.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">So, what is my example problem and how do I fix it with modules. </h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>My ansible role was running Proxmox backups in my home lab. I was only backing up systems in my lab that had been powered on since the last backup, either daily or weekly. My pve_backup role was doing all of the following in YAML:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Multi‑node API discovery</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Cross‑node VM enumeration</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Tag parsing and normalization</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Per‑VM filtering</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Per‑VM state evaluation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Time‑window logic</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Task‑history correlation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Backup triggering</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>UPID polling</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Error handling</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is <strong>imperative logic</strong>. YAML + Jinja is <strong>not</strong> an imperative language. I had effectively built a Python program using a markup language.  Yay me!</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Based on my thought process that I describe above, I could identify many 'code smells':</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Excessive </strong><code>set_fact</code></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is always a sign the playbook is doing computation, not orchestration.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Nested loops + sub elements</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is a red flag that the data model is too complex for YAML.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Repeated REST calls with identical headers</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Modules handle this cleanly; playbooks do not.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Per‑VM include files</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is a workaround for the fact that YAML cannot express real logic.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>State accumulation (</strong><code>vms_powered_on_last_week</code><strong>)</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is business logic, not orchestration.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>UPID polling in YAML</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is the worst possible place to do it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Debug statements everywhere</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Because debugging YAML logic is hell.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>My role wasn't bad in the terms that it did 'work'. It’s simply doing something <strong>Ansible playbooks were never designed to do</strong>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">How did I refactor this mess?</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A good module model I use is:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>One module = one conceptual operation</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>My conceptual operations are:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>“Given a Proxmox cluster, return the list of VMIDs that should be backed up.”</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>“Given a VMID, run vzdump and wait for completion.”</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That’s it. Two modules replace ~300 lines of gnarly YAML.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Why this is objectively better (oh and I simply feel better about it)</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p><strong>Testable</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You can unit‑test the module logic without running Ansible.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Faster</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Fewer tasks, leading to fewer forks, leading to fewer HTTP sessions.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Maintainable</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>No more Jinja filter soup.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Debuggable</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>You can print structured Python objects, not YAML hacks.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Reusable</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Other roles can use the same modules.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Correct abstraction</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Playbooks orchestrate. Modules compute.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">In summary</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Think of your future self now :-)</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Train yourself to spot the above code smells sooner rather than later.</p>
<!-- /wp:paragraph -->
