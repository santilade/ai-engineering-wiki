---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]", "[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]"]
related: ["[[Agent Tool Protocols]]", "[[Model Context Protocol]]", "[[goose]]", "[[Codex App Server]]", "[[Hermes Agent]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-11-30 Orca Repo]]", "[[2026-05-23 The Missing Primitive for Agent Swarms]]"]
supersedes: []
superseded_by: []
tags: [tools, agent-standards, agent-harness]
aliases: [ACP, Agent Client Protocol ACP]
---

The Agent Client Protocol (ACP) is an open JSON-RPC protocol between client software (an editor, desktop, terminal or web app) and an agent harness: the client opens sessions and sends user messages, and the harness streams back text, tool-call notifications and permission requests. It came from Zed and JetBrains, who wanted one editor client able to drive any harness; it is the client-side counterpart to MCP, which standardizes how the agent reaches tools ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).

## Explanation

- Problem (Alex Hancock, Block, July 2026): harnesses expose bespoke interfaces, some drivable by a single app, "like if you had to use one browser ... to connect to every website" ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Design: a connection with declared capabilities; sessions; user messages (text, image, audio); agent updates including tool-call notifications and permission requests; JSON-RPC; custom methods prefixed with an underscore, so common extensions can be spotted across projects and moved onto a standards track ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Transports: stdio locally; the goose team specified HTTP with a WebSocket upgrade for remote use. With remote ACP, remote MCP and remote model APIs, client, harness, tools and model can each run anywhere ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Compared with a harness's own server: [[Dominik Kundel]] ([[OpenAI]]) calls ACP "a more generic protocol" and says the [[Codex App Server]] gives "more control over the individual parts of the harness" ([[2026-10-09 Building on the Codex Harness]]).

## Examples

- Zed and a Poolside terminal client driving the same [[goose]] agent over stdio, and a live-coded web client driving it over the network ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Orca runs [[Hermes Agent]] in its Chat view through `hermes acp` ([[2026-11-30 Orca Repo]]).
- ACPX, a workflow tool on ACP from the OpenClaw community, is one of the swarm-coordination attempts Lou Bichard lists ([[2026-05-23 The Missing Primitive for Agent Swarms]]).

## Related Ideas

- [[Agent Tool Protocols]] (hub): MCP (agent to tools), A2A (agent to agent), ACP (client to agent).

## Open Questions

- Adoption: no source lists which harnesses and clients support ACP or its remote transport.
