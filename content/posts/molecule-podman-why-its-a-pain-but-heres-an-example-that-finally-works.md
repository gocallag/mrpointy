---
title: "Molecule + Podman: Why It’s a Pain, but here's an Example That Finally Works"
date: "2026-07-17T14:47:43"
slug: "molecule-podman-why-its-a-pain-but-heres-an-example-that-finally-works"
draft: false
aliases:
  - "/2026/07/17/molecule-podman-why-its-a-pain-but-heres-an-example-that-finally-works/"
categories:
  - "Ansible"
  - "Podman"
---

<!-- wp:paragraph -->
<p>If you’ve ever tried to run Molecule with Podman instead of Docker, you already know the truth: <strong>it never “just works.”</strong> Between dynamic inventories, missing Python interpreters, inconsistent container images, and Molecule’s habit of generating YAML that looks like it was written by a committee, you spend more time debugging the framework than testing your Ansible roles.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This post walks through a <strong>real, working Molecule + Podman setup</strong> that supports <strong>multiple OS containers</strong> (Ubuntu, Rocky, CentOS Stream), uses <strong>Podman natively</strong>, and avoids the usual landmines:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Python missing inside containers</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Fact‑gathering failures</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Molecule’s dynamic inventory breaking</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Destroy steps leaving orphaned containers</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Podman connection plugin quirks</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>If you’ve been fighting Molecule + Podman, this example will save you hours.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>The Problem: Molecule + Podman Is Not a Drop‑In Replacement for Docker</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Molecule’s Docker driver is mature. Podman’s driver… well... it isn’t.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you’re testing roles across multiple OSes, these problems multiply and you eventually just give up.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>The Working Example: Multi‑OS Molecule Scenario Using Podman</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Here’s the structure:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>molecule/default/
├── create.yml
├── prepare.yml
├── converge.yml
├── verify.yml
├── destroy.yml
├── molecule.yml
└── requirements.yml
</code></pre>
<!-- /wp:code -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>Key idea:</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>We <strong>start our own containers with podman </strong>and generate our <strong>own dynamic inventory</strong> inside <code>create.yml</code> and force Molecule to use it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This avoids Molecule’s broken Podman inventory plugin entirely.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>1. create.yml  Start Containers + Build Inventory</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>We define our Podman containers, start them and force feed the inventory to molecule:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- name: Create
  hosts: localhost
  gather_facts: false
  vars:
    molecule_inventory:
      all:
        hosts: {}
        molecule: {}
    
    podman:
      - name: ubuntu-2404
        image: ubuntu:24.04
        command: /bin/bash
        tty: true
      - name: rocky9
        image: quay.io/rockylinux/rockylinux:9  
        command: /bin/bash
        tty: true
      - name: rocky10
        image: quay.io/rockylinux/rockylinux:10
        command: /bin/bash
        tty: true
      - name: cs9
        image: quay.io/centos/centos:stream9
        command: /bin/bash
        tty: true
  tasks:

    - name: Start Podman container(s)
      containers.podman.podman_container:
        name: "{{ item.name }}"
        image: "{{ item.image }}"
        state: started
        command: "{{ item.command | default(omit) }}"
        tty: "{{ item.tty | default(omit) }}"
      register: result
      loop: "{{ podman }}"
      loop_control:
        label: "{{ item.name }}"

    - name: Add container to molecule_inventory
      vars:
        inventory_partial_yaml: |
          all:
            children:
              molecule:
                hosts:
                  "{{ item.name }}":
                    ansible_connection: containers.podman.podman
      ansible.builtin.set_fact:
        molecule_inventory: &gt;
          {{ molecule_inventory | combine(inventory_partial_yaml | from_yaml, recursive=true) }}
      loop: "{{ podman }}"
      loop_control:
        label: "{{ item.name }}"

    - name: Dump molecule_inventory
      ansible.builtin.copy:
        content: |
          {{ molecule_inventory | to_yaml }}
        dest: "{{ molecule_ephemeral_directory }}/inventory/molecule_inventory.yml"
        mode: "0600"

    - name: Force inventory refresh
      ansible.builtin.meta: refresh_inventory

    - name: Fail if molecule group is missing
      ansible.builtin.assert:
        that: "'molecule' in groups"
        fail_msg: |
          molecule group was not found inside inventory groups: {{ groups }}
      run_once: true # noqa: run-once&#91;task]

