---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]"]
related: ["[[Software Factory]]", "[[Factory Metrics]]", "[[Sampled Review]]", "[[Inner Loop and Outer Loop]]", "[[Orchestration Engineering]]", "[[Loop Engineering]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Merge Queue]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents]
aliases: [Gas Town, Wheelhouse, Beads]
---

Practitioner behind Gas Town, an "agent factory" with a Mayor coordinator, and Wheelhouse, a cron-driven agent setup. Steve Yegge self-merges agent work and predicts human code review will be gone within a year.

## Details

- Gas Town (posts 1 to 5 Jan 2026): roles Overseer, Mayor, Polecats and Refinery, with a merge serialiser; 20 to 30 agents run at once; it keeps a human product manager and treats the system as an "Idea Compiler" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Gas Town costs about $100 per hour (DoltHub measurement) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Wheelhouse (Aug 2026): about 45 launchd/systemd units ("crons watch, models act"); ~175 commits per day, up to 250; megabatches of 120 to 150 ([[2026-10-13 Modern AI Engineering Workbook]]).
- Wheelhouse tokens: ~69B in Jul 2026 with 96% cache hits, ~$87k at list price, ~$2,800 actual; OSS maintenance merges ~88% of PRs, median ~15 h ([[2026-10-13 Modern AI Engineering Workbook]]).
- Review: agentic review and self-merge; predicts human review gone within a year ([[2026-10-13 Modern AI Engineering Workbook]]).
- Snyk found 241 vulnerabilities in Steve Yegge's game after an AI hardening pass ([[2026-10-13 Modern AI Engineering Workbook]]).
- Beads: asked about "the BEADS framework from Steve", [[Matt Pocock]] called it "another way to manage Kanban boards and issues" that he had not tried ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). Inference: this refers to Yegge's Beads; the source gives no surname or details.

## Relationships

- Gas Town is the "agent factory" lineage of [[Software Factory]] (Jan 2026, before StrongDM's term) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Gas Town's Mayor is a coordinator pattern in [[Orchestration Engineering]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- Wheelhouse is an outer-loop trigger example in [[Inner Loop and Outer Loop]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- One of four self-merging setups in [[Sampled Review]]; numbers in [[Factory Metrics]] ([[2026-10-13 Modern AI Engineering Workbook]]).
