---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-00-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-17-14.jpg]]", "[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-06-22.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-19-44.jpg]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]", "[[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]", "[[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]"]
related: ["[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[Model Gateway]]", "[[Model Context Protocol]]", "[[Context Graphs]]", "[[Agent Skills]]", "[[Agent Sandboxing]]", "[[Inner Loop and Outer Loop]]", "[[Code Review Agents]]", "[[Gardening Loops]]", "[[Theory of Constraints]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Shopify River]]", "[[Zach Lloyd]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Merge Queue]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[Soumya Gupta]]", "[[Jai Chopra]]", "[[Agent Observability]]", "[[Evaluation Engineering]]", "[[Self-Improvement Loop]]", "[[Eval Datasets]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]", "[[AI Slop]]", "[[Agent Readiness]]", "[[Automatic Prompt Optimization]]", "[[Code Mode]]", "[[Deterministic Agent Guardrails]]", "[[Generator-Evaluator Loop]]", "[[Human-in-the-Loop]]", "[[LLM-as-Judge]]", "[[Model Routing]]", "[[Reward Hacking]]", "[[Skill Evals]]", "[[Token Efficiency]]", "[[Tool Search]]", "[[Validation Engineering]]", "[[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]", "[[2026-04-21 Taste and Craft with Tuomas Artman]]", "[[Harvey]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, enterprise, uber, evals, product]
aliases: [Uber Minion, Uber Cortana, Cortana, Uber DevPods, Uber Software Factory, uReview, Uber Eats, Uber Eats Food Enhancement Agent]
---

Uber, the ride-hailing and delivery company, is one of the enterprise software-factory examples in the wiki. At AI Engineer World's Fair (June 2026) two of its engineers described a "managed software factory" built from six in-house building blocks plus a cloud coding agent, Minion; more than 70% of Uber's PRs now come from local or cloud agents (self-reported) ([[2026-08-21 Building Blocks for Uber's Software Factory]]). On the evals side, its applied AI team runs a multimodal agent that enhances Uber Eats menu photos, with per-stage evals and closed feedback loops that auto-tune the agents ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).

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

### uReview (code review)

- Will Bond and Ameya Ketkar (World's Fair, June 2026): time to first review grew from about 3 hours (2024) to 9 hours (2026). uReview was built in-house because vendors lacked Phabricator support and Uber wanted agents in the inner loop reviewed against the same rules as humans. Generators at different quality and cost points feed post-processing that rates, filters and deduplicates comments; teams add AI linters and custom agents through the ownership model. About 25,000 comments a week, 67% addressed, cost down 60% against the naive first build (Uber-reported) ([[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b/00-08-20.jpg]]

### Uber Eats food-photo enhancement agent (evals)

- [[Soumya Gupta]] and [[Jai Chopra]] (applied AI and computer vision team, World's Fair Evals track, July 2026) presented a multimodal agent that enhances menu photos for small merchants without making them look AI-generated, homogenizing the marketplace or changing the dish; Uber Eats was described as a ~$90 billion run rate business in 10,000 cities, as big as mobility (self-reported) ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- Pipeline: image understanding and router (enhance or skip, graded as a classifier with recall as the guardrail metric), per-image prompt, edit, multi-dimensional LLM QA with retries (pass@k), post-processing and a redundant "publish-ready QA" ("Swiss cheese model"); every agent logs into one flat JSON ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]). See [[Agent Observability]].
- Three feedback loops (model drift on sampled human-labeled production data, dogfooding thumbs up/down from merchants and internal teams, marketplace A/B tests on conversion) feed a diagnoser agent that auto-tunes the failing agent's config and registers it after benchmarking, with no human in the loop ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]). See [[Self-Improvement Loop]], [[Evaluation Engineering]].

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-19-44.jpg]]

### Quality and golden metrics (Tuomas Artman, ex-Uber)

- Artman, at Uber from 2012: five golden metrics (revenue first, plus trips taken, ride quality, time to first trip) drove decisions, so a feature like Uber Pool that lowered prices raised revenue whatever its quality and quality went unmeasured; early engineers guarded it anyway (a two-pixel review comment), but at scale "it doesn't affect your revenue until it does". He never wants to repeat that hypergrowth ([[2026-04-21 Taste and Craft with Tuomas Artman]]).
## Relationships

- An enterprise factory next to [[Stripe Minions]], [[Spotify Honk]] and [[Shopify River]]; numbers in [[Factory Metrics]]. Like Stripe and Shopify, work can start from Slack (Cortana), and like all three a human reviews the PR ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- [[Zach Lloyd]] ([[Warp]]) referred to Uber's talk the same day as an internal factory and argued most organizations should not build that infrastructure themselves ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Uber's SubmitQueue appears in the wiki as an early [[Merge Queue]] ([[2026-12-14 Multiplayer Software Factories]]).

- Ride-hailing peer [[Lyft]] presented its customer-support agent evals at the same conference: simulation with a fine-tuned user model, binary expert rubrics, confidence intervals, and people rather than a diagnoser agent closing the loop ([[2026-07-19 Build Evals That Actually Matter]]). See [[2026-07-19 Build Evals That Actually Matter#Compared with Uber's closed-loop evals]].
- See also: [[AI Slop]], [[Agent Readiness]], [[Automatic Prompt Optimization]], [[Code Mode]], [[Deterministic Agent Guardrails]], [[Generator-Evaluator Loop]], [[Human-in-the-Loop]], [[LLM-as-Judge]], [[Model Routing]], [[Reward Hacking]], [[Skill Evals]], [[Token Efficiency]], [[Tool Search]], [[Validation Engineering]].
- Gautam Korlam, about nine years on Uber's build and merge infrastructure, describes SubmitQueue first-hand (combinations tested in parallel before trunk) and says most P90 PR-to-production time at Uber was in review; after a feature-flag change cost Uber its London operating licence, every change affecting London needed lineage and controls ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).
- See also: [[Harvey]].

## Open Questions

- All numbers are self-reported, without quality, revert, incident or cost figures, and the demo screens are marked "tooling UI reconstructed for demo" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Uber's own talk on agentic code review (presumably uReview), given next in the same room, is not in raw/; a possible source ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Uber's Minion and [[Stripe Minions]] share a name but are unrelated products.
- The food-enhancement talk gives no eval or business results (recall, pass@k, conversion lift) ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- The uReview talk is now ingested ([[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]). It expects "a percentage of our code landing automatically" with automatic approvals, which would change the "a human reviews the PR" picture above.
