---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]", "[[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]"]
related: ["[[Evaluation Engineering]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Graph Engineering]]", "[[Validation Engineering]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[Context Rot]]", "[[Shreya Shankar]]", "[[Peter Steinberger]]", "[[2026-10-19 The Model Swap Workshop]]", "[[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, people, evals]
aliases: [Hamel]
---

Hamel Husain is an AI evals practitioner who co-wrote, with [[Shreya Shankar]], the FAQ "AI Evals: Everything You Need to Know" (published 2026-09-18 on hamel.dev) ([[2026-09-18 AI Evals FAQ]]). Hamel Husain also published the X Article that named "graph engineering" ([[2026-11-30 Graph Engineering Research]]).

## Details

- In the FAQ authors' projects, 60-80% of development time went to error analysis and evaluation ([[2026-09-18 AI Evals FAQ]]).
- Positions in the FAQ: start with [[Error Analysis]], not infrastructure; prefer binary pass/fail over Likert scales; build one [[LLM-as-Judge|judge]] per failure type; separate CI evals from online monitoring and guardrails from evaluators ([[2026-09-18 AI Evals FAQ]]).
- With Shreya Shankar, distinguishes model benchmarks from product evals and advises against writing evals before seeing failures, except for known constraints ([[2026-09-18 AI Evals FAQ]]) ([[2026-11-30 Evaluation Engineering Research]]).
- The authors call the FAQ's content sharp opinions, not universal truths ([[2026-09-18 AI Evals FAQ]]).
- On 2026-07-18, about 4.5 hours after [[Peter Steinberger]] asked "Are we still talking loops or did we shift to graphs yet?", Hamel Husain published the X Article "Loop Engineering Is Dead. Enter Graph Engineering." ([[2026-11-30 Graph Engineering Research]]).

- Recommended by Pamela Fox (June 2026) as the evals resource (hamel.dev, courses) for building and calibrating LLM judges ([[2026-10-19 The Model Swap Workshop]]).
- His error-analysis field guide is the workflow Mahmoud Mabrouk (Agenta) follows to derive judge metrics before optimizing them with GEPA (April 2026) ([[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]).

## Relationships

- Main voice for product evals in this wiki: [[Evaluation Engineering]], [[Error Analysis]], [[LLM-as-Judge]].
- Named the [[Graph Engineering]] trend.

## Open Questions

- The FAQ's stance against eval-driven development contradicts Anthropic's eval guide, which recommends building evals for planned capabilities first ([[2026-01-09 Demystifying Evals for AI Agents]]) ([[2026-09-18 AI Evals FAQ]]). See [[Evaluation Engineering#Open Questions]].
