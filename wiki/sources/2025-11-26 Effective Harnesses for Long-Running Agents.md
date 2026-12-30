---
type: source
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]"]
related: ["[[Anthropic]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[Claude Agent SDK]]", "[[Context Compaction]]", "[[Agent Verification]]", "[[Memory Engineering]]", "[[Multi-Agent Systems]]", "[[Model Context Protocol]]", "[[Spec-Driven Development]]", "[[Tracer Bullets]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, long-running-agents, agents]
---

Anthropic engineering post (Justin Young, 2025-11-26) on making a coding agent progress across many context windows: an initializer agent sets up a feature list, progress log, `init.sh` and git repo, and a coding agent then does one feature per session and leaves a clean state ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).

## Key Points

### Problem
- Agents get work spanning hours or days, but consistent progress across context windows is still an open problem: each session starts with no memory, like engineers working shifts ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- The [[Claude Agent SDK]] is a general-purpose harness with [[Context Compaction]], but compaction alone is not enough: Opus 4.5 looping across windows with only "build a clone of claude.ai" falls short of a production-quality app ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- Failure mode 1: the agent tries to one-shot the app, runs out of context mid-feature, and leaves a half-implemented, undocumented feature ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- Failure mode 2: later, an agent sees progress and declares the job done ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).

### Two-part harness ([[Long-Running Agents]])
- An initializer agent sets up the environment on the first run; a coding agent makes incremental progress each session and leaves clear artifacts. The two differ only in the initial user prompt; system prompt, tools and harness are identical ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- The initializer creates `init.sh`, a `claude-progress.txt` log and an initial git commit; a fresh agent understands the state of work from the progress file plus git history ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- Feature list: a JSON file of requirements (over 200 for the claude.ai clone), all initially failing; coding agents may only change the `passes` field, with strong instructions not to remove or edit tests; JSON was chosen because the model is less likely to wrongly change it than Markdown ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- Each session ends in a "clean state": code fit to merge to main, no major bugs, orderly and documented ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- Incremental progress: one feature at a time, git commits with descriptive messages, progress summaries; git lets the agent revert bad changes ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- Session start routine: run `pwd`, read git logs and progress files, read the feature list and pick the highest-priority unfinished feature, start the dev server via `init.sh`, and run a basic end-to-end test before new work so a broken state is fixed first ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).

### Testing ([[Agent Verification]])
- Without explicit prompting Claude marked features done after unit tests or curl checks, without end-to-end verification; prompting it to use browser automation (Puppeteer MCP) and test as a human user would dramatically improved performance; it still cannot see browser-native alert modals ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).

### Failure modes and fixes

| Failure mode | Fix |
|---|---|
| Premature victory | Feature list; one feature per session |
| Buggy or undocumented state | Git repo, progress notes, start-of-session test, end-of-session commit |
| Features marked done too early | Self-verify; mark passing only after careful testing |
| Time lost learning how to run the app | `init.sh` |

([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]])

## Entities

- [[Anthropic]], [[Claude Agent SDK]] ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).

## Concepts

- [[Long-Running Agents]], [[Harness Engineering]], [[Context Compaction]], [[Agent Verification]], [[Memory Engineering|Agent Memory]] (progress file as external state) ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).

## Notable Quotes

- "Imagine a software project staffed by engineers working in shifts, where each new engineer arrives with no memory of what happened on the previous shift." ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]])
- "However, compaction isn’t sufficient." ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]])
- "the model is less likely to inappropriately change or overwrite JSON files compared to Markdown files." ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]])

## Open Questions

- Whether one general-purpose coding agent or a [[Multi-Agent Systems|multi-agent]] setup (testing, QA, cleanup agents) performs better ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- How to generalize beyond full-stack web apps, for example to scientific research or financial modeling ([[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]).
- Anthropic's follow-up (May 2026) answers part of both: a planner, generator and evaluator harness built full apps, and on Opus 4.6 Anthropic dropped this post's context resets and one-feature sprints; the speakers say the 200-feature spec "may lead to incorrect design decisions" ([[2026-05-18 Build Agents That Run for Hours]]; [[Generator-Evaluator Loop]]).
