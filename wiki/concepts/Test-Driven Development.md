---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-06-34.jpg]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]"]
related: ["[[Agent Verification]]", "[[Code Review Agents]]", "[[Reward Hacking]]", "[[Doubt-Driven Development]]", "[[Spec-Driven Development]]", "[[Tracer Bullets]]", "[[Deep Modules]]", "[[Feedback Loops]]", "[[Evaluation Engineering]]", "[[Skill Evals]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[pstack]]", "[[OpenSpec]]", "[[Orca]]", "[[poteto]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Superpowers]]", "[[Benny]]", "[[Anti-Rationalization Tables]]", "[[Constraint-Driven Development]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[Ralph Loop]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-09-11 Building Ambitious Software]]", "[[Dioxus]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Property-Based Testing]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]"]
supersedes: []
superseded_by: []
tags: [software-factories, testing, agent-skills, evals]
aliases: [TDD, Red-Green-Refactor, Tautological Tests, Structure-Sensitive Tests]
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

- Matt Pocock in the April 2026 workshop: "TDD I found is absolutely essential for getting the most out of agents". Agents writing implementation then tests, layer by layer, "tend to try to cheat at the tests"; a failing test first makes cheating "a lot harder", and it tends to add good tests. "It's so good that I sort of warped my whole ... technique around getting TDD to work better" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). The [[Ralph Loop]] prompt says "Use /tdd to complete the task" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- In his talk the day before, the reason is pace: the LLM "does way too much at once" and checks only afterwards ("outrunning your headlights"), and "TDD forces the LLM to really take small steps": test first, make it pass, then refactor "to make it nicer and consider the design". Testing is hard because the decisions (unit size, what to mock, which behaviours) depend on each other; a codebase of [[Deep Modules]] makes them easy, since you test at the interface ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Addy Osmani's agent-skills: Discover the Stack First, RED, GREEN, REFACTOR; "Never assume a default like npm test", prefer repo wrappers ([[2026-11-18 Agent Skills Philosophies and Tips]]). For bugs, the Prove-It Pattern: a test reproduces the bug, fails, the fix lands, it passes, the full suite runs; a subagent writes the reproduction test so it has no knowledge of the fix ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Brownfield: "No characterization tests, no refactor" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Addy Osmani's testing guidance: a pyramid of about 80% unit, 15% integration, 5% end-to-end; DAMP over DRY; prefer real over fake over stub over mock; mock at boundaries only ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Matt Pocock's `tdd`: test only at seams confirmed with the user before any test is written, each with a note on what it catches and misses; red before green; one seam, one test, one minimal implementation per cycle; refactoring belongs to review, not the loop; mock only at system boundaries ([[2026-11-27 Matt Pocock Skills Repository]]). `tdd` is a reference that implementer subagents run, not a driver ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock's anti-patterns: implementation-coupled tests, tautological tests (expected value recomputed the way the code does it) and horizontal slicing ([[2026-11-27 Matt Pocock Skills Repository]]). Tautological tests are a poteto pet peeve, and Pocock's tip against them was copied into pstack ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Pocock in September 2026 (AI Engineer Paris): implement in one context window ("make it work", red-green), then code review in another ("make it good", refactor); "this is essentially a red-green-refactor approach" split across two agents ([[2026-09-26 Fixing the PR Bottleneck]]).
- pstack `/tdd`: write the smallest test that fails for the intended reason, run it, fix, rerun; skip it when the test needs broad harness setup, brittle mocks, slow end-to-end infra or production-only state; "Prefer no new test over a bad test" ([[2026-11-26 pstack Repository Snapshot]]). Its bug-fix playbook stages commits so the failing repro lands before the fix in git history ([[2026-11-26 pstack Repository Snapshot]]).
- pstack principle Test Behavior, Not Implementation: a test must fail when observable behavior breaks and pass when only internals change ([[2026-11-26 pstack Repository Snapshot]]).
- Orca keeps a test only if it fails when the fix is reverted, hardcodes expectations instead of computing them with production code, and calls real code with minimal mocks ([[2026-11-30 Orca Repo]]).
- OpenSpec writes scenarios to be testable; task groups land their own tests; the community `anvil` schema adds a `test-plan` that maps each scenario to a named test and serves as a red/green ledger ([[2026-11-29 OpenSpec Repo]]).

### Checks that lie

[[Matt Pocock]]'s catalogue of agent-written tests that pass while proving little: "Does a green CI mean that the code is ready for merge? No, it does not" ([[2026-09-26 Fixing the PR Bottleneck]]).

