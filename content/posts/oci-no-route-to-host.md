---
title: "OCI: No route to host?"
date: "2022-01-12T14:33:16"
slug: "oci-no-route-to-host"
draft: false
aliases:
  - "/2022/01/12/oci-no-route-to-host/"
categories:
  - "OCI"
---

<!-- wp:paragraph -->
<p>I've been doing some work on Oracle's Cloud as they provide a decent free tier to experiment with.  I've been very pleasantly surprised with OCI and will likely move some of my personal workloads there.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>It wasn't without a bit of a head scratching experience though when I was trying to get application connectivity between two OCI images on the same private 10.0.0.0/24 network I had created.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>eg.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>curl http://10.0.0.53/
curl: (7) Failed to connect to 10.0.0.53 port 80: No route to host</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>My first thought was the cloud ingress rules, but i'd added the following as a first desperate attempt to get things working.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":130,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2022/01/image-1024x188.png" alt="" class="wp-image-130"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Try again, Still no route!  </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>What I discovered is the OCI supplied images (I was using the Ampere Ubuntu 20.04 image in this case) have an interesting set of iptables rules baked into the image.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>root@blog:~# cat /etc/iptables/rules.v4
# CLOUD_IMG: This file was created/modified by the Cloud Image build process
# iptables configuration for Oracle Cloud Infrastructure

# See the Oracle-Provided Images section in the Oracle Cloud Infrastructure
# documentation for security impact of modifying or removing these rule

*filter
:INPUT ACCEPT &#91;0:0]
:FORWARD ACCEPT &#91;0:0]
:OUTPUT ACCEPT &#91;463:49013]
:InstanceServices - &#91;0:0]
-A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT
-A INPUT -p icmp -j ACCEPT
-A INPUT -i lo -j ACCEPT
-A INPUT -p udp --sport 123 -j ACCEPT
-A INPUT -p tcp -m state --state NEW -m tcp --dport 22 -j ACCEPT
<strong>#-A INPUT -j REJECT --reject-with icmp-host-prohibited</strong>
-A FORWARD -j REJECT --reject-with icmp-host-prohibited
-A OUTPUT -d 169.254.0.0/16 -j InstanceServices
.
.
.</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>I've commented out the offending line.  With OCI supplied images, even though the default filter is ACCEPT, they place a <strong>reject-with icmp-host-prohibited </strong>at the end of the INPUT table, which effectively rejects everything not specifically allowed (such as the port 22 rule the line before).</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>My two options were to either put in my specific allows (the right thing to do) or remove the <strong>reject </strong>and just use the INPUT filter default.  I chose the latter as I was experimenting in this case and kept the information at my finger tips for more 'production-like' deployments.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The end result, communication between the 2 OCI Ubuntu instances over the private network now works fine.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Caveat</strong>:  In my case I understood the risks associated with removing the <strong>reject </strong>for my Use Case.  Please perform your own due diligence for your Use Case,  you're probably better off specifically adding the communication rules you want to allow.</p>
<!-- /wp:paragraph -->
