---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]"]
related: ["[[Cognition]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[Multi-Agent Systems]]", "[[Factory Metrics]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people]
aliases: [Walden]
---

Walden Yan is a co-founder and the chief product officer of [[Cognition]], which makes the coding agent Devin ([[2026-11-18 40x More Merged PRs at Cognition]]). He wrote Cognition's posts on multi-agent design (June 2025, April 2026) and in November 2026 described how Cognition runs its own engineering as a software factory ([[2025-06-12 Don't Build Multi-Agents]]; [[2026-11-30 Orchestration Engineering Research]]).

## Details

- "Don't Build Multi-Agents" (2025-06-12): share full agent traces, not only messages; actions carry implicit decisions; prefer a single-threaded linear agent; context engineering is the #1 job of agent builders ([[2025-06-12 Don't Build Multi-Agents]]). See [[Multi-Agent Systems]], [[Context Engineering]].
- "Multi-Agents: What's Actually Working" (2026-04-22): multi-agent setups work when extra agents add intelligence while "writes stay single-threaded"; agent swarms are "mostly a distraction" ([[2026-11-30 Orchestration Engineering Research]]).
- AI Engineer Code Summit talk (posted 2026-11-18): Cognition's merged PRs grew 40.4x in a year against 2.7x R&D headcount; self-driving PRs by default, pods of two or three engineers with vertical ownership, work run from Slack on local, hourly-rebuilt test VMs, agents that analyse past sessions to improve the factory, and "jobs, not tasks" for agents ([[2026-11-18 40x More Merged PRs at Cognition]]). See [[Software Factory]], [[Factory Metrics]].

## Relationships

- Co-founder and CPO of [[Cognition]] ([[2026-11-18 40x More Merged PRs at Cognition]]).

## Open Questions

- His talk speaks of pods given "swarms of agents" (02:32), while his April 2026 post called agent swarms "mostly a distraction" ([[2026-11-18 40x More Merged PRs at Cognition]]; [[2026-11-30 Orchestration Engineering Research]]). Inference: the talk means many parallel sessions on separate tasks.
