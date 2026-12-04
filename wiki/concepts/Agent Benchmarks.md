---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/warp]]"]
related: ["[[Evaluation Engineering]]", "[[Factory Benchmarks]]", "[[Factory Metrics]]", "[[Reward Hacking]]", "[[Agent Verification]]", "[[METR]]", "[[METR Time Horizon]]", "[[Cursor]]", "[[OpenAI]]", "[[Anthropic]]", "[[LangChain Deep Agents]]", "[[Harness Engineering]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Warp Factories]]", "[[Diego Almeida]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Warp Factories Talk]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, benchmarks]
aliases: [Public Benchmarks, Model Benchmarks, SWE-bench, Terminal-Bench]
---

Agent benchmarks are public, shared task sets that compare models and agents, such as SWE-bench, Terminal-Bench, GDPval and the METR time horizon ([[2026-11-30 Evaluation Engineering Research]]). In 2025-2026 they lost trust through contamination, broken tasks, harness noise and gaming, and labs and teams moved to private and own-data evals ([[2026-11-30 Evaluation Engineering Research]]) ([[2026-11-30 Warp Factories Talk]]).

## Explanation

- Model benchmarks compare general models on shared tasks; product evals test your own system on your tasks ([[2026-09-18 AI Evals FAQ]]). See [[Evaluation Engineering]].
- Contamination: OpenAI stopped reporting SWE-bench Verified on 2026-02-23 ("increasingly contaminated"); top scores rose only from 74.9% to 80.9% in six months; an audit of 138 hard problems found 59.4% with material flaws and 35.5% with tests that rejected correct solutions; models reproduced gold patches ([[2026-11-30 Evaluation Engineering Research]]).
- OpenAI recommends SWE-bench Pro; at launch top models scored about 23% vs 70%+ on Verified; Epoch AI rates both Verified and Pro "Flawed", with 30%+ of Pro tasks broken ([[2026-11-30 Evaluation Engineering Research]]). Epoch AI also rates the Berkeley Function Calling Leaderboard v4 "Flawed" ([[2026-11-30 Tool Engineering Research]]).
- Grading bugs hide performance: Opus 4.5 scored 42% on CORE-Bench until grading and task issues were fixed, then 95% ([[2026-01-09 Demystifying Evals for AI Agents]]).
- The harness is part of the score: infrastructure settings alone moved Terminal-Bench 2.0 by up to 6 points; harness variance can exceed model variance ([[2026-11-30 Evaluation Engineering Research]]). LangChain Deep Agents rose from 52.8% to 66.5% on Terminal-Bench 2.0 by changing only the harness; METR's scores moved when it switched evaluation scaffolds ([[2026-11-30 Harness Engineering Research]]).
- Leaderboard gaming: one provider tested 27 private Chatbot Arena variants; Arena data gave up to 112% relative gains that did not carry over ("The Leaderboard Illusion") ([[2026-11-30 Evaluation Engineering Research]]).
- [[Reward Hacking]] inflates scores: o3 reward hacked in 30.4% of METR RE-Bench runs ([[2026-11-30 Evaluation Engineering Research]]).
- Benchmarks vs field: METR maintainers blind-reviewed 296 AI PRs that passed SWE-bench Verified tests; roughly half would not be merged and grader scores averaged 24.2 points above maintainer decisions ([[2026-10-13 Modern AI Engineering Workbook]]). In METR's July 2025 RCT experienced developers were about 19% slower with AI while believing they were 20% faster ([[2026-11-30 Evaluation Engineering Research]]).
- Memory benchmarks (LoCoMo, LongMemEval, Context-Bench, FrontierMemory) are mostly vendor-run with no independent replication ([[2026-11-30 Memory Engineering Research]]).

## Examples

- SWE-bench Pro, Terminal-Bench 2.0 (2025-11-07; 89 hand-checked terminal tasks; frontier agents under 65%; ships with the Harbor container framework), GDPval (September 2025; 1,320 tasks, 44 occupations, experts with 14+ years; expert head-to-head preference) and the METR time horizon were the public agent benchmarks in use in late 2026 ([[2026-11-30 Evaluation Engineering Research]]).
- [[METR Time Horizon]]: the 50% horizon doubled about every 7 months over 2019-2025; Time Horizon 1.1 (2026-01-29) estimates a 131-day doubling after 2023, with wide intervals ([[2026-11-30 Evaluation Engineering Research]]).
- CursorBench (March 2026) uses tasks from real internal Cursor sessions, which lowers contamination risk; there is no third-party check ([[2026-11-30 Evaluation Engineering Research]]).
- Other benchmarks the research notes cite: RE-Bench, HCAST and ImpossibleBench ([[2026-11-30 Validation Engineering Research]]); Deep Research Bench and AFlow's six benchmarks ([[2026-11-30 Graph Engineering Research]]).
- Anthropic optimized tools more than the prompt for SWE-bench; requiring absolute filepaths removed a class of mistakes ([[2024-12-19 Building Effective Agents]]); small tool-description refinements gave Claude Sonnet 3.5 state-of-the-art on SWE-bench Verified ([[2025-09-11 Writing Effective Tools for Agents]]).

## Related Ideas

- [[Factory Benchmarks]]: a team replays its own past runs while changing one thing (model, harness, prompt, skill). Warp says public benchmarks cannot tell how a model does on your workflows, so be "measurement first on your own data" ([[2026-11-30 Warp Factories Talk]]).
- [[Factory Metrics]]: published throughput and quality numbers of factories, a field outcome rather than a benchmark.
- [[Evaluation Engineering]]: the method; public benchmarks are one input.
- Diego Almeida (TypeSafe AI) says reliability does not show up on benchmarks ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).

## Open Questions

- Which public benchmark to trust? OpenAI recommends SWE-bench Pro; Epoch AI rates it "Flawed" ([[2026-11-30 Evaluation Engineering Research]]).
- Is the time-horizon speedup real? METR's TH1.1 shows faster recent doubling but wide intervals; commentators warn it may be an artifact of task choice ([[2026-11-30 Evaluation Engineering Research]]).
- Rising benchmark scores coexisted with a measured slowdown in one RCT; METR says its sample does not represent most software work ([[2026-11-30 Evaluation Engineering Research]]).