- Tautological tests reassert the implementation, for example `X_POST_CHARACTER_LIMIT = 280` tested by expecting 280; "Opus 5 got addicted to these" ([[2026-09-26 Fixing the PR Bottleneck]]).
- Structure-sensitive tests ("A test that knows too much about the internal workings of the system"): a test that reads a route file as text and checks that `title="Videos"` comes after `>Content Plan<` breaks on any change to how the source looks ([[2026-09-26 Fixing the PR Bottleneck]]).
- Tests that cannot fail: stubbing the DOM's AudioContext with fake methods hides its error modes, which then surface in production ([[2026-09-26 Fixing the PR Bottleneck]]).
- He calls these good-faith errors, not cheating: the AI writes "tests that are too tied into the structure instead of actually executing code". His fix is design: [[Deep Modules|deeper modules]] mean fewer structure-sensitive tests, and the agent must test through the small interface ([[2026-09-26 Fixing the PR Bottleneck]]). See [[Reward Hacking]] for the bad-faith version.

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-06-34.jpg]]

- Jonathan Kelley ([[Dioxus]], July 2026): agents write "kind of sloppy tests" (given a constructor, they test the constructor); "they can easily write tests for any given API but much like humans they fail to write the right tests". A Dioxus reviewer asked to drop agent tests that "are just testing a mock implementation". The team still enumerates test conditions and builds test APIs by hand, and uses agents for fuzzing harnesses instead ([[2026-09-11 Building Ambitious Software]]).

## Examples

- In the skill-pack comparison talk, Addy Osmani's pack runs every task test-driven even in `/build auto`; for a small feature the talk suggests a quick grill then TDD ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Addy Osmani's plugin eval: the TDD skill fired 0/6 on "add tests" or "fix this bug" prompts with the original description; a clause naming those requests fixed firing, but firing is not adherence (test before fix in only 2/4 or 3/6 runs) ([[2026-11-23 Addy Osmani Agent Skills Repo]]). See [[Skill Evals]].

- "TDD for context" ([[Patrick Debois]], May 2026): the Evaluate step of his [[Context Development Lifecycle]] writes tests for prompts, rules and skills, from linting to judges that run the code ([[2026-05-03 Context Is the New Code]]).
- [[Kiro]] (November 2025): Al Harris asks the agent to put explicit unit test cases in each task, so a task is complete only when those tests pass, with agent hooks to check; next to them, correctness properties become [[Property-Based Testing|property-based tests]] ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Eval-driven development ([[Laurie Voss]], [[Arize AI]], 2026): "Write the eval first, then build the feature. Like test-driven development, but for AI. The eval defines what 'done' means"; for example, write the eval that checks identity verification before a refund, then build until it passes ([[2026-10-05 From Vibes to Production]]). See [[Evaluation Engineering]], where sources disagree on writing evals before failures are seen.
- Evals as ordinary tests (Voss, October 2026): `agent.eval.ts` uses Phoenix's Vitest integration (`px.describe`, `px.test.each` over regression queries, `px.evaluate`) and `npm test`; acceptance criteria fail the build on a guardrail eval or on a judge's average below 0.8, and the red build prints the judge's explanation. He again frames it as eval-driven development: "more and more teams that ship AI quickly write the eval before the feature" ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).

## Related Ideas

- [[Agent Verification]]: TDD is one kind of evidence; runtime verification drives the real app.
- [[Reward Hacking]]: agents edit or disable tests, which is why the sources want tests that are seen failing first.
- [[Tracer Bullets]], [[Deep Modules]]: Pocock's `tdd` bans horizontal slicing and tests at agreed seams ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: this pairs with vertical slices and deep-module interfaces.
- [[Evaluation Engineering]]: eval-driven development is the eval analogue of TDD, and is contested.
- [[Code Review Agents]]: Pocock moves refactoring into review.

## Open Questions

- Refactor inside the loop? Addy Osmani's cycle includes REFACTOR ([[2026-11-18 Agent Skills Philosophies and Tips]]); Pocock's `tdd` says refactoring is not part of the loop ([[2026-11-27 Matt Pocock Skills Repository]]) ([[2026-11-23 Addy Osmani Agent Skills Repo]]). In April 2026 Pocock still described his tdd skill as red-green-refactor ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]), and his talk the day before puts refactoring inside the cycle too ([[2026-04-23 Software Fundamentals Matter More Than Ever]]); Inference: refactoring moved to review later. By September 2026 he puts refactoring in a separate code-review context window ([[2026-09-26 Fixing the PR Bottleneck]]), which dates the change to between April and late September 2026.
- Test by default? Addy Osmani runs every task test-driven ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]); pstack skips a test when no cheap local path exists ([[2026-11-26 pstack Repository Snapshot]]); Orca defaults to "no test: prove a change by running it" and keeps tests only for parsers, security boundaries, persistence, concurrency invariants and cross-platform paths ([[2026-11-30 Orca Repo]]).
- Does TDD help agents? Kun Chen measured that asking agents to do TDD makes them worse, as cited by [[Stanislav Zmiev]] (measurement not ingested) ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Addy Osmani, Pocock and pstack ship TDD skills.
- Who picks the test cases? Kelley keeps test conditions human-written and uses the agent only as a sounding board ([[2026-09-11 Building Ambitious Software]]); the TDD skill packs let the agent write the failing test first ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Inference: Kelley's case is end-to-end testing of foundational software, where the agent cannot easily run the target (for example a Zed extension).
