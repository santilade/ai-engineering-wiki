---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]"]
related: ["[[2026-07-09 The Golden Age of AI Engineering]]", "[[OpenAI]]", "[[Codex]]", "[[Responses API]]", "[[Alexander Embiricos]]", "[[Harness Engineering]]", "[[Agent Instruction Files]]", "[[OpenCode]]", "[[Agent Verification]]", "[[Dominik Kundel]]", "[[Jason Liu]]", "[[2026-10-09 Building on the Codex Harness]]", "[[Codex App Server]]", "[[Model Routing]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, openai]
aliases: [romainhuet]
---

Romain Huet is Head of Developer Experience at [[OpenAI]], known for live Dev Day demos. In this wiki he is the source for [[Codex]] as an open, layered stack that OpenAI builds on itself: models, [[Responses API]], open-source harness, app server, app and plugins ([[2026-07-09 The Golden Age of AI Engineering]]).

## Details

- Handles: twitter.com/romainhuet, linkedin.com/in/romainhuet ([[2026-07-09 The Golden Age of AI Engineering]]).
- Dev Day 2024: built a drone-control interface live with o1-preview, which could not run or verify its code, so the demo might fail; Dev Day 2025: controlled a camera and lighting system live because models could test their own work. Embiricos calls him "the demo god" ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Agent Verification]].
- His layered-stack argument (July 2026): when Codex needs something (compaction for long tasks) it goes into the API first; the harness is open source, model-agnostic by configuration and used in post-training; AGENTS.md was chosen so other agents can share it; the open-source app server is "the path that we use for our own products"; browser use and computer use are plugins on public extension points. "At every layer, we actually use the thing that we give to you" ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Harness Engineering]].
- Speed: GPT-5.6 Sol on Cerebras at 750 tokens a second, "a pretty substantial PR written in like 10 seconds", fast enough for an agent to try five or six approaches in parallel and pick the best ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Model Routing]].

## Relationships

- Works at [[OpenAI]] in Developer Experience, like [[Jason Liu]]; [[Dominik Kundel]] explains the same harness and app server from the inside ([[2026-08-10 How Codex Works]]). Co-speaker of [[Alexander Embiricos]] ([[2026-07-09 The Golden Age of AI Engineering]]).
- Cites the [[OpenCode]] team reading the Codex reference implementation ([[2026-07-09 The Golden Age of AI Engineering]]).
