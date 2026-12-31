---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]"]
related: ["[[Daksh Gupta]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[2026-09-30 The Death of the Code Review]]", "[[Code Review Agents]]", "[[Model Routing]]", "[[Agentic Search]]", "[[Computer Use]]", "[[Laurie Voss]]", "[[Eval Datasets]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[Claude Code]]", "[[Codex]]", "[[Model Context Protocol]]", "[[OpenCode]]", "[[Pi Coding Agent]]", "[[Agent Readiness]]", "[[Agent Sandboxing]]", "[[Evaluation Engineering]]", "[[Feature Map]]", "[[LLM Wiki]]", "[[Retrieval-Augmented Generation]]", "[[Theory of Constraints]]", "[[Token Efficiency]]", "[[Validation Engineering]]", "[[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]", "[[PostHog]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, companies]
aliases: [Greptile Inc]
---

Greptile is a company that builds agents to review and test pull requests with the full context of the codebase. Its co-founder [[Daksh Gupta]] says more than 1% of GitHub PRs go through it each day ([[2026-10-26 How to Build an AI Code Review Agent]]).

## Details

- Started in 2023 as a codebase-context company, teaching models to understand very large codebases, and became a code-validation company later; it targets bugs, logic errors and quality issues "primarily from the AI-generated code" ([[2026-10-26 How to Build an AI Code Review Agent]]).
- Customers on the slide: NVIDIA (the CUDA codebase), Coinbase (the wallet codebase), Scale, Vanta, Decagon, PostHog ([[2026-10-26 How to Build an AI Code Review Agent]]).
- Three selling points (slide "Why Greptile"): codebase context, "It runs your code", and "The right model for each task" ([[2026-10-26 How to Build an AI Code Review Agent]]):
  - Context: a crawled, indexed knowledge base of the codebase and a "living wiki" fed by reverts and incidents, telemetry, docs and tickets.
  - Running code: "dependency-rich sandboxes" (configurable VMs) where the customer's stack runs and a vision-capable browser agent tests user flows; four deployed engineers help customers set up dev boxes and flow maps.
  - Models: about 20 review subtasks, each with its own models; about 20% of spend on frontier models for the critical steps, smaller models for exploration and file reads; a small research team tunes the assignment.
- Evaluates its reviewer across a large corpus of PRs from many companies, which Gupta presents as its edge over internal reviewers ([[2026-10-26 How to Build an AI Code Review Agent]]).
- Helps for free companies whose needs are esoteric enough to build their own reviewer ([[2026-10-26 How to Build an AI Code Review Agent]]).
- [[Laurie Voss]]'s outside description (July 2026): Greptile "builds a graph of the whole repository" so the reviewer sees how a change lands in distant code ([[2026-09-30 The Death of the Code Review]]).

## Relationships

- [[Daksh Gupta]]: co-founder.
- One of the production reviewers in [[Code Review Agents]], next to CodeRabbit, Graphite, Cursor Bugbot and GitHub Copilot ([[2026-09-30 The Death of the Code Review]]).
- See also: [[Claude Code]], [[Codex]], [[Model Context Protocol]], [[OpenCode]], [[Pi Coding Agent]], [[Agent Readiness]], [[Agent Sandboxing]], [[Evaluation Engineering]], [[Feature Map]], [[LLM Wiki]], [[Retrieval-Augmented Generation]], [[Theory of Constraints]], [[Token Efficiency]], [[Validation Engineering]].

## Open Questions

- All figures (1% of GitHub PRs, 10% catch-rate gain from model inversion, –25 per PR for a naive reviewer) are Greptile's own statements, without method ([[2026-10-26 How to Build an AI Code Review Agent]]).
- Grep cost: Gupta's claim that grep is expensive sits against [[Braintrust]]'s small eval, where vector-only search used about 3x the tokens of agentic search for bug fixing ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). Greptile's index (flows, diagrams, file lists) is not the raw-chunk index Braintrust tested. See [[Agentic Search]].
- [[PostHog]], a logo on Greptile's customer slide, said in November 2026 it had dropped Greptile and CodeRabbit for its in-house reviewer ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
