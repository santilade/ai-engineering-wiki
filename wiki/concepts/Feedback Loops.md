---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]", "[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]", "[[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]", "[[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]"]
related: ["[[Matt Pocock Skills]]", "[[Test-Driven Development]]", "[[Agent Verification]]", "[[Validation Engineering]]", "[[Harness Engineering]]", "[[Loop Engineering]]", "[[Deep Modules]]", "[[Ralph Loop]]", "[[Prototyping]]", "[[Mitchell Hashimoto]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2024-12-19 Building Effective Agents]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Forward Pressure and Back Pressure]]", "[[Dex Horthy]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Matt Palmer]]", "[[poteto]]", "[[Don't Automate a Bad Loop]]", "[[Grok Bot]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[Tracer Bullets]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-10-21 Does Code Quality Still Matter]]", "[[Disposable vs Durable Software]]", "[[Max Kanat-Alexander]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[Frontier Development]]", "[[Dru Knox]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[Inner Loop and Outer Loop]]", "[[2026-05-03 Context Is the New Code]]", "[[Context Development Lifecycle]]", "[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[2026-06-03 BDD ADR PRD WTF Capturing Decisions]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, debugging, testing]
aliases: [tight feedback loop, red-capable loop, diagnosis loop]
---

Fast, deterministic pass/fail signals that a coding agent can run on its own work: static types, automated tests, browser access, scripts ([[2026-11-27 Matt Pocock Skills Repository]]). Several sources treat the speed and quality of these signals as the limit on how well an agent works ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-02-05 My AI Adoption Journey]]).

## Explanation

- [[Matt Pocock Skills]]' fix for "the code doesn't work" is feedback loops (static types, browser access, automated tests), quoting *The Pragmatic Programmer*: "The rate of feedback is your speed limit" ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Mitchell Hashimoto]]: agents are more efficient when right the first time, and the surest way is fast, high-quality tools that automatically tell the agent when it is wrong ([[2026-02-05 My AI Adoption Journey]]).
- OpenAI: the engineer's job moves to designing environments, specifying intent and building feedback loops ([[2026-02-11 OpenAI Harness Engineering]]).
- Geoffrey Huntley calls the signal "backpressure": type systems, tests, static analysers and security scanners reject invalid output; "the wheel has got to turn fast" ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Anthropic names feedback loops as one reason coding agents are promising: output can be checked by automated tests ([[2024-12-19 Building Effective Agents]]).

- Pocock (April 2026): without feedback loops "AI is totally coding blind"; "the quality of your feedback loops influences how good your AI can code ... That is the ceiling", so bad output often means improving the loops. Vertical slices ([[Tracer Bullets]]) exist to get that feedback in the first phase, and the AFK prompt runs tests and type checks before every commit ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Pocock (23 Apr 2026 talk): the loops are static types ("if you're not using TypeScript, uh that's crazy"), browser access for front-end apps, and automated tests; but the LLM "doesn't use them very well". It writes a huge amount of code and only then thinks to type check or test, which *The Pragmatic Programmer* calls outrunning your headlights: "the rate of feedback is your speed limit", so take "small deliberate steps". TDD is his way to force that, and "the better your codebase is, the better your feedback loops are" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). See [[Test-Driven Development]] and [[Deep Modules]].

### Pocock's diagnosis loop

