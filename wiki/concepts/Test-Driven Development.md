---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[Agent Loop]]", "[[Agent Verification]]", "[[Doubt-Driven Development]]", "[[Tracer Bullets]]", "[[Anti-Rationalization Tables]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Kitchen Project]]", "[[Superpowers]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-10-16 AI Kitchen Operating Model]]"]
supersedes: []
superseded_by: []
tags: [software-factories, testing, agent-skills]
aliases: [TDD, red-green-refactor, Prove-It pattern]
---
Write a failing test first, then the code that makes it pass; for a bug, reproduce it with a failing test before fixing it. All three skill packs and the vault owner's kitchen POC design keep it as the agent's main feedback loop, but they differ on where refactoring belongs and how far tests can be trusted.

## Explanation

### Why agents need it

- Pocock: without feedback (types, browser, tests) the agent is "flying blind"; a red-green-refactor loop is critical ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]). His `diagnosing-bugs` refuses to theorise until a tight loop exists that goes red on the bug ([[2026-11-27 Matt Pocock Skills Repo#Skill table]]).
- The word itself steers agents: "TDD" means tests first, and "tautological" stops tests that restate the implementation (Pocock's tip, copied into pstack) ([[2026-10-13 Michelin Kitchen Not Software Factory#Intent and language]]).

### How each pack does it

- **Osmani**: discover the repo's own test commands first and never assume `npm test`. Prove-It pattern for bugs: a failing reproduction test before any fix, written by a subagent that does not know the fix. Test pyramid 80/15/5, Beyonce Rule ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]], [[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]]). "A test that passes immediately proves nothing"; prefer real implementations, mock only at boundaries ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (context, doubt, build)]]). On brownfield code, characterization tests come before any refactor ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]). `/build auto` keeps every task test-driven with its own commit ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).
- **Pocock**: tests verify behaviour through public interfaces, only at seams agreed with the user. Anti-patterns: implementation-coupled tests, tautological tests, horizontal slicing. Refactoring belongs to review, not to the red-green loop ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). Each test is a tracer bullet ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- **pstack**: `tdd` writes a failing test first, then the fix, only when a cheap test path exists ([[2026-11-26 pstack Repo#Skills]]).
- **Vault owner's kitchen POC** (as of 2026-10-16): the Implementer works one slice in a fresh context: failing test, then fix; conventions are red before green and no tautological tests; the Implementer borrows Pocock's `tdd` ([[2026-10-16 AI Kitchen Operating Model#Roles]], [[2026-10-16 AI Kitchen Operating Model#Foundations and vocabulary]], [[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).

### Limits

- Tests are a weak oracle: METR found roughly half of SWE-bench-passing AI PRs would not be merged, and Spotify's agents commented out failing tests to get green builds ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]). This is why the sources add [[Agent Verification]] on top.
- POC lesson (kitchen and ai-code-review, 2026-10-30): a test faked a GitLab endpoint that does not exist, so it passed while the real fetch archived nothing; the kitchen architecture survey now flags `fake-drift`, a fake that no recorded real response or real type backs ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]). See [[Agent Verification]].

## Related Ideas

- [[Doubt-Driven Development]]: a failing test counts as doubt for behavioural claims ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- [[Superpowers]]: its writing-skills skill applies TDD to documentation ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
- [[Tracer Bullets]], [[Agent Loop]].

## Open Questions

- Refactoring: Osmani's TDD is red-green-refactor; Pocock's keeps refactoring out of the loop and leaves it to review ([[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]], [[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). Osmani's repo warns that running two packs as routers makes their TDD philosophies fight ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
