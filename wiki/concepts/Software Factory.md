---
type: concept
created: 2026-11-30
updated: 2026-12-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/web/factory-inside-the-software-factory]]", "[[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]"]
related: ["[[pstack]]", "[[Warp]]", "[[Dark Factory]]", "[[Michelin Kitchen]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Factory Metrics]]", "[[Progressive Autonomy]]", "[[Trust Ladder]]", "[[Sampled Review]]", "[[Inner Loop and Outer Loop]]", "[[Assistance vs Automation]]", "[[Retrospective Loop]]", "[[Human-in-the-Loop]]", "[[Deterministic Agent Guardrails]]", "[[Code Review Agents]]", "[[Issue Triage]]", "[[Spec-Driven Development]]", "[[Harness Engineering]]", "[[StrongDM]]", "[[Steve Yegge]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Shopify River]]", "[[One-Way and Two-Way Doors]]", "[[Matt Pocock]]", "[[poteto]]", "[[Warp Factories]]", "[[Insight Helios]]", "[[Grok Bot]]", "[[Benny]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-23 Insight Helios Demo]]", "[[Zach Lloyd]]", "[[LangSmith]]", "[[Matt Pocock Skills]]", "[[Cursor]]", "[[Andrej Karpathy]]", "[[Simon Willison]]", "[[Architecture Decision Records]]", "[[AI Slop]]", "[[Orchestration Engineering]]", "[[Ratchet]]", "[[Helios vs Warp Factories]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Bitter Lesson]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Dex Horthy]]", "[[Factory AI]]", "[[12-Factor Factories]]", "[[Forward Pressure and Back Pressure]]", "[[SlopCodeBench]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[Stanislav Zmiev]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Don't Automate a Bad Loop]]", "[[Matt Palmer]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Concurrent Delivery]]", "[[Patrick Debois]]", "[[Tessl]]", "[[Merge Queue]]", "[[Agent Conflict Resolution]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-orchestration]
aliases: [Software Factories, Agent Factory, AI Software Factory, Cloud Software Factory]
---

A software factory is a system in which agents and deterministic code, not humans at a keyboard, start and carry out software work, from tickets or triggers to merged code. Sources agree on that core but disagree on how much human review stays in the loop, whether the term is even the right one, and what must be built before it.

## Explanation

### Definitions

- Origin of the term for software: Justin McCarthy of [[StrongDM]], 6 Feb 2026: non-interactive development where specs and scenarios drive agents, under two charter rules, no human writes code and no human reviews code ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Steve Yegge]]'s "agent factory" (Gas Town, 1 to 5 Jan 2026): many parallel agents under a Mayor coordinator with a merge serialiser; it keeps a human product manager and treats the system as an "Idea Compiler" ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Matt Pocock]] (AI Engineer talk, reported 26 Sep 2026): a system where agents and deterministic code start the work; it needs three brakes (cheap automated checks, an AI reviewer that commits fixes, human review for high-stakes changes); "stop the slop" first, since PRs faster than humans can review make a "slop cannon" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Pocock's beta software-factory skill: "a system of agents that turns tickets, PRs and schedules into merged code, deployed on remote infrastructure the user chooses" ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock's cohort "Software Factories for Real Engineers" (9 to 20 Nov 2026) frames it as delegation: agents take well-specified tickets and return clean code and informative PRs for human review; two layers, Environment plus Process, and Strategic, which is named as why most attempts fail ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Warp]] ([[Warp Factories]]): every company sets up a loop in the cloud where humans put work in and agents do triage, spec (with the human), implementation and computer-use verification; the business defines the rules of interaction, then measures and improves ([[2026-11-30 Warp Factories Talk]]).
- Glossary in the Michelin kitchen report: "the buzzword for scaling yourself to implausible PR counts with agents" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Dex Horthy]]: "software factories is just good engineering". The pre-AI delivery process (tracker, build, tests, pull request, CI, review, rollout, monitoring) is already a factory; the agentic one replaces "someone builds the thing" with an agent, then adds [[Forward Pressure and Back Pressure]] ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[12-Factor Factories]].
- Factory (the company): "a managed model for producing software with repeatable inputs, standardized tooling, measurable output, and enough retained context to reconstruct how a change was made"; it traces the term to GE in the late 1960s and Hitachi Software Works in 1969 ([[2026-07-18 Inside the Software Factory]]). Horthy traces it to the 1968 NATO conference ([[2026-12-06 Why Software Factories Fail]]).
- [[poteto]] and [[Matt Palmer]] (stream, 9 Dec 2026): "a factory is just an automation", "a trigger in a loop": an event, schedule or alert that starts a high-trust agent loop. poteto calls the term "a meaningless weasel word" and objects to the word, not the concept ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]). See [[Don't Automate a Bad Loop]].
- [[Patrick Debois]] ([[Tessl]], 10 Nov 2026) separates three levels after John Cutler: the single-player or solo factory (one developer and their agents), the shared factory (skills, rules and playbooks reused between people who still work alone) and the multiplayer factory, where many people and their agents share one main and one board; his name for the last is [[Concurrent Delivery]] ([[2026-12-14 Multiplayer Software Factories]]).

### Pocock's factory vocabulary

- Terms: Task, Trigger, Run (never waits for a human; it ends, and a later human change triggers a new run), Runner (disposable), Ticket tracker (the human interface), Ticket source, Git host, Orchestrator, optional Observability platform ([[2026-11-27 Matt Pocock Skills Repository]]).
- "Every trigger is an accelerator. Accelerators without brakes make a slop cannon." Brakes: automated checks, automated review, human review ([[2026-11-27 Matt Pocock Skills Repository]]).
- Each task answers five questions: what triggers it, what it reads and writes, what it triggers next, where a human re-enters, what stops duplicate work; a design is done when every slot names a product and every task answers all five ([[2026-11-27 Matt Pocock Skills Repository]]).
- Three designs: all on GitHub (Issues, Actions as orchestrator and runner); Linear tickets with an own server, database and microVM or VPS runners; an own tracker app. "Buy the services and build the tasks" ([[2026-11-27 Matt Pocock Skills Repository]]).
- Example tasks: explore, implementer, automated review, rework, decompose, [[Ratchet|ratchet]], fix (the factory's own failures; never chains), nightly architecture, and retro on one in ten merged PRs ([[2026-11-27 Matt Pocock Skills Repository]]).
- Gotcha: GitHub's default `GITHUB_TOKEN` starts no new workflow runs, so runs that trigger runs need a GitHub App identity ([[2026-11-27 Matt Pocock Skills Repository]]).

### Warp's cloud factory

- Loop on a slide: Triage, Spec, Implement, Verify, Ship, Monitor, started by a product idea or bug, with human review of spec, code and product ([[2026-11-30 Warp Factories Talk]]).
- Treat the factory as infrastructure ("not as like a product or an AI teammate"): open to any model and harness, adaptable, and defined in code ([[Factory as Code]]); plus AI sovereignty (own data, compute and inference) ([[2026-11-30 Warp Factories Talk]]).
- "Factory engineering" (improving skills, context and the model mix) becomes a second kind of engineering next to product engineering ([[2026-11-30 Warp Factories Talk]]).

### Multiplayer factories

- When the factory runs for a whole team, conflict becomes routine: more PRs than one person can review, merge conflicts and agent "turf wars", rebases that rerun CI for every PR, rising CI cost, "agent incidents" as a new ticket type, and tickets about the factory itself ([[2026-12-14 Multiplayer Software Factories]]). See [[Merge Queue]] and [[Agent Conflict Resolution]].
- "Some of the team now builds the factory, not the product": factory work is skills, review policy, evals and workflows every agent uses; a personal prompt becomes a team rule only with an owner and a way to object, and the factory gets "a platform team and a budget". Debois calls the factory engineer "almost like a platform team. Not for cloud, but for coding" ([[2026-12-14 Multiplayer Software Factories]]). Warp calls the same split "factory engineering" ([[2026-11-30 Warp Factories Talk]]).
- People still own judgment: "You were the lock, the merge queue and the memory. Now the factory is. You're the judgment." ([[2026-12-14 Multiplayer Software Factories]]).

### Prerequisites

- [[poteto]]: "some people like to call this a software factory", but poteto thinks of it as trust: investment in the agent's environment, not blind trust ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Before building a factory: when correcting agents, fix the codebase (lint rule first, then clean old patterns) and make verification strong; with code, static analysis, runtime and formal verification in place "you can really easily build your own factory on top" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- poteto's ~2,500 production PRs a month, mostly gardening, came from more than 10 coordinators after months of environment work ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[pstack]] guide: before leaving a loop autonomous, the task was done once by hand, the agent has your tools and signals, every stage proves its work and can stop the line, and repeated failures from transcripts became tools or checks; maintenance pipelines (triage, reproduce, fix, verify) stay trustworthy when every stage can stop the line and hands over evidence ([[2026-11-26 pstack Repository Snapshot]]).
- Don't automate a bad loop: until the agent writes good code and verifies it itself, automation only produces "a thousand pull requests that are all crap" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

### Critiques

- "The factory doesn't fix bad judgment. It industrializes it." (nibzard, Jul 2026); credible examples are tiny teams; Thoughtworks Radar Vol. 34 puts coding agent swarms and codebase cognitive debt in Caution ([[2026-10-13 Modern AI Engineering Workbook]]).
- Pocock: thousand-ticket claims come from AI labs or companies with unlimited tokens ([[2026-10-13 Modern AI Engineering Workbook]]).
- Counter-arguments: StrongDM's defenders say humans still decide what to build and what done means; Matt Wynne says start small and boring (ADR-conformance loops, dependency upgrades, mutation-test triage) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Dex Horthy: unattended models do not maintain codebase quality over time ([[SlopCodeBench]] data), and no one can sell a company the verification of its own code. Horthy says they are not against factories; these are the choices that make one fail ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Horthy's essay: harness engineering is not enough, because models are trained on rewards that do not measure maintainability; an agent-built codebase starts to struggle after 3 to 6 months (the author's experience, not measured) ([[2026-12-06 Why Software Factories Fail]]).
- Faros telemetry: higher AI adoption goes with more throughput and with more incidents per PR, more bugs per developer and much longer review time ([[2026-12-06 Faros AI Engineering Report 2026]]).
- The "buy-hard" trap: wanting a factory before having a product is like a tennis beginner buying a $5,000 racket; "You haven't shipped anything and yet you want a software factory" (Palmer). The factory is "a byproduct for improving the thing that you're creating", and while the product is still being built "the factory is a distraction" (poteto) ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Debois: aiming for agents that go to production fully automated "could be suicide for your business"; risk is layered and should decide how much is automated ([[2026-12-14 Multiplayer Software Factories]]). See [[One-Way and Two-Way Doors]].

## Examples

- [[StrongDM]]'s factory (no human writes or reviews code), [[Steve Yegge]]'s Gas Town and Wheelhouse, [[Stripe Minions]], [[Spotify Honk]], [[Shopify River]]: see [[Factory Metrics]] for their published numbers ([[2026-10-13 Modern AI Engineering Workbook]]).
- Warp's internal factory "wilson" with foreman, triage, spec, implementation, code-review and design agents ([[2026-11-30 Warp Factories Talk]]).
- [[Insight Helios]] is called Insight's software factory, yet coding stays human-driven and AI-assisted on the laptop; the factory covers product, design, delivery, release and QA documents and views ([[2026-11-23 Insight Helios Demo]]).
- poteto's [[Grok Bot]] outer loop and pstack's [[Benny]] triage automation ([[2026-11-30 poteto Talk Turning Slop Into Gold]]; [[2026-11-26 pstack Repository Snapshot]]).
- Inference: Helios and Warp show two shapes of factory: a document and planning factory with assisted coding, and a cloud automation factory (see [[Assistance vs Automation]]).

## Related Ideas

- [[Dark Factory]] is the far end: no human reads the code and validation replaces review. [[Michelin Kitchen]] is poteto's counter-metaphor, keeping a responsible chef. The workbook says the three metaphors answer one question: who is responsible for what leaves the system ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Progressive Autonomy]] and [[Trust Ladder]] describe how to earn the right to automate; [[Sampled Review]] and [[One-Way and Two-Way Doors]] decide how much review a factory keeps.
- [[Inner Loop and Outer Loop]]: the factory automates the outer loop around an inner coding loop.
- [[Factory as Code]], [[Self-Improvement Loop]], [[Factory Benchmarks]] and [[Factory Metrics]] are how a factory is defined, improved and measured.
- [[Harness Engineering]] is the discipline that builds the environment a factory relies on.

## Open Questions

- Does a software factory keep human code review? StrongDM's charter says no; Pocock's cohort, Stripe and Warp keep human review of PRs ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Warp Factories Talk]]).
- Is "factory" the right word? poteto rejects it for "Michelin kitchen" or "trust", while Warp and Pocock use it ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-30 Warp Factories Talk]]).
- Can a factory include assisted, human-driven coding (Helios) or must agents start the work (Pocock, StrongDM)? ([[2026-11-23 Insight Helios Demo]]; [[2026-10-13 Modern AI Engineering Workbook]]).
- Still useful on frontier models? [[Stanislav Zmiev]] argues a naive, concise prompt to Claude Code with Opus 5.5 beats every factory because factories needlessly constrain the model, and dates the end of software and dark factories to Opus 5.5 under the [[Bitter Lesson]] ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). The other sources here build or recommend factories. Zmiev limits the claim to frontier models; for local models such as Qwen the workflows stay valid ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
