---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/Software Factory.pptx]]"]
related: ["[[poteto]]", "[[pstack]]", "[[Benny]]", "[[Dune Framework]]", "[[Claude Code]]", "[[Addy Osmani Agent Skills]]", "[[Agent Orchestration Patterns]]", "[[Inner Loop and Outer Loop]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-25 Software Factory Deck]]", "[[Agent Skills]]", "[[OpenCode]]"]
supersedes: []
superseded_by: []
tags: [software-factories, company, coding-agent]
aliases: [Cursor editor]
---
AI code editor company (an Electron app) whose plugin repository hosts [[pstack]], and whose Projects, Automations, cloud agents and Bugbot are the outer-loop machinery [[poteto]] builds on ([[2026-11-26 pstack Repo#Install and model roles]], [[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]], [[2026-10-13 Modern AI Engineering Workbook#Loops and review]]).

## Details

### Features the sources rely on

- Projects (10 Sep 2026): a persistent coordinator agent that writes no code and directs cloud subagents; poteto runs more than 10 at once ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]], [[2026-11-26 pstack Repo#Overnight runs and loops]], [[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]). See [[Agent Orchestration Patterns]].
- Cloud subagents with their own VM and branch, Automations, Bugbot, the `/loop` wake command, Custom Modes (Option/Alt+Enter keeps a skill on every turn), and built-in `/create-skill` and `/autopilot` ([[2026-11-26 pstack Repo#poteto-mode router]], [[2026-11-26 pstack Repo#Overnight runs and loops]], [[2026-11-26 pstack Repo#Not shipped here]]).
- Bugbot reads its config from the base branch, so a PR cannot change its own review ([[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]). See [[Code Review Agents]].
- Cursor Automations and Cursor Projects appear in the workbook's list of outer-loop triggers ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]). See [[Inner Loop and Outer Loop]].
- Ships the cursor-team-kit plugin with `/deslop`, control-cli and control-ui, which pstack depends on ([[2026-11-26 pstack Repo#Not shipped here]]).

### Home of pstack

- pstack is a Cursor plugin, installed with `/add-plugin pstack`, and works best there ([[2026-11-26 pstack Repo#Install and model roles]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]]).
- [[Benny]] is Cursor-only because it runs on Cursor Automations ([[2026-11-26 pstack Repo#Benny automations]]). On [[Claude Code]], pstack skips the steps that need Cursor-only features ([[2026-11-26 pstack Repo#Claude Code adapter]]).
- [[Addy Osmani Agent Skills]] also supports Cursor, through `.cursor/skills/` and `.cursor/rules/*.mdc` ([[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]]).

### poteto's work there

- poteto joined Cursor in March 2026 and built its first verification skill; every Cursor app now has an auto-maintained verification skill ([[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]], [[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]). See [[Agent Verification]].
- Anti-patterns poteto saw in Cursor: agents imported main-thread code into the renderer and spread imperative timers (`setTimeout`, `requestAnimationFrame`) with comments justifying them, which made the app laggy ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
- [[Dune Framework|Dune]] is described as Cursor's internal, closed-source framework for Electron apps ([[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]).
- Grok Bot routines start Cursor cloud agents and projects ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]).

## Relationships

- Employer, or past employer, of [[poteto]] (see Open Questions).
- Hosts [[pstack]] in the cursor/plugins repository ([[2026-11-26 pstack Repo#Entities]]).

## Open Questions

> [!warning] Superseded (2026-11-28): the vault owner confirmed that poteto now works on Grok Bot at SpaceX. Cursor is a past employer. See [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]].
- Is Cursor poteto's current employer? The pstack repo and the comparison video say yes ([[2026-11-26 pstack Repo#Philosophy]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]]); the talk calls it the previous company ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]); the deck lists both "Staff Engineer at Meta and Cursor" and "Principal Engineer at SpaceX" ([[2026-11-25 Software Factory Deck#Background (slide 2)]]).

- Corporate link: the vault owner's report says Cursor is referred to in passing as part of "SpaceX AI" ([[2026-10-13 Michelin Kitchen Not Software Factory#Entities]]); no other source confirms this.
- Who owns Dune and Grok Bot? The report calls Dune Cursor's framework ([[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]); the talk says Dune was built for Grok Bot, which poteto works on after leaving Cursor ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
