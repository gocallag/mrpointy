---
title: "Azure Credentials for Ansible"
date: "2019-11-24T14:42:16"
slug: "azure-credentials-for-ansible"
draft: false
aliases:
  - "/2019/11/24/azure-credentials-for-ansible/"
categories:
  - "Ansible"
  - "Ansible Tower"
  - "Azure"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>So, you need Ansible to connect to Azure.   Congrats,  Ansible is awesome for managing Azure resources.   The Ansible team has already put together a scenario on how to integrate Ansible with Azure over at <a href="https://docs.ansible.com/ansible/latest/scenario_guides/guide_azure.html">https://docs.ansible.com/ansible/latest/scenario_guides/guide_azure.html</a>   </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The section '<strong>Authenticating with Azure</strong>' sounds like the right place, but you can't use your AD username / password from Ansible because you turned on 2FA -  You turned it on RIGHT?  So the option left to you is to create a Service Principal (SP).</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>Note:  having 2FA on your account is what you should be doing, so don't turn it off.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>It's quite simple to create a credential for Ansible to use when connecting to Azure.  Simply, fire up the Cloud Shell  (awesome feature BTW Microsoft) and create a Service Principal (SP).</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":73,"sizeSlug":"large"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2019/11/AzureCloudShell-1024x133.png" alt="" class="wp-image-73"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>But <span style="text-decoration: underline;">Hang On</span>,  what is a Service Principal?  The Ansible guide refers you to the Azure documentation over at <a href="https://docs.microsoft.com/en-us/azure/active-directory/develop/howto-create-service-principal-portal">https://docs.microsoft.com/en-us/azure/active-directory/develop/howto-create-service-principal-portal</a>  which you will read, and if you're like me,  you'll wonder what you actually just read.   Have no fear.  As I mentioned above you can use a simple Azure CLI command (via the Cloud Shell you just started) and create the Service Principal.     Think of the Service Principal as a credential an application (in this case Ansible) can use to access the Azure service(s).  </p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>geoff@Azure:~$ az ad sp create-for-rbac --name svc-ansible-azure  # (optional if not specified one will be generated)  --password 'ALovelyComplexPasswor@'
Changing "svc-ansible-azure" to a valid URI of "http://svc-ansible-azure", which is the required format used for service principal names
Creating a role assignment under the scope of "/subscriptions/88888888-4444-4444-4444-cccccccccccc"
  Retrying role assignment creation: 1/36
  Retrying role assignment creation: 2/36
{
  "appId": "appid888-4444-4444-4444-cccccccccccc",
  "displayName": "svc-ansible-azure",
  "name": "http://svc-ansible-azure",
  "password": "password-4444-4444-4444-cccccccccccc",
  "tenant": "tenant88-4444-4444-4444-cccccccccccc"
}
geoff@Azure:~$</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>If you want to see what that command just did in the Azure portal, head over to the Azure Active Directory -> App registrations blade.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":74,"sizeSlug":"large"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2019/11/aad.png" alt="" class="wp-image-74"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>and then you can see the Service Principal you just created.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":75,"sizeSlug":"large"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2019/11/appregistrations.png" alt="" class="wp-image-75"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>So what do you do with the new credential.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The Ansible Azure scenario guide has a section on what to do, however, it's a bit too vague for me.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":4} -->
<h4>Using Environment Variables</h4>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>To pass service principal credentials via the environment, define the following variables:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul><li>AZURE_CLIENT_ID</li><li>AZURE_SECRET</li><li>AZURE_SUBSCRIPTION_ID</li><li>AZURE_TENANT</li></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Azure has given me :</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>"appId": "appid888-4444-4444-4444-cccccccccccc",<br>"displayName": "svc-ansible-azure",<br>"name": "http://svc-ansible-azure",<br>"password": "password-4444-4444-4444-cccccccccccc",<br>"tenant": "tenant88-4444-4444-4444-cccccccccccc"</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For your sanity,  <br>AZURE_CLIENT_ID ==&gt; appId<br>AZURE_SECRET ==&gt; password<br>AZURE_TENANT ==&gt; tenant</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The remaining item, AZURE_SUBSCRIPTION_ID  is exactly that,  you can also get from the Cloud Shell as follows</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>geoff@Azure:~$ az account list
[
  {
    "cloudName": "AzureCloud",
    "id": "subscrip-4444-4444-4444-cccccccccccc
    "isDefault": true,
.
.
.</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>In this case AZURE_SUBSCRIPTION_ID ==> id ,   whichever id in your account that is valid for your use case.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you want to add these credentials into Ansible Tower, simply create a Credential of type <strong>Microsoft Azure Resource Manager </strong>and use the values you've deduced above.   Ansible Tower will automatically translate them into Environment Variables for your Tower template execution.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Enjoy Ansible and Azure!</p>
<!-- /wp:paragraph -->
