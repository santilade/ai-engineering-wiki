---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[poteto]]", "[[Matt Pocock]]", "[[Deterministic Agent Guardrails]]", "[[Constraint-Driven Development]]", "[[Agent Orchestration Patterns]]", "[[Software Factory]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-25 Software Factory Deck]]", "[[Doubt-Driven Development]]", "[[Progressive Autonomy]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, person, agent-skills]
aliases: [Osmani, Addy, addyosmani]
---
Long-time Google engineer, reported to have moved to Anthropic, who created the [[Addy Osmani Agent Skills]] pack: Google-style engineering discipline written as workflows a coding agent must follow ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]], [[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]).

## Details

### Background

- The comparison video describes him as one of Google's most respected engineers for over a decade, author of Learning JavaScript Design Patterns, and lead of Chrome developer experience and web performance work (Lighthouse, Core Web Vitals) ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]).
- Employer: the vault owner's CTO deck lists him as "Director at Google, now at Anthropic" ([[2026-11-25 Software Factory Deck#Background (slide 2)]]); the video says he "recently just moved to Anthropic" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]). The two agree, but neither is a primary source.

### The pack

- Creator of addyosmani/agent-skills, with collaborators Federico Bartoli and Joan León ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Pack size: the repo snapshot at commit e997ac5 (2026-11-23) has 26 skills and 5 personas ([[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]]). The comparison video's 25 skills and 4 personas are older and superseded by the snapshot ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]).
- The repo frames skills as senior-engineer and Google engineering practice encoded for agents ([[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]); the digest says the pack draws heavily on Software Engineering at Google and Google's eng practices ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Summary]]).
- The example CONSTRAINTS.md in the constraint skill lists "@addy" as reviewer and owner ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]). See [[Constraint-Driven Development]].
- The person is the orchestrator: a human checkpoint at each phase, because a full-lifecycle agent loses detail and uses about twice the tokens ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). See [[Agent Orchestration Patterns]].

### The ratchet

- The vault owner's deck credits him with the lint ratchet: no new hits of a banned pattern, and the count of old hits only goes down ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). His digest states the rollout form of the same idea: each adoption phase adds a gate that never comes off ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). See [[Deterministic Agent Guardrails]].

## Relationships

- Author of [[Addy Osmani Agent Skills]], compared with [[Matt Pocock Skills]] and [[pstack]] as "the third of the big three" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Summary]]).
- Reference figure in the vault owner's [[Software Factory]] deck, next to [[poteto]], [[Matt Pocock]] and [[Zach Lloyd]] ([[2026-11-25 Software Factory Deck#Background (slide 2)]]).

## Where They Differ

The vault owner confirmed (2026-11-28) that poteto and Osmani differ in philosophy here; the sources do not contradict each other.

- Comments: his pack keeps "why" comments and tells agents not to remove comments they do not understand ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (verify, review, ship)]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]); [[poteto]]'s Grok Bot bans about 99% of comments ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
- Autonomy: he wants a person to approve each phase ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]); poteto lets agents merge their own PRs after verification ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]).

## Open Questions

- The move to Anthropic is not confirmed by a primary source.
