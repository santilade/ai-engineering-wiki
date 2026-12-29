---
type: entity
created: 2026-11-30
updated: 2026-12-29
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]"]
related: ["[[poteto]]", "[[Cursor]]", "[[Dune Framework]]", "[[pstack]]", "[[Inner Loop and Outer Loop]]", "[[Dark Factory]]", "[[Deterministic Agent Guardrails]]", "[[Factory Metrics]]", "[[Gardening Loops]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[TLA+]]", "[[Organic Architecture]]", "[[Formal Verification]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Progressive Autonomy]]", "[[Software Factory]]", "[[Encode Lessons in Structure]]", "[[Helios vs Warp Factories]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Matt Palmer]]", "[[Bombadil]]", "[[Don't Automate a Bad Loop]]", "[[Feedback Loops]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, outer-loop]
aliases: [Grokbot]
---

Grok Bot is a desktop agent product (an Electron client built on the [[Dune Framework]]) that [[poteto]] works on. It is a personal agent with connectors and routines that can start [[Cursor]] cloud agents and Projects, and poteto presents it as a way to build the outer loop. Its team claims 11,000 PRs in a month at about a 0.5% revert rate ([[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Details

### Product

- poteto says they work on Grok Bot (transcript: "Grokbot at SpaceX SI") ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). The Michelin report says poteto works on the agents window and Grokbot at Cursor ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- A personal agent with connectors to email, calendar, Slack, Linear, X and Plaid; routines subscribe to channels and send findings to a Cursor Project, for example "watch for bug reports about the Grokbot desktop app and send them to my Cursor project" ([[2026-10-13 Michelin Kitchen Not Software Factory]]). The workbook lists connectors to Slack, Sentry, Datadog and PlanetScale that trigger routines which launch cloud agents ([[2026-10-13 Modern AI Engineering Workbook]]).
- It offers connectors, routines that start Cursor cloud agents, and projects that orchestrate hundreds or thousands of agents ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). See [[Inner Loop and Outer Loop]].
- pstack's `/make-bot-ui` builds a local web page whose buttons wake a Grok Bot through a webhook routine (created with `update_state`, URL form `https://api2.cursor.sh/automations/webhook/<id>`). The sender key stays on a local server and never reaches the browser or chat; the page can be exposed on Tailscale ([[2026-11-26 pstack Repository Snapshot]]).
- Routines and triggers: run on every email, every Slack post, or on a cron schedule, and spawn cloud agents; Grok Bot can also monitor a metric and start agents when an alert fires ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Runs in the cloud with its own computer and browser, so it is always online and reachable from a phone, and keeps working overnight ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- The video description links Grok Bot at x.ai/bot ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- poteto's post "Automate Anything with Grok Bot" covers observability and triggers ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

### Codebase rules

- Built on Dune and still an Electron app ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- React `useEffect` is banned in product code; Electron renderer and main live in separate top-level directories with cross-imports banned by a dependency-graph analyzer and lint rules; "99% of comments" are banned because they go stale, humans do not read them, they give agents an escape hatch, and they cannot be enforced; lint errors tell the agent to fix the root cause ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). See [[Deterministic Agent Guardrails]].
- Its first versions were about eight god files of 10,000+ lines each, which poteto split into feature directories ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Before a client release, the team's bot spawns a project (an orchestrator of agents) that boots the production build on its own virtual machine and fuzzes it; the build rolls out only after it passes. The team also uses [[Bombadil]] for UI property-based tests ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

### Results claimed for the team

- 11,000 PRs shipped to production in the month before the talk; a new stable release about once a day; about 227 people contributed at least one PR in October, many of them drive-by contributors; revert rate steady at about 0.5% and lower "on a relative basis"; startup, typing, opening and switching chats all faster than at launch ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). See [[Factory Metrics]].
- On each release, Grok Bot starts a Cursor project that fuzzes the whole build by using the app like a real user, opens a fix PR per bug and auto-merges it, because "most product code that we land no longer really requires deep human review" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). Inference: this is close to the [[Dark Factory]] idea.

## Relationships

- Product of [[poteto]]'s team; built on [[Dune Framework]]; drives [[Cursor]] cloud agents and Projects; woken by [[pstack]]'s `/make-bot-ui`.

## Open Questions

- Name: the auto-transcripts spell it many ways ("Grokbot", "Graph Bot", "Growth Bot", "Gulp bot", "Grabot"; the Michelin captions also "Grockbot", "Grabbot", "Grogbot", "graphbot"); the slide and pstack say "Grok Bot" ([[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Relation to Cursor and employer: the talk says "SpaceX SI" (Inference: likely SpaceX AI); the Michelin report calls Cursor's parent "SpaceX AI"; the pstack README says "at Cursor"; webhooks go to `api2.cursor.sh` ([[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-10-13 Michelin Kitchen Not Software Factory]], [[2026-11-26 pstack Repository Snapshot]]). No source states the relation directly.
- The two connector lists differ (email, calendar, Slack, Linear, X, Plaid against Slack, Sentry, Datadog, PlanetScale); Inference: they may describe different setups or times ([[2026-10-13 Michelin Kitchen Not Software Factory]], [[2026-10-13 Modern AI Engineering Workbook]]).
- The PR and revert numbers are self-reported, with no definition of "relative basis" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
