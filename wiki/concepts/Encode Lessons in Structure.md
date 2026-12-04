---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/warp]]"]
related: ["[[Deterministic Agent Guardrails]]", "[[Build the Lever]]", "[[Harness Engineering]]", "[[Retrospective Loop]]", "[[Self-Improvement Loop]]", "[[Gardening Loops]]", "[[Trust Ladder]]", "[[Guides and Sensors]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Deep Modules]]", "[[Sampled Review]]", "[[Dune Framework]]", "[[Grok Bot]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Mitchell Hashimoto]]", "[[poteto]]", "[[Matt Pocock]]", "[[OpenAI]]", "[[Geoffrey Huntley]]", "[[Ralph Loop]]", "[[Warp Factories]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-11-30 Warp Factories Talk]]", "[[Cursor]]", "[[Organic Architecture]]", "[[Constraint-Driven Development]]", "[[AI Slop]]", "[[Ratchet]]", "[[Helios vs Warp Factories]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, agent-skills]
aliases: [Observe Then Constrain, Fix the Kitchen Not the Cook, Never the Same Mistake Twice, Stop the Bleeding, Environment Design, encode-lessons-in-structure]
---

Encode lessons in structure means turning each repeated agent mistake into a durable change to the environment (architecture, a type, a lint rule, a check, a script, a skill) instead of a correction in chat or another line of prose. pstack's corollary: "The instruction is the symptom." ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Michelin Kitchen Not Software Factory]])

## Explanation

- Observe, then constrain: each time a mistake appears, ask how to make it a lint rule or convention; done enough, the environment guides agents well enough that you can step away ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Better than more prompt rules: agents bump into constraints exactly when they matter, and new human hires are productive from day one ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- pstack's meta principle: when you write the same instruction a second time, encode it as a lint, metadata flag, runtime check or script; if the lesson needs judgement, make the instruction more prominent and add an example of the failure. "If the fix is structural, only use the structural fix. The instruction is the symptom." ([[2026-11-26 pstack Repository Snapshot]])
- poteto on [[Grok Bot]]: "every time we correct our agents, it turns into one of these deterministic checks or we think about how to categorically eliminate that problem in the code"; done enough, "there's nothing left to review" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Matt Pocock's `retro` and `ask-matt`: "Mechanical mistakes become deterministic checks; judgement calls become coding standards." A mechanical violation (fixed syntactic pattern, banned API, import shape, file location) gets a lint rule, pre-commit hook or CI job, "full stop"; `CODING_STANDARDS.md` is only for real judgement calls ([[2026-11-27 Matt Pocock Skills Repository]]).
- The workbook's order of preference: architecture first, then a type or lint rule whose error names the fix, then a test, prose last ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Mitchell Hashimoto]]: whenever an agent makes a mistake, engineer a solution so it never makes that mistake again; in Ghostty each AGENTS.md line answers one bad agent behavior ([[2026-02-05 My AI Adoption Journey]]).
- [[OpenAI]]: review comments, refactors and bugs become doc updates or tooling; when docs fall short, the rule is promoted into code; "golden principles" are encoded as mechanical rules ([[2026-02-11 OpenAI Harness Engineering]]).

## Examples

- One way to do things on the [[Dune Framework]]: a directory per feature, no god files, restrictive lint; type narrowing as the mental model for constraining the code space ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Morning review: revert or modify a bad merge and add the lint rule that would have caught it ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- pstack `/correct`: a mistake class counts once it has happened twice; fix it at the highest level that works (architecture, types, lint, CI, tests, docs); keep a table pairing each rule with what enforces it, so an unenforced rule that repeats gets a structural fix; drop rules once the mistake cannot happen ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Modern AI Engineering Workbook]]).
- pstack `/reflect` sends anything a lint, script or check could enforce to the backlog, not into skill prose; the pstack guide says "add a skill or a check when the same failure shows up twice" ([[2026-11-26 pstack Repository Snapshot]]).
- Pocock's `chief-of-staff`, after friction, offers constrained interfaces, data sources and fixes for causes instead of workarounds; Pocock's software-factory description says what human review catches "becomes new automated checks and sharper automated review" ([[2026-11-27 Matt Pocock Skills Repository]]).
- poteto's first reaction to tech debt is a lint rule ("Stop the bleeding first"); a gardener prunes anti-patterns before agents copy them, because the codebase is memory ([[2026-10-13 Modern AI Engineering Workbook]]).
- Cursor Projects adds "a lint rule whenever it sees the same mistake twice" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Microsoft dotnet/runtime: agent success rose from 38.1% to 69% after instruction files, firewall rules and build commands were added, the largest documented gain from environment work in the workbook ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Geoffrey Huntley]] adds "signs" to the Ralph prompt to stop repeated mistakes, and tests document why they exist for future loops ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- The skill-packs talk: "every time your agent screws something up ... update your skill based on new learnings. That's exactly how all of these three packs were built" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Related Ideas

- [[Retrospective Loop]]: the review process that finds the lessons (Pocock's `retro`, pstack's `/reflect`, transcript mining). This page is about where each lesson goes; the retrospective loop is about how lessons are found ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-26 pstack Repository Snapshot]]). Transcript mining, Matt Pocock's tip that poteto endorses, reviews past chats for corrections and asks an agent to propose lint rules or skills ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Self-Improvement Loop]]: Warp's automated version, where agents aggregate scorer failures, find patterns and propose PRs to the factory definition ([[2026-11-30 Warp Factories Talk]]). Inference: the same idea with an agent, not a human, choosing the fix.
- [[Gardening Loops]]: OpenAI's background agents that open small refactor PRs against encoded golden principles; they apply lessons already encoded rather than encode new ones ([[2026-02-11 OpenAI Harness Engineering]]).
- [[Deterministic Agent Guardrails]]: the structures this habit produces. [[Build the Lever]]: the same move for tooling instead of checks ([[2026-11-26 pstack Repository Snapshot]]).
- [[Trust Ladder]]: poteto's ordering of the layers where a lesson can land, most durable first (architecture; types, lint and CI; rules and skills; style guides and human review). pstack's `/correct` executes it ([[2026-10-13 Modern AI Engineering Workbook]]). This page is the habit; the ladder says which layer to pick.
- [[Harness Engineering]]: Hashimoto uses that name for this habit ([[2026-02-05 My AI Adoption Journey]]).

## Open Questions

- When to act? Hashimoto acts "anytime" an agent makes a mistake ([[2026-02-05 My AI Adoption Journey]]). pstack and Cursor Projects act on the second occurrence ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Modern AI Engineering Workbook]]). The Michelin report asks only whether the mistake repeats across agents; a one-off often needs nothing ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Instruction files as a fix: Hashimoto reports that AGENTS.md lines almost completely resolved bad behaviors in Ghostty ([[2026-02-05 My AI Adoption Journey]]). pstack calls the instruction "the symptom", poteto says deterministic checks beat AGENTS.md lines, Pocock uses CLAUDE.md/AGENTS.md "incredibly sparingly", and Anthropic says "never edit .env" in CLAUDE.md "is a request, not a guarantee" ([[2026-11-26 pstack Repository Snapshot]], [[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]). OpenAI takes a middle path: docs first, code when docs fall short ([[2026-02-11 OpenAI Harness Engineering]]).
- Skills as the target: the skill-packs talk says the packs grew by updating skills after each failure ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]), while pstack's `/reflect` keeps anything a check could enforce out of skill prose ([[2026-11-26 pstack Repository Snapshot]]).
