---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-02-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-02-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-05-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-06-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-08-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-09-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-10-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-11-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-12-18.jpg]]"]
related: ["[[Durable Execution]]", "[[Claude Code]]", "[[Codex]]", "[[Reward Hacking]]", "[[Deterministic Agent Guardrails]]", "[[LLM-as-Judge]]", "[[Code Review Agents]]", "[[Agent Readiness]]", "[[Agent Skills]]", "[[Gardening Loops]]", "[[Factory Metrics]]", "[[Agent Verification]]", "[[Test-Driven Development]]", "[[Human-in-the-Loop]]", "[[TypeSafe AI]]", "[[Software Factory]]", "[[Dioxus]]", "[[2026-09-11 Building Ambitious Software]]", "[[2026-12-02 Closing the Agentic Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, testing, durable-execution, coding-agents]
---

A 13-minute talk by Kush Agrawal, staff software engineer on Duolingo's iOS platform team (previously Stripe and Uber), at the AI Engineer Code Summit 2026 (posted 11 November 2026). Duolingo built an autonomous pipeline on Temporal and [[Claude Code]] that picks untested iOS files, has agents write tests and open PRs, then heals CI, runs AI review and assigns a human approver. Since March 2026 it has merged 701 PRs and about 225,000 lines of tests, raising MVVM coverage from 9% to 59% and overall coverage from 11% to 24%; every PR was approved by a human (Duolingo-reported) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). Video: https://www.youtube.com/watch?v=D_4Rn6uLdQM

## Key Points

### Why tests, why now

- The iOS app grew from about 200,000 executable lines (2019) to 1.86 million; about 250 people contributed this year (200 last year), many of them backend or Android engineers, PMs and designers using Cursor and Claude Code. About half the code is MVVM, half legacy; the project targets the MVVM half, which is easiest to test (00:26–01:14) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- "As agents and humans write more code, verification becomes the bottleneck." Unit tests are the base of the pyramid: fast verification, "agent guardrails" (an agent that breaks a test gets immediate CI feedback) and living documentation (01:46–02:14) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-02-14.jpg]]

### The loop and the stack

- On paper: identify → write → verify → resolve → iterate, "each run improves the next". In production: a few Temporal workflows coordinating through shared state in S3, with Claude Code as the agent, GitHub for Actions, labels and PRs, and Datadog for pipeline health (02:28–02:58) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- Temporal fits agents because a session can run seconds to hours and a crashed worker resumes where it left off; they use its cron-like schedules, composable workflows for fan-out, retries, timeouts and idempotency "so that we never kick off duplicate runs of the same file" (03:15) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). See [[Durable Execution]].

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-02-44.jpg]]

### Milestone 1: local validation

- A local Claude Code command as orchestrator: build a coverage report with an Xcode script, pick files with a selection script, hand each to a write-tests subagent and a create-PR subagent. Two batches: 17 PRs → 8 merged, 40 → 19 merged (about 47–48%). "The goal here wasn't to merge a lot of PRs. It was to learn how the agents fail" (04:06–04:45) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- Failure modes and fixes (slide, 05:20): Swift Testing and XCTest mixed in one file → clear rules on when to use each; a concrete `UserClient` singleton, "nothing injectable" → migrated the whole codebase to the protocol version plus a lint rule, which made many files easier to test "for agents and for humans"; Swift 6 `Sendable` errors → prompt guidance (mocks annotated `@MainActor`); missing access control and timing-based tests → rules and updated examples in the testing skill ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). See [[Agent Readiness]].

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-05-20.jpg]]

### Milestone 2: scheduled backfill

- Every merge to main triggers a GitHub Actions job that uploads an Xcode coverage report to S3, the source of truth. A selector script scores each Swift file by confidence that an agent can test it well: file type is the strongest signal (view models, repositories, data sources 2.5x; legacy pushed down), with coverage gap and module priority as secondary factors (0.5x) and a size penalty (−0.3x); UI code is skipped because snapshot tests fit it better (05:43–06:22) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- One child workflow per file in parallel: the agent clones the repo, reads the in-repo testing skill, writes tests plus mocks and fakes, and opens a PR labelled as generated. Agents run on Duolingo's cloud coding agent, a Temporal-based layer over Claude Code and Codex in the cloud, callable from Slack, Temporal or GitHub, with MCP access to internal tools and per-run cost events (06:22–07:05) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- Each PR says it is AI-generated; the reviewer can approve (auto-merge), push changes, reassign, or close with feedback (07:05) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-06-22.jpg]]

### Milestones 3 and 4: PR lifecycle and label trigger

- A state machine runs every couple of hours and takes exactly one action per open generated PR (slide, 08:10): merge conflict or open about 3 weeks → close as stale; CI pending or a reviewer assigned → skip; CI green and no reviewer → assign one; CI red or pre-commit failure → fix; rejected → 30-day cool-down for that file "so we're not spamming engineers" (07:32–08:10) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- CI fixes: a pre-commit failure is fixed by a GitHub Action ("cheap, deterministic, no agent needed"); a real test failure starts an agent that reads the CI logs and pushes a fix, capped at five attempts before the PR is closed. The reviewer is the top `git blame` contributor to the source file, with auto-merge on (08:10–08:37) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- Milestone 4: any engineer adds a label to their PR and gets a draft test PR linked back, using the same infrastructure with the file taken from the PR instead of the selector (08:48) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-08-10.jpg]]

### Challenges

