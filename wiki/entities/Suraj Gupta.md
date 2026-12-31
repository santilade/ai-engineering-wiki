---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]"]
related: ["[[Warp]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[Ben Holmes]]", "[[Self-Improvement Loop]]", "[[Memory Engineering]]", "[[Model Routing]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Daksh Gupta]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people]
aliases: [Siraj Gupta]
---

Suraj Gupta leads harness development at [[Warp]] (slide: "AI Engineering Lead @ Warp, Previously @ Snowflake"). At the AI Engineer World's Fair (1 July 2026) he showed three ways a software factory improves itself: skills edited by an outer-loop agent, persistent memory, and model routing ([[2026-09-27 Building Self-Improving Agent Software Factories]]). Not the same person as [[Daksh Gupta]] of Greptile.

## Details

- Outer-loop skill improvement: an agent reads human feedback on Warp's triage agent (reactions, corrections, maintainer relabels) and proposes skill edits as pull requests a human reviews ([[2026-09-27 Building Self-Improving Agent Software Factories]]). See [[Self-Improvement Loop]].
- Persistent memory in Oz, Warp's cloud agent platform: "a fact store scoped to an agent", filled by an outer-loop agent, versioned, editable and traceable to its source run, and working across Warp's harness, Claude Code and Codex ([[2026-09-27 Building Self-Improving Agent Software Factories]]). See [[Memory Engineering]].
- Model routing: Warp's auto models, custom rule-based routers in YAML, and an internal eval sidecar that runs best-of-k across models; it found GLM does UI tasks well enough that Opus is not needed. He calls writing routing rules "more of an art than a science" ([[2026-09-27 Building Self-Improving Agent Software Factories]]). See [[Model Routing]].
- Expects maintaining factories to become a large part of software engineers' jobs, as they move "from building products to building factories" ([[2026-09-27 Building Self-Improving Agent Software Factories]]).

## Relationships

- Colleague of [[Zach Lloyd]] (who co-authored the demo repo's commit) and [[Ben Holmes]] at Warp ([[2026-09-27 Building Self-Improving Agent Software Factories]]; [[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- See also: [[2026-09-27 Software Engineering Is Becoming Factory Engineering]].
