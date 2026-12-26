---
title: "Running IBM DB2 database in 'the cloud'"
date: "2024-01-26T11:11:21"
slug: "running-ibm-db2-database-in-the-cloud"
draft: false
aliases:
  - "/2024/01/26/running-ibm-db2-database-in-the-cloud/"
categories:
  - "AWS"
  - "Azure"
---

<!-- wp:paragraph -->
<p>IBM DB2, in my view, is challenging to use and support due to its complexity compared to other databases. Despite this, some people highly regard it. My experience with it ranges from isolated mainframe deployments to modern distributed versions.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">AWS</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>AWS now supports DB2 in their <a href="https://aws.amazon.com/about-aws/whats-new/2023/11/amazon-rds-db2/">RDS </a>family, offering features like provisioning, patching, backup, recovery, and failure detection. They’ve also introduced <a href="https://aws.amazon.com/about-aws/whats-new/2024/01/amazon-rds-db2-cross-region-automated-backups/">Cross Region automated backups</a>, beneficial for DB2 databases used as corporate systems of record. AWS’s Data Migration Services now <a href="https://aws.amazon.com/about-aws/whats-new/2023/12/aws-dms-amazon-relational-database-service-db2-target-endpoint/">support </a>DB2, offering full load and Change Data Capture migration modes. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In my view, AWS offers the best cloud integration for IBM DB2.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">AZURE</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Azure offers extensive options for running IBM DB2, focusing more on DB2’s technology rather than simplifying its management. This includes running DB2 HADR options. IBM views Azure as a platform for <a href="https://www.ibm.com/docs/en/db2/11.5?topic=providers-db2-azure">self-managed DB2 applications</a> without much support for deeper cloud integration. Azure and its partners are skilled in managing complex DB2 workloads, including transitioning Z/OS based workloads to a cloud architecture based on <a href="https://learn.microsoft.com/en-us/azure/virtual-machines/workloads/mainframe-rehosting/ibm/deploy-ibm-db2-purescale-azure">purescale</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Summary</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>IBM DB2 is a complex, non-trivial database with different versions for distributed systems and Z/OS. It’s been battle-tested through extensive enterprise use. Now, AWS offers simplified database management, while Azure and AWS allow re-platforming from on-premises or mainframe to the cloud. It’s important to consider costs, including hidden ones in maintaining custom solutions. The addition of cloud-based DB2 solutions provides more options for organizations.</p>
<!-- /wp:paragraph -->
