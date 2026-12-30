---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-15-32.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-06-52.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-14-58.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]"]
related: ["[[Loop Engineering]]", "[[Ralph Loop]]", "[[Long-Running Agents]]", "[[Offline Memory Consolidation]]", "[[Orchestration Engineering]]", "[[Software Factory]]", "[[Progressive Autonomy]]", "[[Gardening Loops]]", "[[Context Engineering]]", "[[Smart Software]]", "[[Michelin Kitchen]]", "[[Grok Bot]]", "[[Benny]]", "[[Cursor]]", "[[Claude Code]]", "[[Orca]]", "[[pstack]]", "[[poteto]]", "[[Stripe Minions]]", "[[Shopify River]]", "[[Steve Yegge]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[Issue Triage]]", "[[Doom Loop]]", "[[AI Slop]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Don't Automate a Bad Loop]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Software Atelier]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[Answerability]]", "[[Dru Knox]]", "[[Tessl]]", "[[Harness Engineering]]", "[[Feedback Loops]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Peter Steinberger]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Agentic Control Loops]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[Warp]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-loops]
aliases: [Inner Loop, Outer Loop, Meta Loop]
---

Two loops around a coding agent. In the practitioner sense ([[poteto]], the workbook, [[pstack]]), the inner loop is agents building and checking code toward a snapshot of intent, and the outer loop is the stream of new work (bug reports, Slack threads, schedules) that triggers agents without a human ferrying it. In the loop-engineering sense, the inner loop is the model-tool cycle inside one turn and the outer loop restarts the agent until an external check passes.

## Explanation

### Practitioner sense: intent and triggers

- Inner loop: agent engineers building toward a "snapshot of intent", which goes stale when new information arrives; for poteto, Cursor Projects coordinators ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Outer loop: personal agents such as [[Grok Bot]] with connectors (email, calendar, Slack, Linear, X, Plaid) run routines, for example "watch for bug reports about the Grokbot desktop app and send them to my Cursor project"; a simpler version is a Slack MCP or subscription in your own harness ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Connected, a bug report is triaged, reproduced with the verification skill and confirmed on main without a human ferrying it. Guiding question: "where am I the bottleneck, and why do my agents need me to answer this?" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Personal agents watch channels and send work to coordinator agents, which delegate to subagents ([[2026-10-13 Modern AI Engineering Workbook]]).
- Fix the inner loop first: "If your inner coding loop produces slop, then automating that loop just produces more slop" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). The outer loop only adds output once the repo is locked down; otherwise it amplifies garbage PRs ([[2026-10-13 Modern AI Engineering Workbook]]).
- pstack guide: "Every loop above still waits for you to start it. A scheduled or event-driven automation removes that step" ([[2026-11-26 pstack Repository Snapshot]]).

### Loop-engineering sense: turns and restarts

- Inner loop: the model-tool cycle inside one turn; it ends when the model stops calling tools ([[2026-11-30 Loop Engineering Research]]).
- Outer loop: restarts the agent on the same goal across turns or sessions until an external check passes, as in the [[Ralph Loop]] or Cursor's planner, worker and judge cycles; it became a product feature in 2025 to 2026 (Ralph plugin, Claude Code Stop hooks, Cursor judge agents) ([[2026-11-30 Loop Engineering Research]]).
- [[Offline Memory Consolidation]] is described as a second, offline loop next to the task loop ([[2026-11-30 Memory Engineering Research]]).

## Examples

- Outer-loop triggers in use ([[2026-10-13 Modern AI Engineering Workbook]]):
  - [[Stripe Minions]]: a Slack emoji reaction.
  - [[Shopify River]]: a public Slack @-mention.
  - pstack's [[Benny]] pack: a `[benny:bug]` marker in a Slack issue channel.
  - [[Claude Code]] Routines: schedule, API or GitHub events; minimum interval 1 hour; 100 runs per account per hour; pushes to `claude/` branches.
  - [[Cursor]] Automations: schedule, PR events, Slack, webhooks, Linear, Sentry, PagerDuty; each run is a cloud agent. Cursor Projects: a scheduled coordinator that never writes code.
  - [[Steve Yegge]]'s Wheelhouse: about 45 launchd/systemd units, "crons watch, models act".
