---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]"]
related: ["[[Factory Metrics]]", "[[Inner Loop and Outer Loop]]", "[[Build the Lever]]", "[[Loop Engineering]]", "[[Sampled Review]]", "[[Software Factory]]", "[[Spotify Honk]]", "[[Shopify River]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Helios vs Warp Factories]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[Harvey]]", "[[2026-05-23 The Missing Primitive for Agent Swarms]]", "[[Ramp Inspect]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents]
aliases: [Minions]
---

Stripe's one-shot, end-to-end coding agents, started from Slack. They produce 1,300+ PRs per week, and every PR is human-reviewed.

## Details

- 1,300+ PRs per week, up from 1,000 (Feb to Mar 2026); every PR is human-reviewed ([[2026-10-13 Modern AI Engineering Workbook]]).
- Lint runs in under 5 seconds; a run gets at most two CI rounds ([[2026-10-13 Modern AI Engineering Workbook]]).
- Trigger: a create-minion emoji reaction on a Slack message starts a run ([[2026-10-13 Modern AI Engineering Workbook]]).
- Blueprints split a task into deterministic routines or agent loops; "deterministic steps reduce tokens and errors" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Untraced claims: 40% of daily code AI-generated, and $2,400 per month saved per developer; Stripe's own posts could not be opened, so the workbook relays them through third parties ([[2026-10-13 Modern AI Engineering Workbook]]).
- Ona's case-study slide (April 2026): "~1,300 PRs/week. Human-reviewed, zero human-written code", consistent with the figure above ([[2026-05-23 The Missing Primitive for Agent Swarms]]).

## Relationships

- An outer-loop trigger example in [[Inner Loop and Outer Loop]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- Blueprints are an example of [[Build the Lever]] (script the mechanical part, leave judgement to the model) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Two CI rounds is a loop budget, as in [[Loop Engineering]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- Keeps pre-merge human review, unlike the self-merging setups in [[Sampled Review]]; numbers in [[Factory Metrics]] ([[2026-10-13 Modern AI Engineering Workbook]]).

## Open Questions

- The primary Stripe posts were not opened; all facts here are relayed ([[2026-10-13 Modern AI Engineering Workbook]]).
- Name collision: [[Uber]]'s cloud coding agent is called Minion (singular) and is unrelated ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
