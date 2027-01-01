---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]"]
related: ["[[Item Response Theory]]", "[[Agent Benchmarks]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[Agent Skills]]", "[[Open-Weight Models]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, psychometrics, statistics]
aliases: [Stop Evaluating Models Like It's the 50s, Psychometrics for LLM Evals Talk, Alejandro Vidal Talk]
---

A 24-minute recorded talk for AI Engineer World's Fair (posted 13 July 2026) by Alejandro Vidal, founder of Mindmakers, a psychologist and computer scientist. Counting right answers is classical test theory, which weighs every item the same; Item Response Theory (IRT) gives each item a difficulty and a discrimination and each model an ability on a shared scale with intervals. On Epoch AI data he uses it to audit mislabeled items, shrink SWE-bench from 484 to 97 items with the same ranking, flag outliers and leaks, detect biased items, and fingerprint related models ([YouTube](https://www.youtube.com/watch?v=O3FEoMYvUf8)) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

## Key Points

### From counting to IRT

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-01-08.jpg]]

- "A benchmark is one number. It shouldn't be" (slide): summing right answers holds only if all items weigh the same, "which is kind of insane", given harder items and mislabeled ones. He treats each item (psychometrics' word for question) as its own variable in a model × item matrix, using open data from Epoch AI (00:40–02:00) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-03-36.jpg]]

- Each item gets an item response function mapping model ability (theta) to the probability of a right answer; its difficulty b is where the curve crosses 50%. Both b and theta live on one normally distributed scale, so b = 0 is an average item and the scale needs no other models as reference. Example: GPT-5.5 Pro with theta about 1.2 on an item with b = −1.2 answers right with probability 99% (02:00–04:54) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-05-02.jpg]]

- The two-parameter (2PL) model adds the slope a, the item's discrimination: steeper curves carry more information; flat ones are noise, and negative ones mean better models get the item wrong more often (04:54–05:31) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).
- Each answered item bends the likelihood of theta; combined, they give an ability estimate with a likelihood interval, which classical test theory struggles to provide (05:32–06:40) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).
- Claude Opus 4.1 gets 245 right and Gemini 3 Pro 247 of 337 questions, nearly equal by count, yet IRT puts them almost one standard deviation apart, because Gemini answers the harder items (06:42–08:06) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

### Applications

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-08-20.jpg]]

- Audit the benchmark (skill `/aipsychometrics:audit-items`): flag items with discrimination well below zero and have another LLM check them. One flagged item had a wrong gold answer; another asked for "the total number of passengers" but the gold answer, 583, counted passengers plus crew. Mislabeled items are the most common finding; others are just bad items to fix or remove (08:20–10:29) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-13-14.jpg]]

- Shrink the benchmark, keep the ranking: adding items in order of discrimination reaches a 0.99 Spearman rank match on SWE-bench with 97 of 484 items (5.0x smaller); random picking needs about 416. More items do not mean a better estimate when item curves overlap or do not discriminate. Not every benchmark shrinks: GPQA is so well designed that random picking does about as well (10:29–13:40) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-14-16.jpg]]

- Residuals and person-fit (skill `/aipsychometrics:outliers`): with a predicted probability per answer, residuals flag outliers: Gemini 3 Pro had an 86% chance on an item it got wrong; DeepSeek-R1 got an unexpected right answer, which resampling may explain. o4-mini was the least consistent model; inconsistency can reveal a broken inference platform or wrong quantization (SimpleQA Verified, 9 models × 120 items) (13:40–16:32) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-17-46.jpg]]

- "A private bank you can trace back to the leaker" (slide): every organization gets a shared anchor set, representative of the benchmark, plus its own fingerprint set of hard items. When new models arrive, unusually large average residuals on one organization's fingerprint set point to a leak. "Not bulletproof", shown on synthetic data (16:32–18:32) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-19-30.jpg]]

- Differential item functioning (skill `/aipsychometrics:dif-scan`): fit item curves per group (open-weight vs closed-weight models, matched on ability) and flag items with a gap. On GPQA Diamond some items favor one group; a set favoring open-weight models shares something in common, a possible window on how labs train (18:32–20:02) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

![[raw/assets/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind/00-20-26.jpg]]

- "Models that fail alike share a history" (slide): residual correlations, controlling for theta, cluster models from the same lab, versions of one model, the same model at different effort levels, and distillations with their base (DeepSeek distillations, Qwen, Llama, Gemini); two models with one base correlated at 0.38. That could detect distillation without consent (20:02–22:06) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).
- Next: multidimensional and hierarchical models (skills as a shape), merging benchmarks onto one scale (the Meta-Benchmark paper), secondary signals such as tokens and latency, and IRT for alignment and interpretability (22:06–23:34) ([[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]).

## Entities

- Mindmakers (speaker's company), Epoch AI (data source), plain mentions only.

## Concepts

- [[Item Response Theory]] (the method), [[Agent Benchmarks]] (calibrating and shrinking benchmarks, leak detection), [[Eval Datasets]] (auditing items), [[Evaluation Engineering]] (intervals instead of one number), [[Agent Skills]] (the aipsychometrics skills), [[Open-Weight Models]] (items that favor open weights).

## Notable Quotes

- "A benchmark is one number. It shouldn't be" (slide, 01:08).
- "We are like assuming that more questions means better estimation, which is not true" (12:23).

## Transcript Corrections

- 00:02 "Mind Makers" → "Mindmakers" (description)
- 03:36 "GPT 5.5 ... GPT 5" → "GPT-5.5 Pro" (slide row "GPT-5.5 Pro (xhigh)")
- 04:01 "confident intervals" → "confidence intervals" (context)
- 06:08 "a sir scale" → "a shared scale" (Inference: slide "both live on one shared scale")
- 06:42 "Cloud Opus 4.1" → "Claude Opus 4.1" (VOCABULARY.md)
- 11:30 "speak one by one" → "pick one by one" (Inference: context)
- 14:16 "the minute three pro" → "Gemini 3 Pro" (slide)
- 15:20 "O4Minnie" → "o4-mini" (slide)
- 20:26 "Deep Six", "Queen" → "DeepSeek", "Qwen" (VOCABULARY.md)

## Open Questions

- Fingerprint-set leak detection is shown on synthetic data only; false-positive rates on real releases are unknown.
- The 0.38 residual correlation for a shared base is quoted without the comparison baseline for unrelated models.
- The closing frame with the speaker's contact email was dropped; the talk points to materials, skills and benchmarks, but the capture has no link.
