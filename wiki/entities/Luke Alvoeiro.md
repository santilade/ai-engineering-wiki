---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]"]
related: ["[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Factory AI]]", "[[Factory Missions]]", "[[Multi-Agent Systems]]", "[[Agentic AI Foundation]]", "[[Tereza Tížková]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Nick Nisi]]", "[[goose]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people]
aliases: [Luke, lukealvoeiro]
---

Luke Alvoeiro leads the core agent harness at [[Factory AI|Factory]]. About two and a half years before his May 2026 talk he started the project at Block that became goose, an open-source coding agent later donated to the [[Agentic AI Foundation]] ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). GitHub: lukealvoeiro.

## Details

### Positions

- The bottleneck in software engineering is human attention, not model intelligence ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Multi-agent work reduces to five strategies: delegation, creator-verifier, direct communication, negotiation, broadcast; [[Factory Missions|Missions]] composes all but direct communication ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). See [[Multi-Agent Systems]].
- Define "done" before code (a validation contract), validate behavior with agents that did not write the code, and force workers to write structured handoffs ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Serial execution with parallelism only for read-only work beats parallel writers for software tasks ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Put the right model in each role ("Droid whispering"); keep orchestration logic in prompts and skills so the system improves with each model release ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). See [[Model Routing]] and [[Bitter Lesson]].

## Relationships

- Works at [[Factory AI]]; presented [[Factory Missions]] at AI Engineer Europe (posted 2026-05-06). [[Tereza Tížková]] presented Missions again at the World's Fair (Sep 2026) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Formerly at Block, where he started goose ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Contrast: [[Nick Nisi]] at the same conference series argues "enforce with code, not prompts" and moved his harness from a skill to a state machine ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
