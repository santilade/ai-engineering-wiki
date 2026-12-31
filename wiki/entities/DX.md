---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]"]
related: ["[[Justin Reock]]", "[[2026-09-30 The State of AI in Software Development]]", "[[Factory Metrics]]", "[[Agent Readiness]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[McKinsey]]", "[[Code Review Agents]]", "[[Theory of Constraints]]"]
supersedes: []
superseded_by: []
tags: [software-factories, metrics, developer-experience]
aliases: [getdx, DX Core 4, DX AI Measurement Framework, AI Measurement Framework, DeveloperXM]
---

DX (getdx.com) sells a developer-experience and engineering-productivity data platform and publishes quarterly reports on AI's impact on software development. It says the platform is built on the research behind DORA, SPACE and DevEx ([[2026-09-30 The State of AI in Software Development]]).

## Details

- Lineage, per its slide: DORA (2018), SPACE (2021), DevEx (2023), DX Core 4 (2024), AI measurement (2025) ([[2026-09-30 The State of AI in Software Development]]).
- Data: about 200,000 engineers at 400+ companies, combining system data (PRs, deployments, tool telemetry) with developer surveys (perceived delivery rate, maintainability, change confidence, incremental delivery) ([[2026-09-30 The State of AI in Software Development]]).
- Reports: quarterly "State of AI" and "AI impact" reports (a Q1 2026 report; a Q2 2026 report announced for July 2026) ([[2026-09-30 The State of AI in Software Development]]).

### AI Measurement Framework

- Three dimensions: utilization (daily and weekly active users, who uses what, how often, for which use cases), impact (the foundational metrics expected to move as utilization rises) and cost. Organizations usually mature from utilization to impact ([[2026-09-30 The State of AI in Software Development]]).
- Method: AI metrics say what is happening, core developer-experience and productivity metrics say whether it is working; compare cohorts of AI users on PR cycle time, PR size or review pushback ([[2026-09-30 The State of AI in Software Development]]). See [[Factory Metrics]].

### Agent experience

- The product's "AI effectiveness" view includes an "agent experience" score (how effectively engineers work with AI agents) built from the agents' own feedback, with friction areas such as output drifting from the goal, unhelpful steering and poor upfront context, and a breakdown of agent sessions by work type ([[2026-09-30 The State of AI in Software Development]]). See [[Agent Readiness]].

### Headline findings (Q3 2025 to Q2 2026)

- Deployment frequency rising; perceived delivery rate up about 4.5%; change failure rate more volatile per company; maintainability up almost 4% but change confidence down 6%; median PR size 44 → 72 lines; incremental delivery down 10%; median PR throughput gain 7.7%, no one at 2x ([[2026-09-30 The State of AI in Software Development]]). Details on [[Factory Metrics]].

## Relationships

- [[Justin Reock]] is Deputy CTO.
- Cited as one of three sources (with Stanford and GitClear) for the leader-laggard gaps on a Factory slide ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). See [[Agent Readiness]].
- Its findings overlap with and partly conflict with the [[2026-12-06 Faros AI Engineering Report 2026]], another vendor's telemetry study.
- See also: [[Code Review Agents]], [[Theory of Constraints]].

## Open Questions

- Vendor interest: DX sells the measurement it recommends, as Faros does ([[2026-09-30 The State of AI in Software Development]]).
- How DX's +7.7% median and "nobody hit 2x" fit Factory's +108.5% top quartile citing DX is unclear; see [[2026-09-30 The State of AI in Software Development#Open Questions]].
- [[McKinsey]]'s survey claim that the top 20 to 25% of companies see about 2x end to end (October 2026) sits against DX's "nobody hit 2x" on PR throughput ([[2026-11-08 What AI Coding Leaders Do Differently]]); see [[Factory Metrics#Open Questions]].
