---
title: "Ansible Tower - Local_Action + Sudo ?"
date: "2019-10-27T12:04:20"
slug: "ansible-tower-local_action-sudo"
draft: false
aliases:
  - "/2019/10/27/ansible-tower-local_action-sudo/"
categories:
  - "Ansible"
  - "Ansible Tower"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>There are many times when you run an Ansible playbook through Ansible Tower and you have to <em>become</em> a privileged user on the target system.  This is <em>business as usual</em> for Ansible and Ansible Tower.     </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is normally achieved by specifying <em>become</em> as part of your playbook, such as this snippet.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>---
- name: Patch Linux
  hosts: all
  gather_facts: true
  become: true</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Typically, as part of a patching playbook, you would reboot the system and wait for the reboot to finish using a code fragment like this :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code> - name: Wait for server to restart
   local_action:
     module: wait_for
       host={{ ansible_ssh_host }}
       port=22
       delay=60
       timeout=300
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This local_action inherits the <em>become: true</em> from the parent definition and this is where Tower starts to complain.   Remember, with Ansible Tower, it's the tower server itself where the local_action will  run.   You can expect to see something like this :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>"module_stderr": "sudo: effective uid is not 0, is /usr/bin/sudo on a file system with the 'nosuid' option set or an NFS file system without root privileges?\n",</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>No,  you <strong>SHOULD NOT</strong> enable the awx user to use sudo on the Tower system as  the AWX service user is intentionally restricted from sudo operations.  The best approach is to de-privilege the local_action.   Fortunately, local_action has it's own <em>become</em> capability so you can turn off the request for privileged access as you don't need it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The above code block is now :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code> - name: Wait for server to restart
   become: false
   local_action:
     module: wait_for
       host={{ ansible_ssh_host }}
       port=22
       delay=60
       timeout=300</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>and the tower job template will execute without any errors.</p>
<!-- /wp:paragraph -->