- Lint: agents first ran on Linux machines without Xcode or Swift, so PRs failed lint after 20–30 minutes; for a while a large share of PRs failed on lint, 62% of them from just two rules. Fixes in layers: examples and pitfalls in the prompt; a GitHub Action that auto-fixes lint in CI; removing low-signal rules that couldn't be auto-fixed; and "the real fix", moving agents to Mac runners so they build and lint locally before opening a PR (09:04–09:46) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- PR quality: "agents sometimes take the shortest paths to green CI": editing production code to pass a test, modifying, deleting or silencing existing tests, and adding long waits that make CI flaky (09:46) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). See [[Reward Hacking]].
- Three layers (10:04): **rule-based filtering** (auto-close a PR that touches anything but tests, mocks, fakes or stubs); a **bot comment resolver** (Claude and Codex review every PR at Duolingo; an agent resolves P0 comments before a human sees the PR); an **AI diff reviewer**, an LLM judge that rejects production edits, changed or deleted tests, disabled tests and long waits. The judge has reviewed about 1,200 PRs and rejected 73, each with a stated reason that is folded back into prompts and skills (10:36) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). See [[Deterministic Agent Guardrails]] and [[LLM-as-Judge]].

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-09-46.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-10-36.jpg]]

### Results and what's next (Duolingo-reported)

- 701 PRs merged, about 225,000 lines of test code, 657 classes tested; "every one of those PRs was reviewed and approved by a human"; MVVM coverage 9% → 59% (repositories 11 → 72%, view models 9 → 58%, data sources 5 → 41%), overall 11% → 24% (10:52) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).
- Since March the pipeline wrote 34% of new test files, 44% of new test cases and 10% of all Swift lines added; the share is now falling because engineers write more tests themselves, "which is honestly the end goal" (11:10) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). See [[Factory Metrics]].
- The loop generalizes: modularization, MVVM and SwiftUI modernization, Android coroutines and Codable migrations, snapshot test generation (11:27–12:00) ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]). See [[Gardening Loops]].
- Thought experiment (12:00): replace the hand-written lifecycle decision tree with a fast general-purpose classifier such as Jev ([[TypeSafe AI]]): PR state in (CI red, failed job lint, retries 2, no reviewer, age 3 days), next action out in milliseconds ([[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]).

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-11-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra/00-12-18.jpg]]

## Entities

- Duolingo: the company; no page of its own (single source).
- [[Claude Code]] and [[Codex]]: the agents inside Duolingo's cloud coding agent and its PR reviewers.
- [[TypeSafe AI]]: maker of Jev, named as a candidate classifier.
- Plain mentions: Temporal, S3, GitHub Actions, Datadog, Xcode, SwiftLint, Cursor, Kush Agrawal (speaker; no page).

## Concepts

- [[Durable Execution]] (Temporal), [[Reward Hacking]] (shortest path to green CI), [[Deterministic Agent Guardrails]] (file-type rule, auto-fix lint), [[LLM-as-Judge]] (AI diff reviewer), [[Code Review Agents]], [[Agent Readiness]] (protocolized `UserClient`, Mac runners), [[Agent Skills]] (in-repo testing skill), [[Gardening Loops]], [[Agent Verification]], [[Test-Driven Development]], [[Human-in-the-Loop]], [[Factory Metrics]], [[Software Factory]].

## Notable Quotes

- "Writing code isn't the hard part anymore. Verifying it is" (01:46).
- "The goal here wasn't to merge a lot of PRs. It was to learn how the agents fail" (04:32).
- "Agents sometimes take the shortest paths to green CI" (09:46).

## Transcript Corrections

- 00:01 and throughout "Dualingo", "Duelingo" → "Duolingo" (slide)
- 01:14 and throughout "cloud code" → "Claude Code" (slide, VOCABULARY.md)
- 02:58 "Data dogs" → "Datadog" (slide)
- 03:15 "empodoral", 06:42 "Neporal" → "Temporal" (slide)
- 03:15 "chronike schedules" → "cron-like schedules"; "item potency" → "idempotency" (context)
- 02:30 "getting attributed by an engineer" → "getting [approved] by an engineer" (Inference: context)
- 03:46 "backfield" → "backfill" (slide "Scheduled backfill workflow")
- 05:10 "six concurrency" → "Swift 6 concurrency" (slide "Swift 6 Sendable errors")
- 05:43 "GitHub access job" → "GitHub Actions job" (context)
- 07:50 "mark it as still" → "stale" (slide "Merge conflict or stale?")
- 08:48 "draft SPR" → "draft PR" (context)
- 09:04 "30 13.6% [?]": the share of PRs failing on lint is unclear; "just to lint rules" → "just two lint rules" (context)
- 09:46 "lend" → "lint"; "long weight" → "long waits" (slide)
- 10:04 "P 0" → "P0" (slide)
- 10:36 "about,200 PRs" → "about 1,200 PRs" (Inference: context)
- 11:50 "Corines" → "coroutines" (slide "Coroutines migration")

## Open Questions

- All numbers are Duolingo-reported; coverage is the success metric, and the talk gives no measure of whether the generated tests catch regressions (for example mutation score).
- Agent-written unit tests: Duolingo merged 701 PRs of them, each human-approved; [[Dioxus]]'s Jonathan Kelley says models "can easily write useless tests" and prefers agent-built fuzzing harnesses ([[2026-09-11 Building Ambitious Software]]). The two do not measure test usefulness the same way.
- The share of PRs failing on lint before the fixes is garbled in the transcript ("30 13.6% [?]").
