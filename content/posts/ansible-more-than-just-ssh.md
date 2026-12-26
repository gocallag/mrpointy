---
title: "Ansible, more than just SSH"
date: "2019-11-24T10:09:39"
slug: "ansible-more-than-just-ssh"
draft: false
aliases:
  - "/2019/11/24/ansible-more-than-just-ssh/"
categories:
  - "Ansible"
---

<!-- wp:paragraph -->
<p> I <strong>often</strong> see the statement <strong><em>Ansible manages clients using SSH or WinRM</em></strong>.  While this is a true statement, it is also incomplete. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Ansible currently has 26 connection types which you can find at <a href="https://docs.ansible.com/ansible/latest/plugins/connection.html">https://docs.ansible.com/ansible/latest/plugins/connection.html</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For me personally, some of the other interesting connection types are :  </p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul><li><a href="https://docs.ansible.com/ansible/latest/plugins/connection/netconf.html">netconf</a></li><li><a href="https://docs.ansible.com/ansible/latest/plugins/connection/network_cli.html">network_cli</a><br><br>netconf and network_cli are commonly used to perform<a href="https://docs.ansible.com/ansible/latest/network/index.html"> network device automation</a>.<br></li><li><a href="https://docs.ansible.com/ansible/latest/plugins/connection/psrp.html">psrp</a><br><br>psrp is similar to WinRM however it has the added benefit of being used via a proxy which is very useful when you have to consider bastian hosts.<br></li><li><a href="https://docs.ansible.com/ansible/latest/plugins/connection/vmware_tools.html">vmware_tools</a><br><br>vmware_tools is a relatively new addition to the ansible family and allows you to execute commands, transfer files to vSphere based systems without using the VM network.</li></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Most Ansible developers will have also used connection type <strong>local </strong>in many of their playbooks, probably without realizing that it was a different connection type.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Ansible is also extensible.  If you need to connect to something weird and wacky (but of great importance to you) then you can develop your own modules and connection plugin (or other sorts of plugins) - see <a href="https://docs.ansible.com/ansible/latest/plugins/plugins.html">https://docs.ansible.com/ansible/latest/plugins/plugins.html</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Ansible versatility doesn't end there though and many newcomers to ansible don't realise that you can also manage multiple clouds, container platforms and virtualisation platforms - it's the Swiss Army knife of IT automation.</p>
<!-- /wp:paragraph -->
