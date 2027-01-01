---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]"]
related: ["[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[MCP Apps]]", "[[Tool Search]]", "[[Code Mode]]", "[[Agent Skills]]", "[[Computer Use]]", "[[Structured Outputs]]", "[[Anthropic]]", "[[Claude Code]]", "[[Agentic AI Foundation]]", "[[2026-04-25 MCP Mega Context Problem]]", "[[Cloudflare]]", "[[2026-04-27 Gateways Are All You Need]]", "[[MCP Tasks]]", "[[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]", "[[FastMCP]]", "[[2026-01-12 Your MCP Server Is Bad]]", "[[Cross-App Access]]", "[[2026-04-28 Cross-App Access for MCP]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, tool-engineering, agent-standards]
aliases: [The Future of MCP, David Soria Parra Keynote]
---

An 18-minute keynote at AI Engineer Europe 2026 (posted 19 April 2026) by David Soria Parra (Member of Technical Staff, [[Anthropic]]) on where the [[Model Context Protocol]] goes in 2026. His thesis: 2025 was exploration and coding agents, 2026 is general knowledge-work agents in production, and their main need is connectivity, which no single mechanism covers; the best agents will use [[Agent Skills|skills]], MCP and CLIs or [[Computer Use|computer use]] together. He asks client authors for progressive discovery and programmatic tool calling, asks server authors to design for agents instead of wrapping REST, and lists the 2026 protocol roadmap (stateless transport, better tasks, SDK v2, cross-app access, server discovery, skills over MCP) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

Video: https://www.youtube.com/watch?v=v3Fr2JR47KA

## Key Points

### An agent shipping its own interface

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-00-44.jpg]]

- The opening demo is an [[MCP Apps|MCP application]] (Excalidraw `create_view` drawing inside Claude): "an agent shipping its own interface", not through a plugin, an SDK, a UI the model renders on the fly or one hardcoded in the product, but served by an MCP server that works unchanged in Claude, ChatGPT, VS Code or Cursor (00:15–00:50) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- This needs a protocol: both client and server must share semantics, know a UI is coming and how to render it. The same server can ship tools alongside the app, so a human uses the UI and the model uses the tools, which he calls "a very unique thing" not yet explored much (00:50–01:34) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

### Twelve months of MCP

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-02-12.jpg]]

- Timeline slide: Nov '24 open-sourced, Mar '25 remote servers, Jun '25 authorization, Sep '25 elicitation, Dec '25 tasks, Q1 '26 MCP Apps; "Hundreds of clients · Thousands of servers · one spec". Eighteen months earlier MCP was "a little spec document, a few SDKs, mostly written by Claude, local only with little more than just tools" (01:34–02:30) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- 110M+ SDK downloads per month (Python, TypeScript and the rest), pulled in by OpenAI's Agents SDK, Google's ADK, LangChain and thousands of frameworks; he says React took roughly twice as long to reach that volume (vendor-reported, 02:30–03:20) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- Public servers range from toys (WhatsApp, Blender) to SaaS integrations (Linear, Slack, Notion), but "the vast majority" are private, connecting company systems to agents (03:20–03:46) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

### From coding agents to knowledge work

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-04-00.jpg]]

- "We are (still) early": 2024 demos, 2025 coding agents, then knowledge work. Coding is "the most ideal scenario for an agent": local, verifiable, a compiler to call, a developer in front of the screen. A financial analyst or marketer instead needs an agent that connects to "five SaaS applications and a shared drive"; for them the most important part is connectivity (03:46–05:07) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

### The connectivity stack: the right tool for the job

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-05-46.jpg]]

- "If someone tells you there's one solution to all your connectivity problem, be it computer use, be it CLIs, be it MCP, they are probably pretty wrong." Three layers to consider in 2026 (05:07–05:46) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]):
  - Skills: domain knowledge, capturing specific capabilities in a simple, mostly reusable file (slide: "PM skill, commit skill"; "Some platform dependencies. Requires a sandbox").
  - CLIs: an easy start for local coding agents; the model discovers what the CLI can do, and tools already in pre-training (GitHub, Git) work very well, as long as you can assume a sandbox and code execution.
  - MCP: when you need rich semantics, a UI for long-running tasks, resources, full decoupling and platform independence, no sandbox, authorization, governance and policies ("boring but important enterprise stuff"), or experiments such as MCP Apps and skills over MCP (06:13–07:12).
- The 2026 agent uses all of them together (slide: applies skills, runs subagents, rich interaction via MCP Apps, composes calls with code, connectors, long-running tasks, discovers tools). "We're not quite there just yet", partly "because our agents kind of still suck" (07:12–07:47) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-07-26.jpg]]

### Client work 1: progressive discovery

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-08-06.jpg]]

- Context bloat is a client problem, not a protocol problem: "the protocol just puts information across the wire, but the client is responsible for dealing with that information." Everyone so far dumped all tools into the context window and was surprised it grew (07:47–08:40) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- Progressive discovery: defer tool loading with [[Tool Search]] (in the Anthropic API; usable on other APIs) or build it yourself by giving the model a tool-loading tool. Slide, [[Claude Code]] before and after: 56,000+ tokens of tool schemas every turn without tool search, about 9,000 with tools discovered on demand (08:40–09:39) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

