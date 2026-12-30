---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]"]
related: ["[[Domain-Driven Design]]", "[[Ontology Engineering]]", "[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Grilling]]", "[[Architecture Decision Records]]", "[[Deep Modules]]", "[[Agent Instruction Files]]", "[[AI Engineering Disciplines]]", "[[Context Engineering]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Feature Map]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]"]
supersedes: []
superseded_by: []
tags: [software-factories, domain-driven-design, ontology, agent-skills]
aliases: [Domain Glossary, Glossary, GLOSSARY.md, CONTEXT.md, Shared Language, Domain Modeling, ubiquitous-language skill]
---

Ubiquitous language is the shared domain vocabulary of [[Domain-Driven Design]] (Eric Evans) ([[2026-11-27 Matt Pocock Skills Repository]]). In agent work it is a glossary file (GLOSSARY.md, CONTEXT.md, or a section of CLAUDE.md or AGENTS.md) that humans, code and agents all use, so terms stay consistent across sessions ([[2026-11-30 Ontology Engineering Research]]; [[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

- Why agents need it: they "start each session with no memory of past clarifications" ([[2026-11-30 Ontology Engineering Research]]).
- Incremental glossary: add one line each time the agent misreads a term, and keep "avoid" lists of banned synonyms (Dennis Traub) ([[2026-11-30 Ontology Engineering Research]]).
- [[Matt Pocock]]'s README routes "The agent is way too verbose" to a shared language in `GLOSSARY.md` and calls it "the single coolest technique in this repo" ([[2026-11-27 Matt Pocock Skills Repository]]). Example: "a lesson inside a section of a course is made 'real' (i.e. given a spot in the file system)" becomes "the materialization cascade" ([[2026-11-27 Matt Pocock Skills Repository]]).
- Claimed benefits: consistent names for variables, functions and files; easier navigation for the agent; fewer thinking tokens ([[2026-11-27 Matt Pocock Skills Repository]]).
- Glossary format: one or two sentences on what a term *is*, an `_Avoid_:` list of rejected synonyms, bold cross-references, only project-specific terms, no implementation details ([[2026-11-27 Matt Pocock Skills Repository]]).
- Multi-context repos use a root `GLOSSARY-MAP.md` that points to per-context `GLOSSARY.md` files and their relationships; files are created lazily ([[2026-11-27 Matt Pocock Skills Repository]]).
- If a needed concept is not in the glossary, either you are inventing language (reconsider) or there is a real gap ([[2026-11-27 Matt Pocock Skills Repository]]).

### In Pocock's April 2026 talk

The earliest form in the wiki, seven months before the `GLOSSARY.md` snapshot ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).

- The failure mode is the AI being "way too verbose", like talking "at cross-purposes"; it resembles a developer and a domain expert with no shared terms, where you translate words you do not understand into code neither of you understands (slide "Developer vs Domain Expert") ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Definition he uses: conversations among developers, expressions of the code and conversations with domain experts "are all derived from the same domain model"; in practice "a markdown file full of a list of terms that you and the AI have in common" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Then a ubiquitous-language skill: it "scans your code base, looks for terminology" and writes the ubiquitous-language markdown file as markdown tables. He keeps it open while grilling and planning, so it is read by both him and the AI ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Claimed effect, from reading thinking traces: better planning, less verbose thinking, and an implementation "more aligned with what you actually planned" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- The module map of [[Deep Modules]] should also be "part of our ubiquitous language" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- He was then new to DDD: "still kind of on the edge of exploring" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).

## Examples

- In June 2026 Pocock described `domain-modeling` as updating "a local glossary called context.md" and creating architectural decision records, with both templates behind context pointers ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). Inference: this supports reading `CONTEXT.md` as the earlier name of `GLOSSARY.md` (see Open Questions).
- `domain-modeling` (Pocock): challenge terms that conflict with the glossary, sharpen fuzzy words ("account": Customer or User?), stress-test with invented edge cases, cross-check code, and update `GLOSSARY.md` the moment a term resolves ([[2026-11-27 Matt Pocock Skills Repository]]). `grill-with-docs` combines [[Grilling]] with domain-modeling and writes the glossary and [[Architecture Decision Records|ADRs]] inline ([[2026-11-27 Matt Pocock Skills Repository]]).
- In the skill-pack comparison, Pocock's pack builds a shared-language glossary as part of agreeing what to build ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- The Modern AI Engineering Workbook routes "two agents return different numbers for the same word" to the ontology discipline with a glossary as one fix, and puts `GLOSSARY.md` with "the ten terms you already use" on day 1 of a new skills repo ([[2026-10-13 Modern AI Engineering Workbook]]).

## Related Ideas

- [[Domain-Driven Design]]: the parent method; a bounded context gets its own language ([[2026-11-30 Ontology Engineering Research]]).
- [[Ontology Engineering]]: code-level glossaries are one of four carriers of an ontology for agents ([[2026-11-30 Ontology Engineering Research]]).
- [[Agent Instruction Files]]: CLAUDE.md and AGENTS.md often hold the glossary ([[2026-11-30 Ontology Engineering Research]]).
- [[Architecture Decision Records]]: written next to the glossary by the same skills ([[2026-11-27 Matt Pocock Skills Repository]]).

## Open Questions

- File name: the research notes (from an AI Hero article) say Pocock's domain-modeling skill writes a `CONTEXT.md` glossary ([[2026-11-30 Ontology Engineering Research]]); the repository changelog renamed `CONTEXT.md` to `GLOSSARY.md` in 1.3.0 ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: the article describes an earlier version; Pocock's June 2026 talk still says "context.md" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). An even earlier one: in April 2026 a skill Pocock calls the ubiquitous-language skill wrote "the ubiquitous language markdown file" by scanning the codebase, not by interview ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). Inference: the file name and skill name changed at least twice (ubiquitous-language file, `CONTEXT.md`, `GLOSSARY.md`), and the method moved from a codebase scan to `domain-modeling` during grilling.