- Grok Bot's connectors (Slack, Sentry, Datadog, PlanetScale) trigger routines that launch cloud agents ([[2026-10-13 Modern AI Engineering Workbook]]); poteto pitches Grok Bot for the outer loop, with projects orchestrating hundreds to thousands of agents ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- pstack Cursor Projects: one coordinator agent with a persistent thread directs cloud subagents that each read `worker.md` first ([[2026-11-26 pstack Repository Snapshot]]).
- Pocock's equivalent: `loop-me` (workflow specs with trigger, checkpoint, push right and brief) and the experimental `chief-of-staff` ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Orca]] bots are asked from Slack, Linear or GitHub and return a tested PR; triggers include weekday schedules, PR opened, check failed and webhooks. Orca automations run prompts on schedules ("nightly dependency bumps, weekly triage, flaky-test sweeps"), start disabled while tuned, and can skip a run through a precheck command ([[2026-11-30 Orca Repo]]). Inference: Orca's desktop worktree flow is its inner loop and its bots and automations are an outer loop on the same runtime.
- Tan routes React pitfalls found by a routine to a document reviewed every few days, because "pure execution misses the big picture" ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Warp]]'s skill loop (Sep 2026): the inner loop is the work skill (`issue-triage/SKILL.md`: a triage agent classifies new issues), the outer loop is a skill that improves it (`improve-issue-triage/SKILL.md`: a skill updater reviews comments and opens PRs that improve the skill) ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). Inference: a third sense of the pair, where the outer loop edits the inner loop's instructions rather than restarting or triggering it. See [[Self-Improvement Loop]].
- Warp's whiteboards (Oct 2026) name the two loops by target: "Inner loop – improve the product" (the factory wheel from new work to monitoring) and "Outer loop – improve the factory" (review conversations, score, isolate failures, propose improvements every 24 hours) ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). Inference: a third sense next to the two above, close to the Sep 2026 skill loop.
- [[Suraj Gupta]] (Warp, July 2026) uses agent-level terms: the inner-loop agent "is the thing that's actually applying the skill", and an outer-loop agent observes its runs, looks for mistakes and human feedback, and updates the skill through a PR; a second outer-loop agent extracts memories from the same runs ([[2026-09-27 Building Self-Improving Agent Software Factories]]).

- [[Addy Osmani]] (World's Fair, July 2026): "Agents run the inner loop. Engineers own the outer loop." The agent inner loop is capability (investigate, implement, test, report: "do work, return evidence"); the engineer outer loop is agency (decide "is this worth doing?", verify "is the evidence enough?", approve "ship, block, or redirect", own "carry the consequence"); evidence (diff, tests, logs, why) is the boundary, and "constraints and learning feed the next run". "The inner loop is capability. The outer loop is accountability." ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). Inference: a fourth sense, in which the outer loop is a human's decision loop rather than automation; see [[Answerability]].

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-15-32.jpg]]

- [[Dru Knox]] ([[Tessl]], World's Fair, July 2026) adds a third loop. The inner loop is the coding agent before it opens a PR (edit, run, check; cheap, run constantly); the outer loop starts at "open PR" and holds expensive, exhaustive checks run once per PR (tests, lint, architecture, code review, agentic QA, mutation testing) that replace what a human would verify, with the agent iterating on the results; the **meta loop** ("Factory harness") sits outside development, reads agent logs, PRs, the issue tracker and user feedback, and ships fixes back into the inner and outer loops. Slide: "Two loops run on code; a third improves the loops themselves." ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). Inference: a fifth sense, splitting the coding work at the PR boundary; his meta loop is close to Warp's "improve the factory" outer loop and the [[Self-Improvement Loop]].

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-06-52.jpg]]