- `diagnosing-bugs` has six phases: build a feedback loop, reproduce and minimise, hypothesise (three to five ranked, falsifiable hypotheses), instrument, fix with a regression test, clean up ([[2026-11-27 Matt Pocock Skills Repository]]).
- Phase 1 is done only when one command has already run that is red-capable (it asserts the user's exact symptom), deterministic, fast (seconds) and agent-runnable: "Build the right feedback loop, and the bug is 90% fixed" ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- Ten ways to build a loop, in order of preference: failing test, curl script, CLI snapshot diff, headless browser, replay of a captured trace, throwaway harness, property or fuzz loop, bisection harness, differential loop, and a human-in-the-loop bash script as last resort ([[2026-11-27 Matt Pocock Skills Repository]]).
- For non-deterministic bugs, aim for a higher reproduction rate: a 50% flake is debuggable, a 1% flake is not ([[2026-11-27 Matt Pocock Skills Repository]]).
- Tag debug logs with a unique prefix such as `[DEBUG-a4f2]` for grep cleanup; for performance, measure a baseline, then bisect ([[2026-11-27 Matt Pocock Skills Repository]]).
- "If no correct seam exists, that itself is the finding": the architecture prevents locking the bug down ([[2026-11-27 Matt Pocock Skills Repository]]).
- Redact secrets as `<REDACTED>` and build loops against environment variables ([[2026-11-27 Matt Pocock Skills Repository]]).
- "Everything is developer experience" ([[Matt Palmer]]): the DevEx triangle of flow state, feedback loops and cognitive load applies to agents too: give the agent the same tools you have (logs, database insights), shorten its loops with tests and formal methods, and follow the [[pstack]] principle "never block the human" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Cycle time: getting good at anything is about the number of feedback cycles; riding a bike is learned in days because the loop is real-time, a university subject slowly because the exam comes months later ([[Matt Palmer]], [[poteto]]) ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Observability turns a metric into a trigger: an alert can start agents that reproduce and fix the issue ([[poteto]]) ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]). See [[Don't Automate a Bad Loop]].
- Fast and slow cycles for humans: a ticket sent to the factory through chat is fine when the work runs asynchronously, but when you do not yet know what you want, iterating with a local coding agent is faster than waiting for the factory ([[Patrick Debois]]) ([[2026-12-14 Multiplayer Software Factories]]).

## Examples

- OpenAI wired the Chrome DevTools Protocol and a per-worktree observability stack (logs, metrics, traces) into the agent runtime so Codex can reproduce bugs and validate fixes ([[2026-02-11 OpenAI Harness Engineering]]).
- Huntley's Ralph setup lets many subagents search and write, but only one runs build and tests, to avoid bad backpressure ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Pocock's `prototype` skill rule "surface the state after every action" gives a human the same kind of fast signal ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Max Kanat-Alexander]]: make every test fast and deterministic without anyone needing to be a testing expert, which takes test infrastructure work; his long-held wish that every team ship in-memory fakes of its services is now something "the coding agent can do", if someone chooses to make it available to everybody ([[2026-10-21 Does Code Quality Still Matter]]).
- Amazon ("shift testing left", [[Clare Liguori]], June 2026): teams add linters and unit, integration, performance and security tests, and mock services that run entirely locally with deterministic responses, so the agent never needs live cloud services; "the more that your agent can get fast feedback means the more loops that it can do". The ROI of these long-known practices is "finally high enough" ([[2026-08-28 From AI-Assisted to AI-Native]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-13-54.jpg]]
- Split by cost ([[Dru Knox]], [[Tessl]], July 2026): cheap, fast checks the agent runs all the time belong in the inner loop before the PR; expensive, exhaustive checks (agentic QA, mutation testing of the test suite) run once when the PR goes up, and the agent iterates on their results ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). See [[Inner Loop and Outer Loop]].

- Production as feedback on context ([[Patrick Debois]], May 2026): Hud instruments code at function level; when production fails it shows the changed code and the bad input and output, and offers to create a test case so the failure does not recur ([[2026-05-03 Context Is the New Code]]).
- Harvey's "follow-up loop" (Nov 2026) reads a CI failure and pushes another fix, and keeps the PR up with main; "if you only build one of those stages … build a follow-up loop". Four out of five agent PRs merged into the backend repo in October had been through it ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).
- Commit-time rejection that links to the reason (Michal Cichra, June 2026): a violating commit fails with a pointer to the ADR, the agent reads it, fixes and retries; drawbacks are heavy context use and a slow loop ([[2026-06-03 BDD ADR PRD WTF Capturing Decisions]]).
- "Every repair loop is another CI pass" (Gitar, Oct 2026): 13% of PRs on its platform had a recorded CI failure, each a round trip; fixes are fast incremental CI (Gitar's own about 10 minutes to under a minute incremental; −25% cost per pass from retained outputs on the slide) and moving checks left, where the local agent has more context (vendor-reported) ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-08-08.jpg]]

## Related Ideas

- [[Agent Verification]]: the agent proving its own change works; feedback loops are the tools it uses ([[2026-02-05 My AI Adoption Journey]]).
- [[Validation Engineering]]: run-time checks on one output before use. Inference: feedback loops are the development-time version of the same signal.
- [[Test-Driven Development]]: a failing test is Pocock's first choice of loop ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Harness Engineering]] and [[Loop Engineering]]: both treat fast feedback as part of the environment around the agent ([[2026-02-11 OpenAI Harness Engineering]]).
- [[Deep Modules]]: a clean seam is where a red-capable test can attach ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Forward Pressure and Back Pressure]]: [[Dex Horthy]]'s frame for a factory; back pressure is the sum of these signals plus agentic review ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- [[Disposable vs Durable Software]]: easy testing is one of the ways to lower the cost of rigor ([[2026-10-21 Does Code Quality Still Matter]]).
