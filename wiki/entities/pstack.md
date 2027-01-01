---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]"]
related: ["[[poteto]]", "[[Cursor]]", "[[Claude Code]]", "[[Benny]]", "[[Grok Bot]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Agent Skills]]", "[[Agent Verification]]", "[[Feature Map]]", "[[Formal Verification]]", "[[TLA+]]", "[[Encode Lessons in Structure]]", "[[Build the Lever]]", "[[Trust Ladder]]", "[[Sampled Review]]", "[[Code Review Agents]]", "[[Orchestration Engineering]]", "[[AI Slop]]", "[[Decision Log]]", "[[Retrospective Loop]]", "[[Test-Driven Development]]", "[[Spec-Driven Development]]", "[[Long-Running Agents]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-14 All Code Is Slop Except Mine]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Addy Osmani]]", "[[Superpowers]]", "[[Matt Pocock]]", "[[One-Way and Two-Way Doors]]", "[[Dark Factory]]", "[[Architecture Decision Records]]", "[[Issue Triage]]", "[[Worktree Isolation]]", "[[Organic Architecture]]", "[[Michelin Kitchen]]", "[[Prototyping]]", "[[Progressive Autonomy]]", "[[Context Engineering]]", "[[Loop Engineering]]", "[[Inner Loop and Outer Loop]]", "[[Definition of Done]]", "[[Wayfinding]]", "[[Memory Engineering]]", "[[Skill Evals]]", "[[Deterministic Agent Guardrails]]", "[[Software Factory]]", "[[Spec Frameworks Compared]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[Multimodal Code Review]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Agent Conflict Resolution]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, verification, coding-agents]
aliases: [poteto stack, potato stack, P Stack, cursor/plugins/pstack]
---

pstack is [[poteto]]'s open-source (MIT) agent plugin for [[Cursor]], also installable in [[Claude Code]]: skills, one-rule principle skills, playbooks, two subagents and a dormant automation pack, all routed through `/poteto-mode`. Its goal is "less, but higher quality code": prove that work is correct before running many agents in parallel ([[2026-11-26 pstack Repository Snapshot]]).

## Details

### Where it lives

- Canonical at `github.com/cursor/plugins/tree/main/pstack`, with a standalone mirror at `github.com/backnotprop/pstack` ([[2026-10-13 Michelin Kitchen Not Software Factory]]). The wiki's snapshot is commit b7b93c3 (2026-11-26) ([[2026-11-26 pstack Repository Snapshot]]); the workbook used v0.15.23 at commit dbf4981 (13 Oct 2026) ([[2026-10-13 Modern AI Engineering Workbook]]).
- It grew from poteto's early-2026 side project (a skills folder plus a "brain directory") ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Ancestors: `noodle` (a Go loop with an "LLM judgment / Go mechanics split", `cost-aware-delegation`, `block-sleep.sh`) and `brainmaxxing` (`ruminate`) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Install in Cursor with `/add-plugin pstack`; in Claude Code with `/plugin marketplace add cursor/plugins` then `/plugin install pstack@cursor-plugins`, where commands take a `pstack:` prefix ([[2026-11-26 pstack Repository Snapshot]]).

### Philosophy

- "Less, but higher quality code" and "fearless parallelism": trust one deep agent to write verifiable code, then run many; "if you want to go fast, go deep first" ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Modern AI Engineering Workbook]]).
- No planning skill by design: "i don't believe in planning. the best spec is code." The Multi-phase plan playbook writes a plan only on request ([[2026-11-26 pstack Repository Snapshot]]).
- The skill-pack comparison talk sums up pstack's question as "can you prove it works?": weight on investigation, verification and multimodal review after the fact; "the build passed doesn't count as evidence". Reach for it when work gets gnarly: a bug you cannot reproduce, swarms and arenas, migrations, long-running or overnight agents ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

### How `/poteto-mode` works