- [[Peter Steinberger]] (July 2026): a filed issue wakes his manager, which judges it against the project's goals and vision and spawns a worker to implement, test and get an agent review; he reviews once. "The agent runs the inner execution loop. I set the direction and I make decisions in the outer loop" ([[2026-07-09 The Golden Age of AI Engineering]]).

- [[Uber]] (June 2026) draws the line at CI: its cloud agent Minion stops at a draft PR "and it's not going to push it to CI yet", and checks are "shifted" into the inner loop: static and AI detectors that auto-fix, visual validation (simulator screenshot against the Figma spec), backend integration in staging, and a scoped code review by a smaller, faster model. The outer loop keeps self-healing CI and a deeper review by a powerful model with reasoning and a skill. Reasons: end-to-end features need validation before CI, and CI load must stay down; slide learning "Shifting work into the inner loop reduced CI failures" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-14-58.jpg]]
- [[Kyle Mistele]] ([[HumanLayer]], July 2026) runs the outer loop in CI: one scheduled GitHub Actions run is one loop iteration (sense, control, actuate, open a PR), with no new cluster, because CI "has access to your code, it has access to your secrets, and it has great dispatch and scheduling primitives" ([[2026-07-25 Loop Engineering from First Principles]]). See [[Agentic Control Loops]].

## Related Ideas

- [[Loop Engineering]] owns the turn-level sense; [[Ralph Loop]] and [[Long-Running Agents]] are outer loops in that sense.
- [[Software Factory]]: a factory automates the practitioner outer loop; [[Orchestration Engineering]] covers the coordinators between the two loops.
- [[Progressive Autonomy]]: connecting the loops is rung 5 of poteto's climb.
- [[Gardening Loops]]: outer-loop routines that take work from the codebase instead of users.
- [[Smart Software]] uses "inner loop" for an application's runtime logic, a third sense.
- [[Software Atelier]]: Inference: [[Armin Ronacher]]'s "workshop before the factory" is the same sequencing, applied to one engineer's practice ([[2026-11-22 Build the Workshop Before the Software Factory]]).

## Open Questions

- The terms mean different things by source: work intake versus coding (practitioners) or tool cycle versus restart (loop-engineering research). Inference: both senses agree that the outer loop removes the human who would otherwise restart the agent ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-30 Loop Engineering Research]]).
- Who owns the outer loop? In the practitioner and loop-engineering senses it is automation that removes the human restarter ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-30 Loop Engineering Research]]); for Osmani it is the engineer's decide-verify-approve-own loop, which stays human ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). Both kept; the word means different things.
- The Michelin kitchen plugin encodes "events over timers", yet Tan also runs timer routines ([[2026-10-13 Modern AI Engineering Workbook]]).
- Knox's own labels disagree: in speech the inner loop drives autonomy and the outer loop removes human verification (his definition of automation), while his slide labels the inner loop "drives automation" and the outer loop "drives autonomy" ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). Both kept; the speech matches his pillar definitions.
- Steinberger (July 2026) uses Osmani's sense: the human owns the outer loop of direction and decisions, while triggers and a manager agent remove the human restarter inside it ([[2026-07-09 The Golden Age of AI Engineering]]). Inference: his setup combines both senses rather than choosing one.
- Where review and QA belong: [[Dru Knox]] puts code review, agentic QA and mutation testing in the outer loop as expensive once-per-PR checks ([[2026-10-06 Harness Engineering How to Build a Software Factory]]); [[Uber]] moves visual validation, integration tests and a scoped review into the inner loop before CI, keeping a deeper review outside ([[2026-08-21 Building Blocks for Uber's Software Factory]]). Inference: both draw the boundary at the PR or CI, and Uber splits review by model size to have it in both loops; the disagreement is about cost, not definition.
