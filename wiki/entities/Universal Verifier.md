---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-05-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-12-18.jpg]]"]
related: ["[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[LLM-as-Judge]]", "[[Computer Use]]", "[[Agent Benchmarks]]", "[[Human Evaluation]]", "[[Post-Training]]", "[[Verifier's Law]]", "[[Reward Hacking]]", "[[Evaluation Engineering]]", "[[Validation Engineering]]", "[[Automatic Prompt Optimization]]", "[[Eval Datasets]]", "[[Agent Verification]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, computer-use, benchmarks, tool]
aliases: [UV, Universal Verifier for Computer Use Agents, CUAVerifierBench, CUA Verifier Bench, The Art of Building Verifiers for Computer Use Agents]
---

An LLM-based verifier for computer-use and web agents built by Microsoft Research and Browserbase (paper "The Art of Building Verifiers for Computer Use Agents", arXiv 2604.06240, 2026). It grades a trajectory's screenshots against a rubric generated from the task, returns a process score and an outcome label, and comes with CUAVerifierBench, a set of human labels for judging verifiers. Code and labels are at github.com/microsoft/fara ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). All figures here are the authors' own.

## Details

### Pipeline

- Input: the user goal, the screenshots and the actions of the trajectory ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Rubric from the task alone (about ten weighted criteria); the generator never sees the screenshots, so criteria cannot be tailored to what the agent did ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Relevance matrix: every screenshot × every criterion, top-k evidence kept per criterion, so the judge neither misses the key frame nor overflows its context on all of them ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Reality check: each criterion is scored with and without the evidence; where the agent's claim and the pixels disagree, "pixels override claims" and the gap is a hallucination flag ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Output: process score (partial credit), boolean outcome ("what a reasonable user would expect"), and a diagnosis with 7 categories and 24 subcodes ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-05-00.jpg]]

### Design principles

Grade only what was asked; errors do not cascade between criteria; score twice and trust the pixels; separate controllable failures from uncontrollable ones (an out-of-stock item earns full process credit but a failed outcome). The slide calls the near-zero false-positive rate "the cumulative effect of four design decisions" ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). Details and examples are on the source page.

### Results (authors' figures)

- On outcome labels vs humans (internal set / Online-Mind2Web), with GPT-5.2 as backbone: Cohen's κ 0.64 / 0.58, FPR 0.01 / 0.08, FNR 0.32 / 0.31; the WebVoyager judge (GPT-4o) has FPR 0.45 / 0.60 and WebJudge (o4-mini) 0.22 / 0.40. Human–human κ is 0.53–0.57 ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Upgrading the baselines to GPT-5.2 cut their FPR but raised FNR (0.24 → 0.44) and barely moved κ: "The advantage is architectural, not the backbone model" ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Fara-7B on WebVoyager: 74.6% by the benchmark's GPT-4o judge, 37.9% by humans plus the Universal Verifier ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- SFT data filtered by its process score trained a better model than the same number of trajectories filtered by a baseline verifier (3k and 9k; no numbers in the talk) ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-12-18.jpg]]

### CUAVerifierBench

- About 150 trajectories: about 50 labeled by Corby Rosset and used for hill-climbing, about 100 held out and labeled after the verifier was finished by paid annotators, two per trajectory. The held-out labels are published ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- After seeing the verifier's reasoning, annotators flipped 16.6% of outcome judgments, 33 of 34 toward the verifier ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).

### Autoresearch rebuild

- Claude Code with Opus 4.6, searching prompts, code and model endpoint against fixed human labels, reached κ ≈ 0.55 from blank in about a day against the human expert's κ ≈ 0.7 after 32 experiments over three weeks; started from the expert's best version, it surpassed the expert's peak ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).

## Relationships

- An example of [[LLM-as-Judge]] at trajectory scope. Inference: closer to a fixed multi-step pipeline than to an agent-as-a-judge, since it follows a fixed schema of failure modes rather than exploring traces.
- Built for [[Computer Use]] agents; a desktop version that also reads terminal output, telemetry and logs is in progress at Microsoft ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Inference: relevant to [[Verifier's Law]], as a carefully designed LLM verifier for tasks that resist deterministic checks.

## Open Questions

- Higher false-negative rate than the baselines on Online-Mind2Web (0.31 vs 0.12), not discussed in the talk; see [[2026-10-05 Your LLM Judge Is a Confident Liar#Open Questions]].
- Independent replication: all results are from the authors; the paper is not ingested.
