---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-02-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-07-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-09-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-09-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-12-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-14-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-16-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-16-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-18-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-20-50.jpg]]"]
related: ["[[Lakshya Agrawal]]", "[[Automatic Prompt Optimization]]", "[[Post-Training]]", "[[Agent Skills]]", "[[Harness Engineering]]", "[[LLM-as-Judge]]", "[[Data Flywheel]]", "[[Continual Learning]]", "[[Databricks]]", "[[Document Parsing]]", "[[GPU Kernels]]", "[[Snorkel AI]]", "[[Self-Improvement Loop]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-10-14 How to Actually Tokenmaxx and Save Millions]]", "[[2026-10-19 The Model Swap Workshop]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, post-training, prompt-optimization, evals, software-factories]
aliases: [Beating RL With Reflection, Optimize Anything Talk]
---

A 21-minute World's Fair 2026 talk (posted 26 September 2026) by [[Lakshya Agrawal]], creator of GEPA and a PhD student at UC Berkeley's Sky Computing Lab. RL with verifiable rewards squeezes a whole rollout into one number; GEPA has a model read the full trace and rewrite the prompt, keeping a Pareto pool of candidates. `optimize_anything` generalizes this to any text artifact with a score: code, agent harnesses, skills, policies. Author's own and partners' results, mostly self-reported. Video: https://www.youtube.com/watch?v=OA-Mc60Rboo; code: github.com/gepa-ai/gepa (MIT).

## Key Points

### What RL throws away

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-02-36.jpg]]

- Teaching AI a task by weight updates needs huge data: trillions of tokens for pretraining, tens of thousands of labeled examples for SFT, hundreds of thousands of rollouts for RL in math and coding. Most teams lack that, because domain knowledge resources are scarce and rollouts or task metrics are slow and expensive, all the more for agents that run for hours (00:30–02:05) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- RLVR (for example GRPO) runs parallel rollouts, gets 0/1 rewards and turns them into gradients: "there was a lot of information in each rollout, but we only took a 0/1 score" (slide 02:36); chains of thought, tool calls and error messages are diagnostic and wasted (02:08–03:00) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). See [[Post-Training#Reinforcement learning]].
- Reflective optimization in text space: an LM or agent reads the traces of all rollouts, reflects on what worked, may call tools such as retrieval, and updates a prompt; one natural-language edit ("one-line" to "10-line summary") changes behaviour as much as thousands of tiny gradient steps (03:00–04:25) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).

### GEPA

- "RL in text space": instead of a reward score the optimizer gets `<score, text feedback>`; GEPA combines a genetic loop (text feedback creates good prompts from a pool) with Pareto multi-objective selection (discover test-case-specific solutions first and aggregate later) (slide 04:28) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- Versus GRPO (chart not captured): with Qwen3-8B optimizing itself and no external teacher, one round of reflection on three examples already gave twice the gain GRPO reached after 25,000 rollouts, and a few more steps doubled the gap again (04:50–05:40) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- What it learns (slide 05:50): not model tricks ("my grandmother will be angry") but a complete problem specification, for example for the second hop of a multi-hop QA system that the first-hop documents cover one entity and the second hop should retrieve related ones; work that takes engineering teams weeks per new model takes GEPA 30 to 60 minutes (05:40–06:55) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- GPT-4.1 mini, optimized, beat GPT-4.1 on a math task (LiveBench Math, slide 07:02) (06:56) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-07-16.jpg]]

- A new AMD accelerator (NPU, XDNA2) with a new API and almost no public documentation: an existing agent went from 4.25% to 30.52% (NPUEval mean vector utilization, GPT-4o on the slide) with only the prompt changed; GEPA found in one step that AMD's shipped `adf.h` library does not work on this hardware generation (07:16–08:25) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). See [[GPU Kernels]].

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-09-00.jpg]]

