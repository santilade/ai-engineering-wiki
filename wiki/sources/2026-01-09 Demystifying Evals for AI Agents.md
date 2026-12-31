---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]"]
related: ["[[Anthropic]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Harness Engineering]]", "[[LangSmith]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Hamel Husain]]", "[[Agent Benchmarks]]", "[[Error Analysis]]", "[[2026-09-18 AI Evals FAQ]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[Shreya Shankar]]", "[[Agent Observability]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[Eval Datasets]]", "[[Braintrust]]", "[[Arize Phoenix]]", "[[Harbor]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evals, agents, llm-as-judge]
---

Anthropic engineering post (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe, 2026-01-09) on automated evals for agents during development: vocabulary, grader types, capability vs regression evals, per-agent-type advice, pass@k vs pass^k, and a roadmap ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).

## Key Points

### Why and what
- Without evals, teams get stuck in reactive loops and catch issues only in production; autonomy, many turns and state changes make agents harder to evaluate ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Vocabulary: task (inputs plus success criteria), trial (one attempt; run several because outputs vary), grader (scores one aspect, may hold several assertions), transcript/trace/trajectory (full record of a trial), outcome (final environment state, for example whether a reservation exists in the database), evaluation harness, agent harness (scaffold), evaluation suite ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- When you evaluate "an agent" you evaluate the harness and the model together ([[Harness Engineering]]) ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Manual testing and dogfooding go far, but at scale building without evals breaks down: no way to tell regressions from noise; evals also force teams to specify success and speed up adoption of new models ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).

### Graders
- Three grader types: code-based (string match, binary tests, static analysis, outcome and tool-call verification; fast, cheap, objective, brittle), model-based ([[LLM-as-Judge]]: rubrics, natural-language assertions, pairwise, reference-based, multi-judge consensus; flexible, non-deterministic, need human calibration), and human (gold standard, slow, expensive). Scoring can be weighted, binary or hybrid ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Prefer deterministic graders, use LLM graders where necessary and humans for validation; grade what the agent produced, not the path, because step-sequence checks are brittle; build partial credit; give LLM judges an "Unknown" option and grade each dimension with an isolated judge; make graders resistant to hacks ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Grading bugs can hide good performance: Opus 4.5 scored 42% on CORE-Bench until grading and task issues were fixed, then 95% ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).

### Eval kinds and agent types
- Capability evals start at a low pass rate and give a hill to climb; regression evals should pass at nearly 100%; saturated capability evals can "graduate" into the regression suite ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Coding agents: deterministic tests are natural; transcript grading (code-quality heuristics, rubric model graders) adds signal; unit tests plus an LLM rubric is typical ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Conversational agents: evaluate end-state outcomes and interaction quality, often with a second LLM simulating the user (tau-bench, tau2-bench) ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Research agents: combine groundedness, coverage and source-quality checks; calibrate LLM rubrics often against expert human judgment ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Computer-use agents: run in real or sandboxed environments and check outcome state, for example backend verification that an order was placed ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Non-determinism: pass@k (at least one success in k trials) rises with k; pass^k (all k succeed) falls with k; use pass@k when one success matters, pass^k when consistency matters ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).

### Roadmap
- Start early with 20-50 simple tasks drawn from real failures (manual checks, bug trackers, support queues); write unambiguous tasks with reference solutions (0% pass@100 usually signals a broken task); build balanced sets that test when a behavior should and should not occur ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Isolate trials in clean environments; shared state causes correlated failures or inflated scores (Claude once used git history from earlier trials) ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Read transcripts to confirm graders work, watch for saturation, and give suites clear ownership (an evals team owns infrastructure; domain experts and product teams contribute tasks) ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- The authors recommend [[Evaluation Engineering|Eval-Driven Development]]: build evals for planned capabilities before agents can do them, then iterate ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Automated evals are one layer next to production monitoring, A/B testing, user feedback, manual transcript review and human studies; like the Swiss Cheese Model, layers catch what one misses ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).
- Appendix frameworks: [[Harbor]], Braintrust, [[LangSmith]], Langfuse, [[Arize Phoenix]]/AX; frameworks are only as good as the tasks run through them ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).

## Entities

- [[Anthropic]], [[LangSmith]] ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).

## Concepts

- [[Evaluation Engineering|Agent Evaluation]], [[LLM-as-Judge]], [[Evaluation Engineering|Eval-Driven Development]], [[Harness Engineering]] ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]).

## Notable Quotes

- "When we evaluate “an agent,” we’re evaluating the harness and the model working together." ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]])
- "In reality, 20-50 simple tasks drawn from real failures is a great start." ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]])
- "A good task is one where two domain experts would independently reach the same pass/fail verdict." ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]])
- "As a rule, we do not take eval scores at face value until someone digs into the details of the eval and reads some transcripts." ([[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]])

## Open Questions

- This post recommends eval-driven development; [[2026-09-18 AI Evals FAQ]] advises against it except for known constraints. See [[Evaluation Engineering|Eval-Driven Development]].
- This post advises an isolated judge per dimension; [[2025-06-13 How We Built Our Multi-Agent Research System]] found one LLM call scoring all rubric criteria most consistent.
