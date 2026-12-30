---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]"]
related: ["[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Hamel Husain]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Self-Improvement Loop]]", "[[Retrospective Loop]]", "[[Shreya Shankar]]", "[[Thariq Shihipar]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]"]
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
- [[Thariq Shihipar]]: "the number one ... meta learning for designing an agent loop" is "to read the transcripts over and over again"; design questions such as skill vs API are settled by reading what the agent does ([[2026-01-05 Claude Agent SDK Workshop]]).
- Automated clustering ([[Warp]], Oct 2026): a daily agent receives the failing scorer reports (for example 50 of 200 conversations) with each grader's reason and is told to "find commonalities", then proposes skill or architecture changes ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
- [[Anthropic]] Applied AI (May 2026): for its evaluator agent, "the primary debugging loop was this, and not necessarily running more experiments": read what the agent did, find where its judgment diverged from yours, tune the prompt; read the whole trace, not a filtered log. Claude passes over many traces serve as a first pass; transcripts piped to files can be grepped or replayed by another agent that updates the prompts ([[2026-05-18 Build Agents That Run for Hours]]).

## Related Ideas

- [[Evaluation Engineering]]: error analysis is its first step; it is also why Husain and Shankar oppose writing evals before seeing failures.
- [[LLM-as-Judge]]: each judge targets one failure type found by error analysis.
- Criteria drift (Shankar et al.): evaluation criteria change while people grade outputs, which supports grading real traces before fixing criteria ([[2026-11-30 Evaluation Engineering Research]]).
