---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Grilling]]", "[[Deep Modules]]", "[[Spec-Driven Development]]", "[[Context Engineering]]", "[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[One-Way and Two-Way Doors]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[Ontology Engineering]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[Kitchen Project]]"]
supersedes: []
superseded_by: []
tags: [software-factories, domain-driven-design, agent-skills]
aliases: [domain glossary, GLOSSARY.md, shared language]
---
A project glossary, from domain-driven design, that agents and humans share so that code, docs and conversation use the same names. Matt Pocock uses it as his fix for verbose agents and calls it "the single coolest technique in this repo".

## Explanation

- Pocock routes the failure mode "verbosity" to a shared language: a `GLOSSARY.md` so agents stop using "20 words where 1 will do". Example term: "the materialization cascade" ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]], [[2026-10-13 Modern AI Engineering Workbook#Inputs and the diagnostic habit]]).
- Benefits: consistent naming, easier navigation, fewer thinking tokens ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]).
- Format: each term with a definition and _Avoid_ synonyms, then Relationships and Flagged ambiguities ([[2026-11-27 Matt Pocock Skills Repo#Glossary conventions]]).
- `domain-modeling` writes terms the moment they settle; it writes an ADR only if a decision is hard to reverse, surprising, and a real trade-off ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). `grill-with-docs` calls it inline during a grilling session ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- After shipping, the spec goes stale, but the glossary and ADRs last ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Kitchen POC ontology upkeep (as of 2026-10-30 to 2026-10-31): new terms land in the same commit as the code, checks warn on missing or stale terms, and an Avoid word stays only if it almost always means the project's own thing ([[2026-11-28 Confirmed Past Session Conclusions#Ontology Upkeep in the Loops]]). See [[Ontology Engineering]].


## Elsewhere

- The comparison video lists the shared-language glossary and ADRs among Pocock's main ideas and credits his debt to domain-driven design ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]]).
- The workbook's day 1 plan for a skills repo pairs a ~100-line navigation-only AGENTS.md with a `GLOSSARY.md` ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- The vault owner's Stage 3 design (2026-11-14) proposes keeping the glossary in the project repo for the factory POC, with `KITCHEN.md`, architecture and decisions ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]).
- Words are compressed intent: poteto and Pocock name words that change agent behaviour (TDD, tautological, grill, verification, gardening) ([[2026-10-13 Michelin Kitchen Not Software Factory#Intent and language]]).
- Kitchen POC Jira keys (as of 2026-11-28): slices are named by their Jira key once they have one; plan ids are dashless (`AC1`, `S1`) because Jira links `AC-1` as an issue key; every Jira write shows the dry-run issue tree and waits for an explicit yes ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).
- Kitchen POC quality words (decided 2026-10-26): the ontology names the quality loop's parts Quality signal, Signal journal, Lesson, Guardrail, Guardrail level, Grandfathered breaks, Architecture finding, Tech-debt issue and Tech-debt intake, and keeps "Rule" for the owner-written guard rule ([[2026-11-28 Kitchen Repo Docs Snapshot#Ontology Terms]]; [[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]). See [[Ontology Engineering]].

## Related Ideas

- [[Grilling]]: where new terms are found.
- [[Deep Modules]]: Pocock's codebase-design skill has its own strict vocabulary.
- [[Context Engineering]]: Pocock's leading words anchor behaviour in the same way.
