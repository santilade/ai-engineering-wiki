---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]"]
related: ["[[pstack]]", "[[Cursor]]", "[[Dune Framework]]", "[[Matt Pocock]]", "[[Addy Osmani]]", "[[Benny]]", "[[Software Factory]]", "[[Michelin Kitchen]]", "[[Progressive Autonomy]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Inner Loop and Outer Loop]]", "[[Sampled Review]]", "[[Gardening Loops]]", "[[Agent Orchestration Patterns]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-26 pstack Repo]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Dark Factory]]", "[[Encode Lessons in Structure]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[One-Way and Two-Way Doors]]", "[[Project Readiness]]", "[[Spec-Driven Development]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, person, agent-engineering]
aliases: [Lauren Tan, Poteto, Potato]
---
Engineer (real name Lauren Tan) who wrote [[pstack]] and argues that agent output scales only after the environment earns trust: deterministic guardrails first, verification next, prose last ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]], [[2026-11-26 pstack Repo#Philosophy]]). The vault owner's factory POC (deck, 2026-11-25) takes its three-layer model (codebase, inner loop, outer loop) from her ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).

## Details

### Identity and career

- Real name Lauren Tan, stated in the talk ("also known as Lauren"), the comparison video, both of the vault owner's poteto reports and the CTO deck ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]], [[2026-10-13 Michelin Kitchen Not Software Factory#Entities]], [[2026-11-25 Software Factory Deck#Background (slide 2)]]).
- Pronouns: she/her, as in the workbook ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]). The vault owner's Michelin report uses "he"; that is an error, and the vault owner confirmed she/her (2026-11-28) ([[2026-10-13 Michelin Kitchen Not Software Factory#Summary]]).
- Background: React team at Meta, also Netflix; on the React core team, helps build and maintain React Compiler ([[2026-11-26 pstack Repo#Philosophy]], [[2026-10-13 Michelin Kitchen Not Software Factory#Entities]]).
- 2026 timeline from the vault owner's report: burnt out at Meta in Jan-Feb, started an AI-coding side project whose skills folder became pstack, joined [[Cursor]] in March, built Cursor's first verification skill from April, then built [[Dune Framework|Dune]] and strict lint rules, then connected the outer loop ([[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]]).
- Earlier public repos: noodle and brainmaxxing (Feb 2026), how, verification-skill-example ([[2026-10-13 Modern AI Engineering Workbook#Inputs and the diagnostic habit]]).
- Works on the Cursor agents window and Grok Bot, and runs more than 10 coordinator agents at once ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]). In the talk she introduces herself as working on Grok Bot at "SpaceX SI" (as transcribed) and call Cursor the previous company ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]], [[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).

### Output claims

- The PR counts grow over time; they do not contradict each other (vault owner, 2026-11-28):
  - 21 Sep 2026 (posting date per the workbook): the audio says about 2,000 PRs a month, self-reported and mostly maintenance; the post title says 2,500 ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]], [[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]).
  - 13 Oct 2026: the vault owner's Michelin report rounds the same claim to 2,500 PRs a month ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]).
  - Later (the "Slop Into Gold" talk, November 2026 or shortly before): about 3,000 PRs to production in one month, many shipped while asleep, after six months of environment work ([[2026-11-28 Poteto Slop Into Gold Talk#Summary]], [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]).
  - The vault owner's CTO deck says "thousands of pull requests a month" ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- All sources agree that most of the volume is gardening: bug fixes, performance work, banned-pattern removal, migrations ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]], [[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]). See [[Gardening Loops]].

### Ideas

- Trust before throughput: prefers "trust" to "software factory" as the framing, and to her the factory buzzword suggests volume without craft; her counter-metaphor is the [[Michelin Kitchen]] ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]], [[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).
- Inverse pyramid ([[Deterministic Agent Guardrails]]): turn each correction into a lint rule, type, test or better API; ban what needs nuance (useEffect, most comments); forbid cross-directory imports; write AGENTS.md prose last ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]], [[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]]). The workbook gives her ordering, most durable first: architecture, then types/lint/CI, then rules and skills, then style guides and human review ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]).
- [[Agent Verification]] is "the most important skill": a CLI to run the app plus a feature map; most of her tokens go to verification ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]], [[2026-11-28 Poteto Slop Into Gold Talk#Verification]]).
- Order matters: if the inner loop produces slop, an outer loop only produces more slop ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]], [[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]). See [[Inner Loop and Outer Loop]].
- Agents merge their own PRs after verification; review happens afterwards by sampling the commit history each morning ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]). See [[Sampled Review]].
- "i don't believe in planning. the best spec is code." ([[2026-11-26 pstack Repo#Philosophy]]).

### How sources frame her

- The vault owner's CTO deck uses her as a reference figure and credits her with the three-layer model the [[Factory Project]] POC follows (as of 2026-11-25) ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- The comparison video reads her pack as answering "Can you prove it works?" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]]).
- In the conversation with [[Matt Pocock]], poteto copied Pocock's "tautological tests" tip into pstack and endorses his tip to mine past transcripts ([[2026-10-13 Michelin Kitchen Not Software Factory#Intent and language]], [[2026-10-13 Michelin Kitchen Not Software Factory#Skills philosophy]]).

## Relationships

- Author of [[pstack]], a [[Cursor]] plugin, and of its /statechart skill and [[Benny]] automation pack ([[2026-11-28 Poteto Slop Into Gold Talk#Verification]], [[2026-11-26 pstack Repo#Benny automations]]).
- Builder of [[Dune Framework]] ([[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]]).
- Guest of [[Matt Pocock]] in the conversation behind the [[Michelin Kitchen]] report ([[2026-10-13 Michelin Kitchen Not Software Factory#Entities]]).
- Contrasted with [[Addy Osmani]] on comments and autonomy (see Where They Differ).

## Where They Differ

poteto and [[Addy Osmani]] hold different philosophies on comments and autonomy; the vault owner confirmed (2026-11-28) that this is a difference in approach, not a contradiction between sources.

- Comments: poteto's Grok Bot bans about 99% of code comments, because they go stale, humans do not read them, they give agents an escape hatch and they are not enforceable ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]). Osmani's pack keeps "why" comments and tells agents not to remove comments they do not understand ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (verify, review, ship)]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).
- Autonomy: poteto lets agents merge their own PRs after verification and reviews afterwards by sampling ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]). Osmani makes the person the orchestrator, with a human checkpoint at each phase ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).

## Open Questions

> [!warning] Superseded (2026-11-28): the vault owner confirmed that poteto now works on Grok Bot at SpaceX. Cursor is a past employer. See [[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]].
- Employer: the deck lists "Staff Engineer at Meta and Cursor, Principal Engineer at SpaceX" ([[2026-11-25 Software Factory Deck#Background (slide 2)]]); the video and the pstack repo place her at Cursor ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#pstack (as the video describes it)]], [[2026-11-26 pstack Repo#Philosophy]]); the talk says Cursor was the previous company and she now works on Grok Bot at "SpaceX SI" ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]). The vault owner's report says Cursor is referred to in passing as part of "SpaceX AI" ([[2026-10-13 Michelin Kitchen Not Software Factory#Entities]]). A job change or a corporate link may explain this; unverified.

- Talk date: the workbook says the talk behind the 2,000-2,500 count was posted 21 Sep 2026; the vault owner's report places it in early October 2026 ([[2026-10-13 Modern AI Engineering Workbook#Open Questions]], [[2026-10-13 Michelin Kitchen Not Software Factory#Open Questions]]). The sources do not settle which date is right.
