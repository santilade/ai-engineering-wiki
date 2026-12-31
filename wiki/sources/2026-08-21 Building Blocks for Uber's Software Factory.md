---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-00-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-03-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-05-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-09-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-13-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-13-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-14-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-14-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-16-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-16-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-17-14.jpg]]"]
related: ["[[Uber]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[Model Gateway]]", "[[Model Context Protocol]]", "[[Code Mode]]", "[[Tool Search]]", "[[Token Efficiency]]", "[[Agent Sandboxing]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Context Graphs]]", "[[Inner Loop and Outer Loop]]", "[[Code Review Agents]]", "[[Validation Engineering]]", "[[Gardening Loops]]", "[[Self-Improvement Loop]]", "[[Theory of Constraints]]", "[[Model Routing]]", "[[Agent Readiness]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Shopify River]]", "[[Zach Lloyd]]", "[[Dru Knox]]", "[[Coder]]", "[[Deterministic Agent Guardrails]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[Self-Hosted Inference]]", "[[Agent Observability]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[Graph RAG]]", "[[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-infrastructure, enterprise, uber]
aliases: [Building Blocks for Uber's Software Factory, Agentic SDLC at Uber, Uber Software Factory Talk]
---

An 18-minute talk by Uday Kiran Medisetty and Adam Huda of [[Uber]] at AI Engineer World's Fair (track "AI-Native Enterprises", 30 June 2026; posted 21 August 2026). Medisetty walks through six building blocks Uber is investing in toward a "managed software factory" (model gateway, MCP gateway, DevPods, a skills marketplace, a context graph and the Cortana assistant); Huda then takes one feature from a Slack thread through the cloud coding agent Minion, inner-loop validation and managed maintenance loops, and closes on the new bottleneck: whether a thing should be built at all ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). Video: https://www.youtube.com/watch?v=17-YSUHo6Lk

## Key Points

### Scale and starting point

- Uber has "a few thousand engineers" across 12 global tech hubs. Over the last year more than 70% of PRs come from local or cloud agents, and lines of code per engineer doubled year over year. Slide "Agentic AI at Uber scale": adoption 99% (monthly active AI users), velocity >2x (lines of code per engineer YoY), leverage 70%+ (PRs via local and remote coding agents), toil reduction 250+ automated migrations; in speech, the migrations covered 9 million lines of code ([00:34](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=34s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Factory Metrics]].
- Six years of earlier investment in monorepos and Bazel "laid a really solid foundation" to accelerate this (00:58). The blocks are "in various stages of maturity and rollout" (01:26) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Agent Readiness]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-00-34.jpg]]

### Block 1: model gateway

