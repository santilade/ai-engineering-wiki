---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]"]
related: ["[[Continual Learning]]", "[[Continual Learning Bench]]", "[[Agent Benchmarks]]", "[[Memory Engineering]]", "[[Evaluation Engineering]]", "[[Snorkel AI]]", "[[Post-Training]]", "[[Lance Martin]]"]
supersedes: []
superseded_by: []
tags: [evals, continual-learning, benchmarks, agent-memory, research]
aliases: [Beyond Static Intelligence, Evaluating Continual Learning, Parth Asawa Continual Learning Talk]
---

A 20-minute talk at AI Engineer World's Fair (Memory and Continual Learning track, 1 July 2026; posted 12 August 2026) by Parth Asawa, a PhD student at UC Berkeley, on Continual Learning Bench 1.0. Benchmarks wipe a model's memory between instances, so they never measure learning; his benchmark adds gain (stateful minus stateless reward) to reward and cost, built on tasks with headroom, shared latent structure and a learning signal. In the first results vanilla in-context learning beat memory and context-management systems ([YouTube](https://www.youtube.com/watch?v=iqloyWCGYQQ)) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

## Key Points

### What is not being measured

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-01-36.jpg]]

- Today's evals ask a model one task, then another independently, and aggregate into leaderboards; that tells the model "imagine that every time you do something, you completely forget your memory". A learning measure would plot reward against instance and expect it to rise with prior experience (00:36–01:54) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).
- Definition (slide): "Continual learning is sample-efficient, online learning that is stable over long horizons": retain prior information without forgetting while updating from new data. Language models ship as frozen checkpoints; the routes are in-context learning, external memory (notepad, key-value store) and parametric updates (01:54–03:11) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-04-24.jpg]]

- Existing work trains on task A, then B, then C and checks for catastrophic forgetting, or tests factual recall over long conversations. These evals do not make sample efficiency a first-order requirement, do not always measure learning, and do not work for frontier models, which were pre-trained on nearly every task one could pick (03:34–05:08) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

### Designing tasks that measure learning

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-05-52.jpg]]

- Chaining existing benchmarks (AIME problems in sequence) does not work: benchmark instances are designed to be independent, with no shared structure, so earlier experience cannot help later instances (05:13–05:51) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).
- Three design criteria: headroom (the task must need online adaptation, not be solvable from offline training), shared latent structure across instances for the system to exploit, and a learning mechanism in the environment (scalar reward, error messages or textual feedback) (05:52–07:31) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

### Gain, not just reward

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-10-00.jpg]]

- Every task defines a per-instance reward (efficiency, profit, prediction closeness), but cumulative reward "might confound continual learning ability with base model strength": a stronger system can total more reward while improving less over its own stateless baseline than a weaker system that learns (07:42–09:26) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).
- Gain = stateful reward − stateless reward: run each system twice, once keeping state across instances (policy updates, notes, a growing context) and once reset before every instance. Gain on task five answers how much the first four helped. Reward, gain and cost are read together on Pareto frontiers, because base strength and cost still matter (09:26–10:43) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

### The benchmark

- Database exploration: answer natural-language questions with SQL over unfamiliar schemas; a learning system should need far fewer queries by the 10th question. Then a migration (dropped columns, renamed columns, new formats) adds concept drift: the system must detect and discard stale experience while learning the new (10:54–13:01) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-13-02.jpg]]

- Six domains (slide, instance counts): blind spectrum monitoring (signal processing, N=90), codebase adaptation (N=18), cohort studies (epidemiology, N=25), exploitable poker (N=120), database exploration (N=40), sales prediction (N=12); domain experts validated each sequence as learnable and realistic (13:02–13:46) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

### Results and failure modes

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-14-22.jpg]]

