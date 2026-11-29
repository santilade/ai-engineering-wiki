---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/repos/mattpocock-skills/README]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[AI Engineering Disciplines]]", "[[Ubiquitous Language]]", "[[Code Review Agents]]", "[[Kitchen Project]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[ai-code-review]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, domain-modeling]
aliases: [Ontology]
---
Ontology engineering defines entities, properties and relations once, so every tool, prompt, database and validator in an agent system shares one vocabulary. It is layer 10 of the [[AI Engineering Disciplines]]; the vault owner's kitchen POC (as of 2026-10-16) tries it as two small markdown ontologies rather than one company-wide model ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]], [[2026-10-16 AI Kitchen Operating Model#Foundations and vocabulary]]).

## Explanation

- Question: "What do the words mean, everywhere?" Symptom: parts of the system disagree on a term ([[2026-10-08 AI Engineering Disciplines#The map (slides 1-2)]], [[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).
- Without a shared ontology, CRM "account", billing "client", support "user" and prompt "customer" make the agent join the wrong records; with one Customer/Order/Ticket model the query is unambiguous ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- The deck calls it the oldest discipline, borrowed from knowledge graphs and the semantic web and revived by agents ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).

## Examples

- AI code review: Finding, Evidence and ContextBlock are defined once; a finding is open, resolved, dismissed, pre-existing or follow-up ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]).
- Contract management: one model each for storage and transport agreements, addendum, group contracts policy, CEO instruction and terms ([[2026-10-08 AI Engineering Disciplines#Example 1: contract management (slide 14)]]).
- Kitchen POC choice (as of 2026-10-16): a chain ontology for how the team works and a project ontology (`docs/ontology.md`) for the domain, with Term, Meaning, Avoid and In code columns. No company-wide domain ontology; a markdown file, not a database, because a vector store returns the closest match, not the definition; a graph store only past about 150 terms ([[2026-10-16 AI Kitchen Operating Model#Foundations and vocabulary]]).
- The kitchen POC's planning branch (as of 2026-10-16) lets agents write only to `.kitchen/`, the ontology and ADRs ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]).
- Kitchen POC upkeep (as of 2026-10-30 to 2026-10-31): implementers report new terms and add the ontology row in the same commit; `implement check` warns on new public classes missing from the ontology; checks list stale "In code" references; reviews put settled names on the same MR. An Avoid word stays only if it almost always means the project's own thing ([[2026-11-28 Confirmed Past Session Conclusions#Ontology Upkeep in the Loops]]).
- Kitchen POC quality words (decided 2026-10-26): Quality signal, Signal journal, Lesson, Guardrail, Guardrail level, Grandfathered breaks, Architecture finding, Tech-debt issue and Tech-debt intake; "Rule" stays the owner-written guard rule, and a lint or `ast` check is a Guardrail at the check level ([[2026-11-28 Kitchen Repo Docs Snapshot#Ontology Terms]]; [[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]).
- Kitchen POC writing (as of 2026-11-28): every kept text (Jira, plans, commits, MRs, issues, reports) follows ASD-STE100 rules (procedural sentences at most 20 words, descriptive at most 25) with the project's ontology terms; chat gets only the basics ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]). In ai-code-review (as of 2026-11-20) the style check logs warnings and never changes a finding, and a project without a kitchen ontology gets no project-terms section ([[2026-11-20 AI Code Review Repo Docs Snapshot#Pipeline Stages]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Collect Stage]]).


## Related Ideas

- [[Ubiquitous Language]]: Pocock's project glossary (term, definition, _Avoid_ synonyms, relationships, flagged ambiguities) does the same job at project level ([[2026-11-27 Matt Pocock Skills Repo#Glossary conventions]]). Inference: the kitchen POC's project ontology columns mirror this format.

## Open Questions

- The disciplines deck defines the ontology "once for the whole system", while the kitchen POC (as of 2026-10-16) declines a company-wide domain ontology and keeps one per project ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]], [[2026-10-16 AI Kitchen Operating Model#Foundations and vocabulary]]). Inference: "system" may mean one agent system, which fits one project.
