---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.22.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.57.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.24.33.png]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Factory Benchmarks]]", "[[Run Record]]", "[[Retrospective Loop]]", "[[Agent Verification]]", "[[Skill Evals]]", "[[AI Engineering Disciplines]]", "[[Code Review Agents]]", "[[Sampled Review]]", "[[Software Factory]]", "[[Warp Factories]]", "[[ai-code-review]]", "[[Factory Project]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Retrieval-Augmented Generation]]", "[[Warp]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Project Readiness]]", "[[Qwen]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, llm-judge, metrics]
aliases: [Online Evals, Evaluation Engineering, Scorers, Scores, LLM Judge, LLM-as-a-Judge]
---
Agent evaluation scores agent runs, offline over replayed cases or online over every production run, to tell whether a change to any layer of the system helped. In the vault owner's factory POC plan (deck, 2026-11-25) it takes the form of scorers (code checks, an LLM judge on a different model than the author, and a person grading a sample) that grade each [[Run Record]] ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]], [[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).

## Explanation

- Layer 11 of the [[AI Engineering Disciplines]]. Validation checks one output live; evaluation replays hundreds of cases offline, scores them and shows whether a change helped. Evals sit on top of everything and decide which other layer to touch next ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- Symptom of a missing evaluation layer: you cannot tell whether the last change helped ([[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).

### Scorers in a factory

- Three scorer kinds in the vault owner's deck (2026-11-25), proposed for the factory POC: code (fixed checks, for example the tests of the merged MR), an LLM judge that uses a different model than the author, and a person who grades a sample, which also checks the judge ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).
- In the Stage 3 design (2026-11-14), the same scorer grades real runs and benchmark runs ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]). See [[Factory Benchmarks]].
- In the factory POC (as of 2026-11-22), a judge on the same model as an author is recorded as `judge_is_author` ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- Warp calls them "scores", online evals: a set of agents looks at every run and uses LLM-as-a-judge to decide whether the run was good. Human grading "makes total sense" but is not built yet ([[2026-11-28 Warp Cloud Software Factories Talk#Scores (Online Evals)]]).
- Warp argues grading many runs is more efficient with agents than with people ([[2026-11-28 Warp Cloud Software Factories Talk#Scores (Online Evals)]]).

## Examples

- Warp's Redundant Tests scorer judges whether the implementation agent's final test diff has redundant or trivial tests, "a common failure mode"; each scoring run costs about $0.15-0.43. Other scorers: Change Requested, Slack MCP Reply, Computer-Use Ask ([[2026-11-28 Warp Cloud Software Factories Talk#Scores (Online Evals)]]).
- Dashboard prototype (2026-11-28): code checks (tests pass, lint clean, changes requested), AI judges (redundant tests, plan not followed, spec completeness, verification evidence per acceptance criterion) and a grade by a person, plus an "AI judge agreement with people" panel ([[2026-11-28 Factory Dashboard Design#Scores]]).
- The [[Factory Project]] POC's built code scorers (as of 2026-11-22) include `plan-parts`, `spec-criteria-checkable`, `tickets-no-overlap`, `tickets-small`, `mr-description`, `mr-outcome` and `tokens-under-budget` ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- AI code review: offline precision and recall per reviewer on saved cases; online, resolved vs dismissed comments per lane, silent-run rate and reply sentiment ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]).
- Kitchen POC plan (as of 2026-10-16) for the review-quality loop: a weekly pipeline classifies each [[ai-code-review]] finding as fixed, dismissed or contradicted and reports precision, miss rate, revert rate and spend per merged MR; its numbers gate the first [[Sampled Review]] tier ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).
- RAG agent: an offline RAGAS set (faithfulness, context precision and recall, factual correctness) ([[2026-10-08 AI Engineering Disciplines#Example 1: contract management (slide 14)]]).
- ai-code-review improvement loop (as of 2026-11-20): it archives CI review artifacts with a code snapshot at head, renders a window report, runs a blind audit and a verifier audit, and drafts eval cases that a person reviews ([[2026-11-20 AI Code Review Repo Docs Snapshot#Improvement Loop]]). See [[ai-code-review]].
- ai-code-review size note (as of 2026-11-20): from 400 added lines, large above 1,000 added lines or 50 files ([[2026-11-20 AI Code Review Repo Docs Snapshot#Posting and the Review Comment]]).
- POC lesson (factory `assess-project`, as of 2026-11-22): a quote check shows where a judged claim points, not that the judgment is right, so code checks each claim and a verifier session tries to refute each judged suggestion; scores still need a comparison with a person on real repos before they steer work ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).
- POC lesson (ai-code-review, 2026-11-20 to 2026-11-25): recall is measured on planted-bug MRs (bugs hidden in a real feature of at least 1,500 lines, answer key outside the repo, 3 repeats, no prior review); on the first case `develop` missed 4 of 9 bugs and the diff-in-prompt branch missed 5 at about 1.7 times the review time (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Recall Measured With Planted Bugs]]).
- POC preference (ai-code-review, 2026-11-20 and 2026-11-24): review quality is the main KPI, server load the constraint and review time the slack; a redesign is judged on misses and time together (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Review Quality Is the Main KPI]]).
- POC choice (ai-code-review, 2026-11-20): the verifier stays on [[Qwen]] 3.6 with a better prompt instead of a cross-family model; its score on 30 agent-made labels with no hold-out set rose from 10.5-12 to 19.5-21.5, while the judge and audits run on DeepSeek, so the judge still uses another model family (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Verifier Stays on Qwen 3.6]]).

## What to measure

- The workbook's measurement gap: no practitioner publishes incident rate or token cost per PR. A new factory should instrument from day one: merge rate by task size, revert rate vs a human baseline, judge-veto and course-correction rates, review-comment acceptance, token spend per merged PR ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]).
- Tests are a weak oracle: METR found roughly half of SWE-bench-passing AI PRs would not be merged by maintainers ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]). See [[Agent Verification]].

## Related Ideas

- [[Retrospective Loop]]: reads low scores and turns them into proposals.
- [[Skill Evals]]: evaluation of one skill rather than of whole runs.
