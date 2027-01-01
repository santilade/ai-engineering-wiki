---
type: entity
created: 2026-12-06
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/factory-inside-the-software-factory]]", "[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]", "[[raw/software-factories/web/factory-2-0-from-coding-agents-to-software-factories]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]"]
related: ["[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[12-Factor Factories]]", "[[Software Factory]]", "[[Deterministic Agent Guardrails]]", "[[Context Compaction]]", "[[AI Slop]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Tereza Tížková]]", "[[Factory Missions]]", "[[Model Routing]]", "[[Agent Readiness]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Luke Alvoeiro]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-harness, enterprise]
aliases: [Factory, Droid, Droids]
---

Factory is a company that sells a coding agent harness ("Droids") and a control plane for software factories. [[HumanLayer]] and [[Dex Horthy]] joined it in early November 2026; Horthy is a Member of Technical Staff there ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). The source calls the company "Factory"; this page is named "Factory AI" to keep it apart from the concept [[Software Factory]].

## Details

- A post from Factory, as quoted in the talk: the factory mindset is about how to standardize the process, not only the output ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Listed as a harness that a team can buy, with Claude, Codex, Amp, Devin and Cursor ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Has an ESLint plugin against slop ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). See [[Deterministic Agent Guardrails]].
- Stack slide, "building blocks for the undifferentiated stuff, flexibility for what's unique to you" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]):

| Layer | Contents |
| --- | --- |
| 08 Yours | Your repos, your skills, your automations, your quality gates |
| 07 Surfaces | Slack and Teams, IDE, CLI, desktop, web, API and SDK |
| 06 Orchestration | Workstreams (agent fleets with a goal), automations (inside a workstream), sessions (engineer + Droid) |
| 05 Agent harness | Droids, skills and hooks, subagents, programmatic tool calling, memory and context |
| 04 Integrations | GitHub and GitLab, CI pipelines, Jira, incident tooling, MCP connectors |
| 03 Routing | Model router, cost and policy rules, bring your own key, every route visible |
| 02 Compute | Isolated sandboxes, dev containers, Factory cloud or your VPC |
| 01 Models | Anthropic, OpenAI, Google, open weights, your model gateway |
| Governance (across every layer) | SSO and roles, approvals, audit trail, telemetry (OTEL), cost by team |

- The speaker says Factory has "a much bigger view" of the control plane (collaboration on sessions and plans, automations and scheduling, events, governance) and has more of it solved ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Launched in 2023. "Factory 2.0" (2026-06-15, by Matan Grinberg and Eno Reyes) names three requirements: model independence, sovereign intelligence, continual learning. Products named: Router, Automations, Droid Computers, Missions, Automated QA, Factory Private ([[2026-06-15 Factory 2.0]]; [[2026-07-18 Inside the Software Factory]]).
- Customers that Factory names as in production: NVIDIA, EY, Adobe, Palo Alto Networks, Adyen, Blackstone, Wipro, Comarch (vendor claim) ([[2026-06-15 Factory 2.0]]).
- Its definition of a software factory: "a managed model for producing software with repeatable inputs, standardized tooling, measurable output, and enough retained context to reconstruct how a change was made" ([[2026-07-18 Inside the Software Factory]]).
- "Using Linters to Direct Agents" (2025-09-05): 7 lint categories for agents; lint cycle of observe drift, codify, surface violations, remediate with parallel agents, prevent regressions; AGENTS.md gives the "why", lint gives the guarantee; "lint green" is the definition of done ([[2025-09-05 Using Linters to Direct Agents]]).
- `@factory/eslint-plugin`: 23 rules in 6 groups, 4 configs, a fork of internal rules, "fully AI-generated", not maintained; the README says not to simply import the package ([[2025-09-05 Using Linters to Direct Agents]]).
- World's Fair talk by [[Tereza Tížková]] (posted 2026-09-27): the software factory as "the whole cycle of developing software that runs autonomously", with three principles and a product for each: agnostic (automatic [[Model Routing|model routing]], caching discounts on self-hosted open models), autonomous ([[Factory Missions]]) and always improving (deferred context engine, [[Agent Readiness]], plugins, Autowiki). Customers named: EY and Adobe ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Router benchmark (Factory's own) vs Claude Opus 4.7: 99% of the pass rate at 20% lower cost on Terminal-Bench 2, 96% at 25% lower cost on Legacy-Bench ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Deferred context engine (May 2026): a compact capability index of tools; full schemas load on demand and stay warm in cache; tool-context savings rise from −2.1% (1–5 hidden tools) to 50.8% (100+) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). See [[Progressive Disclosure]].
- Plugins are reusable skill packages (prompts, tools, context in one install), listed with `droid plugin list` and a plugin marketplace; Autowiki generates "always-fresh docs from your codebase" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). See [[Agent Skills]].
- AI Engineer Europe talk by [[Luke Alvoeiro]] (posted 2026-05-06), who leads Factory's core agent harness: a five-strategy taxonomy of multi-agent systems and the [[Factory Missions|Missions]] architecture (orchestrator, serial workers, adversarial validators, validation contract, structured handoffs, a model per role, logic in prompts and skills). Factory's mission: "bring autonomy to the entire software development life cycle" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- OpenCompute (October 2026, then planned for open source): a compute plane that manages computers, not sessions, in the customer's cloud; a compute gateway sends CreateComputer to drivers (EC2, Kubernetes, sandbox providers), the agent daemon dials out to Factory's relay, and chat traffic never touches OpenCompute; built for Blackstone, where micro-VM 8-hour caps, custom base images, secret injection and Terraform-only operations had to be solved (Nikhil Harithas, head of forward deployed engineering) ([[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]).

## Relationships

- [[HumanLayer]] and [[Dex Horthy]]: joined Factory.
- [[12-Factor Factories]]: the practice "you cannot buy everything" puts Factory's blocks under what is unique to each team ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[Tereza Tížková]]: Factory speaker on its software-factory principles ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- [[Luke Alvoeiro]]: leads the core agent harness; presented Missions ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Products with their own pages: [[Factory Missions]], [[Agent Readiness]], and the router under [[Model Routing]].

## Open Questions

- The only source is a talk by a person who had just joined the company. No independent data on the product is in the wiki ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- The talk's quote about a post from Factory ("standardize the process, not only the output") is not in the three Factory texts in `raw/`. Nearest: "deliberate engineering effort to codify workflows and standardize processes" ([[2026-06-15 Factory 2.0]]).
- None of the Factory texts in `raw/` uses the word "slop"; "ESLint plugin against slop" is the talk's framing ([[2025-09-05 Using Linters to Direct Agents]]; [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- A second employee talk ([[Tereza Tížková]], Sep 2026) adds many product numbers (router savings, mission lengths, context savings), but all are Factory's own measurements ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- The talk's slides cite "factory.com"; the description and the other Factory texts use factory.ai ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
