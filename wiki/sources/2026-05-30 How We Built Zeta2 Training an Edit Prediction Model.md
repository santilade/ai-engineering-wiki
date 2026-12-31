---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-00-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-01-24.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-02-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-02-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-03-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-07-54.jpg]]"]
related: ["[[Fine-Tuning]]", "[[Post-Training]]", "[[Small Language Models]]", "[[Eval Datasets]]", "[[Data Flywheel]]", "[[Evaluation Engineering]]", "[[Self-Hosted Inference]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, fine-tuning, distillation, small-language-models, evals]
aliases: [How We Built Zeta2, Zeta2]
---

A 10-minute AI Engineer Europe talk (posted 30 May 2026) by Ben Kunkle, edit predictions lead at Zed, on how Zed trained Zeta2, its next-edit prediction model: distill opt-in production snapshots through a frontier teacher, repair bad teacher outputs, format per experiment, and filter "settled" user edits using the student itself as a cheap judge of predictability. The key diagnostic was the reversal ratio, how often a prediction undoes what the user just typed. Practitioner talk without headline numbers; delivered from markdown notes in the editor. Video: https://www.youtube.com/watch?v=phchDt63qAA

## Key Points

### The task

![[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-00-32.jpg]]

- Edit prediction: "predict the user's next edit as they type". Input: an excerpt around the cursor plus cursor position, recent edits, type and variable definitions, diagnostics and errors. It runs on every keystroke with a latency budget under 300 ms (slide 00:32), so it suits "a small, specialized model", fine-tuned to do this task only (00:32–01:04) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]). See [[Small Language Models]].

### The pipeline

![[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-01-24.jpg]]

- Inputs (slide 01:24): opt-in production data, captured as snapshots with all the related context at request time, plus synthetic data from git commits. A frontier teacher is asked what prediction it would make; asked 100,000 times "they're going to give you 100,001 answers", so the teacher prompt needed careful tuning (01:04–01:50) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]). See [[Fine-Tuning#Distillation]].

![[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-02-16.jpg]]

- Static QA then repair (slide 02:16): heuristics flag teacher predictions that undo what the user just typed or ignore the editable-region boundary; failures go to another frontier model with the failure reason ("it failed in this way, can you fix it?"), the repair step (01:50–02:27) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-02-26.jpg]]

- Everything up to distillation is cached and reusable across experiments; prompt formatting is per experiment (include diagnostics or not, how much edit history), then offline evaluation (02:27–03:21) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-03-54.jpg]]

- Each stage is JSONL in, enriched `Example` objects out, so stages just add or move fields; about 100,000 examples for a full training run, 10,000 to 50,000 for small experiments (slide 03:54) (03:21–03:55) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]).

### Settled data

- The user eventually writes the answer: Zed snapshots the editable region once the user has stopped editing it for 10 seconds (no git-commit signal yet) (03:55–04:21, 09:45) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]).
- Settled states are noisy (the user changed their mind, or an agent rewrote the region), so a prediction is kept only if one of several samples from the same original input lands close to the settled state by Levenshtein-style distance, which shows the edit was predictable. Ten teacher samples per example would mean a million frontier requests for 100,000 examples, "prohibitively expensive"; since the student now approaches the teacher, they sample a student checkpoint 50 times instead, at almost no cost (04:21–05:59) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]). See [[Data Flywheel]].
- The useful examples sit in the middle of the distance distribution: far is noise, very close is obvious ("you typed `function add(a, b) a +`, it's obviously `b`"), the middle holds edits the model could almost make, such as code past the student's training cutoff. They train on the closest prediction, not on the settled state itself, which stays noisy (05:59–07:02) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]). See [[Eval Datasets]].

### Evaluation and production

![[raw/assets/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod/00-07-54.jpg]]

- Offline eval (`ep eval`, slide 07:54): the student on a held-out test set, scored by deltaChrF (an n-gram, Levenshtein-like similarity), exact lines, reversal ratio (undoing exactly what the user just typed) and kept rate, against three teacher completions per example because there is no single correct answer (07:03–07:54) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]). See [[Evaluation Engineering]].
- Offline evals "don't necessarily correlate" with what users want, so experiments go live on a share of traffic (one sampled at 15%) with dashboards of acceptance rate, latency, kept rate, token counts and A/B comparisons; diagnostics are snapshotted before and after a prediction to count errors introduced. The released Zeta2 is the "v0211" Seed-Coder-based experiment (07:56–09:20) ([[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]).

## Entities

- Zed (the editor company; plain mention, no page). The teacher model is not named.

## Concepts

- [[Fine-Tuning]], [[Post-Training]], [[Small Language Models]], [[Eval Datasets]], [[Data Flywheel]], [[Evaluation Engineering]], [[Self-Hosted Inference]].

## Notable Quotes

- "If you ask them 100,000 times, they're going to give you 100,001 answers." (01:24)

## Transcript Corrections

- 00:14 "Ben Kunkel" → "Ben Kunkle" (title, slide 00:18; the description's "Ben Conungle" is also a mishearing)
- 00:18, 02:27 "Zed 2" → "Zeta2" (title)
- 07:03 "delta car f" → "deltaChrF" (slide 07:54)
- 08:40 "V 0211 seed coder" → "v0211 Seed-Coder" (Inference: context; the base model is not on a slide)

## Open Questions

- No acceptance-rate, latency or eval numbers are given for Zeta2 versus Zeta1 or the teacher, and the dashboard was not shown; the frame of the internal experiments page was dropped.
- "Student approaches teacher quality" is asserted without a number; how close it must be to replace the teacher as predictability filter is not stated.
