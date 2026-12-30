---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-00-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-17-14.jpg]]"]
related: ["[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[Model Gateway]]", "[[Model Context Protocol]]", "[[Context Graphs]]", "[[Agent Skills]]", "[[Agent Sandboxing]]", "[[Inner Loop and Outer Loop]]", "[[Code Review Agents]]", "[[Gardening Loops]]", "[[Theory of Constraints]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Shopify River]]", "[[Zach Lloyd]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Merge Queue]]", "[[2026-09-27 No That's Not a Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, enterprise, uber]
aliases: [Uber Minion, Uber Cortana, Cortana, Uber DevPods, Uber Software Factory, uReview]
---

Uber, the ride-hailing and delivery company, is one of the enterprise software-factory examples in the wiki. At AI Engineer World's Fair (June 2026) two of its engineers described a "managed software factory" built from six in-house building blocks plus a cloud coding agent, Minion; more than 70% of Uber's PRs now come from local or cloud agents (self-reported) ([[2026-08-21 Building Blocks for Uber's Software Factory]]).

## Details

### Scale (self-reported, June 2026)

- A few thousand engineers across 12 global tech hubs; 99% monthly active AI users; 70%+ of PRs via local and remote coding agents; lines of code per engineer more than doubled year over year; 250+ automated migrations covering 9 million lines ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Foundation: six years of moves to monorepos and Bazel before the agent work ([[2026-08-21 Building Blocks for Uber's Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-00-34.jpg]]

### The six building blocks

Presented by Uday Kiran Medisetty; all are "in various stages of maturity and rollout" ([[2026-08-21 Building Blocks for Uber's Software Factory]]):

| Block | What it does | Numbers |
| --- | --- | --- |
| Model gateway | One OpenAI- and Anthropic-compatible endpoint for every model call: SPIFFE/SPIRE identity, redaction of 20+ PII types, AI Guard (five safety models), cache, smart router, all under 100 ms; attribution per caller, team and project; spend tiers; audit log and session traces. See [[Model Gateway]]. | 800+ projects, 100M+ requests a day |
| MCP gateway | Crawler turns internal APIs into MCP servers; hosts SaaS MCPs and does token exchange; Omni MCP, CLI projection (`aifx mcp call`) and a code mode skill. See [[Model Context Protocol]]. | 1,000+ MCP tools; >40% fleet-wide token savings |
| DevPods | Cloud remote environments, "agentified": pre-provisioned Kubernetes balloon pods with repos snapshotted and search index built; a "mega DevPod" with every repo. See [[Agent Sandboxing]]. | Agents start in seconds |
| Skills marketplace | Core and domain skills behind lint checks and automated review; one-command install; persona-based auto-install; continuous evals for authors. See [[Agent Skills]]. | 2,500 skills; 20,000+ executions a day |
| Context graph | One graph of how Uber runs (services, owners, code changes, flags, incidents, docs, data). See [[Context Graphs]]. | 150+ node and edge types; 40M+ entries |
| Cortana | AI assistant on Slack, CLI, web, MCP and SDK; personas (custom prompt + skills + Slack channel), automations (cron and triggers), memory; runs on Claude Agent SDK and OpenCode SDK. | 300 personas in a month; 20,000+ sessions a day |

### Minion and the end-to-end flow

- Minion is "Uber's cloud coding agent", interactive or autonomous, running on a DevPod across repositories. In Adam Huda's demo it takes a Cortana-prepared spec, writes changes in three repos behind feature flags and opens draft PRs without triggering CI, so validation happens in the inner loop first ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Validation before a human sees the PR: static and AI detectors (go-lint, coverage, mutation, uReview, testvalidator and more) that auto-fix, simulator screenshots compared to Figma, backend staging integration; then self-healing CI and a deeper uReview pass; the PR carries a table of checks and screenshots as evidence ([[2026-08-21 Building Blocks for Uber's Software Factory]]). See [[Inner Loop and Outer Loop]], [[Code Review Agents]].
- Maintenance: services enroll in maintenance skills (feature-flag cleanup, dead-code cleanup, build-graph pruning, severe-bug fixes, perf analysis) on a managed surface that schedules off-peak (Sunday) and caps Monday diffs; landed or rejected diffs are label data; incident reviews become new maintenance skills monthly ([[2026-08-21 Building Blocks for Uber's Software Factory]]). See [[Gardening Loops]].
- Named bottlenecks: CI capacity, how many experiments can run, and decision-making ("should we build it") ([[2026-08-21 Building Blocks for Uber's Software Factory]]). See [[Theory of Constraints]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-17-14.jpg]]

## Relationships

- An enterprise factory next to [[Stripe Minions]], [[Spotify Honk]] and [[Shopify River]]; numbers in [[Factory Metrics]]. Like Stripe and Shopify, work can start from Slack (Cortana), and like all three a human reviews the PR ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- [[Zach Lloyd]] ([[Warp]]) referred to Uber's talk the same day as an internal factory and argued most organizations should not build that infrastructure themselves ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Uber's SubmitQueue appears in the wiki as an early [[Merge Queue]] ([[2026-12-14 Multiplayer Software Factories]]).

## Open Questions

- All numbers are self-reported, without quality, revert, incident or cost figures, and the demo screens are marked "tooling UI reconstructed for demo" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Uber's own talk on agentic code review (presumably uReview), given next in the same room, is not in raw/; a possible source ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Uber's Minion and [[Stripe Minions]] share a name but are unrelated products.
