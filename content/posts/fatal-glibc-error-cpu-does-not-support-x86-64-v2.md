---
title: "Fatal glibc error: CPU does not support x86-64-v2"
date: "2024-01-27T10:10:42"
slug: "fatal-glibc-error-cpu-does-not-support-x86-64-v2"
draft: false
aliases:
  - "/2024/01/27/fatal-glibc-error-cpu-does-not-support-x86-64-v2/"
categories:
  - "Ansible"
  - "AWX"
  - "Red Hat"
---

<!-- wp:paragraph -->
<p>I'm just writing this down in case anyone has a similar issue.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>As per <a href="https://developers.redhat.com/blog/2021/01/05/building-red-hat-enterprise-linux-9-for-the-x86-64-v2-microarchitecture-level">Building Red Hat Enterprise Linux 9 for the x86-64-v2 microarchitecture level | Red Hat Developer</a>, back in 2020, AMD, Intel, Red Hat, and SUSE <a href="https://lists.llvm.org/pipermail/llvm-dev/2020-July/143289.html">collaborated</a> to define three x86-64 microarchitecture levels on top of the x86-64 baseline. The three microarchitectures group together CPU features roughly based on hardware release dates:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul><!-- wp:list-item -->
<li><strong>x86-64-v2</strong>&nbsp;brings support (among other things) for vector instructions up to Streaming SIMD Extensions 4.2 (SSE4.2)&nbsp; and Supplemental Streaming SIMD Extensions 3 (SSSE3), the POPCNT instruction (useful for data analysis and bit-fiddling in some data structures), and CMPXCHG16B (a two-word compare-and-swap instruction useful for concurrent algorithms).</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>x86-64-v3</strong>&nbsp;adds vector instructions up to AVX2, MOVBE (for big-endian data access), and additional bit-manipulation instructions.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>x86-64-v4</strong>&nbsp;includes vector instructions from some of the AVX-512 variants.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This is a great idea and goal except when you have perfectly good old hardware that, while end-of-life is still working and you find it doesn't support the new compile target.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This nice little awk script from the fine folks over at <a href="https://unix.stackexchange.com/questions/631217/how-do-i-check-if-my-cpu-supports-x86-64-v2">stackexchange</a> will show you what microarchitecture your cpu supports by looking at the /proc/cpuinfo flags. I've included a local copy here and as you can see it's pretty simple.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>#!/usr/bin/awk -f

BEGIN {
    while (!/flags/) if (getline &lt; "/proc/cpuinfo" != 1) exit 1
    if (/lm/&amp;&amp;/cmov/&amp;&amp;/cx8/&amp;&amp;/fpu/&amp;&amp;/fxsr/&amp;&amp;/mmx/&amp;&amp;/syscall/&amp;&amp;/sse2/) level = 1
    if (level == 1 &amp;&amp; /cx16/&amp;&amp;/lahf/&amp;&amp;/popcnt/&amp;&amp;/sse4_1/&amp;&amp;/sse4_2/&amp;&amp;/ssse3/) level = 2
    if (level == 2 &amp;&amp; /avx/&amp;&amp;/avx2/&amp;&amp;/bmi1/&amp;&amp;/bmi2/&amp;&amp;/f16c/&amp;&amp;/fma/&amp;&amp;/abm/&amp;&amp;/movbe/&amp;&amp;/xsave/) level = 3
    if (level == 3 &amp;&amp; /avx512f/&amp;&amp;/avx512bw/&amp;&amp;/avx512cd/&amp;&amp;/avx512dq/&amp;&amp;/avx512vl/) level = 4
    if (level > 0) { print "CPU supports x86-64-v" level; exit level + 1 }
    exit 1
}</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Running the awk script on my test system reveals :</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>$ ./testarch.awk
CPU supports x86-64-v1</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>The implications of this are annoying for me. I was trying to get <a href="https://github.com/ansible/awx">awx </a>to work on my little play system, but as the awx container is based on centos9 and compiled requiring at least x86-64-v2 then the awx container just wont start - yes I know there is more to awx than just this container, but it highlights the point nicely in the following command.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>$ docker run --rm  ghcr.io/ansible/awx:latest
Fatal glibc error: CPU does not support x86-64-v2</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>This seems to have started somewhere after <a href="https://github.com/ansible/awx/issues/11879">awx release 19.5.0</a> </p>
<!-- /wp:paragraph -->
