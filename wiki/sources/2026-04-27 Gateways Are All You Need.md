---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]"]
related: ["[[Model Gateway]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Agent Identity]]", "[[Agent Security]]", "[[Agent Observability]]", "[[Anthropic]]", "[[Claude Managed Agents]]", "[[Claude Agent SDK]]", "[[2026-04-19 The Future of MCP]]", "[[Enterprise AI Adoption]]", "[[Claude Code]]", "[[Tailscale]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, security, enterprise, identity]
aliases: [Gateways Are All You Need, MCPs in the Enterprise, Karan Sampath Talk]
---

An 18-minute talk at AI Engineer Europe 2026 (posted 27 April 2026) by Karan Sampath, an Applied AI forward deployed engineer at [[Anthropic]] (the first outside the Americas), on why enterprises stay stuck with a handful of MCP servers and why an MCP gateway fixes it. Observability, access control and security are "a three-headed hydra" that registries do not solve; a security team should "bless one platform", a gateway that handles auth, RBAC, proxying, tunnels, a sub-registry and tooling, so any team (legal, say) ships an MCP server with only its business logic. The longer aim is to separate the agent harness from where the data lives ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

Video: https://www.youtube.com/watch?v=CD6R4Wf3jnY

## Key Points

### The three-headed hydra

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-03-20.jpg]]

- Enterprises lack what they see as table stakes (01:40–03:20) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]):
  - Observability: who uses my MCP servers and tools, and which tools are not working properly; today "completely opaque".
  - Access control: scoping servers and tools to groups, for example everyone may view an observability MCP but only some may change dashboards; "not something that we as a community have worked on enough".
  - Security: verifying a server is safe against exfiltration and harmful use, and letting remote, possibly untrusted clients reach private data.

### Registries help but are not enough

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-04-10.jpg]]

- The official registry (thousands of servers, growing every week) gives discovery of public servers, centralized metadata and unified installation; still missing for the enterprise (slide): authentication and SSO, access control and RBAC, observability and audit logs, credential management (03:20–04:01) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).
- The bottleneck: with Claude Code every team can build MCP servers but cannot get them deployed, security teams are overloaded and cannot see which to allow, and leadership asks why agents are ineffective. Staying with "a handful of MCP tools is going to fundamentally restrict the protocol and hurt agents" (04:10–05:22) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

### Don't hand-roll MCPs: establish a root of trust

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-06-26.jpg]]

- Slide: "Don't hand-roll MCPs. Establish a root of trust. Security blesses one platform → teams ship MCPs that focus on business logic." He calls it the one thing to take away, whether or not the platform is a gateway. Because "every good MCP you have helps all of the agents in your company", enabling decentralized server building has knock-on effects (05:35–07:00) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

### What a gateway is and contains

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-07-02.jpg]]

- "Your enterprise control plane for MCPs": a middle layer between any MCP client and possibly hundreds of servers that does auth, authz, ops, deploy and connect. A legal team's contract-review server then only encodes how redlines and escalations work, not who may access it, how often, or how it scales, and the team can build it without a separate technical team (07:00–08:28) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-08-28.jpg]]

- Components, "neither exhaustive nor all required" (slide "Inside the Gateway"): auth handler, RBAC engine, proxy router (clients see only the gateway, servers trust only the gateway), tunnel handler (a secured connection), subregistry (the internal servers) and tooling, a gateway CLI and MCP server that the team's coding agent can use to create a new server that plugs into the rest (08:28–10:00) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-10-00.jpg]]

- What it gives (slide): auth (plug in your IdP once, not per server; delegated user and agent identity, which he expects to need "newer and novel definitions of identity"); governance and access control (one control plane for server sprawl; allowlists, version pins, RBAC scoped by team or user); observability (a central audit log of every tool call, usage across teams and servers, and which tools are load-bearing so they can be adapted) (10:03–11:30) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]). See [[Agent Identity]].

### Once you have a gateway

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-14-04.jpg]]

- Follow-ons, "almost free lunches" (11:30–15:04) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]):
  - Any surface: one gateway serves claude.ai, Claude Code, Claude Cowork, IDEs, SDKs and agents, instead of 40 servers each configured for one client.
  - Secured connections: every client-to-server hop authenticated and encrypted, so sensitive internal data can be used rather than toy data.
  - Faster iteration: a legal team changes its server "without repeated security reviews".
  - Standard primitives: the gateway encodes the enterprise's procedures, expected tools and forbidden ones.
  - Pluggable credentials: swap user, service-account or environment credentials at the gateway with no server changes.
  - Scale: one place to fan requests from tens to hundreds of thousands of agents across servers.
- Examples exist in open source and in-house, and Anthropic helps customers build them (vendor talk) (14:34–15:04) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

### Separate the agent harness from your data

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-15-14.jpg]]

- "Gateway is the root of trust. Agents run anywhere — private MCP servers and data stay inside your network." Agents (tens of thousands of them) should not be coupled to how data and MCP servers are structured (15:13–16:04) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-15-46.jpg]]

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-16-12.jpg]]

- "In practice" slide, "running in production today — internally and with customers": surface 1, [[Claude Managed Agents]] (Anthropic-hosted loop) over a secured connection to an MCP gateway in the customer VPC; surface 2, the [[Claude Agent SDK]] running locally in the customer VPC or on a laptop against the same gateway, with only prompts and completions going to Claude inference outside the VPC. Which agents stay in-house becomes a free choice; "the gateway remains regardless" (16:04–16:58) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

### Summary

![[raw/assets/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic/00-16-58.jpg]]

- (1) Invest in common infra, don't hand-roll MCPs; (2) gateways plus secured connections are your root of trust; (3) separate the agent harness from your data layer (16:58–17:27) ([[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]).

## Entities

- [[Anthropic]] (speaker's company), [[Claude Managed Agents]], [[Claude Agent SDK]], [[Claude Code]]. Claude Cowork, claude.ai, the official MCP Registry (plain mentions).

## Concepts

- [[Model Gateway]] (MCP gateway), [[Model Context Protocol]], [[Agent Tool Protocols]], [[Agent Identity]], [[Agent Security]], [[Agent Observability]].

## Notable Quotes

- "Don't hand-roll MCPs. Establish a root of trust." (slide, 06:26)
- "Every good MCP you have helps all of the agents in your company." (06:26)
- "The gateway remains regardless." (16:12)

## Transcript Corrections

- 04:10 "cloud core" → "Claude Code" (VOCABULARY.md)
- 09:12 "that cloud core or something else" → "that Claude Code or something else" (VOCABULARY.md)
- 11:30 "cloud.ai ... cloud core ... cloud core work" → "claude.ai ... Claude Code ... Claude Cowork" (VOCABULARY.md, context)
- 16:04 "cloud managed agents" → "Claude Managed Agents" (slide, VOCABULARY.md)
- 16:12 "cloud agent SDK" → "Claude Agent SDK" (slide, VOCABULARY.md)
- 16:12 "the cloud.x ecosystem" → "the Claude ecosystem" (inference, context)
- 03:35 "David David's talk" → David Soria Parra's keynote (context; [[2026-04-19 The Future of MCP]])

## Open Questions

- No numbers: how many servers or agents Anthropic's own gateway serves, or how much review time it saves, is not given.
- Where the gateway sits: Sampath puts it at the MCP layer; [[Tailscale]]'s Remy Guercio put his at the LLM layer because agents increasingly run bash and code rather than structured tool calls ([[Model Gateway#Open Questions]]). A tool-layer gateway does not see what a code-mode agent does between tool calls.
