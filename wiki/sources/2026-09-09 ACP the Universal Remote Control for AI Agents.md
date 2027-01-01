---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]"]
related: ["[[Agent Client Protocol]]", "[[goose]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Agentic AI Foundation]]", "[[Codex App Server]]", "[[MCP Tasks]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-07-08 Building an ACP-Compatible Agent Live]]", "[[Zed]]"]
supersedes: []
superseded_by: []
tags: [tools, agent-standards, agent-harness]
aliases: [ACP the Universal Remote Control, Alex Hancock Talk, Universal Remote Control for AI Agents]
---

An 11-minute talk in the Context Engineering track of AI Engineer World's Fair (1 July 2026, posted 9 September 2026) by Alex Hancock, a software engineer at Block who works on the open-source harness [[goose]] and maintains MCP's Rust SDK. MCP standardizes how an agent reaches out to tools; nothing standard yet lets client software tell a harness what to do and get updates back, so most harnesses have bespoke interfaces, some drivable by exactly one app, "like if you had to use one browser ... to connect to every website". His candidate is the [[Agent Client Protocol]] (ACP) from Zed and JetBrains: JSON-RPC sessions, user messages, streamed text and tool-call notifications, permission requests, and underscore-prefixed custom methods. He demos Zed and a Poolside terminal client driving the same goose agent, then an HTTP and WebSocket transport his team specified, which makes client, harness, tools and model independently placeable ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).

Video: https://www.youtube.com/watch?v=YkNulwcc5jk

All captured frames were dropped: the slide frames showed the presenter's local file path, with his username, in the browser bar, and the rest were blank or stage shots. Slide content is kept as text below.

## Key Points

### Goose, MCP and ACP

- Opening aside, answering the previous speaker's claim that MCP clients skip tasks because their builders are smart ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]): "I'm an MCP client maintainer. I can tell you it's just because I'm lazy" (00:16) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).
- Block is the parent of Cash App, Square and Tidal; goose started as an internal Block project, was open-sourced and donated to the Linux Foundation, where the IP now sits while many Block engineers still work on it (00:34–01:22) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]). See [[Agentic AI Foundation]].

### Every harness has a bespoke interface

- Slide "harness interfaces": bespoke, often one client to one harness; on the web that would be "one browser per website"; "we can do better" (01:23–02:20) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).
- "Standards create ecosystems and markets": MCP is the standard for the agent doing things, and "the most powerful thing about MCP is not anything about MCP itself, but it's that everyone uses MCP", which is why tens of thousands of servers exist. Missing: a standard for "tell agent what to do" (02:21–03:16) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).

### ACP: where it came from and how it works

- From the editor companies: Zed and JetBrains wanted one high-quality client implementation in an editor (Zed, IntelliJ) that can control any harness, sending tasks, getting results and seeing which files are edited. The goose team sees broader use, since the protocol is relatively neutral with few editor-specific features (03:16–04:28) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).
- Design (slide): a connection between client and harness with declared capabilities; create sessions; send user messages (text, image, audio); the agent responds with text, images, audio and updates, including tool-call notifications with the tool and metadata, and permission requests the client can show as "Should I do this tool call? Yes or no?"; JSON-RPC messages; extensible (04:28–05:31) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).
- Extensibility by convention: custom methods start with an underscore. If Codex, goose and client teams each add custom methods, the common ones can be spotted and moved onto a standards track, "shaped by usage and shaped by the community" (05:31–06:06) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).

### Demo: two clients, one agent

- Over stdio, Zed asks goose "Tell me about this project" and shows streamed text and tool-call information; then a terminal client from Poolside gets the same experience from the same agent: "one implementation on the harness side, and you can now use any client" (06:06–07:16) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).

### Remote transport and four movable pieces

- ACP had no remote transport, so the goose team specified one: HTTP with a WebSocket upgrade, same messages and semantics, "just landing now" (07:16–07:50) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).
- The agentic stack has four components: the client (a user app or headless app), the harness (the tool-calling loop), the tools (often MCP) and the model. With remote ACP, remote MCP and remote model endpoints such as responses APIs, "you have the flexibility to move all of these four components around": all local, the harness away from the client, only the model remote, only the tools remote (07:50–08:46) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).
- Demo: a web client he live-coded the night before sends goose "Write a poem" over the network; it could be a container or the cloud, and "the messages are the same and the library you use is the same", so switching between local and remote is easy (08:46–09:21) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).

### Why a client ecosystem raises quality

- Clients and agent servers already range over editors, desktop, mobile and terminal apps. With interoperability come personal clients, domain or company clients and white-label clients that work with every harness; a market lets "users vote with their feet", so clients compete on user experience (09:21–10:39) ([[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]).

## Entities

- [[goose]] (Block's open-source harness), Block (speaker's company; no page), [[Zed]]. JetBrains, Poolside (plain mentions), [[Agentic AI Foundation]] (as the Linux Foundation home of goose), [[Model Context Protocol]].

## Concepts

- [[Agent Client Protocol]], [[Agent Tool Protocols]], [[Codex App Server]] (the bespoke alternative).

## Notable Quotes

- "The most powerful thing about MCP is not anything about MCP itself, but it's that everyone uses MCP." (02:21)
- "One implementation on the harness side, and you can now use any client." (06:43)

## Transcript Corrections

- 00:34 "Title" → "Tidal" (inference: Block's music-streaming company; context)
- 00:34 "Goose" → "goose" (the project's own styling in the wiki; description)
- 05:02 "JSON RPC" → "JSON-RPC" (slide)
- 06:43 "Poolside AI" → "Poolside" (VOCABULARY.md)

## Open Questions

- Which clients and harnesses support ACP, and whether the remote transport is in the ACP specification, is not listed; the talk says the transport was "just landing" in July 2026.
- How ACP relates to harness-specific servers such as the [[Codex App Server]], which Dominik Kundel says gives "more control over the individual parts of the harness" than the "more generic" ACP ([[2026-10-09 Building on the Codex Harness]]).
