---
title: "Taming Ansible Molecule"
date: "2026-07-17T14:29:35"
slug: "taming-ansible-molecule"
draft: true
categories:
  - "Uncategorized"
---

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>A Practical, Multi‑Platform, Enterprise‑Grade Guide for Engineers Who Just Want Their Tests to Run</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Ansible Molecule is powerful, but let’s be honest. It’s also a PITA. Historically it tried to be everything, a provisioning tool, a test runner, a verifier, a container orchestrator, and the result was complexity, inconsistency, and a lot of Python debugging you never wanted.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Molecule 26 finally simplifies the model; however, the documentation can be challenging to navigate to get something working. For me, I treat Molecule like a CI validation pipeline instead of a local dev tool and found it becomes more predictable, maintainable, and genuinely useful.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Molecule is not <code>docker-compose</code>. It’s not a REPL. It’s not meant to be run 50 times an hour. However, that's not a problem if you want to.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Molecule is best as a <strong>contract validator</strong> for your automation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The winning pattern I've settled on:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li><strong>One scenario per role</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>One converge.yml</strong> that mirrors production</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>One verify.yml</strong> that asserts the desired state</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Zero Python</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Zero custom drivers</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Zero scenario sprawl</strong></li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This mindset eliminates 80% of Molecule pain, oh and of course, i'm about to give you some working molecule configurations.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>Core Setup: The Minimal, Maintainable Molecule Structure</strong></h3>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>molecule/
  default/
    molecule.yml
    create.yml
    destroy.yml
    converge.yml
    verify.yml
    side_effect.yml   # optional but powerful
</code></pre>
<!-- /wp:code -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>molecule.yml</strong></h3>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>

platforms:
  - name: ubuntu-2404
    image: ubuntu:24.04
  - name: rocky9
    image: rockylinux:9
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This is the foundation for everything else.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>Multi‑Platform Molecule Testing: The Most Important Advanced Pattern</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Multi‑platform testing is the single most valuable Molecule technique. It solves:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>cross‑distro drift</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>CI explosion</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>inconsistent role behavior</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>hidden idempotence failures</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Instead of multiple scenarios like this:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>molecule/
  rhel/
  ubuntu/
  debian/
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>You use <strong>one scenario with multiple platforms</strong>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>Why this matters</strong></h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>deterministic test flow</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>shared converge logic</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>shared verify logic</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>parallel execution in CI</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>minimal maintenance overhead</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>How Multi‑Platform Testing Works</strong></h3>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">0. Setup</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>venv create</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>pip install molecule</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>ansible-galaxy collection install containers.podman</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading"><strong>1. One converge.yml for all platforms</strong></h4>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- hosts: all
  roles:
    - foo.bar.my_role
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Your role should handle distro differences internally. That's what ansible does after all. If it can’t, Molecule will expose that, which is exactly the point.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading"><strong>2. Platform‑specific assertions in verify.yml</strong></h4>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- hosts: rocky9
  tasks:
    - assert:
        that:
          - "'dnf' in ansible_facts.packages"

- hosts: ubuntu-2404
  tasks:
    - assert:
        that:
          - "'apt' in ansible_facts.packages"

</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Test <strong>behavior</strong>, not implementation.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading"><strong>3. Shared tests using groups</strong></h4>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- hosts: all
  tasks:
    - assert:
        that:
          - "services&#91;'myservice'].state == 'running'"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This keeps verify.yml clean and scalable.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading"><strong>4. Use host_vars to avoid branching inside your role</strong></h4>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>provisioner:
  inventory:
    host_vars:
      rhel9:
        pkg_mgr: dnf
      ubuntu2204:
        pkg_mgr: apt
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then your role uses:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- package:
    name: "{{ my_package }}"
    state: present
    use: "{{ pkg_mgr }}"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This keeps your role deterministic and Molecule‑friendly.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading"><strong>5. Cross‑platform idempotence testing</strong></h4>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Run:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>molecule converge
molecule converge
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>If anything changes on any platform, you have a real bug.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Idempotence failures often reveal:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>missing handlers</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>template churn</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>incorrect package state logic</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>service restart loops</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>distro‑specific defaults</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is one of Molecule’s most valuable signals.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading"><strong>Advanced Molecule Patterns (Merged)</strong></h1>
<!-- /wp:heading -->

<!-- wp:heading -->
<h2 class="wp-block-heading">🧩 <strong>1. Side‑Effect Testing (State Transitions)</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Test not just the final state — test transitions.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Example:</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">converge.yml</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Install + enable service.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">side_effect.yml</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Disable service.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">verify.yml</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Assert disabled.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This pattern validates real‑world lifecycle behavior.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">🧪 <strong>2. Failure‑Mode Testing (Expected Failures)</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Test guardrails:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>yaml</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- command: /usr/bin/myapp --check
  register: result
  failed_when: result.rc == 0
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This is essential for:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>validation roles</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>compliance roles</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>guardrail enforcement</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading">🧱 <strong>3. Layered Converge (Build → Configure → Harden)</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Split logic:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>prepare.yml — OS prep</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>converge.yml — main role</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>verify.yml — functional tests</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>verify_harden.yml — security tests</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Example hardened check:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>yaml</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- find:
    paths: /
    recurse: yes
  register: files

- assert:
    that: "files.matched | length == 0"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This mirrors enterprise pipelines.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">🧬 <strong>4. Dynamic Inventory (Feature Flags)</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Test multiple modes:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>yaml</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>host_vars:
  instance:
    role_mode: "{{ lookup('env', 'ROLE_MODE') | default('standard') }}"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Run:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Code</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>ROLE_MODE=standard molecule test
ROLE_MODE=hardened molecule test
ROLE_MODE=debug molecule test
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Perfect for roles with conditional behavior.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">🧰 <strong>5. Collection‑Level Testing (Modules &amp; Plugins)</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Test custom modules:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>yaml</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- foo.bar.my_custom_module:
    param: value
  register: result

- assert:
    that:
      - result.msg == "OK"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Ensures your Python logic behaves consistently across distros.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">🧱 <strong>6. Contract‑Based Testing (Enterprise‑Grade Validation)</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Define a contract:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>role must be idempotent</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>role must not modify unmanaged files</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>role must not open unexpected ports</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>role must not create world‑writable files</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Then enforce it:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>yaml</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- assert:
    that:
      - "'/etc/passwd' not in ansible_facts.files_changed"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This turns Molecule into a <strong>policy engine</strong>, not just a test runner.</p>
<!-- /wp:paragraph -->
