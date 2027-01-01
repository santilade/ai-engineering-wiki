---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]", "[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]", "[[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]"]
related: ["[[Agent Tool Protocols]]", "[[Model Context Protocol]]", "[[goose]]", "[[Codex App Server]]", "[[Hermes Agent]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-11-30 Orca Repo]]", "[[2026-05-23 The Missing Primitive for Agent Swarms]]", "[[2026-07-08 Building an ACP-Compatible Agent Live]]", "[[Zed]]"]
supersedes: []
superseded_by: []
tags: [tools, agent-standards, agent-harness]
aliases: [ACP, Agent Client Protocol ACP]
---

The Agent Client Protocol (ACP) is an open JSON-RPC protocol between client software (an editor, desktop, terminal or web app) and an agent harness: the client opens sessions and sends user messages, and the harness streams back text, tool-call notifications and permission requests. It came from [[Zed]] and JetBrains, who wanted one editor client able to drive any harness; it is the client-side counterpart to MCP, which standardizes how the agent reaches tools ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).

## Explanation

- Problem (Alex Hancock, Block, July 2026): harnesses expose bespoke interfaces, some drivable by a single app, "like if you had to use one browser ... to connect to every website" ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Design: a connection with declared capabilities; sessions; user messages (text, image, audio); agent updates including tool-call notifications and permission requests; JSON-RPC; custom methods prefixed with an underscore, so common extensions can be spotted across projects and moved onto a standards track ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Transports: stdio locally (JetBrains was also working on a remote transport in spring 2026, per Fenner) ([[2026-07-08 Building an ACP-Compatible Agent Live]]); the goose team specified HTTP with a WebSocket upgrade for remote use. With remote ACP, remote MCP and remote model APIs, client, harness, tools and model can each run anywhere ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Implementing an agent (Bennet Fenner, Zed, TypeScript SDK): four methods, `initialize` (protocol version and capabilities), `newSession` (one session per client thread, bound to a working directory), `prompt` (content blocks plus session ID; runs the tool loop) and `cancel`. Output goes back as `session/update` notifications: `agent_message_chunk` for streamed text, `tool_call` (title, kind, status, locations) then `tool_call_update` (final status and content) ([[2026-07-08 Building an ACP-Compatible Agent Live]]).
- The client can own resources: if it advertises the capabilities, the agent reads and writes files through the client (`readTextFile`, `writeTextFile`, so it sees unsaved editor buffers) and asks the client to create and manage terminals; diffs are a content type (path, old text, new text) that the client renders ([[2026-07-08 Building an ACP-Compatible Agent Live]]).
- Compared with a harness's own server: [[Dominik Kundel]] ([[OpenAI]]) calls ACP "a more generic protocol" and says the [[Codex App Server]] gives "more control over the individual parts of the harness" ([[2026-10-09 Building on the Codex Harness]]).

## Examples

- Zed and a Poolside terminal client driving the same [[goose]] agent over stdio, and a live-coded web client driving it over the network ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Orca runs [[Hermes Agent]] in its Chat view through `hermes acp` ([[2026-11-30 Orca Repo]]).
- ACPX, a workflow tool on ACP from the OpenClaw community, is one of the swarm-coordination attempts Lou Bichard lists ([[2026-05-23 The Missing Primitive for Agent Swarms]]).

- Zed's April 2026 slides count 30+ agents (adapters for Claude Agent, Codex CLI and pi; native modes in [[OpenCode]] and [[Cursor]]) and 40+ clients (JetBrains, [[Obsidian]], [[OpenClaw]], which is both client and agent) ([[2026-07-08 Building an ACP-Compatible Agent Live]]).

![[raw/assets/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed/00-11-58.jpg]]

## Related Ideas

- [[Agent Tool Protocols]] (hub): MCP (agent to tools), A2A (agent to agent), ACP (client to agent).

## Open Questions

- Adoption: Zed's own slides give 30+ agents and 40+ clients ([[2026-07-08 Building an ACP-Compatible Agent Live]]); no independent count, and no source says which clients support the remote transport. Whether the JetBrains remote transport and the goose team's HTTP and WebSocket transport are one effort is not stated.
