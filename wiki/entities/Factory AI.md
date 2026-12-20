---
type: entity
created: 2026-12-06
updated: 2026-12-06
confidence: medium
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/factory-inside-the-software-factory]]", "[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]", "[[raw/software-factories/web/factory-2-0-from-coding-agents-to-software-factories]]"]
related: ["[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[12-Factor Factories]]", "[[Software Factory]]", "[[Deterministic Agent Guardrails]]", "[[Context Compaction]]", "[[AI Slop]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-06-15 Factory 2.0]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-harness]
aliases: [Factory, Droid, Droids]
---

Factory is a company that sells a coding agent harness ("Droids") and a control plane for software factories. [[HumanLayer]] and [[Dex Horthy]] joined it in late 2026 ([[2026-12-06 12-Factor Factories and the War on Slop]]). The source calls the company "Factory"; this page is named "Factory AI" to keep it apart from the concept [[Software Factory]].

## Details

- A post from Factory, as quoted in the talk: the factory mindset is about how to standardize the process, not only the output ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Listed as a harness that a team can buy, with Claude, Codex, Amp, Devin and Cursor ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Has an ESLint plugin against slop ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[Deterministic Agent Guardrails]].
- Stack slide, "building blocks for the undifferentiated stuff, flexibility for what's unique to you" ([[2026-12-06 12-Factor Factories and the War on Slop]]):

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

- The speaker says Factory has "a much bigger view" of the control plane (collaboration on sessions and plans, automations and scheduling, events, governance) and has more of it solved ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Launched in 2023. "Factory 2.0" (2026-06-15, by Matan Grinberg and Eno Reyes) names three requirements: model independence, sovereign intelligence, continual learning. Products named: Router, Automations, Droid Computers, Missions, Automated QA, Factory Private ([[2026-06-15 Factory 2.0]]; [[2026-07-18 Inside the Software Factory]]).
- Customers that Factory names as in production: NVIDIA, EY, Adobe, Palo Alto Networks, Adyen, Blackstone, Wipro, Comarch (vendor claim) ([[2026-06-15 Factory 2.0]]).
- Its definition of a software factory: "a managed model for producing software with repeatable inputs, standardized tooling, measurable output, and enough retained context to reconstruct how a change was made" ([[2026-07-18 Inside the Software Factory]]).
- "Using Linters to Direct Agents" (2025-09-05): 7 lint categories for agents; lint cycle of observe drift, codify, surface violations, remediate with parallel agents, prevent regressions; AGENTS.md gives the "why", lint gives the guarantee; "lint green" is the definition of done ([[2025-09-05 Using Linters to Direct Agents]]).
- `@factory/eslint-plugin`: 23 rules in 6 groups, 4 configs, a fork of internal rules, "fully AI-generated", not maintained; the README says not to simply import the package ([[2025-09-05 Using Linters to Direct Agents]]).

## Relationships

- [[HumanLayer]] and [[Dex Horthy]]: joined Factory.
- [[12-Factor Factories]]: the practice "you cannot buy everything" puts Factory's blocks under what is unique to each team ([[2026-12-06 12-Factor Factories and the War on Slop]]).

## Open Questions

- The only source is a talk by a person who had just joined the company. No independent data on the product is in the wiki ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- The talk's quote about a post from Factory ("standardize the process, not only the output") is not in the three Factory texts in `raw/`. Nearest: "deliberate engineering effort to codify workflows and standardize processes" ([[2026-06-15 Factory 2.0]]).
- None of the Factory texts in `raw/` uses the word "slop"; "ESLint plugin against slop" is the talk's framing ([[2025-09-05 Using Linters to Direct Agents]]; [[2026-12-06 12-Factor Factories and the War on Slop]]).
