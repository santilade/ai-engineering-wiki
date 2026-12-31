---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-04-36.jpg]]", "[[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-12-02.jpg]]", "[[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-13-44.jpg]]", "[[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]"]
related: ["[[Jess Wang]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[Evaluation Engineering]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Arize AI]]", "[[LangSmith]]", "[[Weights & Biases]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Langfuse]]", "[[Arize Phoenix]]", "[[Phil Hetzel]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[Self-Improvement Loop]]", "[[Hossein Niazmandi]]", "[[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]", "[[Hybrid Search]]", "[[Claude Code]]", "[[Agentic Search]]", "[[Retrieval-Augmented Generation]]", "[[2026-04-30 Replacing 12K LoC With a 200 LoC Skill]]"]
supersedes: []
superseded_by: []
tags: [evals, observability, companies]
aliases: [BrainTrust, Brain Trust, braintrust.dev, Braintrust SDK]
---

Braintrust (braintrust.dev) is an AI evals and observability company: its platform runs experiments (a dataset, a task and scorers), compares them, and collects production traces and logs through its SDK ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). Most of what the wiki knows about its products comes from its own staff, developer advocate [[Jess Wang]], head of solution engineering [[Phil Hetzel]] and West solution engineering lead [[Hossein Niazmandi]], so product descriptions here are vendor descriptions.

## Details

### Products shown in Jess Wang's talk (World's Fair 2026, vendor description)

- **Experiments**: each configuration of dataset, task and scoring is one experiment; a comparison view puts two experiments side by side (the screenshot compares "Vector Search" with "Agent Search") with green and red improvement and regression indicators, and lets you drill into the test cases that changed ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- **Scorers**: LLM-judge scorers with choice scores (a `BrandAlignment` judge on GPT-5 mini mapping Y to 1 and N to 0), and code scorers such as `test_passed`, shown as score spans in the trace tree with "+ Dataset" and "Flag for review" actions ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- **Natural-language queries** over traces and experiments ("summarize my experiments", "highlight the problems", "which experiment performed the best"), in the UI (the slide titles it "Loop") or through a CLI and an MCP server ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- **Observability**: wrap application code with the Braintrust SDK to send production logs, then monitor them and build dashboards; Wang calls it Braintrust's "last pillar" ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- Nested traces for subprocess agents: passing parent span IDs to [[Claude Code]] subprocesses through environment variables made every turn, LLM call and shell command appear under the experiment's trace ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-04-36.jpg]]

### Eval maturity talk (Phil Hetzel, AI Engineer Europe 2026, vendor description)

- Hetzel calls Braintrust "an agent quality company" whose two main contributions are evals (gaining confidence before production) and observability (staying confident in production), which it treats as "very much the same problem" from a systems view ([[2026-05-27 The Maturity Phases of Running Evals]]).
- "The flywheel" is Braintrust's internal name for its loop: Observe (log every input, output, trace and failure), Analyze (find patterns), Evaluate (turn failure patterns into new eval cases), Improve (hill-climb, ship, repeat). The slide's "With Braintrust" box claims one platform for both pillars, production traces becoming eval datasets and quality improving with every deployment (vendor claims) ([[2026-05-27 The Maturity Phases of Running Evals]]). See [[Self-Improvement Loop]].

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-12-02.jpg]]

- Products shown: a built-in human annotation view with thumbs up or down and a justification field, which users can "live code" to fit their domain, and a prompt playground (vendor description) ([[2026-05-27 The Maturity Phases of Running Evals]]).
- Braintrust was a platinum sponsor of AI Engineer Europe 2026, with WorkOS and OpenAI (sponsor slide) ([[2026-05-27 The Maturity Phases of Running Evals]]).

### Eval platform talk (Hossein Niazmandi, World's Fair 2026, vendor description)

- [[Hossein Niazmandi]] argues that an eval platform is a systems problem, not "a UI on a spreadsheet": teams pass through spreadsheets, a vibe-coded UI, experiment tools for PMs and SMEs, and a production flywheel, and at the last stage agent traces outgrow typical warehouses. The talk is Braintrust's build-vs-buy case ([[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]).
- Architecture "Before Brainstore" (slide): incoming traces went to Postgres and an open-source warehouse, queried through BTQL, an abstraction layer Braintrust built for querying trace data, with DuckDB in the browser. The talk does not describe Brainstore itself ([[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]).
- Its comparison slide puts AI traces at up to 100k spans/sec, 10 MB traces (p90 "MB → GB") and fields of 1 MB+, against 10-100 KB traces in traditional observability (vendor figures, no measurement cited) ([[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-13-44.jpg]]

- Product claims: the platform "can surface these insights automatically", running inference over logged traces to find "unknown unknowns" such as silent failures or users repeating a request; a topic view clusters a customer-service agent's traces by share. Coding agents can drive it headlessly, shown as Claude Code loading a `bt-eval-workflow` skill. No method or accuracy figure is given (vendor claims) ([[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]).
- The same Observe → Analyze → Eval → Improve flywheel slide as Hetzel's talk, with the same "With Braintrust" box ([[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]).

### Mentions elsewhere

- [[Anthropic]]'s agent-eval guide lists Braintrust among eval frameworks with Harbor, [[LangSmith]], [[Langfuse]] and [[Arize Phoenix]]/AX ([[2026-01-09 Demystifying Evals for AI Agents]]).
- [[Matt Pocock]]'s software-factory skill lists it as an LLM-tracing option with [[Langfuse]], Phoenix and LangSmith ([[2026-11-27 Matt Pocock Skills Repository]]).
- Braintrust was a sponsor of the AI Engineer World's Fair 2026 (sponsor slide) ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- Used by [[Cursor]]'s David Gomes for worktree-skill evals (experiment analysis grouped by agent model); he found writing them with an agent "super super easy" ([[2026-04-30 Replacing 12K LoC With a 200 LoC Skill]]).

## Relationships

- [[Jess Wang]]: developer advocate.
- [[Phil Hetzel]]: head of solution engineering; leads the team that helps customers get value from the platform ([[2026-05-27 The Maturity Phases of Running Evals]]).
- [[Hossein Niazmandi]]: leads solution engineering for the West ([[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]).
- Its CEO, named only as Ankur in the talk, picks topics for the team to eval from posts he reads ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- Peers in trace-based evals: [[Arize AI]], [[Langfuse]], [[LangSmith]], [[Weights & Biases]] (Weave). Inference: no source in the wiki compares them.
- See also: [[Agentic Search]], [[Retrieval-Augmented Generation]].
