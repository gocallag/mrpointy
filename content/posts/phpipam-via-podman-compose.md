---
title: "phpIPAM via podman-compose"
date: "2022-07-09T16:00:46"
slug: "phpipam-via-podman-compose"
draft: false
aliases:
  - "/2022/07/09/phpipam-via-podman-compose/"
categories:
  - "Podman"
---

<!-- wp:paragraph -->
<p>You can use containers inside container orchestration platforms and of course you can do that with phpIPAM as well, but in my case I just wanted the convenience of the container packaging approach and running it on a single Linux host without having to worry about the overheads of K8S style platforms.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>I was using a RHEL derivative, Alma Linux 9.0 in this case and also using Podman rather than Docker.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>I did want to use the docker-compose approach to configuring and maintaining the application. The compose format makes it really quite simple to deploy and maintain simple container applications that are single system hosted.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Since I wasn't using Docker, rather Podman, I found that you can use a tool called podman-compose to orchestrate podman to deliver the outcome you'd expect from a docker-compose file.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Firstly, start like this, getting podman and pip3 installed.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code> yum install podman python3-pip</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then it's simple to install podman-compose</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>pip3 install podman-compose</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>With a docker-compose.yml file similar to the following (change the default passwords i've put in the file) you can get going very quickly.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>version: '3'

services:
  phpipam-web:
    image: docker.io/phpipam/phpipam-www:latest
    ports:
      - "80:80"
    environment:
      - TZ=Australia/Melbourne
      - IPAM_DATABASE_HOST=phpipam-mariadb
      - IPAM_DATABASE_USER=root
      - IPAM_DATABASE_PASS=&lt;mysql_root_pass&gt;
    restart: unless-stopped
    volumes:
      - phpipam-logo:/phpipam/css/images/logo
    depends_on:
      - phpipam-mariadb

  phpipam-mariadb:
    image: docker.io/library/mariadb:latest
    environment:
      - MARIADB_ROOT_PASSWORD=&lt;mysql_root_pass&gt;
    restart: unless-stopped
    volumes:
      - phpipam-db-data:/var/lib/mysql

volumes:
  phpipam-db-data:
  phpipam-logo:</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then it's as simple as</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>podman-compose up -d</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Then you connect to the IP address of your underlying system, and execute the installation dialogue.  You should only need to enter the MySQL/MariaDB username / password, everything else should be pre-filled with the correct information.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":141,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="http://168.138.6.194/wp-content/uploads/2022/07/image-2-1.png" alt="" class="wp-image-141"/></figure>
<!-- /wp:image -->
