---
title: "Exploring oVirt: A Journey Beyond VMware"
date: "2024-03-25T21:02:29"
slug: "exploring-ovirt-a-journey-beyond-vmware"
draft: false
aliases:
  - "/2024/03/25/exploring-ovirt-a-journey-beyond-vmware/"
categories:
  - "oVirt"
---

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The recent changes to VMware by Broadcom have left many of us pondering alternatives for our home labs. As a former user of the free ESXi, I found myself in a predicament when that option started disappearing.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Enter&nbsp;<strong>oVirt</strong>, an open-source project that serves as the upstream counterpart to Red Hat Virtualization (RHV). As someone familiar with Red Hat products at work, I was intrigued by oVirt’s potential. Interestingly, Red Hat itself is planning to exit the RHV space, which seems like a bold move given the industry landscape. However, oVirt remains open-source and, hopefully, resilient. Oracle also utilizes oVirt for its OLVM product.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The oVirt documentation is a mixed bag—sometimes comprehensive, sometimes lacking. When you encounter issues, consider raising a GitHub defect. As part of my contribution to the community, I’ll do my best to address them.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>So, how does one dive into the world of oVirt?</p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true} -->
<ol><!-- wp:list-item -->
<li><strong>Hypervisor-Only Node</strong>: Like ESXi, oVirt allows you to create a hypervisor-only node. This minimalist setup is familiar and straightforward.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Self-Hosted ovirt-engine</strong>: Think of this as the vCenter equivalent in the oVirt ecosystem. It manages your oVirt environment. While the documentation can be verbose and occasionally outdated, the following steps should help you get started:<!-- wp:list -->
<ul><!-- wp:list-item -->
<li><strong>Choose Your Path</strong>: Opt for the oVirt Node and self-hosted ovirt-engine setup. It’s my personal favorite and promises an engaging experience.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>Storage Connection</strong>: I’ll be connecting my oVirt Hypervisors to my QNAP NAS via NFS. Simplicity wins in my home lab.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list --></li>
<!-- /wp:list-item --></ol>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Remember, oVirt is an adventure—a chance to explore beyond the familiar VMware landscape. Let’s embark on this journey together!&nbsp;</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph {"fontSize":"larger"} -->
<p class="has-larger-font-size">Getting the media</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Head off to <a href="https://ovirt.org/download/node.html">oVirt Node | oVirt</a> to download the 'hypervisor-only' ISO. I chose from the 4.5.5 released ISO's and I picked the CentOS 9 version.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":172,"width":"605px","height":"auto","sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large is-resized"><img src="/wp-content/uploads/2024/03/Screenshot_12-3-2024_16361_www.ovirt_.org_-1024x447.jpeg" alt="" class="wp-image-172" style="width:605px;height:auto"/></figure>
<!-- /wp:image -->

<!-- wp:image {"id":173,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="/wp-content/uploads/2024/03/Screenshot_12-3-2024_163710_resources.ovirt_.org_.jpeg" alt="" class="wp-image-173"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph {"fontSize":"larger"} -->
<p class="has-larger-font-size">Install the Hypervisor</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Fortunately, the hypervisor install is very simple, it's just another anaconda-based install ISO. You can find detailed instructions at this link <a href="https://ovirt.org/documentation/installing_ovirt_as_a_self-hosted_engine_using_the_command_line/#Installing_Red_Hat_Virtualization_Hosts_SHE_cli_deploy">Installing oVirt as a self-hosted engine using the command line | oVirt</a> and when you're done, you can logon and you should see the following.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":175,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-12-164840.png" alt="" class="wp-image-175"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph {"fontSize":"larger"} -->
<p class="has-larger-font-size">Deploying the self-hosted engine</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>So, how do you deploy the self-hosted ovirt-engine - that is, the ovirt engine appliance hosted on the oVirt node you just built. It's a simple command, but it will take a while to execute. It downloads / installs an RPM that contains the appliance OVA. It powers it on, patches it and then installs the ovirt-engine into the new virtual machine.  </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The ovirt-engine will then perform extra configuration of your oVirt node and as part of the last step it will copy the ovirt-engine VM to your shared storage. You'll see the important parts in the process detailed below.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Firstly, before you start, make sure the oVirt Node is defined in your DNS and make sure the ovirt manager is also in your DNS.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":187,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-090719-949x1024.png" alt="" class="wp-image-187"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Start tmux, and then run the installer.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":178,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-12-165523-1024x418.png" alt="" class="wp-image-178"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>There are lots of questions to answer, but they're mostly self-explanatory. Note: The --4 option passed to the command sets up IPv4 only. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Here is how I responded to the questions, note, both the VM name and the node name must resolve in the DNS that you nominate.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":189,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-091155-1024x743.png" alt="" class="wp-image-189"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>The setup script has just about everything it needs at this stage. I've called out some step that will take a while to perform. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This step takes a while as the RPM contains the base OVA for the ovirt-engine appliance, it's a big RPM.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":181,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-12-170809-1024x90.png" alt="" class="wp-image-181"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>and this takes even longer</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":182,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-12-171413-1024x417.png" alt="" class="wp-image-182"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Once the OVA is finally available, it gets deployed and powered on. Once deployed, the tool will install the ovirt-engine on the new VM and apply all the patches. This will take another long time.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":184,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-12-173555-1024x467.png" alt="" class="wp-image-184"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Then the oVirt engine gets installed and configured.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":190,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-093807-1024x621.png" alt="" class="wp-image-190"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Note: Once the oVirt Engine starts it will reach back into your oVirt node and perform a range of extra configuration of the oVirt node.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The installer will then prompt you for shared storage options to add into the oVirt node. This is required as the installer will move the oVirt Engine VM from the oVirt node local disk to the shared storage for HA purposes.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In my case I chose NFS.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":191,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-094151-1024x58.png" alt="" class="wp-image-191"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>At this point, the installer asks the oVirt Engine to create the new storage domain. The oVirt Engine will talk to VDSM on the oVirt node to configure the shared storage.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":192,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-094625-1024x73.png" alt="" class="wp-image-192"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Once the storage domain has been created, the installer will create the final oVirt Engine VM and copy the disk image from the local hard drive to the shared storage domain. You have an option to increase the disk size of the appliance. I left it at the default.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":193,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-094811-1024x81.png" alt="" class="wp-image-193"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>This will also take a while depending on your infrastructure.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":198,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-095110-2-1024x37.png" alt="" class="wp-image-198"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Eventually you will get to the end of the script and you'll have an operational self-hosted oVirt Engine running on your oVirt node.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":197,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-105119-1024x352.png" alt="" class="wp-image-197"/></figure>
<!-- /wp:image -->

<!-- wp:image {"id":199,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-105325-1024x724.png" alt="" class="wp-image-199"/></figure>
<!-- /wp:image -->

<!-- wp:image {"id":200,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-105404-1024x699.png" alt="" class="wp-image-200"/></figure>
<!-- /wp:image -->

<!-- wp:image {"id":202,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2024/03/Screenshot-2024-03-25-105601-1024x221.png" alt="" class="wp-image-202"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Voila!</p>
<!-- /wp:paragraph -->
