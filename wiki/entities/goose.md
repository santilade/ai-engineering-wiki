---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]"]
related: ["[[Agent Client Protocol]]", "[[Agentic AI Foundation]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Luke Alvoeiro]]", "[[Memory Engineering]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-01-12 Your MCP Server Is Bad]]", "[[Zed]]"]
supersedes: []
superseded_by: []
tags: [tools, agent-harness, software-factories, agent-standards]
aliases: [Goose, Block goose, goose agent]
---

goose is an open-source agent harness that began inside Block (the parent of Cash App, Square and Tidal), was open-sourced and donated to the Linux Foundation as a founding project of the [[Agentic AI Foundation]], alongside MCP and AGENTS.md ([[2026-11-30 Tool Engineering Research]]) ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).

## Details

- Origin: [[Luke Alvoeiro]] started the project at Block about two and a half years before May 2026 and calls it "one of the leading coding agents" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Build: Rust, with a desktop app, CLI and API, any LLM and 70+ MCP extensions; its memory is "just another MCP server" whose plain-file memories all load into every prompt (Stephen Chin's slides, July 2026) ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Memory Engineering]].
- Client interface: goose implements the [[Agent Client Protocol]]; Block engineer Alex Hancock demoed Zed, a Poolside terminal client and a web client driving the same goose agent, and the goose team specified ACP's HTTP and WebSocket transport (July 2026) ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Block's MCP work: Hancock maintains MCP's Rust SDK ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]), and Jeremiah Lowin recommends Block's MCP playbook ("design top-down from workflows, not bottom-up from API endpoints") as better than his own talk ([[2026-01-12 Your MCP Server Is Bad]]).

## Relationships

- IP held by the Linux Foundation; many Block engineers still work on it ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
