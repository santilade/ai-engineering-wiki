---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]", "[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]", "[[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]"]
related: ["[[2026-11-09 What Your Coding Agent Can't See in the Code]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[Issue Triage]]", "[[Code Review Agents]]", "[[Inner Loop and Outer Loop]]", "[[Cursor]]", "[[2026-04-21 Taste and Craft with Tuomas Artman]]", "[[Taste]]", "[[Product Engineer]]", "[[AI Product Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, issue-tracking, linear, product]
aliases: [Linear App, linear.app, Linear triage agent]
---

Linear is an issue tracker founded in 2019 that now calls itself "the product development system for teams and agents". Many sources in this wiki name a "Linear ticket" as the unit of work an agent picks up; its own engineers use it to carry product context from intake to merge ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).

## Details

- Founded around 2019 out of frustration with slow, buggy issue trackers: "the best craftspeople always invest in the highest quality tools" (Tom Moor) ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).
- Triage agent: labels, assigns, groups into themes, closes duplicates, routes, investigates and leaves enriched context (customers, logs, related decisions) on the issue; small bugs are fixed automatically ([[2026-11-09 What Your Coding Agent Can't See in the Code]]). See [[Issue Triage]].
- Internal review agent that compares PRs against product history (decisions, reverts, incidents), other PRs in the stack, the agent session and ownership; a "Review Guide" UI for human reviewers; a daily automation that turns merged-PR review feedback into AGENTS.md lessons ([[2026-11-09 What Your Coding Agent Can't See in the Code]]). See [[Code Review Agents]].
- Integrations as an agent trigger: at [[Cursor]] every new Linear ticket spawns a cloud agent, including auto-filed stale-feature-flag tickets ([[2026-04-28 Building Your Own Software Factory Cursor]]).

### Quality practices (Tuomas Artman, April 2026)

- Co-founder and CTO Tuomas Artman: Linear still thinks through every feature, says no to many requests, and groups requests to a root problem before designing one solution; AI summarizes and groups but "it still takes time to figure out what the right thing is" ([[2026-04-21 Taste and Craft with Tuomas Artman]]).
- About 10% of incoming bugs are fixed by a single-shot agent whose PR lands with no engineer involved, expected to approach 100% within a few years (self-reported) ([[2026-04-21 Taste and Craft with Tuomas Artman]]).
- Zero-bug policy: agents assign each reported bug at once to whoever created it or owns the area, and it becomes that engineer's first task; after a three-week feature freeze to reach zero, bugs are fixed within seven days, usually in two or three hours (self-reported) ([[2026-04-21 Taste and Craft with Tuomas Artman]]).
- Quality Wednesdays: each engineer shows one self-found quality fix weekly; it began when an hour on one view-options menu found 35 problems, and Linear has since fixed "2,500 or 3,000" small details (self-reported) ([[2026-04-21 Taste and Craft with Tuomas Artman]]). Rules like instant hover highlights with a 150 ms fade-out are the kind of detail it catches.
- Hiring and exposure: a paid week-long work trial for every hire; shared Slack channels with big customers open to everyone; every customer meeting recorded and tagged for search ([[2026-04-21 Taste and Craft with Tuomas Artman]]).

## Relationships

- Integrated with [[Cursor]] cloud agents ([[2026-04-28 Building Your Own Software Factory Cursor]]).
- Its approach is an example of moving context into the outer loop ([[Inner Loop and Outer Loop]]) ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).