# we want to avoid errors like "Failed to create temporary directory"
- name: Validate that inventory was refreshed
  hosts: molecule
  gather_facts: false
  tasks:
    - name: Check uname
      ansible.builtin.raw: uname -a
      register: result
      changed_when: false

    - name: Display uname info
      ansible.builtin.debug:
        msg: "{{ result.stdout }}"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>It's important to note, we added our containers to the inventory with the podman ansible_connection,  <code>containers.podman.podman_container</code>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Out<strong> inventory file </strong>under the covers looks like this:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>all:
  children:
    molecule:
      hosts:
        ubuntu-2404:
          ansible_connection: containers.podman.podman
        rocky9:
          ansible_connection: containers.podman.podman
        rocky10:
          ansible_connection: containers.podman.podman
        cs9:
          ansible_connection: containers.podman.podman
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>And note that we <strong>force Molecule to refresh</strong>:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- meta: refresh_inventory
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This is the magic step most examples miss.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>2. prepare.yml  Only Touch Ubuntu Containers</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Instead of conditionals, we use a <strong>host pattern</strong> and fix the missing python3 in the Ubuntu containers.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- hosts: "ubuntu*"
  gather_facts: false
  tasks:
    - name: Refresh apt cache Ubuntu container
      raw: |
        apt-get update
    - name: Install Python inside Ubuntu container
      raw: |
        apt-get install -y python3
    - name: Set correct Python interpreter for Ubuntu
      set_fact:
        ansible_python_interpreter: /usr/bin/python3

</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Why this works:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Molecule names your Ubuntu containers <code>ubuntu-*</code></li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>No need for OS detection</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>No need for fact gathering</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is the cleanest possible prepare step.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>3. converge.yml  Run Tasks on All Containers</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>This is the thing we're testing</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- hosts: all
  tasks:
    - shell: "cat /etc/*release*"
      register: result
    - debug: msg="{{ result }}"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Simple, predictable, works across all OSes or well, it does what you want your code to do.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>4. verify.yml  OS‑Specific Assertions</strong></h2>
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
<p>This is how you validate OS‑specific behaviour cleanly, again, you do you.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>5. destroy.yml  Clean Container Removal</strong></h2>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>- name: Destroy molecule containers
  hosts: molecule
  gather_facts: false
  tasks:
    - name: Delete Podman container(s)
      containers.podman.podman_container:
        name: "{{ item }}"
        state: absent
      loop: "{{ groups&#91;'all'] | difference(&#91;'localhost']) }}"
      delegate_to: localhost

- name: Remove dynamic molecule inventory
  hosts: localhost
  gather_facts: false
  tasks:

    - name: Remove dynamic inventory file
      ansible.builtin.file:
        path: "{{ molecule_ephemeral_directory }}/inventory/molecule_inventory.yml"
        state: absent
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This avoids:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Molecule leaving orphaned containers</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Podman complaining about missing names</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>localhost being treated as a container</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Why This Example Works When Others Don’t</strong></h2>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>1. We bypass Molecule’s broken Podman inventory plugin</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>We generate our own containers and inventory and force Molecule to use it.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>2. We use host patterns instead of OS detection</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Fact gathering doesn’t work until Python is installed.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>3. We use Podman’s connection plugin correctly</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Every host gets:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>ansible_connection: containers.podman.podman
</code></pre>
<!-- /wp:code -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading"><strong>4. We refresh inventory explicitly</strong></h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Without this, Molecule uses stale inventory.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading"><strong>Conclusion: Molecule + Podman Is Painful .... But Fixable</strong></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Podman is great. Molecule is great. Together? They fight.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>But with:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>explicit container creation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>explicit inventory generation</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>host patterns</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>correct Podman connection plugin</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>correct Ubuntu prepare steps</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>correct destroy logic</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>You can run a <strong>multi‑OS Molecule test matrix</strong> under Podman reliably.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This example proves it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you’re building cloud automation, CI pipelines, or multi‑distro Ansible roles, this pattern will save you hours of frustration.</p>
<!-- /wp:paragraph -->
