---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]"]
related: ["[[Cloudflare]]", "[[Code Mode]]", "[[Tool Search]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Agent Sandboxing]]", "[[Claude Code]]", "[[2026-04-19 The Future of MCP]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, tool-engineering, code-mode, security]
aliases: [MCP Mega Context Problem, Every API Is a Tool for Agents, Matt Carey Talk]
---

A 22-minute talk at AI Engineer Europe 2026 (posted 25 April 2026) by Matt Carey, who works on MCP and agents at [[Cloudflare]]. Cloudflare's OpenAPI spec is 2.3 million tokens and about 1.1 million as naive tools, so it first split its API into 16 per-product MCP servers, which cut context but left users picking servers and coverage incomplete. His answer is that the context limit is "not an MCP problem", tools should be discovered progressively, and of the three ways to do it (CLI, tool search, code mode) the last one now works on the server: the Cloudflare MCP server gives the model a typed SDK of all 2,500-plus endpoints and runs the code it writes in an isolated dynamic worker. He expects clients to adopt programmatic tool calling and MCP to become a one-flag middleware in web frameworks ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).

Video: https://www.youtube.com/watch?v=YBYUvGOuotE

## Key Points

### From bundled tools to a context explosion

- Tool calling began with tools bundled in each agent, so every builder re-wrote the same Gmail tools; MCP and remote MCP (from about April 2025) let service providers publish one standard tool surface beside their CLI, REST or GraphQL APIs. That works with eight tools, not with a whole API (01:26–02:57) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- Cloudflare's OpenAPI spec is 2.3 million tokens; as one tool per endpoint it is about 1.1 million, "never going to fly even with the biggest foundational models" (02:57–03:23) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).

### Split by domain, and why it fell short

![[raw/assets/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey/00-04-06.jpg]]

- Cloudflare adapted by splitting its API into product MCP servers (slide: "One MCP server per product. Each agent only loads the tools it needs"; one giant server would be 2,500+ tools, 1.17M tokens). It had 16 servers quickly. Slide verdict: less context, but user selection needed and incomplete coverage; one product server might have six tools for an API of about 30 endpoints. The API now has about 2,600 endpoints (03:23–04:47) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).

### Three ways to progressive discovery

- "MCP's a protocol. All of these can be exposed over MCP. We just shouldn't be dumping loads of tools into context"; skills "are basically resources" and should not all load at once either (04:47–05:13) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- CLI: the agent runs `wrangler`, reads the commands, drills into `wrangler d1` and `--help` for parameters; it "mostly works" and OpenClaw users like it, but it needs shell access (05:40–06:40) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- [[Tool Search]], as in [[Claude Code]]: keyword matching on the user question loads about K=8 tools; the rest of the loaded ones stay in context, so roughly 2,100 tool tokens load and about 500 are used. "It works quite well" (06:40–07:21) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- [[Code Mode]] (Cloudflare's blog post of summer 2025): generate TypeScript types for the endpoints from the OpenAPI spec, let the model write code against the typed SDK, run it. Types are "a very concise way of representing inputs and outputs"; his demo lists workers, deploys a hello-world worker and puts it behind Cloudflare Access with a policy. It improves as models improve and keeps the OpenAPI spec as the source of truth (07:21–09:08) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).

### Why clients did not ship code mode: untrusted code

![[raw/assets/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey/00-09-08.jpg]]

- Eight or nine months after the post, clients still had not implemented it, because "running untrusted code is mega mega scary": a few years ago executing unread, model-written code with secret access would have been a CVE. Risks: reading the file system and secrets, exfiltrating them over the network, infinite loops, exhausting resources, crypto miners. Past workarounds were DSLs and JSON specs interpreted as code, integration tools, big VMs and code review (09:08–10:40) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- Cloudflare's primitive: execute a worker from a string, a V8 isolate. In the demo generated code runs in a fully isolated dynamic worker on the back end; `process.env` holds no secrets (and does not exist with Node compatibility off); fetches fail with "not permitted to access the internet" until a boolean on the server allows it, or a function allows only some domains, which is what the Cloudflare MCP does. "A programmable sandbox with programmable guardrails", hosted at "Cloudflare level scale" (10:40–13:01) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]). See [[Agent Sandboxing]].

### The Cloudflare MCP server

- Demo: an MCP client asks a question, an OAuth screen appears, and the agent has read-only access to the whole Cloudflare API ("all 2,000 and something endpoints"): list workers, deploy, add Access, inspect DNS, send email "soon" (13:02–14:13) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]). The closing blog post is titled, in his words, how Cloudflare "gave agents an entire API in a thousand tokens" (21:54) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).

