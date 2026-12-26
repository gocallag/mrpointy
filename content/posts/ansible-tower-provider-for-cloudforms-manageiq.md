---
title: "Ansible Tower provider for Cloudforms / ManageIQ"
date: "2020-01-14T11:54:14"
slug: "ansible-tower-provider-for-cloudforms-manageiq"
draft: false
aliases:
  - "/2020/01/14/ansible-tower-provider-for-cloudforms-manageiq/"
categories:
  - "Ansible"
  - "Ansible Tower"
  - "Cloudforms"
  - "ManageIQ"
---

<!-- wp:paragraph -->
<p>Always fun to strike problems in what should be the simplest things.   I wanted to add Ansible Tower as a service into ManageIQ.  Cloudforms would have a similar result.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Following the very simple instructions at <a rel="noreferrer noopener" aria-label=" (opens in a new tab)" href="https://www.manageiq.org/docs/reference/latest/doc-Managing_Providers/miq/index" target="_blank">https://www.manageiq.org/docs/reference/latest/doc-Managing_Providers/miq/index</a> I proceeded to add the new provider.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":100,"sizeSlug":"large"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2020/01/index-1024x481.png" alt="" class="wp-image-100"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>It's all pretty straight forward.  Putting in the URL to my Tower server I get greeted with a bunch of errors.</p>
<!-- /wp:paragraph -->

<!-- wp:preformatted -->
<pre class="wp-block-preformatted"><strong>Credential validation was not successful:  {:headers=>{"server"=>"nginx", "date"=>"Mon, 13 Jan 2020  23:42:12 GMT", "content-type"=>"text/html; charset=utf-8",  "content-length"=>"3873", "connection"=>"close",  "vary"=>"Cookie, Accept-Language, Origin",  "content-language"=>"en", "x-api-total-time"=>"0.046s"</strong>
.
.
.
blah blah
.
.
<strong>status=>404</strong></pre>
<!-- /wp:preformatted -->

<!-- wp:paragraph -->
<p>By default ManageIQ and Cloudforms search for /api/v1 on the Tower server.  /api/v1 was deprecated and removed as of Ansible Tower 3.6, see <a href="https://docs.ansible.com/ansible-tower/latest/html/towerapi/conventions.html" target="_blank" rel="noreferrer noopener" aria-label=" (opens in a new tab)">https://docs.ansible.com/ansible-tower/latest/html/towerapi/conventions.html</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>So, what is a person to do?   Hit the google.  Eventually I came across this bugzilla item <a rel="noreferrer noopener" aria-label=" (opens in a new tab)" href="https://bugzilla.redhat.com/show_bug.cgi?id=1740860" target="_blank">https://bugzilla.redhat.com/show_bug.cgi?id=1740860</a> and it gave a hint as to just specifying the /api/v2 in the URL I gave to ManageIQ rather than just the base hostname.  eg.  https://blah..../api/v2</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Tried it,  it worked!  My credential validated and a provider refresh was automatically initiated and all my Ansible Tower templates and inventories were discovered correctly.</p>
<!-- /wp:paragraph -->
