---
title: "vRA,  where is my template?"
date: "2019-10-27T10:05:17"
slug: "vra-where-is-my-template"
draft: false
aliases:
  - "/2019/10/27/vra-where-is-my-template/"
categories:
  - "vRA"
  - "vRealize"
---

<!-- wp:paragraph -->
<p>So, you’ve automated everything related to your template creation.  You use <em>packer</em> like a boss as part of your CI/CD toolchain.  They’re automatically placed onto your vmware environment and you <em>wait</em> for a mystical event to occur where the templates become available to vRA so you can use them in blueprints….  you <em>sigh</em></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Yes,  you know you can set the refresh for the inventory to an hour 
…..  an hour… OMG you’ll be watching cat videos and forget what you’re 
doing before that happens.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Yes,  you also know that you can navigate the clicky clicky world of 
vRA and refresh the inventory on demand as part of the data collection 
tasks.   Sadly Jenkins is a little unwilling to clicky click and demands
 programmatic access (I know the REST api would be better for this use 
case, please humour me).</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Well,  Cloudclient comes to the rescue.   In a previous post I introduced you to Cloudclient, a CLI interface to vRA.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The thing to note here is that the compute resources are managed by 
the IaaS servers and not the vRA appliance itself.  Since you’ll be 
asking the IaaS server to do something (refresh the inventory) you’ll 
need to ensure your Cloudclient session is logged into the IaaS 
infrastructure.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>vra login iaas --server {iaas-server-vip} --domain {domain} --user {user} --password {password}</code></pre>
<!-- /wp:code -->

<!-- wp:code -->
<pre class="wp-block-code"><code>vra computeresource list</code></pre>
<!-- /wp:code -->

<!-- wp:code -->
<pre class="wp-block-code"><code>vra computeresource datacollection start --name {resource-name} --waitforcompletion yes</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>
You’re a wizard!

</p>
<!-- /wp:paragraph -->
