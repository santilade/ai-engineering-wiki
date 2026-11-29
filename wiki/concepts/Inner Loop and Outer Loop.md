---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-07-contact-humans-with-tools]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-11-trigger-from-anywhere]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Agent Loop]]", "[[Software Factory]]", "[[Progressive Autonomy]]", "[[Retrospective Loop]]", "[[Gardening Loops]]", "[[Agent Orchestration Patterns]]", "[[Michelin Kitchen]]", "[[Project Readiness]]", "[[poteto]]", "[[Cursor]]", "[[Benny]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]", "[[Dex Horthy]]"]
supersedes: []
superseded_by: []
tags: [software-factories, loops, agents]
aliases: [Inner Loop, Outer Loop, Snapshot of Intent]
---
poteto's split of agent work in two. The inner loop is agents building toward a snapshot of intent (plan, implement, verify, merge). The outer loop is connectors and routines that notice new context (bugs, requests, alerts) and feed it into the inner loop. Every source that uses the split says to build the inner loop first, because an outer loop multiplies whatever the inner loop produces ([[2026-10-13 Michelin Kitchen Not Software Factory#Inner loop, outer loop, chief of staff]], [[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).

## Explanation

- Inner loop: agent engineers build toward a snapshot of intent, which goes stale when new information arrives. Outer loop: personal agents (Grok Bot) with connectors and routines that watch Slack, X, email and Linear and send work to a Cursor project ([[2026-10-13 Michelin Kitchen Not Software Factory#Inner loop, outer loop, chief of staff]]).
- Joined loops let agents fetch their own context: triage, reproduce with the verification skill, confirm the bug is on main. poteto's guiding question: where am I the bottleneck? ([[2026-10-13 Michelin Kitchen Not Software Factory#Inner loop, outer loop, chief of staff]]).
- The vault owner's deck (2026-11-25) frames it, for the factory POC, as three concentric layers built from the inside out: codebase, inner loop (plan, implement, verify, create MR, review, merge, deploy), outer loop (intake of feature, bug, alert, incident and tech debt; automation tests; retrospective). The circles touch at the bottom because each layer stands on the one inside it ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- In the deck's POC plan, intake loops watch Jira, GitLab, chat and monitoring and send new context to the inner loop; other outer loops are a review-quality loop and post-merge sampling ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).

## Build the inner loop first

- poteto: "If your inner coding loop produces slop, then automating that loop just produces more slop" ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]).
- Workbook: the outer loop adds output only once the repo is locked down; otherwise it amplifies garbage PRs ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]).
- Kitchen POC (as of 2026-10-16): the implementation loop is the inner loop; the plan puts Slack and email intake last, because an outer loop multiplies bad MRs until the inner loop is trusted ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- See [[Progressive Autonomy]] and [[Project Readiness]] for how the sources decide the inner loop is ready.

## Examples

- Outer-loop triggers in the field: Stripe Minions (Slack emoji), Shopify River (Slack mention), pstack's [[Benny]] (Slack marker), Claude Code Routines, Cursor Automations, Cursor Projects ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]).
- Grok Bot as outer loop: connectors, routines that start Cursor cloud agents, and projects that orchestrate hundreds or thousands of agents; on each release it fuzzes the build and auto-merges fixes ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]).
- The Stage 3 design (2026-11-14) plans a bug intake loop for the factory POC that starts from a bug report or a Grafana alert, closing the loop from monitoring back to work ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- Factory POC bug intake (as of 2026-11-22): triage, diagnose (failing test, root cause, class, options), decide (a gate unless it is a local defect), then an MR or the feature flow. The reported Jira issue is the work item, and a root-cause or product follow-up gets its own linked issue ([[2026-11-28 Confirmed Past Session Conclusions#Bug Intake Flow]]).
- A coordinator agent sits at the joint: a Cursor Project receives outer-loop work and directs inner-loop subagents; see [[Agent Orchestration Patterns]] ([[2026-10-13 Michelin Kitchen Not Software Factory#Inner loop, outer loop, chief of staff]]).
- Kitchen POC Stage 2 flow: three person gates (plan approval, dispatch, merge approval) ([[2026-10-16 AI Kitchen Operating Model#Stages and gates]]; [[2026-11-14 Stage 3 Factory Design#Policy]]). A bug skips the plan: the person approves its reproduction and draft Jira ticket, and it still becomes a Jira ticket, because `wt` runs only with a ticket key ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).

## Related Ideas

- [[Agent Loop]]: the general idea at both scales.
- [[Retrospective Loop]] and [[Gardening Loops]]: outer loops that change the codebase or the factory rather than ship features.

## Open Questions

- The TypeSafe AI talk uses "inner loop" in another sense: intelligence inside a program's own control flow, not agents writing code ([[2026-11-28 TypeSafe AI Jev Talk#Smart Software vs Just-in-Time Software]]). Pages should not mix the two senses.
- [[Dex Horthy]] ([[12-Factor Agents]]) uses "outer loop agents" for agents started by events or crons rather than by a person, which contact a person (`Agent->Human`) at critical points; "inner loop" there means the usual chat-style `Human->Agent` flow ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]). Inference: close to poteto's outer loop (connectors feeding new context) but centred on who starts the run, not on coding agents.
