---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-02-08.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-03-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-04-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-05-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-07-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-09-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-10-40.jpg]]"]
related: ["[[Token Efficiency]]", "[[Prompt Caching]]", "[[Automatic Prompt Optimization]]", "[[Model Routing]]", "[[Small Language Models]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Inference Economics]]", "[[Human Evaluation]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-10-19 The Model Swap Workshop]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, evals, token-efficiency, prompt-optimization, inference-economics]
aliases: [How to Actually Tokenmaxx and Save Millions, Tokenmaxxing, Ceiling Test]
---

An 11-minute recorded talk for AI Engineer New York (posted 14 October 2026) by Alvin Pane, head of agent intelligence at OutRival, whose "digital workers" handle tasks over phone, text and email and process billions of tokens a day. He "reclaims" tokenmaxxing: not burning the most tokens but getting the most work from the fewest. The playbook: observe, measure production's own variance (the "ceiling test"), then cache, shrink the instructions with an optimizer, right-size the model, and release on a paired confidence interval. The worked example, "Harborbyte", is a synthetic proxy prompt; the slides say its numbers are illustrative, apart from the 18% and 7%/93% figures from OutRival's historical studies. Video: https://www.youtube.com/watch?v=8g1N_a3h9H0

## Key Points

### Tokens are not the work

- Internal leaderboards reward whoever burns the most tokens ("token legend" at Meta), but "tokens aren't the work. They're what you pay to get the work done"; at OutRival's scale every redundant call compounds into latency and compute cost (00:00–00:44) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Token Efficiency]].
- The Harborbyte prompt (a fictional customer-intent classifier) shows "structural bloat": about 20 edge cases, pedantic definitions, a paragraph begging the model not to hallucinate, hard-coded transcripts as worked examples, about 4,850 instruction tokens, sent on every request; "a massive self-inflicted compute tax" (00:52–01:17, 04:16–04:54) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]).

### 1. Observe

![[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-02-08.jpg]]

- Instrument the shared model client so every attempt joins a trace of the task's model calls, tools and retries; record prompt version, model settings, token usage, latency and cost, for example with OpenTelemetry. Each trace becomes a benchmark record: replay the input, compare the output (01:43–02:14) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Agent Observability]], [[Eval Datasets]].

### 2. The ceiling test

![[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-03-36.jpg]]

- A cheaper candidate disagreed with the expensive production model on about 18% of a few thousand historical examples, and was thrown out. But that 18% mixes the candidate's difference with the baseline's own variance on ambiguous inputs (02:26–03:06) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]).
- "Does prod even agree with prod?" An A/A test, running the production model three times on the same inputs, found it disagreed with itself about 7% of the time (93% agreement): "we were demanding a standard of perfection from the cheap candidate that our existing expensive system couldn't even hit" (03:06–04:00) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Evaluation Engineering#Reading scores]].

### 3. Three levers, in order

![[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-04-16.jpg]]

- **Cache**: order prompt sections so the shared prefix comes first and the changing parts (date, personalization, transcript) come after; "the same sections, a different order" (slide 04:16) (04:12) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Prompt Caching]].
- **Shrink the instructions**: rules accrete ("Enthusiasm ... do not independently establish purchase authorization", a rule added to protect one boundary) because "nobody wants to be the one who deletes a line and breaks prod". Turn prompting into search: in DSPy define the interface contract (input transcript; output reasoning plus a category such as QUOTATION_REQUESTED or PURCHASE_AUTHORIZED; a score and feedback), then let GEPA revise the instructions against the benchmark labels. It replaced long worked examples with compact rules: 4,850 to 2,380 instruction tokens, 51% fewer, same application contract, still to be tested for quality (04:16–05:56) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Automatic Prompt Optimization]].

![[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-05-56.jpg]]

- **Right-size the model**: split the prompt so a small model routes or extracts and the large model is "a conditional branch" for heavy reasoning; or run the same DSPy/GEPA loop with a small model searching its own prompt space to match the large model's labels. In practice this introduced new failure points and overfitting, and "in many of our downsizing experiments ... the prompts weren't good enough to release" (06:00–07:30) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Model Routing]], [[Small Language Models]].

### 4. Shadow evaluation and release rule

![[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-07-58.jpg]]

- Run a shadow deployment on the same inputs and compare production against production, candidate against candidate, and candidate against production; subtract the average within-version disagreement from the between-version disagreement to see how different the decision probabilities really are (07:30–08:25) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]).
- "Different doesn't automatically mean wrong": the aim is not a clone of a production system that has its own flaws. Pull the diffs and review them by hand: candidate better, production better, or equally acceptable (08:25–09:00) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Human Evaluation]].

![[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-09-18.jpg]]

- Illustrative review of 100,000 matched requests: 443 regressions, 2,463 improvements, net +2,020 or +2.02 percentage points, about 5.6 improvements per regression (slide says "not a recovered production result") (09:00–09:11) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]).
- Do not ship on a point estimate: put a confidence interval on the net gain, keep the comparison paired (both versions answer the same request), keep repeated runs of one conversation grouped when resampling, and require the lower bound above zero; check critical categories separately, since "an overall gain cannot cancel a critical failure" (09:18–10:10) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]). See [[Evaluation Engineering#Reading scores]].

![[raw/assets/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri/00-10-40.jpg]]

- The playbook: cache the obvious stuff, shrink your instructions, right-size your model, understand the variation (ceiling test), test whether quality holds; then ship and keep measuring (10:10–10:40) ([[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]).

## Entities

- OutRival and Alvin Pane are named in plain text (one source). DSPy and GEPA are covered on [[Automatic Prompt Optimization]].

## Concepts

- [[Token Efficiency]], [[Prompt Caching]], [[Automatic Prompt Optimization]], [[Model Routing]], [[Small Language Models]], [[Evaluation Engineering]], [[Eval Datasets]], [[Human Evaluation]], [[Agent Observability]], [[Inference Economics]].

## Notable Quotes

- "Tokens aren't the work. They're what you pay to get the work done." (00:26)
- "Does prod even agree with prod?" (03:06)
- "Different doesn't automatically mean wrong." (08:25)

## Transcript Corrections

- 00:00 "OutReval", 00:26 "OutRrival" → "OutRival" (slide, title)
- 00:00 "tooken legend" → "token legend" (context)
- 00:52 "HarborBite", 09:00 "Harbor Bite" → "Harborbyte" (slide)
- 05:14, 06:35 "DSPI" → "DSPy" (slide)
- 05:28, 06:35 "Jeepa" → "GEPA" (description, wiki page alias)
- 03:06 "AA test" → "A/A test" (slide)
- 10:10 "Rightize your model" → "Right-size your model" (slide)

## Open Questions

- The title promises millions saved, but the description and slides say the Harborbyte numbers (51%, 443 vs 2,463) are illustrative; only the 18% candidate disagreement and 7%/93% self-agreement come from OutRival's studies, and no cost figure is given.
- Which models were production and candidate is not stated.
