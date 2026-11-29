---
type: entity
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/pr/CREDITS]]"]
related: ["[[Matt Pocock]]", "[[pstack]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[Agent Skills]]", "[[Grilling]]", "[[Ubiquitous Language]]", "[[Deep Modules]]", "[[Tracer Bullets]]", "[[Spec-Driven Development]]", "[[Test-Driven Development]]", "[[Code Review Agents]]", "[[Context Engineering]]", "[[Agent Loop]]", "[[Retrospective Loop]]", "[[Software Factory]]", "[[LLM Wiki]]", "[[Pathfinder]]", "[[One-Way and Two-Way Doors]]", "[[Claude Code]]", "[[Kitchen Project]]", "[[Factory Project]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[Agent Orchestration Patterns]]", "[[Loop Contracts]]", "[[Skill Evals]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-25 Software Factory Deck]]", "[[Dex Horthy]]", "[[HumanLayer]]"]
supersedes: []
superseded_by: []
aliases: [mattpocock/skills, mattpocock-skills, Pocock skills, Skills For Real Engineers]
tags: [software-factories, agent-skills, claude-code, spec-driven-development]
---
[[Matt Pocock]]'s public set of small, composable agent skills (github mattpocock/skills), titled "Skills For Real Engineers": "real engineering - not vibe coding" ([[2026-11-27 Matt Pocock Skills Repo#Summary]]). Its focus is agreeing on what to build before coding; the comparison video sums it up as "do we agree on what we're building?" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]]).

## Details

### Philosophy

- Positioned against process-owning frameworks (GSD, BMAD, Spec-Kit) that "take away your control" ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]); the video adds Superpowers to that list and credits The Pragmatic Programmer and domain-driven design ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]]).
- Four failure modes, each with a fix: misalignment ([[Grilling]]), verbosity (shared glossary, [[Ubiquitous Language]]), broken code (feedback loops, TDD), ball of mud ([[Deep Modules]], architecture surveys) ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]). The workbook records the same four-way routing in the README at an earlier commit ([[2026-10-13 Modern AI Engineering Workbook#Inputs and the diagnostic habit]]).
- Without feedback (types, browser, tests) the agent is "flying blind" ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]).

### Structure and invocation

- Buckets: engineering, productivity (promoted, in the plugin, with docs pages), misc (frozen), in-progress (beta), deprecated (empty) ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- User-invoked skills orchestrate and only a human can fire them; model-invoked skills are reusable discipline; a user-invoked skill never calls another user-invoked one ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- Skills call each other with "Call the Skill tool with X"; subagents always start with a fresh context window ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- `/setup-matt-pocock-skills` writes per-repo config under `docs/agents/`, so the skills stay identical everywhere ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- Distribution: a [[Claude Code]] plugin in `claude-plugins-official` (accepted 2026-08-05), its own marketplace for Codex, Copilot and VS Code, and skills.sh for editable copies ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).

### Main flow: idea to ship

