---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-03-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-07-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-07-46.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-09-38.jpg]]"]
related: ["[[Snorkel AI]]", "[[Post-Training]]", "[[Eval Datasets]]", "[[Agent Benchmarks]]", "[[Harbor]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Human Evaluation]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, post-training, reinforcement-learning, rl-environments, evals]
aliases: [Task Fidelity Scaling Laws]
---

A 20-minute AI Engineer Europe talk with Q&A (posted 2 June 2026) by Kobie Crawford, developer advocate at [[Snorkel AI]]. Snorkel split Terminal-Bench-style agentic coding tasks into accepted and rejected by four quality criteria, showed the accepted ones fail for cleaner reasons, then RL-trained the same model on each set: rejected tasks gave about 1% uplift, accepted tasks about 6%. Vendor research, self-reported; no paper, model sizes beyond the slide or error bars shown. Video: https://www.youtube.com/watch?v=YYH0DMQr30A

## Key Points

### Four acceptance criteria

![[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-03-30.jpg]]

- Premise (slide 02:12): model capabilities are bounded by training-data quality regardless of architecture, scale or harness; for agentic benchmarks, evals and tasks, task quality is data quality, but the field lacks empirical evidence that curating better tasks leads to better training outcomes (01:08–03:11) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]).
- A task is a containerized environment plus a task definition, as in [[Harbor]] or OpenEnv; the container gives reproducibility, isolation and parallel rollouts (03:30) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]).
- Criteria (slide 03:30): **achievable** (success criteria well defined and unambiguous), **non-trivial** (easy tasks do not improve models or agents), **functionally correct** (code and logic valid), **reliable** (the environment guarantees all dependencies). Snorkel's research harness checks all four; tasks that pass are accepted, the rest rejected (03:59–05:01) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]). See [[Eval Datasets]].

### Accepted tasks fail more cleanly

- Run with Claude Sonnet 4.5 and Codex (GPT-5.2, 5.1, sometimes GPT-4o, as spoken), accepted tasks averaged twice as many tool calls, a lower pass rate and more output tokens than rejected ones: genuinely harder (05:18–06:22) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]).

![[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-07-12.jpg]]

- Failure taxonomy (slide 07:12): WRONG_APPROACH (misunderstood the problem), INCOMPLETE (partial solution, missing features), SYNTAX_ERROR, LOGIC_ERROR (runs but wrong output), EDGE_CASE (fails edge cases), TEST_MISMATCH (solved a different problem than the tests expect), TIMEOUT, ENV_ISSUE (Docker, dependency or environment problems), OTHER (06:28) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]). See [[Error Analysis]].

![[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-07-46.jpg]]

- The quality signal (slide 07:46): accepted tasks over-represent LOGIC_ERROR (about +13 points) and EDGE_CASE (about +4) and under-represent INCOMPLETE (about −13), ENV_ISSUE, TEST_MISMATCH and TIMEOUT. "Accepted tasks produce harder, cleaner failures. Rejected tasks produce noisy, unlearnable ones" (07:13–08:40) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]).

### The training experiment

![[raw/assets/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel/00-09-38.jpg]]

- Design (slide 09:38): same model (Qwen3-8B), same compute, same number of tasks; group A trained with RL on accepted tasks, group B on rejected tasks (09:10) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]). See [[Post-Training#Agentic RL and environments]].
- Result: about 1% improvement over the base model with rejected tasks, about 6% with accepted tasks, a "5x uplift difference based on just quality" (09:38–10:04) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]). The benchmark the uplift was measured on is not named in the talk.
- Snorkel credits experts in the loop for its datasets and RL environments as the source of quality (10:04–11:07) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]).

### Q&A

- Why tasks get rejected: under-specification, where the tests expect things the task never asked for, which makes a task look harder without being harder; and implicit dependencies the tests need but the task never puts in the model's context (14:19–15:14) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]).
- Impossible tasks are benchmark noise: comparing Terminal-Bench 1 and 2 and SWE-bench variants, some tasks "will never be completed literally just because they actually can't be", which masks whether models actually improved (12:35–13:52) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]). See [[Agent Benchmarks]].
- For less verifiable domains Snorkel builds rubrics used by both LLM judges and human experts and measures inter-annotator agreement between humans and between judges and humans as part of quality assessment (18:30–20:08) ([[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]). See [[LLM-as-Judge]], [[Human Evaluation]].

## Entities

- [[Snorkel AI]] (speaker's employer), [[Harbor]] (task format). Terminal-Bench, OpenEnv, SWE-bench and Qwen3-8B are named.

## Concepts

- [[Post-Training]], [[Eval Datasets]], [[Agent Benchmarks]], [[Error Analysis]], [[LLM-as-Judge]], [[Human Evaluation]].

## Notable Quotes

- "Accepted tasks produce harder, cleaner failures. Rejected tasks produce noisy, unlearnable ones." (slide 07:46)

## Transcript Corrections

- 00:14 "Kobe Crawford" → "Kobie Crawford" (title slide, description link; the video title's "Crawdord" is a typo)
- 05:18 "sign at 4.5" → "Sonnet 4.5" (context)
- 05:18 "GPT 52, 51, and sometimes 40" → "GPT-5.2, 5.1 and sometimes GPT-4o" (Inference: context)
- 03:30 "Open Env" → "OpenEnv" (context)
- 11:34 "a genetic coding" → "agentic coding" (context; Snorkel leaderboard)
- 12:46 "we bench" → "SWE-bench" (Inference: context)

## Open Questions

- "Scaling laws" in the title: the talk shows one pair of runs (1% vs 6%), not a curve over task quality or count; no evaluation set, error bars or seeds are given.
- Crawford's under-specification finding fits Snorkel's other talk, where simple, fully verifiable single-answer data beat richer curricula ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).