- Two-step start: `/setup-pstack` (pick a budget and a model per role), then `/poteto-mode` for anything that needs rigor ([[2026-11-26 pstack Repository Snapshot]]).
- `/poteto-mode` matches the task to a playbook, copies its steps into the todo list, and calls other skills as steps need them; unmatched or large work goes to `/figure-it-out` ([[2026-11-26 pstack Repository Snapshot]]). It is a sticky Custom Mode that drives routing itself, unlike a router that only recommends ([[2026-10-13 Modern AI Engineering Workbook]]).
- The 22 playbooks at b7b93c3: Investigation, Bug fix, Perf issue, Hillclimb, Runtime forensics, Trace forensics, Feature, Refactoring, Prototype, Visual parity, Authoring a skill, Eval, Babysit, Shipping, Autonomous run, Autopilot-full, Autopilot-stack, Session pickup, Pause safely, Multi-phase plan, Worktree cleanup, Opening a PR ([[2026-11-26 pstack Repository Snapshot]]). Playbook steps each name a skill and end in a check, and the PR playbook is always last ([[2026-10-13 Modern AI Engineering Workbook]]).
- The reply must name each principle that shaped a decision and the choice it changed; users steer mid-task by naming a principle ("apply prove it works") ([[2026-11-26 pstack Repository Snapshot]]).

### Skills and principles

- 35 skills, including: poteto-mode, setup-pstack, how (subsystem walkthrough), why (why it was built that way, from source control, issue tracker, docs and chat), recall (rebuild context from chat history into a brief), correct (mine history for repeated mistake classes and fix each at the highest level), reflect, automate-me (draft your own `<name>-mode` skill from your transcripts), architect, arena, swarm, interrogate, tdd, no-comments, unslop (remove AI tells from writing), statechart, create-verification-skill, maintain-verification-skill, create-formal-verification-skill, maintain-formal-verification-skill, show-me-your-work, make-bot-ui and technical-writing ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).
- `create-verification-skill` generates a project-local verify skill with a [[Feature Map]], and `maintain-verification-skill` keeps it in sync ([[2026-10-13 Michelin Kitchen Not Software Factory]]). See [[Agent Verification]].
- `/statechart` visualizes state machines from the user's point of view, easier to review alongside videos and screenshots; poteto showed it in the November talk, whose slides also point to `/no-comments`, `/create-verification-skill` and `/create-formal-verification-skill` in pstack (08:26, 10:40, 11:34) ([[2026-11-14 All Code Is Slop Except Mine]]). [[TLA+]] is the default model-checking language for it and for the formal verification skills ([[2026-11-26 pstack Repository Snapshot]]). See [[Formal Verification]].
- `correct` (added 3 Oct 2026) reads recent commits, reverts, review comments and instruction files, groups mistakes into classes, fixes each at the highest level that works (architecture, types or lint, tests, docs last), and proves each new check fails on a real past mistake ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Retrospective Loop]].
- 24 principle skills in five groups: core (Laziness Protocol, Foundational Thinking, Redesign from First Principles, Attack the Premise, Subtract Before You Add, Minimize Reader Load, Outcome-Oriented Execution, Experience First, Exhaust the Design Space, [[Build the Lever]]), architecture (Model the Domain, Boundary Discipline, Type System Discipline, Make Operations Idempotent, Migrate Callers Then Delete Legacy APIs, Separate Before Serializing Shared State), verification (Prove It Works, Fix Root Causes, Sequence Verifiable Units, Test Behavior Not Implementation, Explain the Number), delegation (Guard the Context Window, Never Block on the Human), and meta ([[Encode Lessons in Structure]]) ([[2026-11-26 pstack Repository Snapshot]]). Each is a few sentences, with `disable-model-invocation: true` ([[2026-10-13 Modern AI Engineering Workbook]]).
- It adopted Matt Pocock's "tautological tests" tip ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

### Subagents, models and autopilot

