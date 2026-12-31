---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]"]
related: ["[[Agent Verification]]", "[[pstack]]", "[[poteto]]", "[[Benny]]", "[[Ubiquitous Language]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[Spec Frameworks Compared]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-12-02 Closing the Agentic Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, agent-skills]
aliases: []
---

A feature map is a user-point-of-view index of every feature of an app, kept inside a verification skill, that tells agents how to reach, drive and prove each feature ([[2026-11-26 pstack Repository Snapshot]]). poteto describes it as "kind of like a site map of all of the features that are available in your application from the user's point of view" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

## Explanation

- It gives humans and agents a shared vocabulary, so agents need not guess what "the thingy in the left sidebar" means ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- pstack layout: a `features/README.md` index plus one file per feature with exactly four H2 sections: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, `Gotchas`; seed it with the top 3-5 features ([[2026-11-26 pstack Repository Snapshot]]).
- `features/README.md` is a top-to-bottom regression order ([[2026-10-13 Modern AI Engineering Workbook]]).
- Rules: keep implementation details out; name only user paths, stable handles (ARIA roles over CSS), required state, commands and observable proof; never weaken a journey to make it pass; a proof through one convenient entry point is incomplete if the map lists others ([[2026-11-26 pstack Repository Snapshot]]).
- pstack's `/create-verification-skill` seeds the map and `/maintain-verification-skill` keeps it in sync with the code ([[2026-10-13 Michelin Kitchen Not Software Factory]]) ([[2026-11-26 pstack Repository Snapshot]]).

## Examples

- pstack's worked example: a Notes app with "Create a note" and "Search notes" features driven by a `control-notes` CLI ([[2026-11-26 pstack Repository Snapshot]]).
- A swarm can split a full verification pass by feature-map entry ([[2026-11-26 pstack Repository Snapshot]]); the workbook fans out a `swarm` per feature-map entry only after verification exists ([[2026-10-13 Modern AI Engineering Workbook]]).
- Benny's repro automation requires a user-owned feature map and refuses to run without it ([[2026-11-26 pstack Repository Snapshot]]).
- [[Greptile]]'s "flow map" (October 2026) is a close cousin: mappings from code to user flows ("Auth code → Sign-in flow", "Checkout code → Purchase flow") that tell its browser agent which flows a PR touches and how to test them ([[2026-10-26 How to Build an AI Code Review Agent]]).
- [[Kent C. Dodds]]'s `primitives.yaml` (Nov 2026) maps a 1.5-million-line codebase from the architecture side: entry points, identity and auth, assistant, runtime, storage, each primitive linking code, docs and ADRs, kept in YAML so deterministic checks run on it. "Of anything else that I show you, this primitives document is probably the most critical" ([[2026-12-02 Closing the Agentic Loop]]).

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-16-02.jpg]]

## Related Ideas

- [[Agent Verification]]: the feature map is the part of a verification skill that says what to drive and what proof to capture.
- [[Ubiquitous Language]]: Inference: a feature map plays the role of a ubiquitous language for UI features, shared by humans and agents.
