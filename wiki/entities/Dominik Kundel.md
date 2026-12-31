---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]"]
related: ["[[2026-08-10 How Codex Works]]", "[[OpenAI]]", "[[Codex]]", "[[Responses API]]", "[[Harness Engineering]]", "[[Agent Permissions]]", "[[Claude Code]]", "[[Jason Liu]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Romain Huet]]", "[[2026-10-06 Cooking with Codex]]", "[[2026-10-09 Building on the Codex Harness]]", "[[Codex App Server]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Agent Sandboxing]]", "[[Agent Skills]]", "[[Code Mode]]", "[[Context Compaction]]", "[[Context Engineering]]", "[[Definition of Done]]", "[[Long-Running Agents]]", "[[Loop Engineering]]", "[[Multi-Agent Systems]]", "[[Prompt Caching]]", "[[Tool Engineering]]", "[[Tool Search]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, agent-harness, openai]
aliases: [dkundel]
---

Dominik Kundel works on [[Codex]] at [[OpenAI]] (developer experience, per the description of his second talk, [[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). His 1 July 2026 talk "Building on the Codex Harness" explains the [[Codex App Server]] as the way to build your own client on the Codex harness ([[2026-10-09 Building on the Codex Harness]]). His 2 July 2026 talk "How Codex Works" walks through the open-source Codex harness from the inside: the app server and [[Responses API]] protocols, context construction, actions, sandbox and auto-review, WebSocket mode, `/goal` and compaction ([[2026-08-10 How Codex Works]]).

## Details

- Talk at AI Engineer World's Fair, Track 8 "Agentic Engineering", 2 July 2026 (posted 10 August 2026). He demos in "Nano Codex", a TypeScript port of the Rust harness he built for the talk ([[2026-08-10 How Codex Works]]).
- Built a plugin that puts Codex into [[Claude Code]] using the Codex app server, and the day before the talk showed Codex running inside Doom over the same protocol ([[2026-08-10 How Codex Works]]).
- His takeaways: the Codex harness and app server are open source (Apache 2, Rust), usable as a blueprint or a base; most of Codex's stand-out features are Responses API features any harness can use ([[2026-08-10 How Codex Works]]). See [[Harness Engineering]].
- On X and GitHub as dkundel ([[2026-08-10 How Codex Works]]).

- His three tips for app-server clients: ship your own version of the harness rather than rely on the user's CLI; expose your own functions as deferred dynamic tools; append developer instructions instead of replacing the base instructions, which are tuned to keep the prompt in distribution ([[2026-10-09 Building on the Codex Harness]]). See [[Harness Engineering]].
- Built an inspector ("Codex Wire") that shows the live JSON-RPC traffic between the Codex app and its app server, and a Visual Basic Windows client written by Codex "largely in one shot" ([[2026-10-09 Building on the Codex Harness]]).

## Relationships

- Second talk, "Building on the Codex Harness" (Expo Stage, 1 July 2026; posted 9 October 2026), now ingested: the app server as a JSON-RPC protocol with 120+ client messages, sign in with ChatGPT, developer instructions on top of the system prompt, deferred dynamic tools, per-thread model and sandbox config, shipping the binary, the Python SDK, `codex exec` versus the app server, and Codex running inside Doom ([[2026-10-09 Building on the Codex Harness]]). Its slide banner dates it the day before "How Codex Works", confirming the earlier inference that it is the Doom talk he mentions there.
- Inference: the "Dom" named in [[Charlie Guo]] and [[Gabriel Chua]]'s June 2026 workshop (asked to review PRs, giving sessions on building on and behind the Codex harness) is Kundel; their app-server slide is the same diagram as his ([[2026-10-06 Cooking with Codex]]).
- See also: [[2026-10-19 Is the Agent Harness Dead]], [[Agent Sandboxing]], [[Agent Skills]], [[Code Mode]], [[Context Compaction]], [[Context Engineering]], [[Definition of Done]], [[Long-Running Agents]], [[Loop Engineering]], [[Multi-Agent Systems]], [[Prompt Caching]], [[Tool Engineering]], [[Tool Search]].
