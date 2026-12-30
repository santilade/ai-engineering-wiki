---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]"]
related: ["[[METR]]", "[[Loop Engineering]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Agent Verification]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation-engineering, loop-engineering, benchmarks]
aliases: [Time Horizon, 50% Time Horizon]
---

The METR time horizon is the length of task, measured in human working time, that a model completes 50% of the time. It is the main public measure of how long agent loops can run usefully, and it has grown fast ([[2026-11-30 Loop Engineering Research]]) ([[2026-11-30 Evaluation Engineering Research]]).

## Explanation

- The 50% horizon doubled about every 7 months over 2019-2025 ([[2026-11-30 Evaluation Engineering Research]]).
- Time Horizon 1.1 ([[METR]], 2026-01-29): doubling time 196.5 days across all models, 130.8 days for models since 2023, 88.6 days for models since 2024. Claude Opus 4.5 scored 320 minutes and GPT-5 214 minutes ([[2026-11-30 Loop Engineering Research]]).
- The task suite grew from 170 to 228 tasks; only 5 of 31 long (8h+) tasks have measured human baselines; METR says the trend "is somewhat sensitive to task composition" ([[2026-11-30 Loop Engineering Research]]).
- Moving the scaffold from Vivaria to Inspect changed GPT-4o and o3 scores, so the harness affects the measure ([[2026-11-30 Harness Engineering Research]]).

## Examples

- In METR's blind maintainer review of SWE-bench-passing PRs, Sonnet 4.5's time horizon fell from about 50 minutes (by the test grader) to about 8 minutes (by maintainer review) ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Tereza Tížková]] ([[Factory AI|Factory]], Sep 2026) calls the METR chart "the scary chart": task length doubles about every 7 months "but only at 50% reliability", so long runs are not yet reliable in production and need verifiable loops ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

## Related Ideas

- [[Loop Engineering]] and [[Long-Running Agents]]: longer horizons are why outer loops, compaction and loop detection became urgent in 2025-2026 ([[2026-11-30 Loop Engineering Research]]).
- [[Agent Benchmarks]] and [[Evaluation Engineering]]: METR time horizon is one of the public agent measures in use in late 2026 ([[2026-11-30 Evaluation Engineering Research]]).
- [[Harness Engineering]]: scaffold choice changes scores ([[2026-11-30 Harness Engineering Research]]).

## Open Questions

- Is the faster recent trend real? METR reports wide intervals and sensitivity to task choice; LessWrong commentators say the speed-up may be an artifact of task selection ([[2026-11-30 Loop Engineering Research]]) ([[2026-11-30 Evaluation Engineering Research]]).
- What counts as "complete"? The horizon measured by test-based graders was about six times longer than by maintainer review in one study ([[2026-10-13 Modern AI Engineering Workbook]]).
