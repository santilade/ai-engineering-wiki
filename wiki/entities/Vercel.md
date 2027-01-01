---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]", "[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]", "[[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]"]
related: ["[[2026-05-12 Give Your Agent a Computer]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Bash Is All You Need]]", "[[OpenCode]]", "[[Tool Engineering]]", "[[2026-05-08 Agentic Search for Context Engineering]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-09-16 Rebuilding the Web for Agents]]", "[[Agentic Web]]", "[[2026-07-23 Notion's Token Town]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, sandboxes, vercel]
aliases: [AI SDK, Vercel AI SDK, Vercel AI Gateway, Vercel Sandbox, Vercel Workflow, ToolLoopAgent]
---

Vercel builds the AI SDK (TypeScript, used by [[OpenCode]]), the AI Gateway for model access, Vercel Sandbox and Vercel Workflow, and runs several internal agents on them ([[2026-05-12 Give Your Agent a Computer]]).

## Details

- AI SDK v6 (Nico Albanese, April 2026): `ToolLoopAgent` defines an agent once for reuse; a global provider defaults to the AI Gateway; three tool types (custom, provider-defined, provider-executed); `prepareStep` and `prepareCall` hooks; typed call options and runtime context; `InferAgentUIMessage` for end-to-end types. [[OpenCode]] is built on the AI SDK ([[2026-05-12 Give Your Agent a Computer]]).
- Vercel Sandbox persistent named sandboxes (beta, April 2026): referenced by name; Vercel routes to a live session or starts one, snapshots the file system after inactivity and restores it on the next request ([[2026-05-12 Give Your Agent a Computer]]). See [[Sandbox Persistence]].
- Internal agents: d0, a data agent over the Vercel back end and Salesforce that improved once given a file system; go-to-market, data and support agents on the same pattern, the support agent cutting tickets by about 90% (vendor-reported); Albanese's background coding agent on AI SDK, AI Gateway and Workflow (23 users, about 3.8B tokens, ~350 PRs, self-reported) ([[2026-05-12 Give Your Agent a Computer]]).
- Relayed secondhand elsewhere: a Vercel post in which bash plus a database tool beat either alone ([[2026-05-08 Agentic Search for Context Engineering]]), and Vercel removing 80% of its agent's tools ([[2026-11-30 Tool Engineering Research]]). See [[Bash Is All You Need]] and [[Tool Engineering]].
- Eve, described as Vercel's harness, took a different path than Claude Code and ChatGPT on the same site and intent in ora's agent-journey runs (June 2026; name as heard) ([[2026-09-16 Rebuilding the Web for Agents]]).

- Vercel runs an agent chain from intake to release (Staging Ship, Ship-DX for launch prep, Ship Closer for release verification), shown by Sarah Sachs as a factory like Notion's own (July 2026) ([[2026-07-23 Notion's Token Town]]).

## Relationships

- AI SDK underlies [[OpenCode]] ([[2026-05-12 Give Your Agent a Computer]]).
