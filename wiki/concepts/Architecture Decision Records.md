---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]", "[[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]"]
related: ["[[Decision Log]]", "[[Ubiquitous Language]]", "[[Grilling]]", "[[One-Way and Two-Way Doors]]", "[[Deep Modules]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[OpenSpec]]", "[[Delta Specs]]", "[[Context Graphs]]", "[[Software Factory]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Ontology Engineering Research]]", "[[pstack]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Kiro]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[2026-06-03 BDD ADR PRD WTF Capturing Decisions]]", "[[2026-07-31 Fighting Slop With Slop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, documentation, architecture]
aliases: [ADR, ADRs]
---

Short, durable records of hard-to-reverse decisions and the reasons for them, kept in the repo so that later humans and agents do not reopen settled choices without cause ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-23 Addy Osmani Agent Skills Repo]]). In agent skill packs they are a shared memory that other skills read ([[2026-11-30 Ontology Engineering Research]]).

## Explanation

### When to write one

- [[Matt Pocock Skills]] offers an ADR only when all three hold: the decision is hard to reverse, surprising without context, and the result of a real trade-off ([[2026-11-27 Matt Pocock Skills Repository]]).
- What qualifies there: architectural shape, integration patterns between contexts, technology choices with lock-in, boundary and scope decisions, deliberate deviations from the obvious path, constraints not visible in code, non-obvious rejected alternatives ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Addy Osmani Agent Skills]]: ADRs are for decisions that are expensive to reverse ([[2026-11-18 Agent Skills Philosophies and Tips]]); its greenfield adoption path keeps ADRs always on from day 0 ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

### Format and storage

- Pocock's minimal format: a title plus one to three sentences (context, decision, why); Status, Considered Options and Consequences only when they add value ([[2026-11-27 Matt Pocock Skills Repository]]).
- They live in `docs/adr/`, numbered `0001-slug.md`, and the folder is created lazily ([[2026-11-27 Matt Pocock Skills Repository]]). The skills repo keeps its own ADRs in `.agents/adr/` (for example 0002 on shipping as a Claude Code plugin) ([[2026-11-27 Matt Pocock Skills Repository]]).
- agent-skills' `documentation-and-adrs` skill: match the project's existing convention first; never delete an ADR, supersede it ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

### How agents use them

- `grill-with-docs` writes ADRs inline during [[Grilling]], next to the glossary ([[2026-11-27 Matt Pocock Skills Repository]]); the domain-modeling skill writes a glossary plus decision records that other skills read ([[2026-11-30 Ontology Engineering Research]]).
- `improve-codebase-architecture` offers an ADR when the user rejects a candidate for a load-bearing reason, "so future architecture reviews don't re-suggest it" ([[2026-11-27 Matt Pocock Skills Repository]]).
- Skills flag ADR conflicts explicitly, for example "Contradicts ADR-0007, but worth reopening because..." ([[2026-11-27 Matt Pocock Skills Repository]]).
- The talk lists ADRs among the up-front artifacts of Pocock's pack, alongside the glossary, specs and tickets ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- ADRs with enforcement ([[2026-06-03 BDD ADR PRD WTF Capturing Decisions|Michal Cichra]], Safe Intelligence, June 2026): each ADR records why and how a rule is enforced; frontmatter names the enforcing tool (`enforced_by: import-linter`) and the `file_patterns` it covers. A lint or hook failure names the rule, so a rejected agent looks up the ADR for the reason and the fix, then iterates; an ADR skill finds ADRs and the code they affect. His product has about 50 ([[2026-06-03 BDD ADR PRD WTF Capturing Decisions]]).

![[raw/assets/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike/00-02-46.jpg]]

## Examples

- Pocock's `domain-modeling` writes ADRs as one of its branches; the ADR template sits in a separate file behind a context pointer, loaded only when a run writes an ADR ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Pocock's `teach` skill keeps learning records that are "the teaching equivalent of ADRs" ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[OpenSpec]]'s community schema `intent-driven` adds ADRs to its spec workflow ([[2026-11-29 OpenSpec Repo]]).
- Matt Wynne suggests ADR-conformance loops as one of the small, boring first jobs for a [[Software Factory]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Kent C. Dodds]]'s Kody (Nov 2026): about 100 ADRs (context, decision, consequences, status accepted or superseded, date), linked from the primitives map. He no longer writes or reads them; they come out of his planning conversation with an agent, and a gardening job is planned to summarize superseded ones ([[2026-12-02 Closing the Agentic Loop]]).
- BAML Enhancement Proposals (Boundary, July 2026): design docs in Markdown with a `bep` CLI for agents and a Slack channel for every update; "code can be slop, writing cannot", and after one person shipped 10 AI-written docs a day, a new rule: a doc ships only after a booked meeting where people read it ([[2026-07-31 Fighting Slop With Slop]]).

## Related Ideas

- [[Decision Log]]: both record decisions with reasons, but they differ in scope and audience. An ADR is a curated, permanent record of a few hard-to-reverse architecture choices, written for future readers of the codebase ([[2026-11-27 Matt Pocock Skills Repository]]). A decision log is an append-only trail of every decision point in one agent run, with evidence pointers, written so a human can audit unattended work ([[2026-11-26 pstack Repository Snapshot]]). Pocock's skills use the ADR name; [[pstack]] uses the decision-log form.
- [[One-Way and Two-Way Doors]]: "hard to reverse" is Pocock's first ADR gate ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Ubiquitous Language]]: the glossary and ADRs are written together by grill-with-docs ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Context Graphs]]: decision traces recorded at decision time are an organizational version of the same idea ([[2026-11-30 Ontology Engineering Research]]).
- [[Delta Specs]] record behavior changes; ADRs record design choices ([[2026-11-29 OpenSpec Repo]], [[2026-11-27 Matt Pocock Skills Repository]]).
- Living specs: Al Harris ([[Kiro]]) says a living spec is "not like an ADR because it's not point in time"; it is living documentation of the system ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Spec-Driven Development]].

## Open Questions

- Whether unread, agent-generated ADRs still stop later agents reopening decisions ([[2026-12-02 Closing the Agentic Loop]]). [[Kent C. Dodds]] no longer reads his.
- Cichra's answer to unread ADRs is to pair each with a tool that enforces it, so the agent meets the ADR through a failing check rather than by reading it unprompted ([[2026-06-03 BDD ADR PRD WTF Capturing Decisions]]).
