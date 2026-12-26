---
title: "Fresh Openshift Cluster install (4.6) on vSphere doesn't complete - Cluster Monitoring Operator stuck"
date: "2021-01-15T13:36:16"
slug: "fresh-openshift-cluster-install-4-6-on-vsphere-doesnt-complete-cluster-monitoring-operator-stuck"
draft: false
aliases:
  - "/2021/01/15/fresh-openshift-cluster-install-4-6-on-vsphere-doesnt-complete-cluster-monitoring-operator-stuck/"
categories:
  - "Uncategorised"
---

<!-- wp:paragraph -->
<p>It's a simple issue to resolve, but just a little annoying.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The CVO doesn't complete because the Cluster-monitoring-operator pod rollout stuck with error message CreateContainerConfigError.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The actual error shows that :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>Error: container has runAsNonRoot and image has non-numeric user (nobody), cannot verify user is non-root</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This is still an open issue with Red Hat and it's being tracked via this <a href="https://bugzilla.redhat.com/show_bug.cgi?id=1904538" data-type="URL" data-id="https://bugzilla.redhat.com/show_bug.cgi?id=1904538">BZ</a>.   It is however easily corrected by deleting the offending pod and letting it get re-created</p>
<!-- /wp:paragraph -->
