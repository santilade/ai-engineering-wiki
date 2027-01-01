---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]"]
related: ["[[2026-07-13 Stop Evaluating Models Like It's the 50s]]", "[[Agent Benchmarks]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[Open-Weight Models]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, psychometrics, statistics]
aliases: [IRT, Psychometrics, Classical Test Theory, 2PL, Item Discrimination, Differential Item Functioning, DIF, Adaptive Testing, Anchor Set, Fingerprint Set]
---

Item Response Theory (IRT) is the psychometric model behind tests like the SAT and GRE: each item has a difficulty and a discrimination, each test-taker an ability on the same scale, and a curve gives the probability of a right answer. Applied to LLM benchmarks it replaces the raw accuracy count (classical test theory) with calibrated items, ability estimates with intervals, and per-answer residuals ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).

## Explanation

- Classical test theory sums right answers and so assumes every item weighs the same; IRT fits, from a model × item answer matrix, an item response function per item: difficulty b (the ability at which P(right) = 50%) and, in the two-parameter (2PL) model, discrimination a (the slope). Abilities theta and difficulties share one normal scale ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).
- Items with high a carry the most information; a near zero is noise; negative a means stronger models fail the item more often, usually a mislabeled or bad item ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).
- Equal counts can hide different abilities: Claude Opus 4.1 (245 right) and Gemini 3 Pro (247 right of 337) sit almost one standard deviation apart on theta (Alejandro Vidal, Epoch AI data) ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).

## Examples

- Item audit: flag strongly negative-discrimination items and have an LLM review them; Vidal found wrong gold answers and a "passengers" question whose gold answer counted crew too ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]). See [[Eval Datasets]].
- Benchmark shrinking: 97 of SWE-bench's 484 items, picked by discrimination, keep a 0.99 rank correlation with the full ranking; random picking needs about 416. GPQA does not shrink, because its items are all discriminating and non-overlapping ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).
- Residuals: answers far from their predicted probability flag outliers, possible leaks and overfitting, and inconsistent models (o4-mini), which can point to a broken inference stack or quantization ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).
- Leak tracing: a shared anchor set plus a private fingerprint set per organization; large residuals on one fingerprint set suggest that organization's copy leaked (synthetic demo) ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).
- Differential item functioning: items that behave differently for open- and closed-weight models at the same ability; residual correlations cluster models by lineage and could expose unauthorized distillation ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).

## Related Ideas

- [[Agent Benchmarks]]: IRT is a tool for calibrating, shrinking and protecting benchmarks against contamination and saturation.
- [[Evaluation Engineering]]: intervals on ability estimates, in the spirit of error bars on eval scores.
- Inference: IRT needs many models answering the same items, so it suits public or shared benchmarks more than a single team's product eval set.

## Open Questions

- Leak detection and distillation fingerprinting were shown by one speaker, partly on synthetic data; no independent validation is in the wiki.
