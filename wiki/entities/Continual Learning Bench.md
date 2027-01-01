---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]"]
related: ["[[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[Continual Learning]]", "[[Memory Engineering]]", "[[Agent Benchmarks]]", "[[Lance Martin]]", "[[Snorkel AI]]"]
supersedes: []
superseded_by: []
tags: [evals, continual-learning, benchmarks, agent-memory, software-factories]
aliases: [CL-Bench, Continual Learning Bench 1.0, CLBench]
---

Continual Learning Bench is an open-source benchmark for whether an AI system gets better across a sequence of related task instances. It was built by Parth Asawa (UC Berkeley) with Snorkel AI and UW collaborators, and it scores systems on reward, gain and cost ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]). Anthropic's [[Lance Martin]] used its database task to show memory gains in Claude models ([[2026-07-22 Claude for Long-Horizon Tasks]]).

## Details

- Design: tasks need headroom (not solvable from pre-training), shared latent structure across instances, and a learning signal in the environment (reward, errors, text feedback). Chaining existing benchmarks fails because their instances are independent ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).
- Metric: gain = stateful reward − stateless reward, from running each system twice (state kept vs reset before every instance), read with reward and cost on Pareto frontiers; cumulative reward alone confounds learning with base-model strength ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).
- Version 1.0 has six domains: blind spectrum monitoring (N=90), codebase adaptation (N=18), cohort studies (N=25), exploitable poker (N=120), database exploration (N=40, with a schema migration for concept drift) and sales prediction (N=12) ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).
- First leaderboard (July 2026): vanilla in-context learning with Claude Sonnet 4.6 ranked first, ahead of Claude Code, Mem0, an ICL notepad and Codex configurations, on reward and on the cost frontiers ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).
- Anthropic's runs on the database task (stateless → with memory store): June 2026, [[Fable]] 5 0.555 → 0.839, Opus 4.7 0.383 → 0.700, Sonnet 4.6 0.330 → 0.364 ([[2026-07-22 Claude for Long-Horizon Tasks]]); November 2026, Opus 5.5 0.655 → 0.838 and Opus 5 0.564 → 0.828 among others (Anthropic-reported) ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).

## Relationships

- Measures [[Continual Learning]]; results bear on [[Memory Engineering]] choices; one of the [[Agent Benchmarks]]. Funded in part by [[Snorkel AI]]'s open benchmarks grants and the Laude Institute's Slingshots program ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).

## Open Questions

- Managed memory vs plain context: Anthropic's slides show memory stores lifting Claude models on the database task, while the benchmark author's cross-domain leaderboard has vanilla ICL beating memory systems; the two compare different setups. The author grants his tasks are medium-horizon ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).
- The June and November Anthropic slides differ in their top row (Fable 5 vs Opus 5); see [[Continual Learning#Open Questions]].
