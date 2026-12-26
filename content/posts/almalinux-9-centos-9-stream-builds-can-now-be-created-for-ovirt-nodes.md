---
title: "AlmaLinux 9 & Centos 9 Stream builds can now be created for oVirt Nodes"
date: "2025-02-23T12:50:24"
slug: "almalinux-9-centos-9-stream-builds-can-now-be-created-for-ovirt-nodes"
draft: false
aliases:
  - "/2025/02/23/almalinux-9-centos-9-stream-builds-can-now-be-created-for-ovirt-nodes/"
categories:
  - "AlmaLinux"
  - "oVirt"
---

<!-- wp:paragraph -->
<p>When PR <a href="https://github.com/oVirt/ovirt-node-ng-image/pull/146" data-type="link" data-id="https://github.com/oVirt/ovirt-node-ng-image/pull/146">https://github.com/oVirt/ovirt-node-ng-image/pull/146</a> lands you will be able to build oVirt nodes using AlmaLinux 9 (new) and Centos 9 Stream (fixed).</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>There are still a few issues with AlmaLinux 9, not because of AlmaLinux, but because the oVirt engine force enables a bunch of Centos 9 Stream repositories breaking the system.  You can get around this by basically disabling those repositories in /etc/yum.repos.d/  as they appear - bugs will be filed with the engine.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
