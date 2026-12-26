---
title: "Adding a custom credential type in Ansible Tower for ServiceNOW"
date: "2019-11-08T15:07:31"
slug: "adding-a-custom-credential-type-in-ansible-tower-for-servicenow"
draft: false
aliases:
  - "/2019/11/08/adding-a-custom-credential-type-in-ansible-tower-for-servicenow/"
categories:
  - "Ansible"
  - "Ansible Tower"
  - "ServiceNOW"
---

<!-- wp:paragraph -->
<p>It's been one of those weeks and I needed to get some more experience with the ansible ServiceNOW  modules, specifically within Ansible Tower.   It looked pretty simple and in fact it really was quite simple.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Ansible Tower neatly stores credentials within it - or externally if that fills you with joy.  There isn't a ServiceNow credential type in Ansible Tower.   Undeterred, I thought I would use machine credentials, but tower has an annoying behavior of only allowing 1 instance of each credential type attached to a tower template and I am already using machine credentials in my template.   </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Fortunately on the left hand side of the tower ui there's an entry labelled  <strong>credential types</strong> </p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":54,"align":"center"} -->
<div class="wp-block-image"><figure class="aligncenter"><img src="/wp-content/uploads/2019/11/credtype.png" alt="" class="wp-image-54"/></figure></div>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>When creating the credential type you need to supply two (2) pieces of information.  The first piece is called the <strong>Input configuration</strong> - or what the fields look like on the web ui when you create a credential of this type and secondly, the <strong>Injector configuration</strong> which details what do do with thew credentials.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":55,"align":"center"} -->
<div class="wp-block-image"><figure class="aligncenter"><img src="/wp-content/uploads/2019/11/credconfig.png" alt="" class="wp-image-55"/></figure></div>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>In my case,  the new credential type is called SNOW and i'm providing the instance name, username and password as part of the structure for this credential - via the Input configuration and then I detail that I want to store this data in environment variables that will be accessible from my playbook when run in tower.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4>Input configuration</h4>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>fields:
  - id: instance
    type: string
    label: Instance
  - id: username
    type: string
    label: Username
  - id: password
    type: string
    label: Password
    secret: true
required:
  - instance
  - username
  - password
</code></pre>
<!-- /wp:code -->

<!-- wp:heading {"level":4} -->
<h4>Injector configuration</h4>
<!-- /wp:heading -->

<!-- wp:code -->
<pre class="wp-block-code"><code>env:
  SN_INSTANCE: '{{instance}}'
  SN_PASSWORD: '{{password}}'
  SN_USERNAME: '{{username}}'</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>The way you use them in your playbook is quite simple.  The following is a snippet of playbook showing that.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>
   - name: Create an incident
     snow_record:
       username: '{{ lookup("env", "SN_USERNAME") }}'
       password: '{{ lookup("env", "SN_PASSWORD") }}'
       instance: '{{ lookup("env", "SN_INSTANCE") }}'
       state: present
       data:
         short_description: "This is a test incident opened by Ansible"
         severity: 3
         priority: 2
     register: new_incident</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
