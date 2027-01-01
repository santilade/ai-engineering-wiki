---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]"]
related: ["[[Agent Client Protocol]]", "[[Zed]]", "[[Agent Tool Protocols]]", "[[Model Context Protocol]]", "[[Loop Engineering]]", "[[OpenCode]]", "[[Cursor]]", "[[OpenClaw]]", "[[Obsidian]]", "[[Anthropic]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]"]
supersedes: []
superseded_by: []
tags: [tools, agent-standards, agent-harness]
aliases: [Building an ACP-Compatible Agent, Bennet Fenner Talk]
---

An 18-minute live-coding talk at AI Engineer Europe (posted 8 July 2026) by Bennet Fenner of [[Zed]]. He takes a minimal TypeScript coding agent (an Anthropic tool-calling loop with two tools, read file and edit file) and makes it speak the [[Agent Client Protocol]] (ACP) with the TypeScript SDK: implement `initialize`, `newSession`, `prompt` and `cancel`, then stream `session/update` notifications for text chunks, tool calls and tool-call updates, proxy file reads and writes through the client, send diffs, and finally have the agent add a terminal tool to itself over ACP's client terminal capability ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).

Video: https://www.youtube.com/watch?v=HsxQICTLF84

## Key Points

### Why ACP

- Zed asked how users could bring their agent of choice (Claude Code, Codex, Gemini CLI and the other terminal agents that rose in 2025) to one unified editor interface. The answer was ACP, "similar to like MCP or LSP", a JSON-RPC protocol through which agents and clients talk; it is open source (00:14–01:14) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).
- Adoption (slides): "30+ Agents", either through an adapter that translates the agent's native interface into ACP (Claude Agent, Codex CLI, pi ACP adapters) or built in (OpenCode, Cursor); "40+ Clients", including [[OpenClaw]] (which is both client and agent), JetBrains and [[Obsidian]] (01:14–02:02) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).

![[raw/assets/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed/00-01-14.jpg]]

### The base agent

- Minimal coding agent: a `read_file` tool and an `edit_file` tool that takes a path, `old_text` and `new_text` (02:10–02:50) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).
- "Model APIs are stateless": the loop sends the conversation so far, gets a message back, stops on end turn, or runs the requested tool locally, appends the result and calls the API again (03:04–03:58) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]). See [[Loop Engineering|agent loop]].

### Four methods make it an ACP agent

- Implement the SDK's `Agent` interface (04:22–06:34) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]):
  - `initialize`: return the supported protocol version; client and agent can each advertise capabilities. `authenticate` is a no-op here because the API key comes from an environment variable.
  - `newSession`: every new thread in the client creates a session. The agent generates an ID, instantiates a coding agent for the client's working directory, stores it in a map and returns the ID.
  - `prompt`: receives an array of content blocks (text, images and so on) plus the session ID, looks up the agent and runs the tool-calling loop.
  - `cancel`: stops a running turn.
- Hooking it into Zed needs no special code: a setting that names the command (`node` plus the path to `agent.js`) (06:34–07:01) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).
- Zed has an ACP debug view showing each message: `session/new`, the session ID, `session/prompt` and the stop reason (07:38–08:11) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).

![[raw/assets/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed/00-04-32.jpg]]

### Session updates: streaming text and tool calls

- Nothing shows in the client until the agent sends session updates: notifications, not request and response, that can arrive at any time. On each text event from the Anthropic SDK stream, the agent sends an `agent_message_chunk` update for the session (08:24–09:56) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).
- Tool calls take two kinds of update: first a `tool_call` (title, kind, which Zed uses for icons, status `in_progress`, and locations that tie it to files), then, when it finishes, a `tool_call_update` carrying the final status and content (10:46–12:26) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).

![[raw/assets/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed/00-11-58.jpg]]

### The client owns the file system and the terminal

- ACP can proxy the file system: if the client advertises the capability, the agent calls `readTextFile` and `writeTextFile` over ACP instead of `fs.readFile`. For an editor this matters because unsaved changes live in the buffer, not on disk, and the agent should still see them (12:26–13:04) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]). Inference: "unsafe changes" in the captions read as "unsaved changes".
- Diffs are a content type: the agent sends path, old text and new text, and the client does the diffing (13:58–14:32, Q&A 17:12) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).
- Bootstrapping: once the agent can read and edit files, he prompts it to add a terminal tool to itself using ACP's client terminal capability (the client creates and manages terminals for the agent); it builds, and `sleep 5; ls` runs in a Zed terminal (15:02–16:36) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).
- The demo showed duplicated tool-call output, a bug left undebugged on stage (13:34) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]).

![[raw/assets/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed/00-13-58.jpg]]

### Transport

- ACP works over stdio; people from JetBrains are working on a remote transport, expected "soon" (Q&A 17:51) ([[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]). Demo code: github.com/bennetbo/acp-demo ("please don't use it in production. It's all agent generated"); spec at agentclientprotocol.com (16:46–17:12).

## Entities

- [[Zed]] (speaker's company), [[Anthropic]] (model and SDK used), [[OpenCode]], [[Cursor]], [[OpenClaw]], [[Obsidian]] (ACP adopters named on slides or in speech). JetBrains, Gemini CLI (plain mentions). No Bennet Fenner page (one talk).

## Concepts

- [[Agent Client Protocol]], [[Agent Tool Protocols]], [[Model Context Protocol]] (the comparison), [[Loop Engineering|agent loop]].

## Notable Quotes

- "All agents basically work [like this]: the model APIs are stateless." (03:04)
- "If I have [unsaved] changes in my buffer, they're not actually on the file system, but the agent should still see them." (12:34)

## Transcript Corrections

- 00:14 "Bennett" → "Bennet" (title)
- 01:14 "open code and co-" → "OpenCode" (slide, VOCABULARY.md)
- 01:36 "open claw" → "OpenClaw" (VOCABULARY.md)
- 11:25, 17:34 "Z" → "Zed" (context)
- 12:34 "MC uh ACP" → "ACP" (speaker self-correction)
- 12:34 "unsafe changes" → "unsaved changes" (inference: context)
- 13:58 "agent.typescript" → "agent.ts" (frame)

## Open Questions

- Remote transport: this talk (recorded around April 2026) says JetBrains is working on one; [[2026-09-09 ACP the Universal Remote Control for AI Agents]] says the goose team specified HTTP with a WebSocket upgrade. Whether these are the same effort is not stated.
- The adoption counts (30+ agents, 40+ clients) are from Zed's own slides.