- Three goals: no PII leaves the perimeter to any vendor by default; the latency of any guardrail is strictly bounded; every request is attributable per user, project and team. Slide problems: "PII hits third-party LLMs" (every app team rolled its own redaction or skipped it), "Safety checks add seconds" (a full moderation model on every request kills latency), "Cost attribution at scale" ([01:52](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=112s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- All internal use cases, coding harnesses and user-facing AI products (customer support, rider app, Eats app on the slide) go through one OpenAI- and Anthropic-compatible endpoint. Middlewares in order: identity (SPIFFE/SPIRE), a data anonymizer that redacts 20+ PII types, AI Guard (five specialized models for safety and policy), LLM cache, smart router; all guardrails together run under 100 ms (02:25) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Management: project catalog, per-caller and per-user attribution (real time and in the data lake), spend tiers; observability: audit log, session traces, cost reconciliation. Session traces feed benchmarking and "self-improvement loop efforts" (02:52) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- An engineer takes "the vanilla client", sets the project ID, and the gateway does the rest; the slide's code comment reads "PII anonymized, 5 guards checked, response cached -- all < 100ms. Zero app-side config". 800+ active projects, 100M+ model requests a day, across frontier and open-source models hosted by Uber or vendors (03:24) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Model Gateway]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-03-24.jpg]]

### Block 2: MCP gateway and the token tax

- Problems: thousands of internal APIs (Protobuf and Thrift services on the slide), none agent-accessible; every SaaS tool with its own auth and install; enough MCPs add up to "a massive token tax" because tool schemas serialize on every request (03:51) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- An automated crawler projects internal APIs into MCP servers "with one single config change"; third-party SaaS MCPs (Google, Slack, Jira; Glean and GitHub on the slide) are hosted by Uber behind the gateway, which does the token exchange. Request flow: auth, discovery, schema, route, execute; plus rate limits, observability, proxy MCP, registry and playground (04:29) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Caller patterns, in the order Uber adopted them, marked by cost on the slide: direct MCP ($$$$, N tool schemas in context); Omni MCP ($$$, "one single MCP that you install which can discover and invoke any MCPs"); `aifx mcp call` ($$, the MCPs projected into a CLI "so that even the response doesn't eat up in your context": "JSON out, zero context cost", large results saved to disk); and an auto-installed code mode skill ($) that writes Python scripts on the fly for the top token-consuming use cases ([04:55](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=295s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Result: 1,000+ MCP tools and more than 40% fleet-wide savings from these optimizations (05:28). Harnesses on the slide: Claude Code, Codex, OpenCode, Cursor, LangChain ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Model Context Protocol]], [[Code Mode]], [[Token Efficiency]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-05-28.jpg]]

### Block 3: DevPods for agents

- DevPods have been Uber's cloud remote environments for years, because of monorepos with millions of lines. They were "agentified": agents need environments that run longer, start quickly, are isolated, scale to any number and are available at all sites (05:48) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Pre-provisioned Kubernetes "balloon pods": an agent takes one that already has all repositories snapshotted and the search index built, so it "can start working within a matter of seconds" ([06:15](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=375s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Agent Sandboxing]].
- Roles are blurring: Uber used to offer a DevPod per language (Go, Java, Android); a "mega DevPod" with all repositories in one place now serves the autonomous coding agents. Non-engineers get a way to start any agent harness in seconds (06:44) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

### Block 4: managed skills marketplace

- Three problems with skills built across many repositories: duplication, hard discovery and configuration, and "a lot of skills were of [subpar] quality" (07:18) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- An "entire life cycle around skills": core and domain-specific skills go into one managed marketplace behind lint checks and automated reviews for a baseline quality; one command discovers and installs any plugin; default skills are auto-installed by engineer persona, so "you don't even have to install them" (07:45) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Newer work, "an area of big investment": collect traces and comments and run continuous evals to give feedback to skill authors. 2,500 skills, more than 20,000 skill executions a day (08:13) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Agent Skills]], [[Skill Evals]].

### Block 5: context graph

- Execution traces showed agents spending a lot of time finding basic context in the monorepos: where a service lives, its dependencies, who owns it, which patterns to follow. That context sits in 20 to 30 systems (30+ sources on the slide), each needing its own skill or MCP, which "burns tokens", adds latency and "creates more unpredictable outcomes" (08:39) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- One context graph of "how Uber runs": 150+ node and edge types, 40M+ nodes and edges, from mobile apps to back end to data lake, design docs, Jira and incidents. Node types on the slide include engineer, team, service, repository, code change, feature flag, API endpoint, design doc, incident, on-call, experiment, pipeline and dataset; data sources include asset registry, code review, issue tracker, project planning, incident management, feature flags and CI/CD. Skills and use cases (on-call RCAs, planning, ownership, data analysis, security scans) are being plugged into it (09:07–09:41) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Example on the slide, "What % of Mobility trips in India use Cash?", both runs correct: with graph 44 s, $0.38, 8 tool calls; without graph 627 s (14x slower), $2.75 (7x more), 94 tool calls, "93 Bash calls exploring" ([09:56](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=596s)). He says the same improvement in tokens, turns and latency shows across earlier evals (Inference: "earlier val" heard as eval) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Context Graphs]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-09-56.jpg]]

### Block 6: Cortana, the AI assistant

