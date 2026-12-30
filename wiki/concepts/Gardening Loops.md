---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-16-14.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]"]
related: ["[[Organic Architecture]]", "[[Encode Lessons in Structure]]", "[[Inner Loop and Outer Loop]]", "[[Sampled Review]]", "[[Harness Engineering]]", "[[AI Slop]]", "[[Retrospective Loop]]", "[[Factory Metrics]]", "[[poteto]]", "[[OpenAI]]", "[[Codex]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Grok Bot]]", "[[Michelin Kitchen]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Tessl]]", "[[Patrick Debois]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Dru Knox]]", "[[Tessl]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Agentic Control Loops]]", "[[Context Development Lifecycle]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[2026-09-11 Building Ambitious Software]]", "[[Dioxus]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, maintenance]
aliases: [Gardening, Codebase Gardening, Doc Gardening, Garbage Collection Agents]
---

Recurring background agent tasks that keep a codebase clean: fixing foot-guns, performance regressions, banned patterns, stale docs and migrations through small PRs. Some routines log findings to a buffer first so a human can spot shared root causes.

## Explanation

- Most of [[poteto]]'s ~2,500 monthly PRs are gardening: bug fixes, performance work, banned-pattern removal and migrations ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- The word "gardening" reframes maintenance as continuous upkeep and changes agent behaviour ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- It matters most on large human teams: a tended codebase lets new hires be productive on day one; some work orders come from reading the code, not from users ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Buffer beats instant execution: dispatching a sub-agent per finding hides the big picture, while a queue lets patterns surface; "pure execution misses the big picture" ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-10-13 Modern AI Engineering Workbook]]).
- [[poteto]]: the engineer's job "has become kind of like gardening": creating the environment so agents write good code and can be trusted, for your own agents and for other people's (poteto says Theo makes the same point) ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Examples

- poteto's ban-pattern routine: an agent scans for banned React patterns, appends each finding to a document instead of fixing it; poteto reads the document every couple of days, spots shared root causes, and fixes at the root, often as a lint rule or convention ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[OpenAI]]: a recurring "doc-gardening" agent opens fix-up PRs for stale docs ([[2026-02-11 OpenAI Harness Engineering]]).
- OpenAI: weekly manual "AI slop" cleanup (every Friday, 20% of the week) did not scale; "golden principles" became mechanical rules, and background [[Codex]] tasks open small refactoring PRs, like garbage collection ([[2026-02-11 OpenAI Harness Engineering]]).
- The factory needs gardening too: [[Tessl]] is automating maintenance of its own factory, because context goes stale and skills and coding standards drift; some checks fit at commit level, others need a nightly or weekly loop that looks more holistically. Factory upkeep (model bump and eval rerun, flaky sandbox, stale AGENTS.md) arrives as its own kind of ticket ([[2026-12-14 Multiplayer Software Factories]]).
- Harness gardening: [[Grok Bot]]'s bot watches the shim-firing dashboard and opens a PR to remove each shim that has stopped firing ([[Jediah Katz]]) ([[2026-10-19 Is the Agent Harness Dead]]).
- [[Ben Holmes]] ([[Warp]]) lists "gardening" with "meta engineering" and "factory engineering" as names for improving the system that drives the agents (skills, architecture, static analysis); Warp's version scores past conversations and proposes skill fixes daily ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
- [[Dru Knox]] ([[Tessl]], July 2026) puts repo maintenance first among improvement-loop components: sweeps of the codebase every day, night or week to look for problems. Tessl Agent ships out-of-the-box weekly scans (architecture quality, code duplication, test-suite quality, security vulnerabilities) installable in one click ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).

- Managed maintenance loops ([[Uber]], June 2026): a service or feature is enrolled in maintenance skills from the skill marketplace (feature-flag cleanup after an experiment, dead-code cleanup, build-graph pruning, severe-bug scanner fixes, perf analysis) that run off-peak and open PRs for review. "We don't want thousands of loops being set up across the company without any bounds", so loops are set up on one managed surface: the demo runs on Sunday when CI capacity is free and caps how many diffs engineers see on Monday. Landed and rejected diffs are label data for the skill, and incident reviews are mined monthly for new maintenance skills ([[2026-08-21 Building Blocks for Uber's Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-16-14.jpg]]
- [[HumanLayer]]'s Effect migration ([[Kyle Mistele]], July 2026): a weekday 6am workflow finds unmigrated procedures with ast-grep, picks the smallest or the one with the most errors in Sentry, has an agent migrate it, and opens one labelled PR; it skips a run while the last PR is open. About 150 procedures at one a day would take 6 months, so the next steps are more per run or one PR per teammate ([[2026-07-25 Loop Engineering from First Principles]]). See [[Agentic Control Loops]].
- [[Steve Yegge]]'s factory (November 2026): Mouse, his "head of antimemetics", looks for "invisible stuff that nobody else is looking for", such as stalled work; context stores are cleaned by bringing in another model to slash accumulated rulings. "Mouse ain't enough" against the garbage ([[2026-11-24 Escape from Trash Mountain]]).
- Release chores at [[Dioxus]] (July 2026), slide "Coding agents excel at the mundane": verifying archive formats for releases, filtering release-note comments, backporting and cherry-picking fixes to stable releases, checking that docs and comments match the code, and writing bespoke scripts for rare tedious work. With three core engineers, this allowed a weekly or faster patch-release cadence ([[2026-09-11 Building Ambitious Software]]).

## Related Ideas

- [[Organic Architecture]] is poteto's view of the codebase as a garden that agent code grows around; Gardening Loops are the recurring jobs that tend it. OpenAI uses "garbage collection" for the same jobs.
- [[Encode Lessons in Structure]]: a buffered routine ends in a lint rule or convention, not in a one-off fix.
- [[Retrospective Loop]] mines agent transcripts for lessons; a gardening loop mines the codebase.
- [[Inner Loop and Outer Loop]]: gardening routines are outer-loop triggers that come from the code instead of users.
- [[Factory Metrics]]: gardening PRs inflate PR counts, so high counts are not features.

## Open Questions

- Buffer or PR? poteto's routine logs findings to a document so a human can spot shared root causes before fixing ([[2026-10-13 Michelin Kitchen Not Software Factory]]); Uber's maintenance skills open PRs directly and learn from which land, with incident reviews as the root-cause step ([[2026-08-21 Building Blocks for Uber's Software Factory]]). Both kept; neither compares the two.
- How many loop PRs at once? HumanLayer allows one open PR per loop ([[2026-07-25 Loop Engineering from First Principles]]); Uber caps the diffs engineers see on Monday ([[2026-08-21 Building Blocks for Uber's Software Factory]]); poteto buffers findings without PRs ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Inference: three work-in-progress limits at different points.
- Gardening as the metaphor for the job: [[poteto]] says the engineer's job "has become kind of like gardening" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]). [[Zach Lloyd]] says working with coding agents is "not about like growing a garden or following a recipe. We're all engineers" ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). He names no one. Both want agents to produce good code reliably; they differ on whether the work is tending an environment or engineering a measured system.
