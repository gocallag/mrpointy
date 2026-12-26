---
title: "The Two Patterns of Ansible Automation"
date: "2026-07-12T12:01:14"
slug: "the-two-patterns-of-ansible-automation"
draft: false
aliases:
  - "/2026/07/12/the-two-patterns-of-ansible-automation/"
categories:
  - "Ansible"
  - "Ansible Tower"
  - "AWX"
---

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Pipeline Execution vs Controller Execution</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Most teams don’t realize they’re choosing an automation architecture every time they run a playbook. They think they’re choosing a tool. They’re actually choosing a <strong>pattern</strong>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In my opinion, there are only two patterns that matter:</p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true,"start":1} -->
<ol start="1" class="wp-block-list"><!-- wp:list-item -->
<li><strong>Pipeline‑Driven Execution</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Controller‑Driven Execution (AWX/AAP)</strong></li>
<!-- /wp:list-item --></ol>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Both work. Both fail. Both solve different problems.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This article breaks down the patterns, the guidance for using them, the anti‑patterns that cause outages, and when combining them actually makes sense.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">Pattern 1: Pipeline‑Driven Execution</h1>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">“Automation lives in Git. Execution happens in CI.”</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>This is the alleged cloud‑native. I hate the term 'cloud-native', it's just a modern pattern and can equally apply to on-premises, but I'll use it as it's become an industry norm.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The pipeline:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>checks out the repo</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>runs <mark style="background-color:#eee" class="has-inline-color">ansible-playbook</mark> directly</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>injects secrets at runtime</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>uses inventories stored in Git</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>uses vars stored in Git</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>uses execution environments defined in Git</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>tests automation before deploying</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>runs deterministically and reproducibly</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This pattern treats Ansible like any other automation tool: <strong>code ---> test ---> deploy ---> verify</strong>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">When to use it</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Pipeline execution is the right answer when you need:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>reproducibility</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>portability</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>deterministic execution</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Git as the single source of truth</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>cloud‑neutral automation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>ephemeral runners</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>multi‑cloud or hybrid cloud</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>developer‑friendly workflows</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>automation that can run anywhere</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is the pattern used by 'cloud‑native' teams, platform teams, and anyone who values <strong>Git truth over controller truth</strong>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Strengths</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Fully reproducible</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Fully portable</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Fully version‑controlled</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>No hidden state</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>No GUI configuration</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>No controller dependency</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Works in any CI/CD system</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Works locally</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Works in DR</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Works in multi‑cloud</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Weaknesses</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Pipelines must understand environment boundaries</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Pipelines must manage secrets securely</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Pipelines must enforce guardrails</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Pipelines can become too flexible</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Pipelines can accidentally bypass governance</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is why enterprises often avoid this pattern, not because it’s wrong, but because they fear losing control. The fear is real.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">Pattern 2: Controller‑Driven Execution (AWX/AAP)</h1>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">“Automation runs inside a governed platform.”</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>This is the typical enterprise pattern.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>AWX/AAP:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>pulls playbooks from Git</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>stores inventories</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>stores credentials</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>enforces RBAC</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>provides audit trails</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>standardizes execution environments</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>triggers automation from events</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>provides multi‑team visibility</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This pattern treats Ansible as a <strong>governed automation platform</strong>, not a CLI tool.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">When to use it</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Controller execution is the right answer when you need:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>RBAC</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>credential isolation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>auditability</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>inventory synchronization</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>standardized execution environments</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>event‑driven automation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>multi‑team governance</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>compliance and regulatory controls</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is the pattern used by large enterprises, regulated industries, and teams with strict governance requirements.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Strengths</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Centralized governance</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Centralized credentials</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Centralized inventory</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Centralized audit</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Standardized execution environments</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Event‑driven automation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Multi‑team visibility</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Strong guardrails</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Weaknesses</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Hidden state</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>GUI configuration</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Non‑portable automation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Not fully reproducible</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Not fully version‑controlled</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Controller dependency</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Harder to test automation before deployment</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Harder to run automation outside AWX</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is why 'cloud‑native' teams avoid this pattern, not because it’s wrong, but because it’s not portable.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">Anti‑Patterns</h1>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>These are the patterns that break automation, cause outages, and create drift.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Anti‑Pattern 1: AWX as the “automation store”</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Pipelines call AWX job templates as if AWX stores automation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>It doesn’t.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>AWX stores <strong>configuration</strong>, not automation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Automation lives in Git. AWX overrides Git with controller‑side state.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This creates split‑brain automation, if you think git is the source of truth, surprise, it isn't.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Anti‑Pattern 2: Pipelines storing credentials</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>This is a governance failure.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Pipelines should inject secrets at runtime, not store them.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>AWX should manage credentials. Actually, just about anything else should manage credentials.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Anti‑Pattern 3: AWX storing inventories that drift from Git</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Inventories should be version‑controlled.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If AWX is the inventory source of truth, Git is no longer authoritative.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This breaks reproducibility.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Anti‑Pattern 4: Pipelines bypassing RBAC</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>If pipelines can run any playbook against any host using any credential, you’ve lost governance.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is dangerous in enterprise environments.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Anti‑Pattern 5: AWX storing controller‑side vars that override Git</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>This creates non‑deterministic execution.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Playbooks behave differently depending on controller configuration.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This breaks portability.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">Does the Combination Make Sense?</h1>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Here’s the part most teams miss:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>The two patterns are not mutually exclusive.</strong> <strong>They are complementary.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">The Practical Guidance</h1>
<!-- /wp:heading -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Use pipeline execution when:</h2>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>automation must be reproducible</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>automation must be portable</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>automation must be version‑controlled</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>automation must run anywhere</strong></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>automation must be tested before deployment</strong></li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Use controller execution when:</h2>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>governance matters</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>RBAC matters</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>credential isolation matters</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>auditability matters</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>inventory sync matters</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>event‑driven automation matters</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Use both when:</h2>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>you need reproducibility <strong>and</strong> governance</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>you need portability <strong>and</strong> control</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>you need Git truth <strong>and</strong> environment truth</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>you need cloud‑native execution <strong>and</strong> enterprise guardrails</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is the two‑layer architecture.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">Final Takeaway</h1>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>There are two patterns.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Trying to make one do both is how teams create drift, outages, and brittle automation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