### Client work 2: programmatic tool calling

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-10-16.jpg]]

- Programmatic tool calling, "what other people usually refer to [as] code mode" ([[Code Mode]]): letting the model orchestrate one call at a time spends inference and latency; instead give it a REPL tool and an execution environment (a V8 isolate, Monty, a Lua interpreter) and let it write code that composes MCP tools with loops, branches and error handling (09:39–10:32) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- MCP's structured output declares a tool's return type, which gives the model the type information to compose calls. Without it, ask a cheap model to extract a value in an expected type. The slide example turns a Linear issue into a Notion page in one code call instead of two tool calls (10:32–11:49) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]). See [[Structured Outputs]].

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-10-32.jpg]]

### Server work: build for agents

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-12-00.jpg]]

- Stop converting REST APIs one-to-one into MCP servers ("every time I see someone building another REST to MCP server conversion tool ... it just results in horrible things"). Design for the agent, or for yourself as a human: slide, "clear intent, not thin SDK wrappers over a REST surface" (e.g. Sentry MCP) (12:00–12:28) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- "Reach for code mode" on the server too: the Cloudflare MCP server exposes an execution environment instead of tools, which cuts tokens and latency (12:28–13:09) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- Use the semantics only MCP has: ship MCP Apps ("when interaction wants a canvas", e.g. Excalidraw MCP), skills over MCP, tasks and elicitation, which are "currently slightly underused" (13:09–13:42) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

### Protocol roadmap for 2026

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-15-26.jpg]]

- Improved core (13:42–15:20) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]):
  - Stateless transport: current streamable HTTP is "very hard to scale if you're a large hyperscaler"; a Google proposal makes MCP servers deployable like any stateless REST server (Cloud Run, Kubernetes), due "in June".
  - Improved tasks: the asynchronous task primitive is "a very fancy way to say we just want to have agent-to-agent communication"; the experimental version has very few clients.
  - TypeScript SDK v2 and Python SDK v2; he concedes FastMCP "is just way better than [the] Python SDK that we're shipping ... that's on me because I wrote the Python SDK".
- Integrate everywhere (15:23–16:13): [[Cross-App Access]], built with identity providers (Google, Okta), so one company login reaches MCP servers without re-login; server discovery via server cards at `.well-known/mcp-server-card/server.json` (slide), so crawlers, browsers and agents can find a site's MCP server, also due with the June specification ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- Pushing the boundary (16:13–17:15): extensions some clients support and others do not (MCP Apps only in web-based interfaces, "if you're a CLI, you just have a hard time rendering HTML"); skills over MCP, so a large server ships the domain knowledge for its tools and updates it continuously without plugin mechanisms or registries. Today a load-skills tool approximates it ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).
- MCP now sits in a foundation and runs as an open-source community (Discord, issues) (17:15–17:38) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]). See [[Agentic AI Foundation]].

### Closing demo

![[raw/assets/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic/00-18-10.jpg]]

- A recently shipped Claude feature that draws interactive explanations (a camera-diaphragm slider) is "nothing but an MCP application" under the hood (18:10–18:38) ([[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]).

## Entities

- [[Anthropic]] (speaker's company), [[Model Context Protocol]], [[Claude Code]] (tool-search before and after), [[Agentic AI Foundation]] (the foundation he mentions). [[Cloudflare]] (Cloudflare MCP server), [[FastMCP]]. Sentry MCP, Excalidraw, OpenAI Agents SDK, Google ADK, LangChain, Okta (plain mentions).

## Concepts

- [[Agent Tool Protocols]], [[MCP Apps]], [[Tool Search]], [[Code Mode]], [[Agent Skills]], [[Computer Use]], [[Structured Outputs]].

## Notable Quotes

- "Connectivity is not one thing." (05:07)
- "The protocol just puts information across the wire, but the client is responsible for dealing with that information." (08:06)
- "The best agents use every available method." (17:38)

## Transcript Corrections

- 00:15 "put it into cloud" → "put it into Claude" (VOCABULARY.md, context)
- 03:20 "SAS integrations" → "SaaS integrations" (VOCABULARY.md)
- 07:47 "a cloud code, be it a pie" → "a Claude Code, be it a Pi" (VOCABULARY.md)
- 09:39 "to code mode" → "as code mode" (context)
- 10:16 "hard code" → "Claude Code" (context)
- 10:32 "a repple tool" → "a REPL tool" (context)
- 10:32 "a monty" → "Monty" (inference: the Pydantic Python sandbox interpreter; context)
- 12:00 "rest APIs" → "REST APIs" (slide)
- 14:26 "lining in the SDKs" → "landing in the SDKs" (context)
- 14:54 "fast MCP" → "FastMCP" (VOCABULARY.md after this ingest; context)
- 15:26 "cross-app access" → "Cross-App Access" (slide)
- 16:32 "the main knowledge" → "the domain knowledge" (context, slide "Domain Knowledge")

## Open Questions

- Dates: he expected the stateless transport and server discovery "in June" 2026; the wiki's research notes date the stateless specification 2026-07-28 ([[Model Context Protocol#Governance and spec history]]). Probably a slip from June to July; the server-card discovery is not listed there.
- The 110M monthly downloads and the React comparison are the speaker's own figures, not independently checked.
