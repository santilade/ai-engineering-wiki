---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]"]
related: ["[[poteto]]", "[[Cursor]]", "[[Claude Code]]", "[[Benny]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[Agent Skills]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Decision Log]]", "[[Agent Loop]]", "[[Context Engineering]]", "[[Spec-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Retrospective Loop]]", "[[Progressive Autonomy]]", "[[Agent Orchestration Patterns]]", "[[Software Factory]]", "[[Kitchen Project]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[Harness Engineering]]", "[[One-Way and Two-Way Doors]]", "[[Sampled Review]]", "[[Skill Evals]]", "[[Test-Driven Development]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
aliases: [cursor/plugins pstack, potato stack, P Stack, poteto-mode]
tags: [software-factories, agent-skills, cursor, agent-verification]
---
[[poteto]]'s [[Cursor]] plugin of agent skills ("potato stack"), centred on investigation, verification and parallel agents rather than planning ([[2026-11-28 Poteto Slop Into Gold Talk#Verification]]; [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]]). At commit b7b93c3 it ships 59 skills (the `poteto-mode` router, 22 playbooks, 24 principle skills), two subagents and the [[Benny]] automation pack, with a [[Claude Code]] adapter ([[2026-11-26 pstack Repo]]).

## Details

### Location and versions

- Canonical home github.com/cursor/plugins/tree/main/pstack; mirror backnotprop/pstack ([[2026-11-26 pstack Repo]]; [[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- Versions read by the vault's sources: `dbf4981` (v0.15.23) by the workbook, `f713f14` (v0.15.25) by the kitchen operating model, `b7b93c3` (2026-11-26) by the repo snapshot ([[2026-10-13 Modern AI Engineering Workbook#Open Questions]]; [[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]; [[2026-11-26 pstack Repo]]).
- The workbook counts 24 principle skills and 23 playbooks; the snapshot counts 24 principle skills and 22 playbooks ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]; [[2026-11-26 pstack Repo#poteto-mode router]]).

### Philosophy

- "If you want to go fast, go deep first": less code of higher quality, not throughput without quality ([[2026-11-26 pstack Repo#Philosophy]]).
- "Fearless parallelism": trust one agent to write verifiable code, then run many in parallel ([[2026-11-26 pstack Repo#Philosophy]]).
- Multi-model by design: default review and design panels seat one each of Fable 5.2, Opus 5.5 and Gemini 4 Neon ([[2026-11-26 pstack Repo#Philosophy]]). See [[Code Review Agents]].
- No up-front planning skill: pstack relies on Cursor's plan mode, and poteto says "i don't believe in planning. the best spec is code." Plans still exist: the Multi-phase plan playbook and `/figure-it-out` write them, but only after prototypes settle the design. This is nuance, not a contradiction ([[2026-11-26 pstack Repo#Philosophy]], [[2026-11-26 pstack Repo#The 22 playbooks]]). The video calls its core question "can you prove it works?" and quotes "the build passed doesn't count as evidence" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]]).

### poteto-mode router

- `/poteto-mode` reads an inline principles index, matches one of 22 playbooks, copies its steps into the todo list, routes to other skills, and unslops its replies; unmatched or large work goes to `/figure-it-out` ([[2026-11-26 pstack Repo#poteto-mode router]]).
- Each reply names each principle that shaped a decision and the choice it changed ([[2026-11-26 pstack Repo#poteto-mode router]]).
- Autonomy: reversible work proceeds without asking; it pauses only for force-push to shared branches, deploys, data deletion and customer messages ([[2026-11-26 pstack Repo#poteto-mode router]]).
- Every spawned agent starts with "Read <path>/worker.md before anything else.", which carries operator rules such as "never ask" and PRs ready, not draft ([[2026-11-26 pstack Repo#poteto-mode router]]).

### Verification and review

- `/create-verification-skill` generates a project-local `verify-<app>` skill (Launch, Doctor, Drive, Evidence, Cleanup, Helpers, feature map) that must prove itself once; `/maintain-verification-skill` keeps it honest; the guide calls it the item that pays off most ([[2026-11-26 pstack Repo#Review and verification skills]]). See [[Agent Verification]].
- The podcast report calls the verification skill the one skill that belongs in every toolkit ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]).
- `/statechart` checks a TLA+ model and draws the state machine from the user's point of view for review beside videos and screenshots ([[2026-11-28 Poteto Slop Into Gold Talk#Verification]]).
- `/interrogate`: adversaries on several models try to break a change; only findings a rerun proves survive. `/arena`'s judge is never from the parent's vendor. `/blast-radius` grades safety claims up to running code ([[2026-11-26 pstack Repo#Review and verification skills]]).
- Only a verdict from an agent that did not write the code counts; green CI and bot approvals are not verdicts ([[2026-11-26 pstack Repo#Workflow from understanding to shipping]]). The vault owner's deck quotes it: "no agent merges on its own verdict; a fresh verifier decides" ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- Comment Sicko is a read-only comment reviewer behind `/no-comments`, because an author defends its own comments ([[2026-11-26 pstack Repo#Agents]]).

### Overnight runs

- Overnight contract: goal, "done means" predicate, fresh worktree, pre-granted permissions, `/loop` until done, escape hatch; "a duration is not a finish condition" ([[2026-11-26 pstack Repo#Overnight runs and loops]]; [[2026-11-26 pstack Repo#Notable Quotes]]). See [[Agent Loop]].
- Autopilot-full: one owner agent per PR, a swarm of fresh verifiers, merge only on a verified patch (`git patch-id`), an hourly loop audit ([[2026-11-26 pstack Repo#Overnight runs and loops]]; [[2026-10-13 Modern AI Engineering Workbook#Loops and review]]).
- `/show-me-your-work` keeps an append-only TSV [[Decision Log]] reviewed by another vendor's model ([[2026-11-26 pstack Repo#Overnight runs and loops]]).

### Self-improvement

- `/reflect` turns session lessons into skill edits; `/correct` fixes repeated mistake classes at the highest level (architecture, types/lint, tests, docs last); `/automate-me` drafts a personal `-mode` skill from transcripts ([[2026-11-26 pstack Repo#Self-improvement]]).
- The workbook reads `/correct` as the trust ladder in code: classes after two occurrences, highest-level fix, each check proven to fail on a past mistake ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]). See [[Retrospective Loop]] and [[Encode Lessons in Structure]].

### Install, harnesses and dependencies

- `/setup-pstack` writes a per-role model rule with budgets large, medium, small; defaults Opus 5.5 xhigh for code and judgement ([[2026-11-26 pstack Repo#Install and model roles]]).
- Claude Code install via the cursor/plugins marketplace; an adapter maps Cursor tool, subagent, model and path names; Cursor-only features are skipped with a note ([[2026-11-26 pstack Repo#Claude Code adapter]]).
- Depends on Cursor's cursor-team-kit plugin for `/deslop`, control-cli and control-ui ([[2026-11-26 pstack Repo#Not shipped here]]).
- Ships the dormant, Cursor-only [[Benny]] pack for Slack issue triage and repro ([[2026-11-26 pstack Repo#Benny automations]]).

### Use in the vault owner's design

- The podcast report lists pstack items it names: poteto-mode, create/maintain-verification-skill, how, why, unslop, recall ([[2026-10-13 Michelin Kitchen Not Software Factory#pstack items named]]).
- The kitchen POC loaded (as of 2026-10-16) pstack principles into its role skills (prove-it-works, build-the-lever, encode-lessons-in-structure, guard-the-context-window, attack-the-premise) and took orchestrate's brief fields for the Coordinator and blast-radius for the Risk scorer ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]; [[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).
- Clashes the kitchen POC set aside (as of 2026-10-16): benny goes from reproduction to fix on its own, and orchestrate runs the coordinator as one long session; the kitchen POC used a fresh typed call per decision ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- The deck notes that poteto, pstack and Stripe agree that a deterministic step costs no tokens and gives the same result each time ([[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]]).

## Comparison with other skill packs

| | pstack | [[Matt Pocock Skills]] | [[Addy Osmani Agent Skills]] |
| --- | --- | --- | --- |
| Weight | Verification, investigation, parallel agents | Alignment before code | Full lifecycle with gates |
| Planning | Plan after prototypes | Grilling, spec, tickets | Gated spec, plan, tasks |
| Human role | Pauses only for irreversible actions | Light, at grilling and tickets | Orchestrator, checkpoint per phase |
| Comments | Banned by a dedicated reviewer | Not stated in the sources | Keeps "why" comments |
| Host | Cursor first, Claude Code adapter | Claude Code first | Many hosts |

Sources: [[2026-11-26 pstack Repo#poteto-mode router]]; [[2026-11-26 pstack Repo#Agents]]; [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]]; [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]; [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Comparison with other packs (the repository's own view)]]; [[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]].

- The video's advice: reach for pstack for bugs you cannot reproduce, migrations, overnight agents and Cursor with several models ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]]).
- The workbook contrasts the routers: poteto-mode drives, Pocock's `ask-matt` recommends ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- Comments: pstack and poteto's team ban nearly all comments ([[2026-11-26 pstack Repo#Agents]]; [[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]), while Osmani's pack keeps "why" comments and forbids removing comments the agent does not understand ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). The vault owner confirmed (2026-11-28) that poteto and Osmani differ in philosophy here; the sources do not contradict each other.
- Autonomy: pstack proceeds without asking on reversible work and poteto's agents merge after verification ([[2026-11-26 pstack Repo#poteto-mode router]], [[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]); Osmani's pack makes the person the orchestrator, with a checkpoint per phase ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).
- Like [[Superpowers]], pstack favours long autonomous runs; unlike it, it has no up-front planning pipeline ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]; [[2026-11-26 pstack Repo#Philosophy]]).

## Relationships

- Author: [[poteto]]; host: [[Cursor]] (cursor/plugins); second harness: [[Claude Code]].
- Contains [[Benny]].
- Embodies [[Agent Verification]], [[Deterministic Agent Guardrails]], [[Decision Log]] and [[Progressive Autonomy]] ("earn trust first") ([[2026-11-26 pstack Repo#Overnight runs and loops]]).
- Borrowed by the vault owner's [[Kitchen Project]] POC.

## Open Questions

> [!warning] Superseded (2026-11-28): the vault owner confirmed that poteto now works on Grok Bot at SpaceX. Cursor is a past employer. See [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]].
- poteto's employer: the pstack README says these are the skills used "to ship at Cursor" ([[2026-11-26 pstack Repo#Philosophy]]); the talk calls Cursor the previous company and says poteto now works on Grok Bot ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]).

- Much overnight and autopilot machinery is Cursor-only; model names and defaults describe one commit only ([[2026-11-26 pstack Repo#Open Questions]]).
- Playbook count: 23 in the workbook, 22 in the snapshot ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]; [[2026-11-26 pstack Repo#poteto-mode router]]). Inference: version drift.