- Vanilla in-context learning (experience appended to context, no management) tops the leaderboard on aggregate reward and on the reward-vs-cost and gain-vs-cost Pareto frontiers; "more expensive context management systems perform a lot [more] poorly". He grants these were medium-horizon tasks that may not stress ICL enough (13:57–14:52) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).
  - The leaderboard frame (overlaid by a slide transition, so read with care) ranks ICL with Claude Sonnet 4.6 first (aggregate reward about 0.223, gain 0.254, $30.43), then ICL with GPT-5.4, Claude Code with Sonnet 4.6, Mem0 with GPT-5.4 and ICL with Claude Opus 4.7; an ICL notepad, ICL with Gemini 3 Flash and Codex with GPT-5.4 sit at the bottom (slide, 14:22).

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-15-28.jpg]]

- Most failures fall on one side of the stability-plasticity trade-off. Stability failure (sales prediction): told it overpredicted, the model revised down; told it now underpredicted, it jumped back to the overprediction instead of splitting the difference, having forgotten the first correction (15:04–16:12) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).
- Plasticity failure (epidemiology, notepad system): it wrote "These seem to be cohort definitions from a different study schema that doesn't apply here" when the schema did apply, and never updated its priors (16:12–16:57) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

### Opinion: design models to learn

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-17-38.jpg]]

- He favors parametric methods that jointly rethink architecture, data and algorithms. The training stack grew from pre-training, SFT and RLHF to data-mix curation, continued pre-training, mid-training, RL with several teachers and multi-teacher on-policy distillation, and continual learning is bolted on after a frozen checkpoint; his hypothesis is a "sunk cost fallacy": designed first-order, continual learning might be one training phase followed by deployment in which the weights keep updating (16:57–18:46) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-19-38.jpg]]

- A collaboration of Berkeley, Snorkel AI, UW and UW Madison, funded by Snorkel's open benchmarks grant program and the Laude Institute's Slingshots program. Roadmap: more domain-specific and longer-horizon tasks, open-source models and parametric approaches, and simulation beyond verifiable deterministic domains, such as personalizing to a simulated user (19:16–20:03) ([[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]).

## Entities

- [[Continual Learning Bench]] (the benchmark), [[Snorkel AI]] (collaborator and funder), UC Berkeley, Laude Institute, Mem0 (plain mentions).

## Concepts

- [[Continual Learning]] (definition, gain, stability-plasticity), [[Agent Benchmarks]] (why chained benchmarks fail), [[Memory Engineering]] (ICL vs context-management systems), [[Evaluation Engineering]] (stateless baselines), [[Post-Training]] (the modern training stack).

## Notable Quotes

- "Continual learning doesn't look like point capabilities. We need to measure it the right way to optimize for the right objective as a field" (20:03).
- "Total reward alone might confound continual learning ability with base model strength" (08:13).

## Transcript Corrections

- 00:12 "Partasawa" → "Parth Asawa" (title)
- 05:13 "Amy data sets", "AM problems" → "AIME data sets", "AIME problems" (slide "AIME 2025")
- 08:58 "per room" → "headroom" (Inference: context)
- 10:15 "Parto Frontiers", "PTO Frontiers" → "Pareto frontiers" (slide "Pareto Frontiers", VOCABULARY.md)
- 17:07 "RHF" → "RLHF" (slide)
- 17:24 "multi-teer on policy distillation" → "multi-teacher on-policy distillation" (slide "Multi-Teacher OPD")
- 19:16 "Udub, Madison" → "UW, UW Madison" (Inference: contributors slide affiliations)
- 19:22 "LOD institute", "LOD slingshots" → "Laude Institute", "Slingshots" (VOCABULARY.md)

## Open Questions

- Same benchmark, different reading: [[Lance Martin]] ([[Anthropic]]) used its database task to show a memory store lifting Claude models (Opus 4.7 0.383 → 0.700) ([[2026-07-22 Claude for Long-Horizon Tasks]]), while Asawa's cross-domain leaderboard finds vanilla ICL beating memory and context-management systems. Different systems, tasks and aggregation; not a direct contradiction, but the value of managed memory over plain context is open ([[Continual Learning#Open Questions]]).
- The leaderboard numbers come from one frame blended with a transition; exact values need the paper or site (continual-learning-bench.com per the closing slide).
- A tangent on open science, power concentration and third-party AI research institutions (18:46–19:16) is outside the wiki's lines.