### Isolated environments everywhere

- "Code is actually a very compact plan": one `code` tool has "so many more degrees of freedom" than individual tool calls, so as models improve more infrastructure will run untrusted code. Primitives today: workerd dynamic workers, Deno (`deno run` with permission flags) and Pydantic's Monty interpreter for untrusted Python (14:18–16:12) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- Like handing punch cards to an operator in the 1950s, "your users can write code cuz your users are AI". Consequence for service owners: APIs "have to be ready to take a beating", with good rate limiting, because one agent can run a script in a loop on many sandboxes at once (16:12–17:36) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).

### Clients will catch up

![[raw/assets/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey/00-18-44.jpg]]

- Client innovation stalled because building an MCP client "got really really hard": stateful connections, resumability between them; most clients were stripped-down wrappers over bare-bones SDKs (17:39–18:36) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- Three predictions (slide): programmatic tool calling in every client ("code-as-tool-call. It's coming"; remote clients in isolates, local ones may "just YOLO it"); saved mini-scripts, reusable generated code for recurring jobs such as a daily scrape that the agent repairs when it breaks; stateless agent loops in remote environments, "full isolation, no VM needed", because a sandbox per agent does not scale to "100 agents for each person" (18:36–20:29) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).
- Server side: MCP becomes middleware, "a flag that you can flag on in your favorite framework"; the TypeScript SDK is getting small enough to ship natively in full-stack frameworks, so a Next.js app with a thousand APIs sets "MCP equals true". The last blocker is fixing the SDK to fit every bundle (20:29–21:54) ([[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]).

## Entities

- [[Cloudflare]] (speaker's company; Cloudflare MCP, dynamic workers, workerd, Wrangler, Access). [[Claude Code]] (tool search example). OpenClaw, Deno, Pydantic Monty, Next.js (plain mentions).

## Concepts

- [[Code Mode]], [[Tool Search]], [[Model Context Protocol]], [[Agent Tool Protocols]], [[Agent Sandboxing]].

## Notable Quotes

- "MCP's a protocol. All of these can be exposed over MCP. We just shouldn't be dumping loads of tools into context." (04:47)
- "Running untrusted code is mega mega scary." (09:40)
- "Code is actually a very compact plan." (14:52)

## Transcript Corrections

- 03:23 "open API spec" → "OpenAPI spec" (VOCABULARY.md)
- 03:50 "16 MCP service" → "16 MCP servers" (context, slide)
- 05:40 "Wrangler D1" → "`wrangler d1`" (context; Cloudflare CLI)
- 06:12 "{dash} {dash} help" → "`--help`" (context)
- 06:12 "open claw" → "OpenClaw" (VOCABULARY.md)
- 06:12 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 08:17 "add access, which is like our managed IDP" → "add Access, Cloudflare's managed IdP" (context)
- 09:40 "That's a CV" → "That's a CVE" (VOCABULARY.md)
- 11:07 "an isolat in V8" → "an isolate in V8" (context)
- 15:20 "WorkerD" → "workerd" (context; Cloudflare's open-source Workers runtime)
- 15:47 "Pydantic. Monty" → "Pydantic Monty" (context)
- 18:06 "performative" → "performant" (context)
- 21:54 "NPMI agents" → "npm i agents" (inference: Cloudflare's `agents` npm package)

## Open Questions

- 21:54 "Any accessibility providers, please just do this" [?]: probably "API providers", unclear.
- The 2,500-plus endpoints "in a thousand tokens" figure is Cloudflare's own (vendor-reported); no comparison of task success between split servers, tool search and code mode is shown.
- Carey's tool-search figure (about 2,100 tokens loaded, 500 used) is an illustration, not a measurement.
