---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]"]
related: ["[[Hamel Husain]]", "[[Evaluation Engineering]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Validation Engineering]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, people]
aliases: [Shankar]
---

Shreya Shankar co-wrote, with [[Hamel Husain]], the FAQ "AI Evals: Everything You Need to Know" (published 2026-09-18 on hamel.dev), which covers product evals ([[2026-09-18 AI Evals FAQ]]). The authors call its content sharp opinions, not universal truths ([[2026-09-18 AI Evals FAQ]]).

## Details

### Positions in the AI Evals FAQ

All positions below are shared with Hamel Husain as co-author.

- "Evals" means model benchmarks (general models on shared tasks) or product evals (your own prompts, retrieval, tools and code on your tasks); the FAQ covers product evals ([[2026-09-18 AI Evals FAQ]]) ([[2026-11-30 Evaluation Engineering Research]]).
- "Start with error analysis, not infrastructure": review 20-50 outputs after significant changes, with one domain expert as quality decision maker ("benevolent dictator"). [[Error Analysis]] is the most important eval activity ([[2026-09-18 AI Evals FAQ]]).
- In the authors' projects 60-80% of development time went to error analysis and evaluation; a 100% pass rate likely means the system is not challenged ([[2026-09-18 AI Evals FAQ]]).
- Prefer binary pass/fail over 1-5 Likert scales; combine checks with a "pass all" rate or group by severity, not with weighted composite scores ([[2026-09-18 AI Evals FAQ]]).
- Generally against eval-driven development, because LLM failure surfaces cannot be anticipated: "Write evaluators for errors you discover, not errors you imagine." Known constraints such as "never mention competitors" are the exception ([[2026-09-18 AI Evals FAQ]]).
- Build automated evaluators only for failures that persist after prompt fixes; try code assertions first; an [[LLM-as-Judge|LLM judge]] needs 100+ labeled examples, one judge per failure type, and validation against human labels (true positive and true negative rates) ([[2026-09-18 AI Evals FAQ]]).
- The same model for task and judge is usually fine if the judge aligns with human labels ([[2026-09-18 AI Evals FAQ]]).
- Separate CI evals (small, deterministic) from online monitoring (sampled traces, reference-free judges), and inline guardrails from async evaluators ([[2026-09-18 AI Evals FAQ]]).
- For agents: judge end-to-end task success first, then step-level diagnostics; test tool name, arguments, result and resulting state as separate checks ([[2026-09-18 AI Evals FAQ]]).

### Criteria drift

- A UIST 2024 paper by "Shankar et al." (arXiv 2404.12272) found that "it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs"; graders changed criteria and even earlier grades while grading ([[2026-11-30 Evaluation Engineering Research]]).
- Inference: the research note does not say that this Shankar is Shreya Shankar. If it is, the paper supports the FAQ's position against writing evals before seeing failures, as [[Evaluation Engineering]] notes.

## Relationships

- Co-author with [[Hamel Husain]] of the main product-evals source in this wiki ([[2026-09-18 AI Evals FAQ]]).
- Positions feed [[Evaluation Engineering]], [[Error Analysis]], [[LLM-as-Judge]] and [[Validation Engineering]] (guardrails vs evaluators) ([[2026-09-18 AI Evals FAQ]]).

## Open Questions

- The FAQ's stance against eval-driven development contradicts Anthropic's eval guide ([[2026-01-09 Demystifying Evals for AI Agents]]) and OpenAI's "evaluation flywheel" ([[2026-11-30 Evaluation Engineering Research]]). See [[Evaluation Engineering#Open Questions]].
- One judge per failure type contradicts Anthropic's research system, which found one combined judge call most consistent ([[2025-06-13 How We Built Our Multi-Agent Research System]]). See [[LLM-as-Judge#Open Questions]].
- Is the "Shankar et al." of the criteria-drift paper the same person? The wiki's sources do not confirm it.
