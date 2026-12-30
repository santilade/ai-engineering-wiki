---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]"]
related: ["[[Anthropic]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Harness Engineering]]", "[[Durable Execution]]", "[[Orchestration Engineering]]", "[[Letta]]", "[[Tejas Kumar]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, anthropic, products]
aliases: [Managed Agents, Anthropic Managed Agents, Claude Managed Agent]
---

Claude Managed Agents is [[Anthropic]]'s hosted agent API (beta in late 2026): you define an agent (model, system prompt, tools), an environment and a session, and Anthropic runs the agent loop, caching and compaction on its side. [[Tejas Kumar]] calls it "a harness as a service, harness as an API" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

## Details

- API shape in Kumar's `managed.ts` (November 2026, `client.beta`, "not fully production ready"): "Agent, environment, session: three API calls, made once, on the first line" (`client.beta.agents.create`, `client.beta.environments.create`, a session); the client sends `user.message` events and follows `client.beta.sessions.events.stream` until the agent goes idle ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Custom tools: a tool declared with `type: "custom"` runs on the caller's machine ("Its function never leaves this laptop"), so a local permission gate still applies; the hosted environment's sandbox can stay unused and closed to the internet ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Kumar's framing: Anthropic does "all the things we just talked about" (compaction and the rest) server side "and they say, trust me, bro, it works"; it is "exactly what we built but running on someone else's infrastructure with someone else's control" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Before Claude Code dynamic workflows, Managed Agents needed a developer-configured coordinator and subagent roster (Latent Space, via the research notes) ([[2026-11-30 Orchestration Engineering Research]]).
- On Letta's own FrontierMemory benchmark (15 tasks, late October 2026), Claude Managed Agents scored 33.3% against Letta Dream's 73.3%; one task moves a score by about 6.7 points ([[2026-11-30 Memory Engineering Research]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-53-22.jpg]]

## Relationships

- Product of [[Anthropic]]; Kumar ports his hand-built harness to it to frame build versus buy: buy the loop, caching and compaction, sessions that survive a deploy and streams that resume; build the tool registry, gates, phases and budgets ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Harness Engineering]] and [[Durable Execution]].
- Compared on memory with [[Letta]] and the [[OpenAI Agents SDK]] ([[2026-11-30 Memory Engineering Research]]).
