---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]"]
related: ["[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Hamel Husain]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Self-Improvement Loop]]", "[[Retrospective Loop]]", "[[Shreya Shankar]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, evals]
aliases: [Open Coding, Axial Coding, Failure Taxonomy]
---

Error analysis is the practice of reading traces, labeling failures and grouping them into a taxonomy with counts, to decide what to fix and what to evaluate ([[2026-09-18 AI Evals FAQ]]). Hamel Husain and [[Shreya Shankar]] call it the most important eval activity ([[2026-09-18 AI Evals FAQ]]).

## Explanation

- Steps: build a trace dataset; open-code it (free-form notes, focus on the first failure in each trace); axial-code the notes into a failure taxonomy and count each type; iterate until new reviews reveal no new failure modes ([[2026-09-18 AI Evals FAQ]]).
- "Start with error analysis, not infrastructure"; review 20-50 outputs after significant changes ([[2026-09-18 AI Evals FAQ]]).
- Multi-step pipelines: segment errors by stage and use transition failure matrices (last successful state vs first failure) to find hotspots ([[2026-09-18 AI Evals FAQ]]).
- Build automated evaluators only for failures that persist after prompt fixes ([[2026-09-18 AI Evals FAQ]]). Error analysis thus decides which [[LLM-as-Judge]] judges are worth building.

## Examples

- Anthropic: read transcripts before trusting scores ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Anthropic's tool work: read raw tool-eval transcripts; what agents omit matters ([[2025-09-11 Writing Effective Tools for Agents]]).

## Related Ideas

- [[Evaluation Engineering]]: error analysis is its first step; it is also why Husain and Shankar oppose writing evals before seeing failures.
- [[LLM-as-Judge]]: each judge targets one failure type found by error analysis.
- Criteria drift (Shankar et al.): evaluation criteria change while people grade outputs, which supports grading real traces before fixing criteria ([[2026-11-30 Evaluation Engineering Research]]).
