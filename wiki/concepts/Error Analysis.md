---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]"]
related: ["[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Hamel Husain]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Self-Improvement Loop]]", "[[Retrospective Loop]]", "[[Shreya Shankar]]", "[[Thariq Shihipar]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[Laurie Voss]]"]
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

- Before writing criteria, [[SallyAnn DeLucia]]'s workshop opens one or two traces to take inventory (what users ask, which tools the agent called, what it answered, "was this an answer that you would share?") and asks "What would stop you shipping it?" and "Where in the trace would you look?" ([[2026-10-25 How to Write Your First AI Eval]]). Inference: a light, single-pass version of open coding.
- Read traces before writing evals ([[Laurie Voss]], [[Arize AI]], World's Fair 2026), "the most important practice in this entire workshop": in a 13-trace demo, reading showed 3 runs that tried to write the report to a non-existent disk and returned only "the report is saved", one endless web-search loop, and a confident but unverifiable report on a company with little public data. None would show as a failure without reading ([[2026-10-05 From Vibes to Production]]).
- Open coding in natural language first, no pre-made categories ("vague recommendation", "made up a number", "talked about the wrong ticker"), then axial coding into categories; ask why each failure happened, because the root cause picks the fix (retrieval failure, reasoning error, hallucination, scope violation). Rank by severity times frequency: one bomb-making answer in 100 outranks the most frequent category. His frequency table (looks good 5, possible hallucination 3, reasoning gap 2, unverifiable data 1, missing recommendation 1) used randomly assigned codes, as a format demo ([[2026-10-05 From Vibes to Production]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-48-38.jpg]]

- Each criterion of the later judge rubric maps to a failure seen here: "Your error analysis is what tells you what criteria to write" ([[2026-10-05 From Vibes to Production]]). See [[LLM-as-Judge]].

## Related Ideas

- [[Evaluation Engineering]]: error analysis is its first step; it is also why Husain and Shankar oppose writing evals before seeing failures.
- [[LLM-as-Judge]]: each judge targets one failure type found by error analysis.
- Criteria drift (Shankar et al.): evaluation criteria change while people grade outputs, which supports grading real traces before fixing criteria ([[2026-11-30 Evaluation Engineering Research]]).
- [[Agent Observability]]: collecting the traces that error analysis reads.
