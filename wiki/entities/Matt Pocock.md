---
type: entity
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[Matt Pocock Skills]]", "[[poteto]]", "[[Addy Osmani]]", "[[Grilling]]", "[[Ubiquitous Language]]", "[[Deep Modules]]", "[[Wayfinding]]", "[[Michelin Kitchen]]", "[[Software Factory]]", "[[Ralph Loop]]", "[[Encode Lessons in Structure]]", "[[Retrospective Loop]]", "[[Spec-Driven Development]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Superpowers]]", "[[pstack]]", "[[Spec Kit]]", "[[Andrej Karpathy]]", "[[Agent Instruction Files]]", "[[Domain-Driven Design]]", "[[Agent Skills]]", "[[One-Way and Two-Way Doors]]", "[[Dark Factory]]", "[[Progressive Disclosure]]", "[[LLM Wiki]]", "[[Progressive Autonomy]]", "[[Context Engineering]]", "[[Spec Frameworks Compared]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-08-12 show-me Skill Post]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, person]
aliases: [mattpocock, Matt]
---

TypeScript educator (Total TypeScript, AI Hero) and author of the [[Matt Pocock Skills]] repository ("Skills For Real Engineers"), a set of small composable agent skills grounded in classic software-engineering books ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Michelin Kitchen Not Software Factory]]). Openly against frameworks that own the process ([[2026-11-27 Matt Pocock Skills Repository]]).

## Details

### Background

- Has a drama degree, teaches TypeScript (Total TypeScript), maintains a popular skills library, is filming a software-factory course, and earlier hosted Uncle Bob ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Runs the AI Hero site and newsletter (aihero.dev); the README claims about 60,000 newsletter subscribers ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- The README credits *The Pragmatic Programmer* (Thomas and Hunt), *Domain-Driven Design* (Eric Evans), *A Philosophy of Software Design* (John Ousterhout) and *Extreme Programming Explained* (Kent Beck) ([[2026-11-27 Matt Pocock Skills Repository]]); the talk also names The Pragmatic Programmer and DDD as the lineage ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Also authors Sandcastle, a deterministic loop for AFK agent work, which the implement-spec docs recommend over agent orchestration for truly AFK work ([[2026-11-27 Matt Pocock Skills Repository]]).

### Positions

- Rejects process-owning frameworks: "Approaches like GSD, BMAD, and Spec-Kit try to help by owning the process. But while doing so, they take away your control and make bugs in the process hard to resolve." ([[2026-11-27 Matt Pocock Skills Repository]]). The talk calls Pocock openly "anti-framework" and adds [[Superpowers]] to the list ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Personal rule for the repo: a behaviour that composes from existing skills does not get a new skill; the repo takes no new-skill contributions ([[2026-11-27 Matt Pocock Skills Repository]]).
- Uses GitHub, which is why GitHub is the first-class issue tracker in the skills ([[2026-11-27 Matt Pocock Skills Repository]]).
- Names four failure modes and routes each to a skill: misalignment to [[Grilling]], verbosity to a glossary ([[Ubiquitous Language]]), broken code to types, tests and `/diagnosing-bugs`, ball of mud to `/improve-codebase-architecture` ([[2026-10-13 Modern AI Engineering Workbook]]).
- AI Engineer talk (reported 26 Sep 2026): a factory is a system where agents and deterministic code start the work; it needs three brakes (cheap automated checks, an AI reviewer that commits fixes, human review for high-stakes changes); "stop the slop" first; PRs faster than humans can review make a "slop cannon" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Ran the cohort "Software Factories for Real Engineers" (9 to 20 Nov 2026), with an Environment plus Process layer and a Strategic layer ([[2026-10-13 Modern AI Engineering Workbook]]).
- Ralph tips: iteration caps of 5 to 10 for small tasks and 30 to 50 for larger ones; a Docker sandbox ([[2026-10-13 Modern AI Engineering Workbook]]); see [[Ralph Loop]].
- Cautions against auto-updating memory loops, and says thousand-ticket claims come from AI labs or companies with unlimited tokens ([[2026-10-13 Modern AI Engineering Workbook]]).

### In the conversation with poteto

- Known for the skills grill-me, wayfinder and docs, and for the tip on eliminating tautological tests, which [[pstack]] copied ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Interested in language: how an agent hooks onto a word and reuses it in its thinking traces ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Proposed the "dimmer switch" image (some parts of a factory dark, some lit), the extension "make it impossible in the environment" instead of correcting it in a prompt, and the tip to mine past transcripts for corrections ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Said "my kitchen has a capacity of one" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Note: that report calls the host only "Matt"; the identification as Matt Pocock comes from the raw folder name `poteto-x-matt-pocock` and the Total TypeScript detail ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

### Media

- Podcast with the Pragmatic Engineer (17 Sep 2026, "Memento-driven development"); Latent Space interview (20 Aug 2026) on wayfinder and AFK planning; a livestream with Lauren Tan (about 2 Oct 2026) ([[2026-10-13 Modern AI Engineering Workbook]]).

## Relationships

- Author of [[Matt Pocock Skills]] ([[2026-11-27 Matt Pocock Skills Repository]]).
- Conversation partner of [[poteto]] in the source of the [[Michelin Kitchen]] idea ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Compared with [[Addy Osmani]] and poteto in a skill-pack talk ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- The workbook says Pocock's factory definition is closer to the kitchen than to the dark factory ([[2026-10-13 Modern AI Engineering Workbook]]); see [[Software Factory]].
