---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]"]
related: ["[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Anthropic]]", "[[LangChain]]", "[[Claude Managed Agents]]", "[[Claude Tag]]", "[[Brain and Hands Separation]]", "[[Memory Engineering]]", "[[Offline Memory Consolidation]]", "[[Bitter Lesson]]", "[[Graph Engineering]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[Generator-Evaluator Loop]]", "[[Harness Engineering]]", "[[Long-Running Agents]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[2026-08-12 Lessons from Studying Every Memory System]]", "[[Continual Learning Bench]]", "[[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, anthropic]
aliases: [rlancemartin, R. Lance Martin]
---

Lance Martin is a Member of Technical Staff at [[Anthropic]] on the Claude Platform, working on [[Claude Managed Agents]] and the claude-api skill in [[Claude Code]]. Before Anthropic he was on the early team at [[LangChain]], and before that he worked on vision for self-driving cars (Uber ATG, Ike, Nuro); he has a PhD from Stanford ([[2026-07-22 Claude for Long-Horizon Tasks]]).

## Details

- June 2026 World's Fair talk "Towards asynchronous agents": four harness themes for long-horizon Claude agents: decouple brain and hands around an append-only session, verify in a separate context, self-learning with in-band memory plus offline dreaming, and org-level harnesses such as [[Claude Tag]] ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Brain and Hands Separation]], [[Generator-Evaluator Loop]], [[Offline Memory Consolidation]].
- He ran the experiments shown in that talk himself: a parameter-golf verifier loop on Managed Agents with Outcomes, Continual Learning Bench runs across Claude models, and "a lot of games of Pokémon with Claude" to find the dreaming example ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Author of Anthropic's post "The components of agent memory" (2026-11-06), which splits agent memory into transcripts, memory notes, memory representations and injected context ([[2026-11-30 Memory Engineering Research]]). See [[Memory Engineering]].
- Bitter-lesson stance: his 2024 research workflow's fixed structure could not use tool calling or MCP and gave disjoint reports, hence "make structure easy to remove" (blog post, July 2025) ([[2026-11-30 Graph Engineering Research]]); in 2026 he applies the same view to memory: "Don't give it a prescribed memory schema" ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Bitter Lesson]].
- Links: X @RLanceMartin, website rlancemartin.github.io ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- November 2026 Code Summit keynote "Exploring Claude's frontier": 1,000 [[Fable]] 5.2 agents formalized Fermat's Last Theorem in Lean in about 30 hours with only Git and a database, and memory results (CL-Bench across models, Pokémon memory directories, dreaming that fixes poisoned notes and builds wikis) ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).

## Relationships

- Works at [[Anthropic]] on [[Claude Managed Agents]] ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Formerly early team at [[LangChain]] ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- See also: [[Harness Engineering]], [[Long-Running Agents]].
- See also: [[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]].

## Open Questions

- The wiki's [[2025-07-02 LangChain Context Engineering for Agents]] post is credited to "The LangChain Team"; whether Martin wrote it is not stated in the sources.
