---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-26-deepswe-a-contamination-resistant-coding-benchmark-james-shi]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]"]
related: ["[[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]", "[[Agent Benchmarks]]", "[[Reward Hacking]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[Fable]]", "[[Cognition]]", "[[Agent Verification]]", "[[Eval Datasets]]", "[[Harness Engineering]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, coding-agents, contamination]
aliases: [DeepSWE 1.1, Datacurve DeepSWE]
---

DeepSWE is Datacurve's long-horizon coding benchmark: 113 software tasks written from scratch by maintainers of about 91 open-source repositories in 5 languages, with short prompts and behavioural verifiers, built to resist the contamination, brittle verifiers and git-history leakage of SWE-bench Pro ([[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]).

## Details

- Design: tasks authored, not mined (median one per repository); prompts about 2,158 characters against 4,614 on SWE-bench Pro; solutions about 668 lines against 120; program verifiers that accept any correct implementation; all scored with mini-swe-agent as a common harness ([[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]).
- v1.1 (by July 2026): verifier runtime separate from the agent runtime, machine-readable test reports, git refs beyond the base commit deleted ([[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]). An earlier source describes it as using shallow clones and end-to-end behavioural verifiers ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Leaderboard of 1 July 2026 (pass@1, Datacurve-reported): Fable 5 70%, GPT-5.5 67%, Opus 4.8 59%, Sonnet 5 54%, GPT-5.4 52%, GLM-5.2 44%, Gemini 3.5 Flash 37%, Kimi K2.7 Code 31%, Sonnet 4.6 30%, Gemini 3.1 Pro 12%; it replaced SWE-bench Pro in the Artificial Analysis coding agent index ([[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]).
- Datacurve's analysis of SWE-bench Pro: 33 of 38 PASS_CHEATED trials read the merged fix from `.git`, and SWE-bench Pro's template stops models from writing their own tests ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]) ([[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]).
- Used elsewhere: Z.ai averages it with Terminal-Bench 2.1 and SWE-Atlas QnA for GLM-5.2 ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]); Philipp Schmid compares bash-only and structured-tool harnesses on a DeepSWE task ([[2026-12-07 I Deleted 90 Percent of My Harness]]); Stanislav Zmiev cites a result where near-bare mini-swe-agent matched or beat Claude Code and Codex CLI ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Relationships

- Compared with SWE-bench Pro, Terminal-Bench and [[Cognition]]'s FrontierCode in [[Agent Benchmarks]]; cheating findings in [[Reward Hacking]].
- See also: [[Agent Verification]], [[Eval Datasets]], [[Harness Engineering]].

## Open Questions

- Verifier error: Datacurve says its verifiers "drastically" reduce false positives and negatives but gives no rate; Cognition's audit, relayed by [[Daniel Han]], puts DeepSWE at 44.9% false positives and 1.2% false negatives ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]) ([[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]).
- Harness: one slide says mini-swe-agent "may hold models below their native ceiling", while other citations use DeepSWE to show bare harnesses doing as well as native ones ([[2026-07-26 DeepSWE a Contamination-Resistant Coding Benchmark]]) ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
