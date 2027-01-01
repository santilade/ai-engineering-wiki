---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]"]
related: ["[[Warp]]", "[[Zach Lloyd]]", "[[Software Factory]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Factory Metrics]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Orchestration Engineering]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[Assistance vs Automation]]", "[[Agent Sandboxing]]", "[[Claude Code]]", "[[Codex]]", "[[Insight Helios]]", "[[Model Context Protocol]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-11-23 Insight Helios Demo]]", "[[Issue Triage]]", "[[Agent Benchmarks]]", "[[Encode Lessons in Structure]]", "[[Spec Frameworks Compared]]", "[[Helios vs Warp Factories]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Model Routing]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Ben Holmes]]", "[[Warp Skill Doctor]]", "[[Suraj Gupta]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cloud-agents, evals, multi-agent]
aliases: [Warp Factory, wilson]
---

Warp Factories is [[Warp]]'s commercial platform for building cloud software factories: sandboxed cloud agents, a foreman agent that dispatches gated steps, scorers (online evals), a self-improvement loop and private benchmarks, all defined in a code repository. Warp runs its own development on it through an internal factory named "wilson" ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

## Details

### Product position

- Not open source. Not enterprise-only, but best for teams of about 10 or more engineers; for an individual it is overkill compared to a [[Claude Code]] subscription ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- The cloud software factory is a loop of Triage, Spec, Implement, Verify, Ship and Monitor, with three human touchpoints: reviewing the spec, the code and the product ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Software Factory]].
- Supports any model and harness (Warp, Claude Code, [[Codex]]), bring-your-own inference (Bedrock, Vertex) and custom model routing ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Access through a Factory MCP, Slack or Teams, Jira or Linear, GitHub or GitLab, web and mobile, and an API and SDK ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Model Context Protocol]].

### Agents and workflow

- Default workflow agents: Foreman ("Orchestrates the factory workflow and dispatches each gated step"), triage, spec, implementation, code-review, and design (interviews the user, then builds competing Figma mock variants) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Orchestration Engineering]].
- Each agent definition holds MCPs, secrets, prompt, harness, model, host (Warp-hosted or own) and runner ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- The foreman's prompt: reach the user's goal at the lowest cost; stages get more expensive (message, issue, spec, implementation); "A pull request that nobody asked for, or one that solves the problem in a shape the user would not have chosen, is the most expensive mistake the factory makes"; ask before moving to a costlier stage; work can enter at any stage ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- A wilson implementation run reports the checks it passed (Go tests, golangci-lint, go vet, go build, go fmt, git diff --check) and discloses a validation it could not run ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Agent Verification]].

### Factory as code

- The factory lives in a repo (`factory-dev/v1/`) with folders for agents, automations, benchmarks, runners, scorers, skills and webhooks plus a `factory.yaml` (`name: wilson`); the UI shows config as read-only and points to the repo; a bot commits changes ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Factory as Code]].
- The factories stack has seven layers, each Warp-hosted or customer-hosted: 00 Factories-as-Code, 01 Data and Context, 02 Compute, 03 Inference, 04 Improvement, 05 Orchestration, 06 Access ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

### Measurement and improvement

- Dashboard tabs: Productivity, Spending, Scorers. wilson over 7 days: 16.6 human interactions per PR; median kickoff to merge 13h, kickoff to PR 40m, PR to first human review 2h, first review to merge 22m; 310 PRs opened, 175 merged; 1,857 runs (797 top-level) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Factory Metrics]].
- Cost per PR $17.63 ($5,466.13 for 310 PRs), split into compute, platform and inference; spend by source across 11 sources (Slack, Scorer, Warp Web, Factory MCP, Scheduled, Linear, GitHub, Self-improvement and others) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Scorers are agents that judge every run with [[LLM-as-Judge]]; the speaker calls them online evals. Examples: Change Requested 97%, Slack MCP Reply 96%, Computer-Use Ask 98%, Redundant Tests 100% ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Evaluation Engineering]].
- Self-improvement: agents aggregate scorer failures, find patterns and propose changes to the factory definition as PRs; 13 of 51 changes were approved (25%). Example: "Read matching repository skills before implementing", backed by 37 failed runs ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Self-Improvement Loop]].
- Private benchmarks: any past run can be added to a suite. WarpBench 0.1 holds 29 tasks distilled from real wilson runs; one run scored gpt-5.6-sol 0.95 correctness and glm 5.3 flash 0.93 at about a third of the cost. Correctness is graded by LLM-as-judge; human grading is not built yet ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Factory Benchmarks]].
- [[Ben Holmes]] (AI Engineer New York, 14 Oct 2026) shows the same loop from the inside: agents run in isolated Docker sandboxes, so all traces land in one place; scorers are markdown rubrics with graded labels and a pass line; a cron agent reads the failing reports and proposes PRs into a Self-improvement inbox ("Needs review" / "Approved"; 31 items in the sidebar). A merged example patched factory config so the triage agent could spawn research subagents ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
- [[Warp Skill Doctor]] is a free single-player version that grades local conversations once; its report advertises Warp Factories for "continuous scoring · continuous skill tuning" ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

