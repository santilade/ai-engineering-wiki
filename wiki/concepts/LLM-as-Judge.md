---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]"]
related: ["[[Evaluation Engineering]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Error Analysis]]", "[[Factory Benchmarks]]", "[[Hamel Husain]]", "[[LangSmith]]", "[[Spotify Honk]]", "[[Warp Factories]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Warp Factories Talk]]", "[[Self-Improvement Loop]]", "[[Loop Engineering]]", "[[Skill Evals]]", "[[Guides and Sensors]]", "[[Shreya Shankar]]", "[[Helios vs Warp Factories]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Arize AI]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Philipp Schmid]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Warp Skill Doctor]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]"]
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
- [[Philipp Schmid]] (Google DeepMind, July 2026) on skill evals: most checks can be regex over the produced code or trace (slide: about 90%), cheap enough to rerun on every model release; a judge only for what regex cannot capture (code style, design quality, tone), with Pydantic structured output for boolean pass/fail and numeric grades, the prompt and artifact passed with an explicit rubric, used selectively to control API cost. Google DeepMind's skill evals pair script validators with judge expectations such as "Agent did NOT expose secrets in plain text CLI args" ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Skill Evals]].
- [[Laurie Voss]] ([[Arize AI]]): "the last reviewer is production"; watching what code does there "with another model grading it, that is an eval" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- [[Ben Holmes]] ([[Warp]], Oct 2026): a scorer is a markdown rubric "like a specialized skill definition". The efficiency rubric has four labels (highly efficient 1, mostly efficient 0.8, mostly inefficient 0.4, highly inefficient 0.2) with the pass line between 0.8 and 0.4; it scores against "what a competent engineer with the same tools would have needed", counts a mistake that better tooling, a skill or a check would have prevented, and weights routine overhead beyond one run because it "recurs on every future conversation until a skill or rule fixes the pattern". "It's more of an art than a science"; start with a couple of bullet points ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

- [[Anthropic]]'s run-time evaluator (May 2026): "Tuning a standalone evaluator to be skeptical is tractable. Making a generator self-critical is not." Out of the box Claude was "a really, really bad general QA agent" with the sycophancy and generosity bias of LLM-as-judge systems ("fix it later, might take 2 weeks"); a harsh prompt tuned from read traces, a four-criterion rubric with few-shot calibration and 27 granular contract criteria fixed it ("vague criteria, ... vague critiques"). The evaluator sees only the output, never the generator's trace, so the generator's self-deception does not leak in ([[2026-05-18 Build Agents That Run for Hours]]). See [[Generator-Evaluator Loop]].

## Related Ideas

- [[Evaluation Engineering]]: judges as offline graders. [[Validation Engineering]]: judges as run-time vetoes.
- [[Code Review Agents]]: a judge specialised to code diffs, usually advisory.
- [[Error Analysis]]: tells you which failure types need a judge.

## Open Questions

- One judge or many? Anthropic's research system (June 2025) found one combined judge call most consistent ([[2025-06-13 How We Built Our Multi-Agent Research System]]); Anthropic's eval guide (January 2026) and Husain and [[Shreya Shankar|Shankar]] (September 2026) prefer one judge per dimension or failure type ([[2026-01-09 Demystifying Evals for AI Agents]]) ([[2026-09-18 AI Evals FAQ]]).
- Same model as judge? Husain and Shankar say the same model for task and judge is usually fine if it aligns with human labels ([[2026-09-18 AI Evals FAQ]]); Anthropic's evaluator is Claude grading Claude and relies on a separate context and a skeptical prompt rather than a different model ([[2026-05-18 Build Agents That Run for Hours]]); research shows self-preference bias ([[2026-11-30 Validation Engineering Research]]); pstack wants a verifier on a different model family from the writer ([[2026-10-13 Modern AI Engineering Workbook]]).
- Run-time veto or advisory? Spotify removed its veto judge as "too rigid"; OpenAI keeps an advisory reviewer at 100k+ PRs per day. Inference (research notes): the difference may be design, diff-only with veto power vs repo access with advisory comments ([[2026-11-30 Validation Engineering Research]]).
- The deck puts a judge in the default validation stack ([[2026-11-03 AI Engineering Disciplines Deck]]); see [[Validation Engineering#Open Questions]].
- Graded labels or binary? Holmes' rubrics use four graded labels collapsed to pass/fail at a threshold, and one grading run scores all criteria for a conversation ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]); this sits between the deck's scores and Husain and Shankar's binary, one-judge-per-failure advice ([[2026-09-18 AI Evals FAQ]]).