- Cortana packages skills, MCPs and the context graph for everyone in the company on Slack, CLI and web (MCP and SDK also on the slide); it can look up the graph, invoke any skill and check code in any codebase. Slide problems: "Most users aren't in a terminal" (ops, data scientists, product managers, support), "Every team needs a different bot", "Some workflows need to run unattended" (10:19) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Platform on the slide: capabilities personas (custom prompt + skills + Slack), automations (cron + trigger-based IFTTT) and memory; backend auth, harness router, skill router, personalization; harnesses Claude Agent SDK and OpenCode SDK; foundation skills, MCPs, context graph, DevPods ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Teams personalize Cortana with custom skills and prompts in their channel so it "works like a ... teammate"; several people can collaborate with it in one Slack channel. 300 unique personas in the last month and more than 20,000 sessions a day ([10:49](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=649s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-08.jpg]]

### One feature end to end

- Slide "Now we can build any agentic flow on top": one idea → idea (Slack jam to specs) → build (specs to PR) → validation (PR self-improved before a human sees it) → maintenance (continuously self-improving codebase) → feature shipped. The demo screens carry a banner "Illustrative | tooling UI reconstructed for demo" (11:40) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-40.jpg]]

- **Idea** (11:46): a World Cup 2026 pickup interstitial that steers riders leaving a stadium to a faster, less crowded pickup spot. Product, design and engineering jam in a Slack channel and tag Cortana, which uses the context graph for business research (past large venue events, which stadiums), product requirements (a North America rollout), Figma mock-ups for an A/B experiment (two button strings) and the code changes (what the app and back end already have). Slide learnings: "Context is the input, not the prompt"; "Roles converge instead of hand off ... What used to take weeks to align on can now happen within a day"; "Human time shifts from searching to deciding" ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-11-46.jpg]]

- Cortana's engineering design screen runs Sourcegraph across the iOS, Android and Go repos to map affected surfaces (reuse an existing geofence, a new Swift screen, extend an Android fragment) and ends "Handoff ready ... Ready for Minion" (13:06) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-13-06.jpg]]

### Build: Minion stops short of CI

- Minion is "Uber's cloud coding agent", run in interactive or autonomous mode, on a DevPod with a full build environment, across repos (back end and front end together). Slide capabilities: steer mid-task, cross-repo, review loop, your identity, persistent workspace, every surface (13:28) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- In the demo it writes 246 lines across three repos behind two feature flags (enabled off by default; variant A/B) and opens three draft PRs, one per repo, with "CI not triggered yet. Ready for inner loop verification" ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Why stop before CI: the earlier flow was "great for doing ... toil sort of workloads", but end-to-end features need validation first, and Uber wants to keep extra load off CI ([13:54](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=834s)). Slide learnings: "Engineers choose the task, not the model. Model routing is the platform's job"; "Cross-repository planning is the unlock"; "Toil workloads came first. End-to-end feature work required more. Making validation first-class on every PR was the unlock" ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-13-54.jpg]]

### Validation: every PR self-improves before a human sees it

- Slide: "Most validation used to happen after the PR. Reviewers caught what machines should have caught. We shifted that left." Checks are being shifted into the inner loop: static analysis (detectors on the slide: go-lint, coverage, mutation, uReview, testvalidator, +12 more; "22 issues auto-fixed, 2 flagged for review"), visual validation (a skill launches a simulator, takes a screenshot and compares it to the Figma spec) and backend integration (bring the service up in staging and test front end and back end together) ([14:14](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=854s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-14-14.jpg]]

- Outer loop: self-healing CI fixes many CI failures (the slide shows a stale-base conflict auto-rebased and CI rerun); code review is split, with a smaller, faster model scoped in the inner loop and a powerful model with reasoning and a skill doing a deeper review in the outer loop (uReview, "multi-agent review (runs as a Skill)") (14:58) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- Evidence for the human: an autonomous diff from Minion carries a table of every check it went through, with screenshots, so the reviewer knows it "has gone through a lot of self-improvement already". Slide: "Validation complete · proof attached" (code validation, visual validation iOS and Android against Figma, backend staging, self-healing CI, agentic review; "Ready for human review"). Learnings: "Shifting work into the inner loop reduced CI failures"; "The agent does not flag issues. It fixes them"; "Trust comes from evidence" ([15:30](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=930s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Inner Loop and Outer Loop]], [[Code Review Agents]], [[Validation Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-14-58.jpg]]

