---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]"]
related: ["[[Grok Bot]]", "[[Cursor]]", "[[poteto]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Organic Architecture]]", "[[Trust Ladder]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[AI Slop]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Taste]]"]
supersedes: []
superseded_by: []
tags: [software-factories, lint-rules, architecture]
aliases: [Dune]
---

Dune is an internal, closed-source client framework for Electron apps, "kind of like Next.js for Electron apps", built for [[Grok Bot]]. Its value is not technical novelty but the constraints and lint rules that encode lessons from building desktop apps, so agents cannot easily write bad code ([[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Details

- [[poteto]] describes Dune as a client framework the team built for Grok Bot to implement "organic architecture", and as "not really that interesting technically" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). The Michelin report calls it [[Cursor]]'s internal, closed-source framework, "an internal Next.js for their Electron apps" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Structure: every feature in its own directory; a registry discovers features by crawling the codebase; very restrictive lint; one way to do something ([[2026-10-13 Michelin Kitchen Not Software Factory]]). The workbook adds import boundaries in the dependency graph ([[2026-10-13 Modern AI Engineering Workbook]]).
- Dune apps put Electron renderer and Electron main in separate top-level directories, and a dependency-graph analyzer plus lint rules ban imports between them ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- React's `useEffect` is allowed only inside some Dune APIs and banned in product code, so the problem is "categorically eliminated" from code review ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Dune lint rules give helpful error messages that tell the agent to fix the root cause rather than patch around it ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Origin: early Grokbot was about eight god files of 10,000+ lines each, which poteto split into feature directories in spring and summer 2026; Dune and the strict lint came from that pain ([[2026-10-13 Michelin Kitchen Not Software Factory]]). In the same conversation Matt Pocock noted that TypeScript itself once carried a 25,000-line checker file ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- The workbook places Dune at layer 1 (architecture and codebase) of poteto's ordering of correction mechanisms, the most durable layer ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Trust Ladder]].
- poteto: Dune "encodes a lot of our engineering taste" so that a designer or PM who has barely coded can build and ship a production-quality feature end to end "and not worry that they're going to cause, like, an outage" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Relationships

- Framework for [[Grok Bot]]; built by poteto's team at [[Cursor]].
- Main example of [[Encode Lessons in Structure]], [[Deterministic Agent Guardrails]] and [[Organic Architecture]].

## Open Questions

- Ownership: "Cursor's internal framework" ([[2026-10-13 Michelin Kitchen Not Software Factory]]), "the team built for Grok Bot" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]), and "Lauren Tan's internal framework" in the workbook's wording ([[2026-10-13 Modern AI Engineering Workbook]]). This ties to the open question about poteto's employer.
- Dune is closed source; all details come from poteto's descriptions.
