---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/SNAPSHOT]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.14.41.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/README]]"]
related: ["[[Dark Factory]]", "[[Michelin Kitchen]]", "[[Factory Engineering]]", "[[Harness Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Loop]]", "[[Inner Loop and Outer Loop]]", "[[Loop Contracts]]", "[[Run Record]]", "[[Agent Gateway]]", "[[Pathfinder]]", "[[Gardening Loops]]", "[[Retrospective Loop]]", "[[Factory Benchmarks]]", "[[Agent Evaluation]]", "[[Progressive Autonomy]]", "[[Project Readiness]]", "[[Agent Verification]]", "[[Sampled Review]]", "[[Code Review Agents]]", "[[Spec-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Assistance vs Automation]]", "[[Agent Orchestration Patterns]]", "[[Warp]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[poteto]]", "[[pstack]]", "[[Benny]]", "[[Addy Osmani]]", "[[TypeSafe AI]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Claude Code]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-26 pstack Repo]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[Constraint-Driven Development]]", "[[LiteLLM]]", "[[Open WebUI]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agents, automation, ai-engineering]
aliases: [Software Factories, Cloud Software Factory, Agent Factory]
---
A software factory is a system where agents, not people, carry software work from a ticket or trigger to merged code, with each run recorded, scored and used to improve the system. Every source agrees on that core, but the sources differ on how much a person still reviews, on the name, and on who builds it ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]], [[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]], [[2026-11-25 Software Factory Deck#Purpose and scope (slide 1)]]).

## Definitions compared

| Source | Definition | Human role |
| --- | --- | --- |
| StrongDM (origin of the term) | Specs and scenarios drive agents | No human writes or reviews code ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]) |
| [[Warp]] ([[Zach Lloyd]]) | A loop in the cloud where humans put work in and agents triage, spec, implement and verify | Humans review the spec, the code and the product ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]) |
| [[Matt Pocock]] | "A system of agents that turns tickets, PRs and schedules into merged code, deployed on remote infrastructure the user chooses" | Human review is one of three brakes; start with review on every PR ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]) |
| [[poteto]] | Rejects the word: prefers "Michelin kitchen" (podcast) or "trust" (talk) | Samples merged work each morning; agents merge overnight ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]], [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]) |
| The vault owner (POC) | "A set of agent loops that run in Kubernetes", each run with a full record, connected to the issue tracker, Git host, chat and monitoring | POC plan: Stage 2 reviews every MR; Stage 3 would review a risk-based sample ([[2026-11-25 Software Factory Deck#Purpose and scope (slide 1)]], [[2026-11-14 Stage 3 Factory Design#Goal and stages]]) |

### Origin of the term

- Justin McCarthy (StrongDM) coined "software factory" on 6 Feb 2026: specs and scenarios drive agents and no human writes or reviews code. Its lineage is the [[Dark Factory]] idea, where validation replaces review ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]], [[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]).

### Warp: the factory as infrastructure

- Warp frames the move from "interactive prompting" (engineers run Claude Code or Codex on laptops) to "automated development". Local agents are bottlenecked on a person, hard to cost-control, hard to govern and a security risk, so the fix is sandboxed agents in the cloud ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]).
- Loop stages: idea or bug, Triage, Spec, Implement, Verify, Ship, Monitor ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]).
- The factory is "infrastructure", not a product or AI teammate: open (any model, any harness), adaptable (existing infrastructure) and defined in code ([[Factory Engineering]]). Warp adds "AI sovereignty" (own data, compute and inference) and "measurement first on your own data" ([[2026-11-28 Warp Cloud Software Factories Talk#Factory as Infrastructure]]).
- Warp's orchestrator prompt sets the cost logic: each stage costs more than the one before, and an unwanted PR is "the most expensive mistake the factory makes" ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]).
- [[Warp Factories]] is the vendor product; Warp says it is "overkill for an individual" and pays off at about 10 or more engineers ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]]).

### Matt Pocock: vocabulary and brakes

- Pocock's in-progress `software-factory` skill defines the parts: task (defined once, run many times), trigger, run (never waits for a human), runner (disposable; memory lives only in the tracker, git host and orchestrator) ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- Service slots: ticket tracker (the human interface), ticket source, git host, orchestrator, optional observability. "Buy the services and build the tasks" ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- "Start slow": triggers are accelerators; brakes are automated checks, automated review and human review. Add one trigger at a time and cap each loop at a few tries before a human ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- The workbook puts Pocock's factory closer to the kitchen than to the dark factory: agents and deterministic code start the work, "stop the slop" is the first principle, and he ran a "Software Factories for Real Engineers" cohort on 9-20 Nov 2026 ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]], [[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]).

### poteto: kitchen, not factory