- Two subagents: `poteto-agent` (a delegate that reads poteto-mode in full first) and Comment Sicko (a read-only comment reviewer used by `/no-comments`) ([[2026-11-26 pstack Repository Snapshot]]).
- Default models at b7b93c3: code, prose and judgment on Opus 5.5 xhigh-fast; mechanical edits and verification on Opus 5.5 high-fast; review panels of Fable 5.2 high, Opus 5.5 high-fast and Gemini 4 Neon xhigh; no role above xhigh; Fable outside a panel only when named or after two failed Opus runs ([[2026-11-26 pstack Repository Snapshot]]).
- Full autopilot: per-PR verifier agents fuzz the running app, fix, re-verify, then land ([[2026-10-13 Michelin Kitchen Not Software Factory]]). In `autopilot-full` no owner merges on its own verdict; only a clean verdict from fresh verifiers on the exact merging patch authorises merge. `shipping` uses one verifier per PR that did not write the code ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Code Review Agents]] and [[Sampled Review]].
- The guide's overnight chapter sets four preconditions before leaving a loop unattended: you did the task once by hand, the agent has your tools and signals, every stage proves its work and can stop the line, and repeated failures became tools or checks; "a duration is not a finish condition" ([[2026-11-26 pstack Repository Snapshot]]). See [[Long-Running Agents]].

### Automations and adapters

- Ships the dormant [[Benny]] automation pack for Slack issue triage and reproduction ([[2026-11-26 pstack Repository Snapshot]]).
- `/make-bot-ui` builds a local web page whose buttons wake a [[Grok Bot]] through a webhook routine; the sender key stays on a local server ([[2026-11-26 pstack Repository Snapshot]]).
- Ships a 10-page guide and a Claude Code adapter that maps Cursor tool names, subagent fields, models and paths; Cursor-only features are skipped with a one-line note ([[2026-11-26 pstack Repository Snapshot]]).
- Depends on `cursor-team-kit` for `/deslop`, `control-cli` and `control-ui`, and uses the Cursor built-ins `/loop`, `/create-skill` and `/autopilot` ([[2026-11-26 pstack Repository Snapshot]]).

## Relationships

- Author: [[poteto]]. Host: [[Cursor]]. Second harness: [[Claude Code]].
- Compared with [[Matt Pocock Skills]] and [[Addy Osmani Agent Skills]]: pstack has no planning skills and puts its weight on proof after the fact ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). The Michelin report calls pstack and Pocock's library complementary ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Concepts: [[Agent Skills]], [[Agent Verification]], [[Encode Lessons in Structure]], [[Trust Ladder]], [[AI Slop]], [[Decision Log]] (principle naming in replies).

## Open Questions

- Contents change between snapshots: 23 playbooks at dbf4981 (13 Oct 2026, including orchestrate) and 22 at b7b93c3 (26 Nov 2026, no Orchestrate playbook) ([[2026-10-13 Modern AI Engineering Workbook]], [[2026-11-26 pstack Repository Snapshot]]).
- Review panel models: the Michelin report says the default panel pairs Opus 5.5 with Grok ([[2026-10-13 Michelin Kitchen Not Software Factory]]); the b7b93c3 defaults have no Grok model (Fable 5.2, Opus 5.5, Gemini 4 Neon) ([[2026-11-26 pstack Repository Snapshot]]). The workbook records the model rule moving Grok 4.5 to 4.6 to 4.7 between July and October 2026 ([[2026-10-13 Modern AI Engineering Workbook]]).
- The README says the skills ship code "at Cursor", while poteto's talk has poteto working on Grok Bot ([[2026-11-26 pstack Repository Snapshot]], [[2026-11-14 All Code Is Slop Except Mine]]).
- The comparison talk transcript says "potato mode"; Inference: it means `poteto-mode` ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- The snapshot has markdown only, so helper-script behaviour is known only from the skill text ([[2026-11-26 pstack Repository Snapshot]]).