- How it works (slide 09:00): run the system on a few examples and collect feedback; an LLM or agent reflects and proposes a better prompt; keep a Pareto pool of every candidate that wins on even one example, not just the top scorer. It wraps any agent framework or raw LLM calls (08:25) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-09-42.jpg]]

- Why a pool beats a loop (slide 09:42): keeping only the best candidate gets stuck in a local optimum and burns the budget on siblings of one node; across HotpotQA, IFBench, HoVer and PUPA the aggregate rose from 48.84 (baseline) to 54.89 with select-best, 53.95 with beam search and 61.28 with GEPA (+12.44), so more than half of GEPA's gain comes from the Pareto selection (09:00–10:10) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- About +10% from prompts alone on QA, instruction following, claim verification and math (AIME 2025), domains labs already optimize for (slide 10:12) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).

### optimize_anything

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-12-38.jpg]]

- "If you can write it as text and score it, GEPA can optimize it" (slide 11:02): an agent harness is a Python or JavaScript file, a CUDA kernel is code, numbers and scheduling heuristics serialize to text. An evaluator compiles, profiles or runs the candidate and returns a score plus "actionable side information" (compiler and profiler output, tool errors, expert feedback, docs, job traces, SLA violations), which the proposer reads (10:35–12:05) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- API (slide 12:38): a set of problems, a fitness function returning a score and an open-ended dictionary of side information, and a seed candidate (or none); `optimize_anything(...)` returns the best candidate. Coding agents such as Claude Code can write the call themselves (12:05–12:55) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-14-00.jpg]]

- Harness discovery: from a four-line program calling the model's chain of thought, 16 rounds of reflection produced a six-step ARC-AGI agent (rule hypothesis, induction, code synthesis, execute and trace, debug, apply to test inputs) taking Gemini Flash from 32.5% to 89.5%; on MATH-500 a discovered two-step agent lifted GPT-4.1 nano by 20% (13:35–15:10) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). See [[Harness Engineering]].

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-16-06.jpg]]

- Skills (gskill): optimize a `SKILL.md` with tasks created automatically from repository data ("learn a skill from the trajectory"). Mini-SWE-Agent on GPT-5 mini went from 24% to 93% on a Go repository's issues; the same cheaply learned skills moved Claude Sonnet 4.5 to 100% resolution and cut resolution time by almost half (the slide at 17:34 says "47% faster"), because skills hold how the repo is organized, how to run tests, where features live, which build system (15:10–16:40) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). See [[Agent Skills]].

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-16-44.jpg]]

- Three modes (slide 16:44): single-task search (one problem, for example black-box function optimization), multi-task search (related problems that share information, for example CUDA kernels for several algorithms on the same hardware) and generalization mode, "build a skill", for deployments that will see new problems (prompt and agent architecture optimization) (16:40–17:30) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- Other results (slide 17:34): cloud scheduling policies cutting cost 40% over expert heuristics, custom solvers matching or exceeding Optuna on black-box optimization; people at [[Snorkel AI]] improved internal benchmarks within 20 hours of release (17:30–18:02) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).

### In production

- OCR: GEPA-optimized prompts raised JSON extraction accuracy for Gemini 2.5 Pro, 2.5 Flash and 2.0 Flash, cutting error rates by almost 35%, per an Intrinsic Labs report (slide 18:06) (18:02) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). See [[Document Parsing]].

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-18-18.jpg]]

