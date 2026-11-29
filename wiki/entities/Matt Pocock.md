---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]"]
related: ["[[Matt Pocock Skills]]", "[[poteto]]", "[[Claude Code]]", "[[Kitchen Project]]", "[[Software Factory]]", "[[Grilling]]", "[[Retrospective Loop]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Spec-Driven Development]]", "[[Michelin Kitchen]]", "[[Pathfinder]]", "[[LLM Wiki]]", "[[Superpowers]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[Addy Osmani]]", "[[Agent Orchestration Patterns]]", "[[Dark Factory]]", "[[Deep Modules]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Progressive Autonomy]]", "[[Ubiquitous Language]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, person, typescript, agent-skills]
aliases: [Pocock, mattpocock]
---
TypeScript educator (Total TypeScript, AI Hero) who maintains the [[Matt Pocock Skills]] pack and front-loads alignment between human and agent ([[2026-11-25 Software Factory Deck#Background (slide 2)]], [[2026-11-27 Matt Pocock Skills Repo#Summary]]). His tips on PR risk lines and retros feed the vault owner's factory and kitchen POCs ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]], [[2026-10-16 AI Kitchen Operating Model#Decisions]]).

## Details

### Background

- Founder of Total TypeScript and AI Hero ([[2026-11-25 Software Factory Deck#Background (slide 2)]]); TypeScript educator with a drama degree ([[2026-10-13 Michelin Kitchen Not Software Factory#Entities]]).
- Runs a skills newsletter on aihero.dev with about 60,000 developers ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- Host of the conversation with [[poteto]] that the vault owner's [[Michelin Kitchen]] report covers ([[2026-10-13 Michelin Kitchen Not Software Factory#Entities]]).
- Runs a cohort, "Software Factories for Real Engineers", 9-20 Nov 2026 ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]).

### Positions

- Anti-framework: process-owning frameworks "take away your control". The repo names GSD, BMAD and Spec-Kit ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]); the comparison video names BDD, Spec Kit and [[Superpowers]] ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]]). Both sources agree his answer is small, composable, hackable skills.
- Credits The Pragmatic Programmer and domain-driven design ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]]).
- Alignment first: [[Grilling]] (grill-me) is his most popular skill, the agent interrogates the user before it builds ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]]). He rejects AskUserQuestion-style pickers for grilling after trying them ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]]).
- Deterministic loops: built Sandcastle, a deterministic AFK loop, and says deterministic loops beat agent orchestration for truly AFK work ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Make the failure impossible: his extension in the poteto conversation is that what an agent reliably gets wrong should be made impossible in the environment ([[2026-10-13 Michelin Kitchen Not Software Factory#Determinism vs judgement]]).
- Uses GitHub himself, so GitHub is the tracker backend he keeps correct ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]]).

### Software factory view

Three sources describe his factory idea and agree on its shape:

- The workbook: agents and deterministic code, not humans, start the work, with three brakes (cheap automated checks, an AI reviewer that commits fixes, human review for high stakes); "stop the slop" is the first principle ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]).
- His in-progress `software-factory` skill: "a system of agents that turns tickets, PRs and schedules into merged code"; triggers are accelerators and brakes are automated checks, automated review and human review; "start slow" ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- With poteto he prefers a dimmer switch to a fully dark factory ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).

### Practices others borrow

- Door type and blast radius in each PR, so cheap-to-revert changes get less review ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]); his `/pr` template requires Door and Blast Radius lines ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]). See [[One-Way and Two-Way Doors]] and [[Sampled Review]].
- Retro: mechanical lessons go to a lint rule, pre-commit hook or CI ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]); a repo with no guardrail is a finding ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]); the skill closes the loop by changing the environment ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). See [[Retrospective Loop]].
- Tips from the conversation: eliminate tautological tests (copied into pstack) and mine past transcripts ([[2026-10-13 Michelin Kitchen Not Software Factory#Intent and language]], [[2026-10-13 Michelin Kitchen Not Software Factory#Skills philosophy]]).
- The vault owner's [[Kitchen Project]] POC kept (as of 2026-10-16) his planning skill names (grilling, domain-modeling, grill-with-docs, to-spec) ([[2026-10-16 AI Kitchen Operating Model#Decisions]]), and its [[Pathfinder]] planner was adapted from his ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]). Inference: the original is probably his `wayfinder` skill, which plans a huge effort as a map of decision tickets ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- His in-progress `chief-of-staff` skill keeps agent memory as an [[LLM Wiki]] ([[2026-11-27 Matt Pocock Skills Repo#Chief of staff (in-progress skill)]]).

## Relationships

- Author of [[Matt Pocock Skills]]; [[Claude Code]] is its primary harness ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- Conversation partner of [[poteto]]; his router skill ask-matt recommends, while poteto-mode drives ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).

## Open Questions

- He rejects Spec-Kit and spec-owning frameworks ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]), yet his main flow writes a spec with `to-spec` ([[2026-11-27 Matt Pocock Skills Repo#The main flow: idea to ship]]). Inference: the objection is to frameworks that own the process, not to specs; the sources do not say this.
