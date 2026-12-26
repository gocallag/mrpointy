---
title: "Don't Trust the LLM: Putting Contracts Around the Agentic AI"
date: "2026-09-28T11:28:37"
slug: "dont-trust-the-llm-putting-contracts-around-the-agentic-ai"
draft: false
aliases:
  - "/2026/09/28/dont-trust-the-llm-putting-contracts-around-the-agentic-ai/"
categories:
  - "AI"
---

<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading"></h1>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>I’ve been spending quite a bit of time recently looking at agentic AI, particularly how we move from interesting demos into something you could reasonably let loose inside an enterprise.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>One thing is becoming increasingly obvious.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>The LLM isn't really the important bit.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Or, perhaps more accurately, it isn't the bit we should be building our architecture around.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The Australian Signals Directorate (ASD) recently published Agentic AI Harnesses: The layer above the model, and it describes something I think is genuinely important when designing agentic systems: the <strong>harness</strong>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What's a harness?</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>ASD describes the harness as everything around the LLM that allows it to interact with the real world. Think:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>context</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>tools</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>connectors</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>permissions</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>memory</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>execution environments</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>workflows</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>audit and observability</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>The LLM decides what it <em>thinks</em> should happen. The harness determines what it is actually <strong>capable of doing and what it is allowed to do</strong>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That's a pretty important distinction.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If an LLM decides:</p>
<!-- /wp:paragraph -->

<!-- wp:quote -->
<blockquote class="wp-block-quote"><!-- wp:paragraph -->
<p>delete that file</p>
<!-- /wp:paragraph --></blockquote>
<!-- /wp:quote -->

<!-- wp:paragraph -->
<p>there is a considerable difference between the model generating that response and your system actually executing <code>rm</code>. The harness sits between those two things.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">This looks remarkably familiar</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>When I looked at Microsoft Agent Framework 1.0 recently, one of the architectural decisions I liked was the separation between Agents and Workflows.</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Agents handle reasoning and interpretation.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Workflows provide deterministic execution and control.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Middleware provides logging, telemetry, filtering and compliance.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>MCP and tools provide controlled access to external capabilities.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>ASD's harness model puts a useful security architecture around essentially that same problem.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":340,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2026/09/image-683x1024.png" alt="" class="wp-image-340"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>That separation matters.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Treat the LLM as replaceable</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>This is probably the most interesting point in the ASD paper. A harness can support multiple LLMs, and a well-designed harness can survive model upgrades. ASD therefore argues that the harness is likely to become the longer-term organisational investment.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>I think that's exactly the right way to look at it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>We should be constructing systems where:</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":341,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2026/09/image-1-1024x683.png" alt="" class="wp-image-341"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Becomea:</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":342,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2026/09/image-2-683x1024.png" alt="" class="wp-image-342"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Models can and will change.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Your identity model, permissions, workflows, integrations, audit trail and security boundaries shouldn't need to. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>If you've gone through the prompt engineering phase of this little journey, then this will likely resonate with you. Change the model and there’s a reasonable chance you’ll need to revisit the prompts, assumptions and expected outputs. The harness is your opportunity to remove a lot of that pain. Especially when you combine it with schema contracts (see below).</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Security outside the model</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>There's another consequence. Prompt engineering isn't your security boundary.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>ASD notes that prompt injection cannot currently be reliably solved inside the model. Controls therefore need to exist across the harness, connected systems and organisational governance.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That's just normal security architecture when you think about it. <strong>Don't trust the clever thing in the middle.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Constrain it.</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Least privilege.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Explicit permissions.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Controlled tools.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Validated inputs and outputs.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Human approval for sensitive operations.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Logging everything useful.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li>Isolated execution environments.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>ASD specifically recommends these sorts of harness-level controls rather than relying on model safety behaviour alone. </p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Context is also a security boundary</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>One particularly interesting recommendation concerns context.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>ASD recommends keeping context focused on the task, retaining only relevant information and deleting stale context rather than continually summarising it. Durable facts and decisions should instead be stored externally.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That's interesting for both security <strong>and</strong> engineering.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Huge, endlessly growing agent conversations aren't necessarily good architecture, nor are they cheap to operate. Small bounded contexts and external durable state start looking considerably more sensible. So do sub-agents.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>ASD recommends isolating exploratory tasks into sub-agents with only the tools, context and permissions required for that particular operation. That's basically least privilege applied to agent architecture.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">The interesting engineering isn't the AI</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>And I think this is where enterprise agentic AI becomes considerably more interesting. We've all seen the vibe-coded demo apps where someone whips up a cool demo concept.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":343,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2026/09/image-3-1024x683.png" alt="" class="wp-image-343"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>The production problem is:</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":344,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2026/09/image-4-683x1024.png" alt="" class="wp-image-344"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>The LLM is only one component and quite possibly the easiest component to replace.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>ASD's three key takeaways summarise it rather nicely: organisations control the harness rather than the LLM, organisational value and governance accumulate in the harness, and the surrounding harness ecosystem should be a primary focus for security and risk management.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That's probably where we should be concentrating our engineering effort as well.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Because ultimately, <strong>don't give the monkey a gun</strong> is still a perfectly reasonable architectural principle.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">How can we use the harness effectively</h3>
<!-- /wp:heading -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading">AKA Reducing the ability for the LLM to 'innovate'</h4>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Currently, I am introducing <strong>typed contracts on both sides of the LLM</strong>, rather than treating the LLM boundary as text:</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":345,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2026/09/image-5-683x1024.png" alt="" class="wp-image-345"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>The important distinction is:</p>
<!-- /wp:paragraph -->

