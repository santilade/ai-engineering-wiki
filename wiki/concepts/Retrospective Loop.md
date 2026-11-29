---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.19.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]"]
related: ["[[Run Record]]", "[[Agent Evaluation]]", "[[Factory Benchmarks]]", "[[Software Factory]]", "[[Factory Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Code Review Agents]]", "[[Gardening Loops]]", "[[Loop Contracts]]", "[[Agent Skills]]", "[[AI Engineering Disciplines]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[pstack]]", "[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Hermes]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[Agent Loop]]", "[[Inner Loop and Outer Loop]]", "[[Warp]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Honcho]]", "[[Claude Code]]", "[[Skill Evals]]", "[[Project Readiness]]", "[[ai-code-review]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]"]
tags: [software-factories, self-improvement, retrospective, feedback]
aliases: [Self-Improvement Loop, Transcript Mining, Retro Loop, Retrospective, Improvement Inbox, Transcript Miner]
---
The retrospective loop reads past agent runs for failures and for places where a person corrected an agent, groups and ranks them, and proposes each lesson as a change to the codebase or to the factory, which a person approves. Every source routes lessons to the most durable layer first: a check before a tool, a tool before prose ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]], [[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]).

## Explanation

### Three scales

- Personal transcript mining: read your own past sessions for corrections and route each lesson to lint, skill, rule or memory. Pocock's tip, endorsed by poteto: past chats are the real process, materialised ([[2026-10-13 Michelin Kitchen Not Software Factory#Skills philosophy]]).
- Project retro: Pocock's `retro` skill closes his main flow by changing the agent's environment, not the code ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Factory retrospective (the vault owner's factory POC, as of 2026-11-22): an automated pass over all scored runs that proposes changes to the factory definition or a project ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]], [[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]).

### The factory pass (vault owner's design)

The factory POC uses this pass (as of 2026-11-22). It is a POC choice, not a final design.

- Steps: score runs; find signals (failed runs, timeouts, rejections, low scores, rejected gates, person answers, MR corrections); group by loop and cause, with a cause judge model naming and merging groups; rank by `runs x (1 + wasted minutes + wasted thousands of tokens)`; propose with linked runs; a person gates ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- Fix at the highest level that works: a check (lint, type, CI, test), then a tool, then a skill or document, because a check stops the mistake for every agent and person and uses no context ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- The Stage 3 design (2026-11-14) proposed: factory findings go to the factory repo (the loop owner approves); project findings to the project repo; a lesson seen in 3 or more projects becomes a factory lesson ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]).
- A factory proposal needs a finished [[Factory Benchmarks|benchmark]] before approval and opens a draft MR; a project proposal becomes a plan, then a spec, then one Jira issue ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- The Stage 3 design expects most proposals to be rejected, and rejections are data ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]).
- In that design, inputs also include review-bot reply outcomes and loop input rejections ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).

### Warp's self-improvement loop

