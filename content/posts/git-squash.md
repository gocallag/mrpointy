---
title: "Git squash"
date: "2025-03-18T07:21:25"
slug: "git-squash"
draft: true
categories:
  - "Uncategorized"
---

<!-- wp:paragraph -->
<p>You can do this fairly easily without&nbsp;<code>git rebase</code>&nbsp;or&nbsp;<code>git merge --squash</code>. In this example, we'll squash the last 3 commits.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you want to write the new commit message from scratch, this suffices:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>git reset --soft HEAD~3
git commit
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>If you want to start editing the new commit message with a concatenation of the existing commit messages (i.e. similar to what a pick/squash/squash/…/squash&nbsp;<code>git rebase -i</code>&nbsp;instruction list would start you with), then you need to extract those messages and pass them to&nbsp;<code>git commit</code>:</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>git reset --soft HEAD~3 &amp;&amp; 
git commit --edit -m"$(git log --format=%B --reverse HEAD..HEAD@{1})"
</code></pre>
<!-- /wp:code -->

<!-- wp:paragraph -->
<p>Both of those methods squash the last three commits into a single new commit in the same way. The soft reset just re-points HEAD to the last commit that you do not want to squash. Neither the index nor the working tree are touched by the soft reset, leaving the index in the desired state for your new commit (i.e. it already has all the changes from the commits that you are about to “throw away”).</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Edit Based on Comments</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>You have rewritten that history you must than use the --force flag to push this branch back to remote. This is what the force flag is meant for, but you can be extra careful, and always fully define your target.</p>
<!-- /wp:paragraph -->

<!-- wp:code -->
<pre class="wp-block-code"><code>git push --force-with-lease origin &lt;branch-name&gt;</code></pre>
<!-- /wp:code -->
