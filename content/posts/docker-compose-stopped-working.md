---
title: "docker-compose stopped working?"
date: "2024-01-13T16:11:53"
slug: "docker-compose-stopped-working"
draft: false
aliases:
  - "/2024/01/13/docker-compose-stopped-working/"
categories:
  - "Docker"
  - "Docker-Compose"
---

<!-- wp:paragraph -->
<p>The symptom is when using the pip3 (python) version of docker compose you get :</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>kwargs_from_env() got an unexpected keyword argument 'ssl_version'</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Docker’s SDK for Python v7.0.0+ isn’t compatible with docker compose v1, which the python version of docker compose provides. To continue using the python version of docker-compose, ie docker compose v1, downgrade the docker SDK for python to v6.1.3. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>However, as the Python version is deprecated, I’ve personally switched to docker compose v2, a golang implementation and sub-option of the Docker command.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>docker compose version
Docker Compose version v2.21.0</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>If you still want to use the python version of docker-compose you'll need to downgrade the docker sdk for python to version 6.1.3.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>pip3 list | egrep docker
docker                    7.0.0
pip3 install docker==6.1.3
Collecting docker==6.1.3
.
.
.</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