- Agents read failure modes, aggregate them, find patterns and propose changes to the factory definition so a failure does not recur ([[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]).
- Example: "read matching repository skills before implementing", seen to fail 37 times. Implementation runs read only AGENTS.md, WARP.md and CLAUDE.md and missed repository skills; the fix tells the step to read skills whose descriptions match the code ([[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]).
- Proposals need human approval: 13 of 51 approved (25%) in the demo ([[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]).
- [[Zach Lloyd]]'s takeaway: set up a closed loop you can measure and improve ([[2026-11-28 Warp Cloud Software Factories Talk#Q&A]]).

### The kitchen retro (vault owner's POC)

The kitchen POC uses this retro (as of 2026-11-28). It is a POC choice, not a final design.

- Loop hand-offs quietly append quality signals to a signal journal; the retro runs only on request, and a lesson seen in two different MRs or slices gets a proposal ([[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]; [[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]).
- Hermes-written [[Honcho]] conclusions are leads: each lead is confirmed in its session first, the person marks the lesson, the lesson lands in one file, and `quality inbox --drop` deletes the acted-on conclusion ([[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]).
- The architecture survey runs on request. Each approved finding and accepted retro proposal becomes one GitLab `tech-debt` issue, and an on-request intake groups the issues and picks one group with the person to become a plan; debt is never fixed on the side of feature work ([[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]). See [[Gardening Loops]].
- Factory POC project proposals (as of 2026-11-22): an approved `assess-project` proposal is the plan, and approval is the gate. One `to-spec` run writes the spec, and the platform, not `to-spec`, then creates one Jira issue of type Task with the labels `factory-proposal` and `IMPROVEMENT`, linked to the project's optional improvement epic ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]). Each suggestion carries What, Why, Evidence, Steps, Size, Risks and How to check, and code counts the Size ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).

## Examples

- Dashboard prototype (2026-11-28) improvement inbox: each finding has a target (factory or project), a cause (missing context, prompt, missing guardrail, flaky environment), a fix kind (skill or document, hard check, tool), a proposed MR, the affected runs, and optionally a before/after benchmark ([[2026-11-28 Factory Dashboard Design#Improvement inbox]]).
- The deck's (2026-11-25) proposed retrospective prefers a check (lint rule, test) to more prompt text; Pocock's retro sends mechanical lessons to a lint rule, pre-commit hook or CI ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]], [[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).
- Pocock's `retro` looks for environment fixes in seven categories (navigation, automated checks, coding standards, global AGENTS.md, tool economy, no-ops, information access); judgement calls go to `CODING_STANDARDS.md`, which the reviewer reads ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- In Pocock's factory skill, the retro task runs on 1 in 10 merged PRs and proposes changes to the factory's own instructions; his `chief-of-staff` runs `retro` on about 1 in 5 subagent sessions ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]], [[2026-11-27 Matt Pocock Skills Repo#Chief of staff (in-progress skill)]]).
- [[pstack]]: `/correct` fixes each repeated mistake class (counted after two occurrences) at the highest level: architecture, then types or a lint whose error names the fix, then a test, docs last, "because nothing fails when an agent skips them"; each new check must fail on a real past mistake. `/reflect` mines one transcript into Accepted, Rejected and Backlog lessons; `/automate-me` drafts a personal mode skill from transcripts ([[2026-11-26 pstack Repo#Self-improvement]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]. In the kitchen POC snapshot the retro runs only on request, and signals are captured quietly; there is no weekly miner cron.
- Kitchen POC (operating model, 2026-10-16): the Transcript miner is planned as a weekly Hermes cron that pulls corrections from the session store, and a typed agent classifies them by layer and routes them; it adapts poteto's brainmaxxing `ruminate` and Pocock's retro categories ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]], [[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- The workbook notes that no tool turns transcripts into skills end to end ([[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]).
- POC lesson (ai-code-review, 2026-10-31 to 2026-11-20): the vault owner judged the review findings mostly correct but the reviews too soft; one fix gave the functionality lane sole ownership of the upgrade-path and CI/deploy-script checks (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Reviews Mostly Correct but Too Soft]]).
- Since 2026-11-03 the vault owner uses a [[Claude Code]] skill to review [[Hermes]] kitchen sessions and route each lesson to a layer; in its eval (3 cases, 1 run each) it passed 96% of checks against 70% without the skill (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code Skill Reviews Hermes Sessions]]). See [[Skill Evals]].
- In the vault owner's POC work (2026-10-26 to 2026-11-20), Claude Code acts as a supervisor: it reviews Hermes kitchen sessions on request and sends subagents to make the fixes, instead of running kitchen's loops (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code as Supervisor]]).

## Related Ideas

- [[Encode Lessons in Structure]] and [[Deterministic Agent Guardrails]]: where the lessons land.
- [[Agent Evaluation]]: the scores the loop reads.
- [[Run Record]]: the evidence each proposal links.
- [[AI Engineering Disciplines]]: the kitchen POC (2026-10-16) tags each finding with a `layer::` label ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).
