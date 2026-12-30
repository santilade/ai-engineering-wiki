---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-16-02.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]"]
related: ["[[METR]]", "[[Loop Engineering]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Agent Verification]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]"]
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

- [[Anthropic]]'s slide (May 2026), citing "METR-Horizon-v1.1, minimal scaffold, 50% success (corrected Mar 3 '26)": Sonnet 3.7 about 1h (60 min), Opus 4/Sonnet 4 about 1h 40m (100 min), Sonnet 4.5 about 1h 53m (113 min), Opus 4.5/Haiku 4.5 about 4h 53m (293 min), Opus 4.6/Sonnet 4.6 about 12h (719 min). The speakers stress it is "a very minimal scaffold" and that their harnesses run much longer ([[2026-05-18 Build Agents That Run for Hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-16-02.jpg]]

- [[Lance Martin]] ([[Anthropic]], June 2026) ties product shapes to the measure: Opus 3 (2024) did "maybe 10 to 20 minutes" of autonomous work "measured by [METR]", enough for autocomplete and chat; about an hour suited synchronous coding agents; frontier models from Anthropic ("Mythos class") and OpenAI are now in "that 12 plus hour regime", enough for asynchronous agents ([[2026-07-22 Claude for Long-Horizon Tasks]]). He adds that reaching that regime in a product takes memory, security and agent architecture, not only the model.

## Related Ideas

- [[Loop Engineering]] and [[Long-Running Agents]]: longer horizons are why outer loops, compaction and loop detection became urgent in 2025-2026 ([[2026-11-30 Loop Engineering Research]]).
- [[Agent Benchmarks]] and [[Evaluation Engineering]]: METR time horizon is one of the public agent measures in use in late 2026 ([[2026-11-30 Evaluation Engineering Research]]).
- [[Harness Engineering]]: scaffold choice changes scores ([[2026-11-30 Harness Engineering Research]]).

## Open Questions

- Is the faster recent trend real? METR reports wide intervals and sensitivity to task choice; LessWrong commentators say the speed-up may be an artifact of task selection ([[2026-11-30 Loop Engineering Research]]) ([[2026-11-30 Evaluation Engineering Research]]).
- Opus 4.5's figure: 320 minutes in the research notes for TH1.1 (2026-01-29) ([[2026-11-30 Loop Engineering Research]]) vs 293 minutes on Anthropic's slide, marked "corrected Mar 3 '26" ([[2026-05-18 Build Agents That Run for Hours]]). Inference: the slide may reflect a later METR correction; neither source explains the difference.
- What counts as "complete"? The horizon measured by test-based graders was about six times longer than by maintainer review in one study ([[2026-10-13 Modern AI Engineering Workbook]]).
