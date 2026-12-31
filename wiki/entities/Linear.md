---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]", "[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]"]
related: ["[[2026-11-09 What Your Coding Agent Can't See in the Code]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[Issue Triage]]", "[[Code Review Agents]]", "[[Inner Loop and Outer Loop]]", "[[Cursor]]"]
supersedes: []
superseded_by: []
tags: [software-factories, issue-tracking, linear]
aliases: [Linear App, linear.app, Linear triage agent]
---

Linear is an issue tracker founded in 2019 that now calls itself "the product development system for teams and agents". Many sources in this wiki name a "Linear ticket" as the unit of work an agent picks up; its own engineers use it to carry product context from intake to merge ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).

## Details

- Founded around 2019 out of frustration with slow, buggy issue trackers: "the best craftspeople always invest in the highest quality tools" (Tom Moor) ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).
- Triage agent: labels, assigns, groups into themes, closes duplicates, routes, investigates and leaves enriched context (customers, logs, related decisions) on the issue; small bugs are fixed automatically ([[2026-11-09 What Your Coding Agent Can't See in the Code]]). See [[Issue Triage]].
- Internal review agent that compares PRs against product history (decisions, reverts, incidents), other PRs in the stack, the agent session and ownership; a "Review Guide" UI for human reviewers; a daily automation that turns merged-PR review feedback into AGENTS.md lessons ([[2026-11-09 What Your Coding Agent Can't See in the Code]]). See [[Code Review Agents]].
- Integrations as an agent trigger: at [[Cursor]] every new Linear ticket spawns a cloud agent, including auto-filed stale-feature-flag tickets ([[2026-04-28 Building Your Own Software Factory Cursor]]).

## Relationships

- Integrated with [[Cursor]] cloud agents ([[2026-04-28 Building Your Own Software Factory Cursor]]).
- Its approach is an example of moving context into the outer loop ([[Inner Loop and Outer Loop]]) ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).
