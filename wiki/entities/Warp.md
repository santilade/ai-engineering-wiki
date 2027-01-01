---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]"]
related: ["[[Zach Lloyd]]", "[[Warp Factories]]", "[[Software Factory]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Factory Metrics]]", "[[Claude Code]]", "[[Codex]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[Assistance vs Automation]]", "[[Helios vs Warp Factories]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Ben Holmes]]", "[[Warp Skill Doctor]]", "[[Computer Use]]", "[[Suraj Gupta]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[Open-Weight Models]]", "[[Inner Loop and Outer Loop]]", "[[Memory Engineering]]", "[[Model Routing]]", "[[Z.ai]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, cloud-agents]
aliases: [Warp Terminal, warpdotdev, Oz]
---

Warp is a company in the agentic development space, founded and led by [[Zach Lloyd]]. It makes Warp Terminal and the [[Warp Factories]] platform, and its current focus is helping companies build internal cloud software factories ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

## Details

- Warp Terminal is an open-source agentic terminal with about 65,000 GitHub stars and almost a million active developers ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Current focus: internal [[Software Factory|software factories]] for companies, built with Warp Factories ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Warp runs its own development through an internal factory named "wilson" ("Autonomous software-development factory for Warp repositories"), defined in the repo `warpdotdev/factory-dev` and covering about 11 repositories ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Factory as Code]].
- Engineers feed wilson through Slack, Linear and GitHub PR comments; all work lands in one place ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- wilson's 7-day dashboard in the demo: 310 PRs opened, 175 merged, 16.6 human interactions per PR, median kickoff to merge 13 hours, cost per PR $17.63 ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Factory Metrics]].
- Most larger enterprises Warp works with want "AI sovereignty": own data, own compute, own inference ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

### Open source and the public factory (Sep 2026 talk)

- Warp built closed for five years, then open-sourced its terminal "a couple months" before the World's Fair 2026 talk (posted 2026-09-27) ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- The stated main reason: to build a public factory. build.warp.dev shows every issue flowing through Warp's system, its state and which agents and contributors work on it, "a proto-factory done at scale" that is "not working perfectly, but it is working" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- What made Warp decide was that a set of automations ("really a software factory") could absorb the usual pain of open source: noisy issues, sloppy PRs, code review and verification ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Numbers over time: at the Sep 2026 talk, over 60,000 GitHub stars (slide: 62K), a couple hundred contributors and over 800,000 active developers ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]); in the later talk (AI Engineer New York, 14 Oct 2026), about 65,000 stars and almost a million active developers ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Warp's own factory writes a product spec and a tech spec for hard issues; the factory primitives slide names product surfaces Terminal, Oz Web, Warp Drive and Warp Hosted Cloud ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Published a starter repo, "Cloud Factory Demo": agent skills and GitHub Actions workflows that move work from an incoming issue to a verified change ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Lloyd says Warp is "hiring more people than we've ever hired" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

### Self-improvement and Skill Doctor (Oct 2026 talk)

- [[Ben Holmes]], DevEx engineering lead, presented the factory's self-improvement loop at AI Engineer New York and released [[Warp Skill Doctor]] (warp.dev/skilldoctor), a skill that grades local agent conversations and proposes skill edits ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- On Warp's own team "about 100%" felt agents write too many tests, which is why a redundant-tests scorer exists ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

### Oz, memory and routing (World's Fair, July 2026)

- [[Suraj Gupta]], who leads harness development, presents Oz as Warp's cloud agent platform for running agents in the cloud and building software factories; Warp's client repository is open source and "fully run as a factory" ([[2026-09-27 Building Self-Improving Agent Software Factories]]).
- Oz memory stores: agent-scoped fact stores filled by an outer-loop agent, versioned, editable by humans and traced to their source run; they work for any harness on Oz (Warp's own, Claude Code, Codex) ([[2026-09-27 Building Self-Improving Agent Software Factories]]). See [[Memory Engineering]].
- Model choice: auto models (responsive, cost-efficient, genius, open-weights) that Warp re-evaluates for Pareto efficiency, and custom model routers written as YAML rules; an internal eval sidecar runs best-of-k across models and found GLM good enough for UI tasks ([[2026-09-27 Building Self-Improving Agent Software Factories]]). See [[Model Routing]].

### Code Summit keynote (Nov 2026)

- Lloyd describes Warp as building "a platform for companies to build their own internal software factories". The open-source agentic terminal has about 65,000 GitHub stars and is used by almost a million developers ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).
- Warp runs several internal factories from one repo, `warpdotdev/factory-dev` (wilson, eng-factory-slim, mobile-factory, router-factory-slim, saga-factory and others) ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Warp Factories]].
- Warp says its own factory work "drastically" improved its throughput and lowered its cost, but gives no numbers ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).

## Relationships

- Founder and CEO: [[Zach Lloyd]]. Product: [[Warp Factories]]. Its factory stack supports [[Claude Code]] and [[Codex]] as harnesses next to Warp's own ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- See also: [[Inner Loop and Outer Loop]].

## Open Questions

- The demo shows only Warp's own internal factory on a staging host; the talk gives no numbers from other customers ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Active users: Gupta says "about a million" ([[2026-09-27 Building Self-Improving Agent Software Factories]]), while Lloyd's talk at the same event (World's Fair, July 2026) says over 800,000 ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]), and the October 2026 New York talk almost a million ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). Inference: rounding, not a real conflict.