- To poteto the buzzword suggests volume without craft; a [[Michelin Kitchen]] keeps quality, taste and the chef's name on the plate in a system that still scales ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).
- In the talk, poteto frames the work as "trust" (investment in the agents' environment), "not blind trust", and says others call it a software factory ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]).
- The factory comes last: fix the codebase, make verification strong, then automate. "If your inner coding loop produces slop, then automating that loop just produces more slop" ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]).
- Example of the finished state: on each release, Grok Bot starts a Cursor project that fuzzes the build like a user, opens a fix PR for each bug and auto-merges it ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]).
- [[pstack]] does not use the term, but its overnight machinery has the same shape: a maintenance line (triage, reproduce, fix, verify) where every stage can stop the line and hands over evidence, and autopilot-full, where one owner agent per PR merges only on a verdict from fresh verifiers ([[2026-11-26 pstack Repo#Overnight runs and loops]]). Inference: this is a factory in all but name; [[Benny]] is its Slack-triggered maintenance line.

### The vault owner: loops in Kubernetes, built from the inside out

The points below are POC plans for the vault owner's [[Factory Project]], dated by their source, not final choices.

- The CTO deck calls the factory "the first solid framework that we found for AI-assisted coding", whose parts can adapt to a fast-changing field ([[2026-11-25 Software Factory Deck#Background (slide 2)]]).
- Three phases, each starting only when the one before works: AI-assisted development, first automations (build trust), software factory. "More agents without a system make more MRs to review, not more value" ([[2026-11-25 Software Factory Deck#Three phases (slide 3)]]).
- Three concentric layers built from the inside out, credited to poteto: codebase, [[Inner Loop and Outer Loop|inner loop]] (plan, implement, verify, create MR, review, merge, deploy), outer loop (intake, automation tests, retrospective) ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- POC plan (2026-11-25), one owner per loop: the factory engineer owns loops (workflow, prompts, limits, gates, metrics); the product engineer owns intent, plans, the codebase checks and the final merge ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- The Stage 3 design (2026-11-14) takes the POC's improvement model from the Warp talk (log everything, score runs, find pain points, propose a fix as an MR, prove it with a benchmark) and adopts Warp's seven layers, adding Policy and Verification ([[2026-11-14 Stage 3 Factory Design#Goal and stages]], [[2026-11-14 Stage 3 Factory Design#Architecture and layers]]).
- Proposed "extend only" rule (2026-11-14): a project can add facts, checks, skills and benchmark tasks and make rules stricter, but never remove a step or loosen a gate ([[2026-11-14 Stage 3 Factory Design#Vocabulary]]).
- Ecosystem: Jira is the cockpit, the factory the workers, GitLab where people review and merge; the weak point is input quality (specs, tickets) ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- With self-hosted models, the team limit is GPU capacity, not money ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- Build vs buy (deck, 2026-11-25): the deck argues that a custom POC build fits self-hosted models because code does the deterministic steps and the LLM only reasons, and queues control GPU load. The vendor option is made for frontier models and assumes unlimited GPU capacity ([[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]]).
- The implementation is the [[Factory Project]] POC; the local Stage 2 POC tooling is [[Kitchen Project]], named after the Michelin Kitchen metaphor ([[2026-11-22 Factory Project Docs Snapshot#Goal and stages]], [[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).

As of 2026-11-28 the kitchen POC README names three stages: people control the agent at each step (Stage 1); loops and skills automate parts while people orchestrate and approve (Stage 2, the current stage); the pipeline runs on its own and people review only critical changes (Stage 3). Its goal is to become a software factory ([[2026-11-28 Kitchen Repo Docs Snapshot#Purpose and Stages]]).

### TypeSafe AI: a dissent

- The TypeSafe AI talk says the field focuses too much on coding agents and not enough on putting reliable intelligence inside software ([[Assistance vs Automation]]), and that AI systems need engineering basics: decomposition, verifiable stages, real state management ([[2026-11-28 TypeSafe AI Jev Talk#Smart Software vs Just-in-Time Software]], [[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]).

## Where the sources agree

- Build the inside first. poteto, the deck, pstack and Pocock all say automation multiplies whatever the inner loop produces; see [[Progressive Autonomy]] and [[Project Readiness]] ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]], [[2026-11-25 Software Factory Deck#Three phases (slide 3)]], [[2026-11-26 pstack Repo#Notable Quotes]], [[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- Verification is the hinge: Warp names spec-driven development and computer-use verification as the fix for PR pile-up; poteto calls verification the most important skill ([[2026-11-28 Warp Cloud Software Factories Talk#Q&A]], [[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). See [[Agent Verification]].
- Measure on your own data and close the loop: Warp's scorers, benchmarks and self-improvement inbox match the vault owner's POC parts: [[Run Record]], [[Agent Evaluation]], [[Factory Benchmarks]] and [[Retrospective Loop]] ([[2026-11-28 Warp Cloud Software Factories Talk#Q&A]], [[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).
- Define the factory in a repository and change it by PR ([[Factory Engineering]]) ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Definition in a Repo]], [[2026-11-28 Factory Dashboard Design#Factory definition]]).
- A factory can make PRs faster than people review them ([[2026-11-28 Warp Cloud Software Factories Talk#Q&A]], [[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).

## Where the sources differ

- Human review: none (StrongDM); spec, code and product touchpoints (Warp); every PR at first, then fewer brakes (Pocock); risk-based [[Sampled Review]] earned per project (the vault owner's POC design, 2026-11-14); morning sampling after self-merge (poteto) ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]], [[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]], [[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]], [[2026-11-14 Stage 3 Factory Design#Policy]], [[2026-10-13 Michelin Kitchen Not Software Factory#Review by sampling, doors, verifiability]]).
- Who orchestrates: [[Addy Osmani]]'s pack keeps the person as orchestrator, because a full-lifecycle agent loses detail and uses about twice the tokens; poteto runs hundreds of agents under coordinators ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]], [[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]). See [[Agent Orchestration Patterns]].
- Build or buy: Warp sells a platform; Pocock says buy the services and build the tasks; the vault owner's deck (2026-11-25) argues for a custom POC build over a vendor ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]], [[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]], [[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]]).
- The name itself: factory, [[Dark Factory]], [[Michelin Kitchen]] or "trust" ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]).

## Architecture: the seven layers

- Warp's stack, bottom up: 00 factories as code, 01 data and context, 02 compute, 03 inference, 04 improvement, 05 orchestration, 06 access; the lower layers can be vendor- or customer-hosted ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
- The vault owner's POC design (as of 2026-11-22) maps every layer and adds Policy (guard, three gates, risk tier) and Verification (four levels) ([[2026-11-22 Factory Project Docs Snapshot#Architecture]]).
- Proposed POC platform parts (2026-11-14): [[Agent Gateway]] (one MCP server for all connectors), loop API, dispatcher, runner, store, improvement engines, skill registry, model proxy. The proxy and the gateway see nearly every agent action, so policy and trace do not depend on the [[Harness Engineering|harness]] ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]).
- Pocock's runner types (CI runner, microVM API, bundled agent platform, own worker, own VPS) differ in who owns the agent loop and the machine; the choice can differ per task ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).

## Measuring a factory

- The deck's metrics: cycle time, automation share and human interventions per MR, tokens and latency, post-merge quality (reverts, performance) ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).
- Warp's own factory, as the vendor reports it for 7 days: 16.6 human interactions per PR, 13 h kickoff to merge, 310 PRs opened and 175 merged, $17.63 per PR ([[2026-11-28 Warp Cloud Software Factories Talk#Demo of Wilson, Warp's Internal Factory]]).
- Measurement gap: no practitioner publishes incident rate or token cost per PR ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]).
- poteto's volume grows over time: about 2,000 PRs a month in the talk posted 21 Sep 2026, 2,500 (the same claim rounded) in the vault owner's 13 Oct 2026 report, and about 3,000 in one month in the later "Slop Into Gold" talk ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]], [[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]], [[2026-11-28 Poteto Slop Into Gold Talk#Summary]]). The vault owner confirmed (2026-11-28) that this is growth, not a contradiction.

## Related Ideas

- [[Agent Loop]], [[Loop Contracts]], [[Pathfinder]] and [[Gardening Loops]]: the loops a factory runs.
- [[AI Engineering Disciplines]]: the vault owner's layer model for diagnosing agent failures.
- [[Spec-Driven Development]], [[Code Review Agents]], [[Deterministic Agent Guardrails]].
- [[12-Factor Agents]]: design principles for single production agents (small loops in deterministic code, humans via tool calls), not a factory model.

## Open Questions

- Slide 2 of the deck says there was "no standard" nine months ago; its speaker notes say six months ([[2026-11-25 Software Factory Deck#Open Questions]]).
- Pocock's factory skill says a run "never waits for a human", while his interactive main flow keeps human gates; the skill is in progress and can change ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- Mapping pstack onto the factory idea is an inference; pstack never uses the term ([[2026-11-26 pstack Repo#Overnight runs and loops]]).
> [!warning] Superseded (2026-11-28): the vault owner confirmed that poteto now works on Grok Bot at SpaceX. Cursor is a past employer. See [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]].
- poteto's employer differs by source: the podcast and comparison video place her at Cursor, the talk at Grok Bot ("SpaceX SI", as transcribed) with Cursor as the previous company ([[2026-11-28 Poteto Slop Into Gold Talk#Open Questions]]).