- [[Databricks]] (Mosaic Research blog "Building State-of-the-Art Enterprise Agents 90x Cheaper with Automated Prompt Optimization", 24 September 2025, slide 18:18): GEPA-optimized gpt-oss-120b (about 0.84) beat unoptimized Claude Opus 4.1 (about 0.82) on information extraction at about 90x lower serving cost, and the lift on Claude Opus 4.1 itself was larger than on the open models (18:06–18:40) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). The "tuning" is prompt optimization, not weight training.
- Better models need better prompts, not fewer: smarter models follow precise instructions better, so the more precise the task description, the more they gain (18:40–19:10) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).
- Learning evals for subjective tasks: collect production traces, have a human annotate about 50 trajectories with detailed feedback, optimize an LLM-as-judge prompt with GEPA, then use that judge to optimize and redeploy the agent, a data flywheel some leading teams already run (19:10–19:55) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). See [[LLM-as-Judge]], [[Data Flywheel]].
- Fast-slow learning (FST, paper "Learning Fast and Slow"): co-optimize model weights and prompt or harness, with properties he calls desirable for continual learning (slide 19:58: small model drift at higher accuracy) (19:55–20:20) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]). See [[Continual Learning]].
- Users on the slide (20:26): AWS, Uber, Dropbox, Databricks, Dia, Prime Intellect, OpenAI, Meta, Shopify, Pydantic AI; Dropbox's and Shopify's CEOs have talked about it and OpenAI wrote a self-improving-agents cookbook with it. `pip install gepa`; it plugs into DSPy, LangChain, Pydantic, verifiers and ADK, any model, no GPUs, zero hard dependencies (slide 20:46) ([[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-20-50.jpg]]

## Entities

- [[Lakshya Agrawal]] (speaker), [[Databricks]], [[Snorkel AI]]. AMD, Intrinsic Labs, Optuna and the companies on the users slide are plain mentions.

## Concepts

- [[Automatic Prompt Optimization]], [[Post-Training]], [[Agent Skills]], [[Harness Engineering]], [[LLM-as-Judge]], [[Data Flywheel]], [[Continual Learning]], [[Self-Improvement Loop]], [[Document Parsing]], [[GPU Kernels]].

## Notable Quotes

- "If you can write it as text and score it, GEPA can optimize it." (slide 11:02)
- "There was a lot of information in each rollout, but we only took a 0/1 score." (slide 02:36)

## Transcript Corrections

- 00:12 "Lakshia Agraal" → "Lakshya Agrawal" (title, description)
- 04:25 and throughout "JPEA", "Japa", "Jpa", "JEPA", "Jeppo", "Jepper" → "GEPA" (slides, description)
- 04:28 "parto" → "Pareto" (slide 04:28)
- 04:50 "gRPO", "gpo" → "GRPO" (description)
- 05:21 "Quen 38B" → "Qwen3-8B" (context, VOCABULARY.md)
- 07:16 "GPT4" → GPT-4o (slide 07:16 legend; Inference)
- 08:16 "ADF.h H" → "adf.h" (slide 07:16)
- 13:35 "RKGI" → "ARC-AGI" (slide 14:00, description)
- 15:30 "minisu agent" → "Mini-SWE-Agent" (slide 16:06)
- 16:06 "clots onet 4.5" → "Claude Sonnet 4.5" (context)
- 12:55 "plot code", 15:10 "cloud code" → "Claude Code" (slide 15:30, VOCABULARY.md)
- 17:34 "Optina" → "Optuna" (slide 17:34)
- 16:36 "GSkill" → "gskill" (slide 20:50)

## Open Questions

- GEPA versus GRPO is framed differently by source: the research notes give +6% on average (up to 20%) with up to 35x fewer rollouts across six tasks ([[2026-11-30 Prompt Engineering Research]]); this talk says one reflection round on three examples doubled the gain of 25,000 GRPO rollouts on one task. The two are not contradictory but the talk's figure is the most favourable single case.
- Small targets: Agrawal shows GPT-4.1 mini overtaking GPT-4.1 and gpt-oss-120b overtaking Claude Opus 4.1, while Alvin Pane found GEPA on a small target model often overfit and was not good enough to release ([[2026-10-14 How to Actually Tokenmaxx and Save Millions]]).
- "Up to 100%" on a Go repository with Claude Sonnet 4.5: the repository, task count and whether the evaluation tasks were held out from skill learning are not stated.
