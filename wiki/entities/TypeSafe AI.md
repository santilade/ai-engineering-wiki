---
type: entity
created: 2026-11-28
updated: 2026-11-29
confidence: medium
status: current
sources: ["[[raw/software-factories/jev/transcript.txt]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.58.12.png]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Diego Almeida]]", "[[Assistance vs Automation]]", "[[Semantic Dependent Typing]]", "[[Claude Code]]", "[[Factory Benchmarks]]", "[[Deterministic Agent Guardrails]]", "[[Warp]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[Context Engineering]]", "[[Software Factory]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[Factory Project]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Qwen]]"]
supersedes: []
superseded_by: []
tags: [software-factories, company, llm]
aliases: [TypeSafe, Jev, JEP]
---
AI company whose model and interface, "Jev", is pitched as reliable, machine-native intelligence for automation rather than human-in-the-loop assistance ([[2026-11-28 TypeSafe AI Jev Talk#Speaker and Organization]], [[2026-11-28 TypeSafe AI Jev Talk#RLHF as the Cause]]).

## Details

### Company

- The talk slides carry the "TypeSafe AI" logo; speaker [[Diego Almeida]] presents for it ([[2026-11-28 TypeSafe AI Jev Talk#Speaker and Organization]]).
- Has raised money; wants to fund "software research" but lacks operations help ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]).
- Thesis: optimize models for automation (reliability), not assistance; "100% of LMs today are optimized for assistance" ([[2026-11-28 TypeSafe AI Jev Talk#RLHF as the Cause]]). See [[Assistance vs Automation]].

### Jev

- Had an unplanned "ChatGPT moment for developers" ([[2026-11-28 TypeSafe AI Jev Talk#Speaker and Organization]]).
- Made its leap by optimizing for a different task than RLHF-style assistance ([[2026-11-28 TypeSafe AI Jev Talk#The Bitterest Lesson]]).
- People love it for narrow, extreme reliability, not speed, cost or interface; that reliability does not show up on benchmarks ([[2026-11-28 TypeSafe AI Jev Talk#Reliable Intelligence]]).
- Proposed use: a Jev-like model inside a lint checker for [[Semantic Dependent Typing|semantic type safety]] ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]).

### Relevance to software factories

- The talk puts coding agents such as [[Claude Code]] on the assistance side, "too good to be true" ([[2026-11-28 TypeSafe AI Jev Talk#The Jagged AI Problem]]).
- It also distrusts benchmarks, like [[Warp]]'s talk, but for a different reason: reliability does not show up on them ([[2026-11-28 TypeSafe AI Jev Talk#Reliable Intelligence]], [[2026-11-28 Warp Cloud Software Factories Talk#Factory as Infrastructure]]). See [[Factory Benchmarks]].
- The talk says AI should make the decision, then hand back to code, "the language of automation" ([[2026-11-28 TypeSafe AI Jev Talk#The Jagged AI Problem]]). Inference: this matches the vault owner's POC choice (kitchen 2026-10-16, deck 2026-11-25) that code does the deterministic steps and the model only reasons ([[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]], [[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]); no source links the two. See [[Deterministic Agent Guardrails]].
- The factory POC plans decision models to move small typed decisions from GPU to CPU nodes: a `decide` function compared three ways (the current agent or judge, a [[Qwen]] 3.6 baseline through the model proxy, a CPU encoder) against person labels, built only after real runs give benchmark data (as of 2026-11-22) ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]; [[2026-11-22 Factory Project Docs Snapshot#Out of scope for the first version]]).

## Relationships

- Speaker: [[Diego Almeida]].

## Open Questions

- "TypeSafe AI" comes only from the slide logo; "Jev" (once "JEP") comes only from an auto-generated transcript ([[2026-11-28 TypeSafe AI Jev Talk#Open Questions]]).
- The talk gives no technical detail on Jev (model size, training task, API) ([[2026-11-28 TypeSafe AI Jev Talk#Open Questions]]).
