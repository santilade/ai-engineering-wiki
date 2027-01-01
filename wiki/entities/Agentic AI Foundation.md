---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]", "[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]", "[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]"]
related: ["[[Model Context Protocol]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[A2A Protocol]]", "[[Anthropic]]", "[[OpenAI]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[Orchestration Engineering]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Luke Alvoeiro]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[Mike Chambers]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]", "[[Steve Yegge]]", "[[2026-04-19 The Future of MCP]]", "[[Agent Tool Protocols]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]", "[[goose]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-standards, mcp, retrieval, tools]
aliases: [AAIF]
---

The Agentic AI Foundation (AAIF) is a Linux Foundation body formed on 2025-12-09 to govern open agent standards. Its projects include the [[Model Context Protocol]], [[Agent Instruction Files|AGENTS.md]], goose, [[Agent Skills]] and the [[A2A Protocol]] ([[2026-11-30 Tool Engineering Research]]) ([[2026-11-30 Orchestration Engineering Research]]).

## Details

- Founded by the Linux Foundation on 2025-12-09 with three founding projects: [[Anthropic]]'s MCP, [[OpenAI]]'s AGENTS.md and Block's goose ([[2026-11-30 Tool Engineering Research]]).
- Platinum members include AWS, Anthropic, Google, Microsoft and OpenAI ([[2026-11-30 Tool Engineering Research]]).
- [[Mike Chambers]] (AWS, July 2026) says AWS is "one of the founding members" and that he works on the foundation behind the scenes ([[2026-09-14 Building the Production Cage for Domain Agents]]). The research notes name founding projects (MCP, AGENTS.md, goose), not founding members, so this does not conflict ([[2026-11-30 Tool Engineering Research]]).
- Anthropic donated [[Agent Skills]] to the AAIF after publishing it as an open standard on 2025-12-18 ([[2026-11-30 Prompt Engineering Research]]).
- The [[A2A Protocol]] joined on 2026-08-17, next to MCP, AGENTS.md, goose and agentgateway ([[2026-11-30 Orchestration Engineering Research]]).
- goose began as a project at Block started by [[Luke Alvoeiro]], who calls it "one of the leading coding agents" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- goose's memory (Stephen Chin's slides, July 2026): an open-source agent built in Rust (desktop app, CLI and API, any LLM, 70+ MCP extensions) whose memory is "just another MCP server" with `remember_memory()`, `retrieve_memories()`, `remove_specific_memory()` and `remove_memory_category()`; memories are plain files under `~/.config/goose/memory/`, local or global, and all of them load into every prompt. Chin's catch: "more tokens on every call — and still no relationships", and a forget tool one call away ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Memory Engineering]].

- [[Steve Yegge]] (June 2026) said he wants to donate Beads, his agent task tracker, to the foundation, with multiple backends ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).
- Soria Parra (April 2026): MCP has "just created a foundation" and runs as an open-source community ([[2026-04-19 The Future of MCP]]).
- Angie Jones, responsible for developer experience at the foundation, announced the stateless MCP spec in May 2026 (Cornelia Davis, July 2026) ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).
- [[goose]]'s IP now sits with the Linux Foundation while many Block engineers still work on it (Alex Hancock, July 2026) ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).

## Relationships

- Governs the [[Model Context Protocol]] (tool serving), [[Agent Instruction Files|AGENTS.md]] (repository instructions), [[Agent Skills]] (packaged instructions) and the [[A2A Protocol]] (agent-to-agent calls) ([[2026-11-30 Tool Engineering Research]]) ([[2026-11-30 Prompt Engineering Research]]) ([[2026-11-30 Orchestration Engineering Research]]).

## Open Questions

- The research notes give no date for the Agent Skills donation; they report it together with the 2025-12-18 open-standard release ([[2026-11-30 Prompt Engineering Research]]).
- The 2026-08-17 member list for A2A's entry names agentgateway, which the founding list does not; the sources do not say when it joined ([[2026-11-30 Orchestration Engineering Research]]).
