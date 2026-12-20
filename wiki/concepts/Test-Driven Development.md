---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]"]
related: ["[[Agent Verification]]", "[[Code Review Agents]]", "[[Reward Hacking]]", "[[Doubt-Driven Development]]", "[[Spec-Driven Development]]", "[[Tracer Bullets]]", "[[Deep Modules]]", "[[Feedback Loops]]", "[[Evaluation Engineering]]", "[[Skill Evals]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[pstack]]", "[[OpenSpec]]", "[[Orca]]", "[[poteto]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Superpowers]]", "[[Benny]]", "[[Anti-Rationalization Tables]]", "[[Constraint-Driven Development]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-12-06 Faros AI Engineering Report 2026]]"]
supersedes: []
superseded_by: []
tags: [software-factories, testing, agent-skills]
aliases: [TDD, Red-Green-Refactor]
---

Test-driven development (TDD) means writing a failing test before the code that makes it pass ([[2026-11-27 Matt Pocock Skills Repository]]). For coding agents the sources value it as a falsifiable feedback signal and as a word that reorients the agent to write tests first; they disagree on when a new test is worth writing ([[2026-10-13 Michelin Kitchen Not Software Factory]]) ([[2026-11-30 Orca Repo]]).

## Explanation

### Why it matters for agents

- Matt Pocock: a red-green-refactor loop gives the agent consistent feedback "that results in far better code" ([[2026-11-27 Matt Pocock Skills Repository]]).
- poteto: whether TDD is strictly right matters less than that the word makes the agent write tests first and reprioritize ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Addy Osmani: "A codebase with good tests is an AI agent's superpower; a codebase without tests is a liability" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- "A test that passes immediately proves nothing" ([[2026-11-18 Agent Skills Philosophies and Tips]]). The workbook's fix for "tests pass but code wrong" is falsifiable tests (red first, mutation testing) plus a judge separate from the worker ([[2026-10-13 Modern AI Engineering Workbook]]).
- Limits: METR found about half of test-passing AI PRs unmergeable, so tests are a weak oracle on their own ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Agent Verification]].

### How each skill pack does it

- Addy Osmani's agent-skills: Discover the Stack First, RED, GREEN, REFACTOR; "Never assume a default like npm test", prefer repo wrappers ([[2026-11-18 Agent Skills Philosophies and Tips]]). For bugs, the Prove-It Pattern: a test reproduces the bug, fails, the fix lands, it passes, the full suite runs; a subagent writes the reproduction test so it has no knowledge of the fix ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Brownfield: "No characterization tests, no refactor" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Addy Osmani's testing guidance: a pyramid of about 80% unit, 15% integration, 5% end-to-end; DAMP over DRY; prefer real over fake over stub over mock; mock at boundaries only ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Matt Pocock's `tdd`: test only at seams confirmed with the user before any test is written, each with a note on what it catches and misses; red before green; one seam, one test, one minimal implementation per cycle; refactoring belongs to review, not the loop; mock only at system boundaries ([[2026-11-27 Matt Pocock Skills Repository]]). `tdd` is a reference that implementer subagents run, not a driver ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock's anti-patterns: implementation-coupled tests, tautological tests (expected value recomputed the way the code does it) and horizontal slicing ([[2026-11-27 Matt Pocock Skills Repository]]). Tautological tests are a poteto pet peeve, and Pocock's tip against them was copied into pstack ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- pstack `/tdd`: write the smallest test that fails for the intended reason, run it, fix, rerun; skip it when the test needs broad harness setup, brittle mocks, slow end-to-end infra or production-only state; "Prefer no new test over a bad test" ([[2026-11-26 pstack Repository Snapshot]]). Its bug-fix playbook stages commits so the failing repro lands before the fix in git history ([[2026-11-26 pstack Repository Snapshot]]).
- pstack principle Test Behavior, Not Implementation: a test must fail when observable behavior breaks and pass when only internals change ([[2026-11-26 pstack Repository Snapshot]]).
- Orca keeps a test only if it fails when the fix is reverted, hardcodes expectations instead of computing them with production code, and calls real code with minimal mocks ([[2026-11-30 Orca Repo]]).
- OpenSpec writes scenarios to be testable; task groups land their own tests; the community `anvil` schema adds a `test-plan` that maps each scenario to a named test and serves as a red/green ledger ([[2026-11-29 OpenSpec Repo]]).

## Examples

- In the skill-pack comparison talk, Addy Osmani's pack runs every task test-driven even in `/build auto`; for a small feature the talk suggests a quick grill then TDD ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Addy Osmani's plugin eval: the TDD skill fired 0/6 on "add tests" or "fix this bug" prompts with the original description; a clause naming those requests fixed firing, but firing is not adherence (test before fix in only 2/4 or 3/6 runs) ([[2026-11-23 Addy Osmani Agent Skills Repo]]). See [[Skill Evals]].

## Related Ideas

- [[Agent Verification]]: TDD is one kind of evidence; runtime verification drives the real app.
- [[Reward Hacking]]: agents edit or disable tests, which is why the sources want tests that are seen failing first.
- [[Tracer Bullets]], [[Deep Modules]]: Pocock's `tdd` bans horizontal slicing and tests at agreed seams ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: this pairs with vertical slices and deep-module interfaces.
- [[Evaluation Engineering]]: eval-driven development is the eval analogue of TDD, and is contested.
- [[Code Review Agents]]: Pocock moves refactoring into review.

## Open Questions

- Refactor inside the loop? Addy Osmani's cycle includes REFACTOR ([[2026-11-18 Agent Skills Philosophies and Tips]]); Pocock's `tdd` says refactoring is not part of the loop ([[2026-11-27 Matt Pocock Skills Repository]]) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Test by default? Addy Osmani runs every task test-driven ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]); pstack skips a test when no cheap local path exists ([[2026-11-26 pstack Repository Snapshot]]); Orca defaults to "no test: prove a change by running it" and keeps tests only for parsers, security boundaries, persistence, concurrency invariants and cross-platform paths ([[2026-11-30 Orca Repo]]).
- Does TDD help agents? Kun Chen measured that asking agents to do TDD makes them worse, as cited by [[Stanislav Zmiev]] (measurement not ingested) ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Addy Osmani, Pocock and pstack ship TDD skills.
