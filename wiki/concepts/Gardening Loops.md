---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/mattpocock-skills/README]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Agent Loop]]", "[[Inner Loop and Outer Loop]]", "[[Project Readiness]]", "[[Sampled Review]]", "[[Retrospective Loop]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Agent Orchestration Patterns]]", "[[Software Factory]]", "[[poteto]]", "[[Factory Project]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[Kitchen Project]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]"]
tags: [software-factories, maintenance, tech-debt, loops]
aliases: [Gardening, Debt Scanner, Ban-Pattern Routine]
---
Gardening loops are scheduled agent runs that keep a codebase clean: they scan for banned patterns, debt and regressions. Most sources make them buffer findings for a person (or a later loop) to fix at the root cause, instead of fixing each hit at once. They have low blast radius, so they are the first candidates for less review ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-10-13 Michelin Kitchen Not Software Factory#Gardening and buffers]]).

## Explanation

- poteto's image: code arrives as a near-continuous organic stream, constraints are the foundations it grows around, so engineering becomes gardening. Workarounds and tech debt are "weeds" the next agent copies as the established pattern ([[2026-11-28 Poteto Slop Into Gold Talk#Codebase as a garden]]).
- Gardening is continuous agent upkeep: foot-guns, performance regressions, pattern migrations ([[2026-10-13 Michelin Kitchen Not Software Factory#Gardening and buffers]]).
- Buffer, then cluster: poteto's ban-pattern routine scans for banned React patterns but fixes nothing; it appends findings to a document read every couple of days, so the fix goes to the root cause (often a lint rule). Pure execution misses the big picture ([[2026-10-13 Michelin Kitchen Not Software Factory#Gardening and buffers]]).
- Volume: most of poteto's monthly PRs are gardening (bug fixes, performance, banned patterns, migrations), not features ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]).

## Examples

- Stage 3 design (2026-11-14) for the factory POC: gardening loops start from a schedule, not a ticket; they list findings without fixing them; a person or another loop fixes the root cause ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
- Dashboard prototype (2026-11-28): a Gardening loop (agent "gardener") makes weekly clean-up MRs for dependencies, dead code and flaky tests, routed to Create MR when a change is ready ([[2026-11-28 Factory Dashboard Design#Factory definition]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]. In the kitchen POC snapshot the architecture survey runs on request, and there is no nightly scanner.
- Kitchen POC (operating model, 2026-10-16): the Debt scanner is planned to run nightly, logs debt to a GitLab inbox and fixes nothing; the Debt triager groups entries by root cause and proposes the highest-layer fix. The tech-debt scan is planned as the first cron because it has no blast radius ([[2026-10-16 AI Kitchen Operating Model#Roles]], [[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]], [[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- Pocock's example factory tasks include a ratchet (one file off a lint exception list per day) and a nightly architecture scan ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- Kitchen POC architecture survey (2026-10-29 to 2026-10-31), evidence from one run on [[ai-code-review]]: 19 findings, 8 approved. Fan-in hubs were judged noise, and long functions in eval fixture repos were survey errors. In response, tech-debt issues open with a one-paragraph summary, and the survey gained fixture excludes, evidence re-checks, new/resolved diffs and the `artifact-contract` and `fake-drift` kinds ([[2026-11-28 Confirmed Past Session Conclusions#Survey Lessons on ai-code-review]]).
- Kitchen POC (as of 2026-11-28): the architecture survey runs on request; each approved finding and accepted retro proposal becomes one GitLab `tech-debt` issue, and an on-request intake groups the issues and picks one group with the person to become a plan; debt is never fixed on the side of feature work ([[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]). See [[Retrospective Loop]].
- Kitchen POC Jira drift check (decided 2026-10-24 and 2026-10-25): it runs only when the vault owner starts it, and the daily Jira brief cron was removed ([[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-6 Jira Loop]]). The parked process-health sweep is in a session only.

## Role in the factory

- In the Stage 3 design (2026-11-14), gardening raises a project's readiness score during onboarding: assess, prepare with gardening loops, then feature work ([[Project Readiness]]) ([[2026-11-14 Stage 3 Factory Design#Verification]]).
- The Stage 3 design names gardening loops, as low risk and easy to revert, the first candidates for [[Sampled Review]] ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- Buffered findings feed the [[Retrospective Loop]] and the guardrail work of [[Encode Lessons in Structure]].

## Open Questions

- Fix or only list? The Stage 3 design, the factory docs, poteto's ban-pattern routine and the kitchen POC Debt scanner list findings and fix nothing, but the dashboard design's Gardening loop opens weekly clean-up MRs ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-28 Factory Dashboard Design#Factory definition]]). Inference: the two may be different loop kinds (scan vs clean-up), not a change of mind.