- grill-with-docs, then to-spec, then to-tickets, then implement or implement-spec (with tdd and code-review), then pr and retro; `ask-matt` is a router that can only hint ([[2026-11-27 Matt Pocock Skills Repo#The main flow: idea to ship]]).
- Grilling walks a design tree, asks the whole frontier each round with a recommended answer, and ends when the frontier is empty; facts are the agent's job, decisions the user's ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- A spec only for multi-session work: "the tickets are disposable and the spec is not"; tickets are vertical [[Tracer Bullets]] sized for one fresh context window ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- code-review runs two axes (Standards, Spec) in parallel fresh subagents; the reviewer, not the implementer, enforces coding standards ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). See [[Code Review Agents]].
- retro turns mechanical mistakes into checks ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]); the vault owner's deck cites it as sending lessons to a lint rule, pre-commit hook or CI ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). See [[Retrospective Loop]].
- Context: a "smart zone" of about 150k tokens; keep grill, spec and tickets in one window and give each implement a fresh one ([[2026-11-27 Matt Pocock Skills Repo#The main flow: idea to ship]]). See [[Context Engineering]].
- The `pr` skill's visual menu is copied from [[Dex Horthy]]'s `show-me` skill at [[HumanLayer]], not depended on ([[2026-11-27 Matt Pocock Skills Repo#Skill table]]).

### Scope rules

- New skills need an observed failure from a real session plus fit with the philosophy; no new skills are accepted now; rejected ideas live in `.out-of-scope/` ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]]).
- No harness question tool, no question cap, no subagent-recursion guards (the harness's job); only GitHub, GitLab and local markdown trackers are first-class ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]]).

### In-progress skills

- `software-factory` defines factory vocabulary: "a system of agents that turns tickets, PRs and schedules into merged code"; tasks, triggers, runs that never wait for a human, disposable runners; "start slow" with brakes ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]). See [[Software Factory]].
- `chief-of-staff` keeps agent memory as an [[LLM Wiki]] ([[2026-11-27 Matt Pocock Skills Repo#Chief of staff (in-progress skill)]]).

### Versions seen

- 9 Oct 2026, commit `49dd158`, v1.3.1: 38 SKILL.md files, 27 promoted ([[2026-10-13 Modern AI Engineering Workbook#Inputs and the diagnostic habit]]).
- 27 Nov 2026, commit `bbadaa6`, v1.3.2: 20 engineering, 7 productivity, 8 in-progress and 4 misc skills ([[2026-11-27 Matt Pocock Skills Repo#Skill table]]).

### Use in the vault owner's design

- The kitchen POC kept (as of 2026-10-16) Pocock's planning skill names (grilling, domain-modeling, grill-with-docs, to-spec) and adapted his pathfinder ([[2026-10-16 AI Kitchen Operating Model#Decisions]]).
- Borrowed per role in the kitchen POC (as of 2026-10-16): tdd for the Implementer, code-review's Spec axis for the Drift checker, pr's Door line for the MR writer, retro categories for the Transcript miner ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]). See [[One-Way and Two-Way Doors]].
- Clash: to-spec and to-tickets mark work ready on their own; the kitchen POC tried readiness as a human dispatch approval instead ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- In the Stage 3 POC design (2026-11-14), the factory's [[Pathfinder]] map format comes from the kitchen pathfinder ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).

## Comparison with other skill packs

| | Matt Pocock Skills | [[pstack]] | [[Addy Osmani Agent Skills]] |
| --- | --- | --- | --- |
| Core question (video) | "Do we agree on what we're building?" | "Can you prove it works?" | "Did we follow the whole process?" |
| Planning | Grilling, glossary, ADRs, spec, tickets | "The best spec is code"; plan after prototypes | Gated spec, plan, tasks |
| Router | `ask-matt` hints | `poteto-mode` drives | Meta-skill `using-agent-skills` |
| Evals | None in repo | Blinded Eval playbook for skill edits | Three-tier CI evals |

Sources: [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]]; [[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]; [[2026-11-26 pstack Repo#Philosophy]]; [[2026-11-26 pstack Repo#The 22 playbooks]]; [[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]; [[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]].

- Osmani's repo calls this pack a toolbox of focused commands, strong on the grill-me interview and TDD, with light human-in-the-loop ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Comparison with other packs (the repository's own view)]]), Claude Code first and with no in-repo evals ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
- The video's advice: reach for it when the problem is fuzzy or the codebase long-lived; grill me is the single best skill to install first ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]]).
- The workbook contrasts the two routers: Pocock's `ask-matt` recommends, poteto-mode drives ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- On how much the person stays in the loop, Osmani's digest rates this pack "light", [[Superpowers]] "few stops" and its own pack "checkpoint at each phase" ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Comparison with other packs (the repository's own view)]]).

## Relationships

- Author: [[Matt Pocock]].
- Main ideas: [[Grilling]], [[Ubiquitous Language]], [[Deep Modules]], [[Tracer Bullets]], [[Spec-Driven Development]], [[Test-Driven Development]].
- Borrowed by the vault owner's [[Kitchen Project]] and [[Factory Project]] POCs.

## Open Questions

- The README positions the pack against Spec-Kit as a process-owning framework, yet the main flow writes specs ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]; [[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). Inference: the objection is to a framework owning the process, not to specs.
- The in-progress `software-factory` skill says a run never waits for a human, while the main flow has interactive human gates; the repo does not map one onto the other ([[2026-11-27 Matt Pocock Skills Repo#Open Questions]]).
- Skill counts differ by source: Osmani's comparison doc says about 30 skills; the snapshot has 39 ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]; [[2026-11-27 Matt Pocock Skills Repo#Skill table]]).
- In-progress skills can change or disappear without warning ([[2026-11-27 Matt Pocock Skills Repo#Open Questions]]).
