# Demystifying evals for AI agents

- URL: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Author / org: Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares and Jiri De Jonghe, Anthropic (Engineering)
- Published: 2026-01-09
- Fetched: 2026-11-29

## Key points
- Without evals, teams get stuck in reactive loops, catching issues only in production. Agent capabilities (autonomy, many turns, state changes) make agents harder to evaluate. The post focuses on automated evals run during development without real users.
- Vocabulary: task (inputs plus success criteria), trial (one attempt; run several because outputs vary), grader (scores one aspect, may contain several assertions), transcript/trace/trajectory (full record of a trial), outcome (final environment state, for example whether a reservation exists in the database), evaluation harness, agent harness (scaffold), and evaluation suite.
- When you evaluate "an agent" you evaluate the harness and the model together.
- Teams get far with manual testing and dogfooding, but once an agent scales, building without evals breaks down: no way to tell real regressions from noise. Evals also force teams to specify success, resolve spec ambiguity, and speed up adoption of new models.
- Three grader types: code-based (string match, binary tests, static analysis, outcome and tool-call verification; fast, cheap, objective, but brittle), model-based (rubrics, natural-language assertions, pairwise, reference-based, multi-judge consensus; flexible but non-deterministic and need human calibration), and human (gold standard but slow and expensive). Task scoring can be weighted, binary or hybrid.
- Capability evals start at a low pass rate and give a hill to climb; regression evals should pass at nearly 100%. Saturated capability evals can "graduate" into the regression suite.
- Coding agents: deterministic graders (tests) are natural; grading the transcript (code-quality heuristics, rubric-based model graders) adds signal. In practice, unit tests plus an LLM rubric are typical.
- Conversational agents: evaluate end-state outcomes and interaction quality, often with a second LLM simulating the user (as in tau-bench and tau2-bench).
- Research agents: quality is relative to the task; combine groundedness, coverage and source-quality checks, and calibrate LLM rubrics frequently against expert human judgment.
- Computer use agents: run in real or sandboxed environments and check outcome state (for example, backend verification that an order was placed).
- Non-determinism: pass@k (at least one success in k trials) rises with k; pass^k (all k trials succeed) falls with k. Use pass@k when one success matters, pass^k when consistency matters.
- Roadmap: start early with 20-50 simple tasks drawn from real failures; start from manual checks, bug trackers and support queues; write unambiguous tasks with reference solutions (0% pass@100 usually signals a broken task); build balanced sets that test both when a behavior should and should not occur.
- Harness: trials must be isolated in clean environments; shared state causes correlated failures or inflated scores (Claude once used git history from earlier trials).
- Graders: prefer deterministic graders, use LLM graders where necessary, humans for validation. Grade what the agent produced, not the path, because step-sequence checks are brittle. Build partial credit. Give LLM judges an "Unknown" way out and grade each dimension with an isolated judge. Make graders resistant to hacks.
- Grading bugs can hide good performance: Opus 4.5 scored 42% on CORE-Bench until grading and task issues were fixed, then 95%.
- Read transcripts to confirm graders work and failures seem fair; watch for capability eval saturation; give eval suites clear ownership (dedicated evals team for infrastructure, domain experts and product teams contribute tasks).
- The authors recommend eval-driven development: build evals for planned capabilities before agents can do them, then iterate.
- Automated evals are one layer next to production monitoring, A/B testing, user feedback, manual transcript review and systematic human studies; like the Swiss Cheese Model, combining layers catches what one misses.
- Appendix lists eval frameworks (Harbor, Braintrust, LangSmith, Langfuse, Arize Phoenix/AX); frameworks are only as good as the eval tasks run through them.

## Quotes
- "An evaluation (“eval”) is a test for an AI system: give an AI an input, then apply grading logic to its output to measure success."
- "When we evaluate “an agent,” we’re evaluating the harness and the model working together."
- "Agent evaluations typically combine three types of graders: code-based, model-based, and human."
- "In reality, 20-50 simple tasks drawn from real failures is a great start."
- "A good task is one where two domain experts would independently reach the same pass/fail verdict."
- "So as not to unnecessarily punish creativity, it’s often better to grade what the agent produced, not the path it took."
- "As a rule, we do not take eval scores at face value until someone digs into the details of the eval and reads some transcripts."
- "The most effective teams combine these methods: automated evals for fast iteration, production monitoring for ground truth, and periodic human review for calibration."