### Maintenance as a managed loop

- With more code coming through the factory, "maintenance is even more important". A feature or service is enrolled into maintenance skills from the skill marketplace: feature-flag-cleanup (enrolled in the demo, to remove variant B once the experiment concludes), dead-code-cleanup, build-graph-pruning, severe-bug-scanner-fix, perf-analysis; "Runs off-peak · opens PRs for review" (16:01) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-16-14.jpg]]

- "We don't want thousands of loops being set up across the company without any bounds": loops are set up on a managed surface. The demo loop runs on Sunday when CI capacity is free and caps how many diffs engineers see on Monday morning; its diffs get comments and are landed or not, which is "good label data" to improve the skill. Monthly, incident reviews are mined for new maintenance skills applied to all services ([16:32](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=992s)). The demo output: three PRs generated Sunday 11:47 pm, "93 lines removed across 3 repos" ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Gardening Loops]], [[Self-Improvement Loop]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-16-32.jpg]]

### Bottlenecks

- Closing slide "Invest in the building blocks toward your managed software factory": the agentic SDLC as idea, build, validation, maintenance, monitoring, debugging, XP analysis; building blocks model gateway ("any model, governed"), MCP gateway ("tools for agents"), agent skills ("reusable expertise"), context graph ("org knowledge"), DevPods ("agent workspaces"), AI assistant ("zero-setup access"); bottlenecks infrastructure, validation, experimentation, decision-making (17:14) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]).
- More strain on infrastructure means anticipating CI capacity; only so many experiments can feasibly run; and decision-making: "it's not about ... can we build — we know we can probably build it now — it's more of a question of should we build it" ([17:29](https://www.youtube.com/watch?v=17-YSUHo6Lk&t=1049s)) ([[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]). See [[Theory of Constraints]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-17-14.jpg]]

## Entities

- [[Uber]]: the company; speakers Uday Kiran Medisetty (building blocks) and Adam Huda (end-to-end flow), no separate pages. Internal products named: Cortana (AI assistant), Minion (cloud coding agent), DevPod, uReview, Omni MCP, `aifx`.
- Harnesses and tools named: [[Claude Code]], [[Codex]], [[OpenCode]], [[Cursor]], [[LangChain]], [[Claude Agent SDK]], [[Model Context Protocol]].
- Passing mentions: OpenAI, Anthropic, Google (LLM providers on the slide), Bazel, Kubernetes, SPIFFE/SPIRE, Sourcegraph, Figma, Slack, Jira, Glean, GitHub, Phabricator, QueryRunner, Flipr.

## Concepts

- [[Software Factory]]: Uber's "managed software factory" built from in-house blocks.
- [[Model Gateway]], [[Deterministic Agent Guardrails]]: one governed endpoint for every model call (guardrails outside the model), and the MCP gateway beside it.
- [[Model Context Protocol]], [[Code Mode]], [[Tool Search]], [[Token Efficiency]]: the token tax and four caller patterns.
- [[Agent Sandboxing]]: DevPods and pre-provisioned balloon pods.
- [[Agent Skills]], [[Skill Evals]]: the managed marketplace and continuous evals.
- [[Context Graphs]]: an organization-wide entity graph.
- [[Inner Loop and Outer Loop]], [[Code Review Agents]], [[Validation Engineering]]: shifting checks into the inner loop, evidence on the PR.
- [[Gardening Loops]], [[Self-Improvement Loop]]: managed maintenance loops and label data.
- [[Theory of Constraints]]: CI capacity, experiments and decisions as the new bottlenecks.
- [[Factory Metrics]], [[Model Routing]], [[Agent Readiness]].

## Notable Quotes

- "No PII ever leaves our [perimeter] to any of the vendor[s] by default." (01:52)
- "For an engineer at Uber, you take the vanilla client, you set the project ID and we take care of everything else." (03:24)
- "Once you end up with enough [MCPs] they'll all add up to ... a massive token tax." (03:51)
- "We don't want thousands of loops being set up across the company without any bounds." (16:26)
- "It's not about ... can we build — we know we can probably build it now — it's more of a question of should we build it." (17:29)

## Transcript Corrections

- 00:01, 11:34 "Udai", "Ud", "UD" → "Uday" (description: Uday Kiran Medisetty)
- 00:01 "manage software factory" → "managed software factory" (closing slide)
- 00:58 "monor repos", 08:39 "monor repos" → "monorepos" (context)
- 00:58 "basil" → "Bazel" (Inference: context, "moving to monorepos, moving to [Bazel]")
- 01:52 "parimeter" → "perimeter" (context)
- 01:52 "coding hardnesses" → "coding harnesses" (VOCABULARY.md)
- 01:52 "OpenAI anthropic compatible endpoint" → "OpenAI- and Anthropic-compatible endpoint" (context)
- 02:25, 03:51 "middleares" → "middlewares" (slide "Middlewares")
- 02:25 "Spire" → "SPIFFE/SPIRE" (slide "Identity (SPIFFE/SPIRE)")
- 02:52 "spend years" → "spend tiers" (slide "Spend Tiers")
- 03:51, 04:29 "SAS tools", "SAS MCPS" → "SaaS tools", "SaaS MCPs" (slide "Every SaaS needs its own auth")
- 04:55 "Omni MCP" confirmed (slide)
- 05:28, 05:48, 06:15, 06:44 "devpod", "devots", "dev port", "mega dev port" → "DevPod(s)", "mega DevPod" (slide "DevPods")
- 07:18 "superpar quality" → "subpar quality" (context)
- 09:56 "earlier val" → "earlier eval" (Inference: context)
- 11:46 "if you were a writer" → "if you were a rider" (slide "steers riders")
- 12:54 "Cortana 2 can help us" → "Cortana too can help us" (context)
- 13:28 "UD mentioned the dev pod" → "Uday mentioned the DevPod" (description, slide)
- 14:14 "aensified" → "agentified" (Inference: context, the word used at 05:48)
- 14:14, 14:58 "inter loop", "interloop" → "inner loop" (slide "inner")
- 14:58 uReview named only on the slide ("uReview · multi-agent review")

## Open Questions

- Build or buy: Uber built every block in-house (gateways, DevPods, marketplace, graph, assistant, Minion); [[Zach Lloyd]] ([[Warp]]), in a talk the same day that refers to Uber's, says a factory that scales takes "a lot of stuff" and most teams should focus on their own product rather than building this infrastructure ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). Inference: both can hold, since Uber has thousands of engineers and a platform organization; recorded on [[Software Factory]].
- Inner or outer loop for review and QA: Uber shifts visual validation, backend integration and a scoped code review into the inner loop before CI, keeping a deeper review in the outer loop; [[Dru Knox]] ([[Tessl]]) places code review and agentic QA in the outer loop as expensive once-per-PR checks ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). Recorded on [[Inner Loop and Outer Loop]].
- "Context graph" here means an entity and ownership graph of the organization, not the decision-trace "system of record for decisions" of the wiki's [[Context Graphs]] page; recorded there.
- The 70%-of-PRs and 2x-lines-of-code figures are self-reported, with no quality, revert, incident or cost numbers, and lines of code measure activity, not value ([[Factory Metrics]]). The talk does not say what counts as a PR "by" an agent (opened, co-authored or substantially written).
- The demo UIs are marked "tooling UI reconstructed for demo", so the screens show the intended flow, not necessarily the shipped tools; the speakers say the blocks are in various stages of rollout.
- The 14x and 7x context-graph numbers come from one example question; the talk says earlier evals agree but shows none.
- Name collision: Uber's "Minion" is unrelated to [[Stripe Minions]].
- The next talk in the room, from Uber, on agentic code review (presumably uReview), is introduced as "aha and will be presenting that next" [?]; the speaker's name is unclear. Not in raw/; a possible source.