<!-- wp:quote -->
<blockquote class="wp-block-quote"><!-- wp:paragraph -->
<p><strong>The LLM produces intent. The schema establishes a contract. Validation establishes whether software may trust that contract structurally. Policy and authorisation decide whether anything may actually happen.</strong></p>
<!-- /wp:paragraph --></blockquote>
<!-- /wp:quote -->

<!-- wp:paragraph -->
<p>That lines up well with current structured-output practice: schemas constrain shape, while application validation and authorisation remain separate concerns. </p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><strong>In practical terms I’m experimenting with defining three contracts.</strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Not simply input and output, but three explicit boundaries:</p>
<!-- /wp:paragraph -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li><strong>AgentRequest</strong> defines what we're prepared to give the model.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>AgentResponse</strong> defines what we're prepared to accept back from the model.</li>
<!-- /wp:list-item -->

<!-- wp:list-item -->
<li><strong>ToolRequest</strong> defines what the deterministic side of the system is permitted to ask a tool to execute.</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>This gives us something much closer to a conventional software interface around a decidedly unconventional software component.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":346,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="/wp-content/uploads/2026/09/image-6-683x1024.png" alt="" class="wp-image-346"/></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Critically, I <strong>wouldn't let the LLM directly construct the privileged tool invocation</strong>.  The LLM can propose intent. It doesn't get execution authority. No matter what the cool kids tell me, I think that's a nuts idea on anything resembling a production system. Yes, please review the <strong>Monkey with a Gun</strong> architectural principle if you're considering this.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>There's another useful side effect here. These schemas are APIs. If I change <code>AgentResponse v1</code>, that's an API contract change regardless of whether GPT, Claude or something running locally is sitting behind it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That means I can version it, test it, regression test model upgrades against it and, importantly, fail closed when the model produces something I don't understand.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">References</h3>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Australian Signals Directorate, Agentic AI Harnesses: The layer above the model, September 2026. <a href="https://www.cyber.gov.au/sites/default/files/2026-09/Agentic%20AI%20Harnesses%20-%20The%20layer%20above%20the%20model.pdf">[cyber.gov.au]</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Looking at the Microsoft Agent Framework 1.0, Made For Cloud. <a href="https://madeforcloud.com/2026/05/23/looking-at-the-microsoft-agent-framework-1-0/">[madeforcloud.com]</a></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Structured Outputs: Why Production AI Needs Schemas, Not Just Prose [<a href="https://www.truefoundry.com/blog/llm-structured-outputs-json-schema">https://www.truefoundry.com/blog/llm-structured-outputs-json-schema</a>]</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p></p>
<!-- /wp:paragraph -->
