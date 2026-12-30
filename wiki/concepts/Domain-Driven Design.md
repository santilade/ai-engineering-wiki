---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]"]
related: ["[[Ubiquitous Language]]", "[[Ontology Engineering]]", "[[Tool Engineering]]", "[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[AI Engineering Disciplines]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[Semantic Layer]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Agent Conflict Resolution]]", "[[Patrick Debois]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]"]
supersedes: []
superseded_by: []
tags: [software-factories, domain-driven-design, ontology, software-design]
aliases: [DDD, Bounded Context, Anti-Corruption Layer]
---

Domain-Driven Design (DDD) is a software design method built on a domain model and one shared language per bounded context (Eric Evans) ([[2026-11-27 Matt Pocock Skills Repository]]; [[2026-11-30 Ontology Engineering Research]]). In 2026 practitioners apply it to coding agents so that agents do not mix up domain terms ([[2026-11-30 Ontology Engineering Research]]).

## Explanation

- One word, many meanings: "customer" can mean lead, prospect, consignee, debtor or claimant in different subdomains (Dennis Traub, AWS, 2026-05-21) ([[2026-11-30 Ontology Engineering Research]]).
- Agents "start each session with no memory of past clarifications", so practitioners write DDD glossaries into agent context files ([[2026-11-30 Ontology Engineering Research]]). See [[Ubiquitous Language]].
- Context-scoped tool names such as `refunds.create_partial` vs `accounting.reverse_transaction` encode the bounded context in the tool itself ([[2026-11-30 Ontology Engineering Research]]).
- An anti-corruption layer at the tool boundary turns the strings an LLM sends into domain objects ([[2026-11-30 Ontology Engineering Research]]).
- Silent term drift: an agent picks one meaning for a term ("booking" in revenue recognition vs "reservation" in risk allocation) and writes plausible code that compiles and passes tests; the error appears in production ([[2026-11-30 Ontology Engineering Research]]).

## Examples

- [[Matt Pocock]] credits *Domain-Driven Design* (and *The Pragmatic Programmer*) as the lineage of the skill pack ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Matt Pocock Skills]]: the `domain-modeling` skill challenges terms against `GLOSSARY.md`, invents edge-case scenarios, cross-checks code and writes glossary entries and decision records inline ([[2026-11-27 Matt Pocock Skills Repository]]). Multi-context repos use a root `GLOSSARY-MAP.md` that points to one glossary per context ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Matt Pocock]] in April 2026 came to DDD through the verbosity problem: "everything I'm reading about DDD is just music to my ears", though he was "still kind of on the edge of exploring" it; what he took from it then is the [[Ubiquitous Language]] as a markdown glossary shared with the AI ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- [[Patrick Debois]] splits parallel agents' work by domain directories (billing, authentication) and modules, as a team splits tickets by expertise, and reads a change's risk from the folder it touches and its code owners: "we're reinventing DDD, but it's all cool" ([[2026-12-14 Multiplayer Software Factories]]). See [[Agent Conflict Resolution]].

## Related Ideas

- [[Ubiquitous Language]]: the DDD element that practitioners write into agent context files as a glossary ([[2026-11-30 Ontology Engineering Research]]).
- [[Ontology Engineering]]: the deck's discipline 10 asks for one meaning per term for the full system ([[2026-11-03 AI Engineering Disciplines Deck]]); DDD scopes meaning to a bounded context and translates between contexts ([[2026-11-30 Ontology Engineering Research]]).
- [[Tool Engineering]]: tool names and schemas carry the bounded context ([[2026-11-30 Ontology Engineering Research]]).

## Open Questions

- One language per bounded context (DDD) conflicts with the enterprise single-ontology view (Palantir, Microsoft) and with the deck's "one meaning for each term in all parts of the system" ([[2026-11-30 Ontology Engineering Research]]; [[2026-11-03 AI Engineering Disciplines Deck]]).
