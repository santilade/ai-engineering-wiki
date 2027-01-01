---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]"]
related: ["[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Zubin Aysola]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[Harness Engineering]]", "[[Automatic Prompt Optimization]]", "[[Arize AI]]", "[[Claude Code]]", "[[Andrej Karpathy]]", "[[Agent Sandboxing]]", "[[Agent Benchmarks]]", "[[Data Flywheel]]", "[[Braintrust]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[CoreWeave]]", "[[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]"]
supersedes: []
superseded_by: []
tags: [evals, self-hosting, companies, observability]
aliases: [W&B, WandB, wandb, W&B Weave, Weave, Weave for Agents, ARIA, CoreWeave ARIA, WBAF, WandB Agent Factory, W&B Agent Factory, WBAgent, WB Agent]
---

Machine-learning experiment-tracking company whose platform includes W&B Weave, an observability and evaluation product for LLM applications and agents, and ARIA ("AI Research & Iteration Agent"), an agent inside the platform that W&B now uses to help improve itself ([[2026-09-26 How We Built an Agent That Improves Itself]]). Its 2026 slides carry CoreWeave branding and call the agent "CoreWeave ARIA".

## Details

### Weave

- W&B Weave for Agents (generally available as of July 2026, vendor description): "Observability and continuous improvement for production agents"; production agents "learn and improve from real-world experience"; a "full improvement loop from context and harness engineering to model training"; coding agents such as [[Claude Code]] "can connect to Weave at runtime and run autonomous iteration cycles" ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- The demo shows Agents, Conversations, Spans and Signals views; per-conversation metadata (turns, tool calls, tokens, cost, time); an "Add to dataset" action on a trace; Evaluations and a Nightly CI traces view; and W&B Reports that ARIA writes ([[2026-09-26 How We Built an Agent That Improves Itself]]). See [[Agent Observability]].

### ARIA

- ARIA (public preview as of July 2026, vendor description): "Turn on self-improvement loops" as an always-on research partner that runs experiments and improves models and agents; creates custom visualizations; analyzes runs for insights "in minutes instead of digging for hours" ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- The production ARIA agent ran on gpt-5.5 in the demo; demos at the same event had it train models on H200s on CoreWeave infrastructure and run autoresearch for [[Andrej Karpathy]]'s nanochat ([[2026-09-26 How We Built an Agent That Improves Itself]]).

### WBAF, the offline benchmark

- The W&B Agent Factory (WBAF) runs "the literal production WBAgent against live W&B & Weave, inside throwaway sandboxes", with 886 benchmark tasks, 29 eval suites, 10 scorer types and prod-identical code kept in sync by a 4-hourly re-clone; production misses (and wins) become tasks, and a candidate ships as a PR into `wandb/core` ([[2026-09-26 How We Built an Agent That Improves Itself]]). See [[Self-Improvement Loop]], [[Eval Datasets]], [[Harness Engineering]].
- Tracks GEPA judge-optimization runs in Agenta's workshop notebook (`wandb_project="judge-the-judge"`, April 2026) ([[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]).

## Relationships

- [[Zubin Aysola]] is a senior software engineer on Weave ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- Competes in agent observability and evals with [[Arize AI]] (Inference: both sell trace-based eval platforms; no source compares them).
- See also: [[2026-06-18 The Production AI Playbook]], [[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]].
- Owned by [[CoreWeave]]: "we bought Weights and Biases about a year back" (Sitanshu Gupta, CoreWeave, July 2026); CoreWeave's GLM inference is listed on OpenRouter under the W&B brand ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).

## Open Questions

- The slides pair W&B and CoreWeave logos and name the agent "CoreWeave ARIA" ([[2026-09-26 How We Built an Agent That Improves Itself]]); the corporate relationship is not stated in the source (Inference, general knowledge: CoreWeave acquired W&B in 2025).
  - Answered (2026-12-31): a CoreWeave speaker confirms the acquisition ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).
