---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]"]
related: ["[[Evaluation Engineering]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Error Analysis]]", "[[Factory Benchmarks]]", "[[Hamel Husain]]", "[[LangSmith]]", "[[Spotify Honk]]", "[[Warp Factories]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Warp Factories Talk]]", "[[Self-Improvement Loop]]", "[[Loop Engineering]]", "[[Skill Evals]]", "[[Guides and Sensors]]", "[[Shreya Shankar]]", "[[Helios vs Warp Factories]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Arize AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, validation, evals]
aliases: [LLM Judge, LLM as Judge, Judge Model, Model Grader, Model-Based Grader, LLM Grader]
---

LLM-as-judge means using a language model to grade or veto another model's output, against a rubric or a pass/fail criterion, either offline in evals or at run time as a check ([[2026-01-09 Demystifying Evals for AI Agents]]) ([[2026-11-30 Validation Engineering Research]]). Sources agree that judges are flexible but biased and must be calibrated against human labels; they disagree on one judge vs many ([[2026-09-18 AI Evals FAQ]]).

## Explanation

- Model-based graders take several forms: rubrics, natural-language assertions, pairwise comparison, reference-based grading and multi-judge consensus; they are flexible and non-deterministic and need human calibration ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Use a judge only when code assertions cannot test the condition; build it as a binary classifier for one error; it needs 100+ labeled examples and ongoing maintenance ([[2026-09-18 AI Evals FAQ]]).
- Validate the judge with train, dev and test splits; measure true positive rate and true negative rate ([[2026-09-18 AI Evals FAQ]]).
- The most common mistake is one judge for many error types; build one judge per failure type and give it only the context it needs ([[2026-09-18 AI Evals FAQ]]). Anthropic's 2026 eval guide also grades each dimension with an isolated judge and gives judges an "Unknown" option ([[2026-01-09 Demystifying Evals for AI Agents]]).
- OpenAI judge guidance: prefer pairwise or pass/fail; control for length; have the judge reason before scoring; validate agreement with human labels before scaling ([[2026-11-30 Evaluation Engineering Research]]).
- Criteria drift (Shankar et al., UIST 2024): "it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs" ([[2026-11-30 Evaluation Engineering Research]]).
- [[LangSmith]] supports few-shot judge calibration from human corrections ([[2026-11-30 Evaluation Engineering Research]]).
- Biases: position bias that "is not due to random chance" (Judging the Judges) and self-preference bias ([[2026-11-30 Validation Engineering Research]]).
- "A reviewer that's asked to find problems will always find something" (Claude Code docs) ([[2026-11-30 Validation Engineering Research]]).
- Run time vs offline: a slow LLM judge is almost never a synchronous guardrail ([[2026-09-18 AI Evals FAQ]]); the same judge can serve one case at run time or a dataset offline ([[2026-11-30 Validation Engineering Research]]).

## Examples

- The deck's invoice validation stack ends with a judge model asking "Is this a real invoice?" ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Spotify's background coding agent ran an LLM judge only after deterministic verifiers; it got the diff and the original prompt and looked for over-ambitious changes (refactors, disabled flaky tests); it vetoed about 25% of sessions and agents course-corrected about half the time, with no evals for the judge (December 2025). By March 2026 Spotify removed it as "too rigid" and relied on prompt verification steps plus CI ([[2026-11-30 Validation Engineering Research]]).
- Anthropic's research system: one LLM call scoring factual accuracy, citation accuracy, completeness, source quality and tool efficiency (0.0-1.0 plus pass/fail) was the most consistent and human-aligned setup ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- Warp's scorers are LLM-as-judge agents that inspect every factory run; benchmark correctness is also graded by LLM-as-judge, with human grading not yet built ([[2026-11-30 Warp Factories Talk]]).
- MAST provides an LLM-as-judge pipeline for multi-agent traces ([[2026-11-30 Orchestration Engineering Research]]).
- 12-Factor Agents (factor 8) lets you add an LLM judge between steps by owning control flow ([[2026-11-30 Graph Engineering Research]]).
- poteto names LLM-as-a-judge as one of the most popular ways to evaluate a skill: run the skill with an agent, have another agent score the transcript or output against a rubric, and repeat enough to tell whether the skill helps ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- [[Laurie Voss]] ([[Arize AI]]): "the last reviewer is production"; watching what code does there "with another model grading it, that is an eval" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

## Related Ideas

- [[Evaluation Engineering]]: judges as offline graders. [[Validation Engineering]]: judges as run-time vetoes.
- [[Code Review Agents]]: a judge specialised to code diffs, usually advisory.
- [[Error Analysis]]: tells you which failure types need a judge.

## Open Questions

- One judge or many? Anthropic's research system (June 2025) found one combined judge call most consistent ([[2025-06-13 How We Built Our Multi-Agent Research System]]); Anthropic's eval guide (January 2026) and Husain and [[Shreya Shankar|Shankar]] (September 2026) prefer one judge per dimension or failure type ([[2026-01-09 Demystifying Evals for AI Agents]]) ([[2026-09-18 AI Evals FAQ]]).
- Same model as judge? Husain and Shankar say the same model for task and judge is usually fine if it aligns with human labels ([[2026-09-18 AI Evals FAQ]]); research shows self-preference bias ([[2026-11-30 Validation Engineering Research]]); pstack wants a verifier on a different model family from the writer ([[2026-10-13 Modern AI Engineering Workbook]]).
- Run-time veto or advisory? Spotify removed its veto judge as "too rigid"; OpenAI keeps an advisory reviewer at 100k+ PRs per day. Inference (research notes): the difference may be design, diff-only with veto power vs repo access with advisory comments ([[2026-11-30 Validation Engineering Research]]).
- The deck puts a judge in the default validation stack ([[2026-11-03 AI Engineering Disciplines Deck]]); see [[Validation Engineering#Open Questions]].
