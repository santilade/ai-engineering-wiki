---
type: entity
created: 2026-11-30
updated: 2026-12-29
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]"]
related: ["[[Software Factory]]", "[[Dark Factory]]", "[[Factory Metrics]]", "[[Sampled Review]]", "[[Simon Willison]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Helios vs Warp Factories]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[Stanislav Zmiev]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Agent Sandboxing]]"]
supersedes: []
superseded_by: []
tags: [software-factories]
aliases: [StrongDM Software Factory]
---

Company whose software factory charter (Justin McCarthy, 6 Feb 2026) gave "software factory" its software meaning: specs and scenarios drive agents, no human writes code and no human reviews code.

## Details

- factory.strongdm.ai, published 6 Feb 2026 by Justin McCarthy; two charter rules: no human writes code, no human reviews code ([[2026-10-13 Modern AI Engineering Workbook]]).
- Quality is measured as satisfaction over holdout scenarios, with a 90% gate (relayed by Pulumi); a figure of 94% across 10,000 trajectories is cited by Groktopus ([[2026-10-13 Modern AI Engineering Workbook]]).
- Cost: at least $1,000 per engineer per day, about $20,000 per month according to [[Simon Willison]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- Defenders say humans still decide what to build and what done means ([[2026-10-13 Modern AI Engineering Workbook]]).
- Horthy's essay found no definitive outcome data for StrongDM's factory; public reports were sparse from February to June 2026 ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]).
- Patrick Debois cites "StrongDM digital twins" as the example of stateful, replayable twins of outside APIs that keep each agent in its own world ([[2026-12-14 Multiplayer Software Factories]]). See [[Agent Sandboxing]].

## Relationships

- Origin of the term [[Software Factory]] for software; part of the [[Dark Factory]] lineage (Shapiro, StrongDM, Willison) where validation replaces review ([[2026-10-13 Modern AI Engineering Workbook]]).
- One of four self-merging setups in [[Sampled Review]], all greenfield-ish or single-team with heavy harness investment ([[2026-10-13 Modern AI Engineering Workbook]]).
- Numbers in [[Factory Metrics]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Stanislav Zmiev]]'s graph starts "software and dark factories" at StrongDM's factory and ends them at Claude Opus 5.5 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Open Questions

- The 94% figure comes from a third party (Groktopus), not StrongDM ([[2026-10-13 Modern AI Engineering Workbook]]).
