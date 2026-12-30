---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]"]
related: ["[[2026-08-10 How Codex Works]]", "[[OpenAI]]", "[[Codex]]", "[[Responses API]]", "[[Harness Engineering]]", "[[Agent Permissions]]", "[[Claude Code]]", "[[Jason Liu]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Romain Huet]]", "[[2026-10-06 Cooking with Codex]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, agent-harness, openai]
aliases: [dkundel]
---

Dominik Kundel works on [[Codex]] at [[OpenAI]] (developer experience, per the description of his second talk, [[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). His July 2026 talk "How Codex Works" walks through the open-source Codex harness from the inside: the app server and [[Responses API]] protocols, context construction, actions, sandbox and auto-review, WebSocket mode, `/goal` and compaction ([[2026-08-10 How Codex Works]]).

## Details

- Talk at AI Engineer World's Fair, Track 8 "Agentic Engineering", 2 July 2026 (posted 10 August 2026). He demos in "Nano Codex", a TypeScript port of the Rust harness he built for the talk ([[2026-08-10 How Codex Works]]).
- Built a plugin that puts Codex into [[Claude Code]] using the Codex app server, and the day before the talk showed Codex running inside Doom over the same protocol ([[2026-08-10 How Codex Works]]).
- His takeaways: the Codex harness and app server are open source (Apache 2, Rust), usable as a blueprint or a base; most of Codex's stand-out features are Responses API features any harness can use ([[2026-08-10 How Codex Works]]). See [[Harness Engineering]].
- On X and GitHub as dkundel ([[2026-08-10 How Codex Works]]).

## Relationships

- A second talk, "Building on the Codex Harness" (posted 9 October 2026), is captured at [[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]] but not yet ingested. Its description names him as working in OpenAI's Codex developer experience team and covers the app server in depth (JSON-RPC, more than 120 client messages, developer instructions, deferred dynamic tools, the Doom demo). Inference: it is probably the app-server talk he mentions giving the day before "How Codex Works".
- Inference: the "Dom" named in [[Charlie Guo]] and [[Gabriel Chua]]'s June 2026 workshop (asked to review PRs, giving sessions on building on and behind the Codex harness) is Kundel; their app-server slide is the same diagram as his ([[2026-10-06 Cooking with Codex]]).