### Earlier view: factory primitives (Sep 2026)

- In the World's Fair talk (posted 2026-09-27), before the Warp Factories name appears in the wiki's sources, Lloyd shows "The factory primitives": entry points (Terminal, Oz Web, Integrations, CLI/API/SDK, Mobile); an Agent Control Plane (agent configuration: skills, model/harness, environments, tools/MCP, permissions, memory; orchestration: smart agent routing, rules; administration: cost controls, governance, billing, user management, evals); Agent Execution (Warp-hosted cloud or self-hosted infra; harnesses Warp Agent, Claude Code, Codex; orchestrator, validator and builder agents); and an Agent Data Plane (artifacts, Warp Drive, skills, memory, knowledge bases, rules) ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Inference: this four-part view is an earlier form of the seven-layer factories stack shown later; Factories-as-Code, Inference and Improvement become their own layers there ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- The same talk argues most organizations should buy rather than build this infrastructure, since a factory that scales needs "a lot of stuff" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

- At the same event (1 July 2026), [[Suraj Gupta]] demoed pieces of this stack on Oz: an outer-loop agent that improves skills through PRs, agent-scoped memory stores, and custom model routers with an eval sidecar ([[2026-09-27 Building Self-Improving Agent Software Factories]]). Inference: these map to the Improvement, Data and Context, and Inference layers of the later stack.

### Second factory: eng-factory-slim (Code Summit, Nov 2026)

- `warpdotdev/factory-dev` holds several factories besides wilson: blueprint-factory-slim, eng-factory-slim, mobile-factory, router-factory-slim, saga-factory, frank and experimental ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).
- eng-factory-slim's `factory.yaml` uses `schemaVersion: v1alpha2` ("Production software-development operations with a facilitator foreman and persistent lifecycle workers"). It sets `credentialStrategy: CREATOR` and a `networkPolicy` that extends shared policies (`warp/package-registries@^1`, `github/actions@^1`) and lists allowed hosts, each with a comment saying why it is allowed ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Factory as Code]].
- Its blueprint, in the same file, starts in a `research` stage for bounded questions or a `work` stage for changes. Each stage has a worker, typed inputs and outputs, a prompt file and conditional transitions. The Blueprint UI shows 9 stages (triage, design-exploration, spec, implement and review inside work) and 28 transitions ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Orchestration Engineering]].
- Runs view: a live, "Google Docs style" view of every engineer's agents, with trigger, artifacts and conversation ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).
- Last 7 days (6–12 Nov): 19.4 human interactions per PR; kickoff → merge 5.8h; 342 PRs opened, 188 merged; 1,188 runs; cost per PR $10.68 ($3,651.68 total) ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Factory Metrics]].
- Scorers: Stage Transition Compliance 71%, Self-improvement Quality 69%, Human Feedback 70%, Verbosity 67%, Unnecessary Test Removal Correction 95%, Task Compliance 90% ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).
- Self-improvement: 1 of 43 changes approved (2%). One draft PR from `warp-agent-staging[bot]` rewrites the factory's GitHub skill so the agent probes capabilities before reporting an access blocker ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Self-Improvement Loop]].

## Relationships

- Made by [[Warp]], presented by [[Zach Lloyd]].
- Contrast with [[Insight Helios]]: Helios keeps coding on the laptop and is "not a set of unattended cloud loops" ([[2026-11-23 Insight Helios Demo]]), while Warp Factories moves implementation into sandboxed cloud agents ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Assistance vs Automation]].

## Open Questions

- Warp open-sourced its terminal to run a public factory ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]), but Warp Factories itself is not open source ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). The open-source starter repo uses Warp's agent platform but says it is optional ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- The dashboard numbers come from Warp's own platform in a vendor demo; they are not independent measurements ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- How people review self-improvement proposals, and whether approved changes are measured afterwards, is not shown ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- The foreman's configured model ("gpt-6.1-sol (high)") differs from the benchmark's best result; the talk does not explain why ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Measuring approved changes: Holmes says score trends show when a merged skill moved a metric, but the dashboard could not be shown live ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). The earlier open question above is only partly answered.
- Self-improvement approval rate: 13 of 51 (25%) in wilson in mid-October 2026 ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) and 1 of 43 (2%) in eng-factory-slim a month later ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). Neither talk explains the rejections.
