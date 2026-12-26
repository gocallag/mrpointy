---
title: "ESXi 6+ PXE Boot from Centos 8 - Nope?"
date: "2019-11-04T12:31:45"
slug: "esxi-6-pxe-boot-from-centos-8-nope"
draft: false
aliases:
  - "/2019/11/04/esxi-6-pxe-boot-from-centos-8-nope/"
categories:
  - "Ansible"
  - "ESXi"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>I was rebuilding some Lab ESXi physical hosts, but also thought i'd upgrade my 'builder' system to Centos 8.   My builder system uses a bunch of Ansible playbooks to create the necessary DHCP, TFTP etc configuration to support PXE booting multiple OS types - including ESXi 6.5/6.7.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>I started with test builds of Centos 7/8 using my now Centos 8 build server and it was all fine.  </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>However.....  when I tried to build ESXi 6.5+ the TFTP delivered the ESXi mboot.c32 file to the host (via syslinux 6.04 which is new to Centos 8) but it couldn't be loaded.   After several hours of frustration I tried downgrading to the syslinux 3.86 version mentioned in <a href="https://www.vmware.com/techpapers/2015/installing-vmware-esxi-6.0-using-pxe-10508.html">https://www.vmware.com/techpapers/2015/installing-vmware-esxi-6.0-using-pxe-10508.html</a> .  Sadly you can't install that version on Centos 8 without considerable grief.   </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>I was able to install syslinux 4.05 on Centos 8 and lo and behold the build process works.   Clearly something in syslinux 6 doesn't like PXE booting ESXi.   I'm not sure what yet, but hopefully this blog post at least gives people a workaround to a frustrating problem.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
