---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-03-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-05-28.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]", "[[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]"]
related: ["[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Model Context Protocol]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[Deterministic Agent Guardrails]]", "[[Lethal Trifecta]]", "[[Coder]]", "[[Michael Patterson]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Shadow AI]]", "[[Factory Metrics]]", "[[Token Efficiency]]", "[[Software Factory]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Self-Hosted Inference]]", "[[Agent Observability]]", "[[Databricks]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[AI Sovereignty]]", "[[Agent Security]]", "[[Agent Identity]]", "[[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]", "[[2026-08-17 Security Firewall for Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-infrastructure, agent-security, enterprise, self-hosting, evals, security]
aliases: [AI Gateway, LLM Gateway, Model Proxy, MCP Gateway, LLM Proxy]
---

A model gateway is a single internal endpoint that every model call in an organization goes through, so that identity, data redaction, safety checks, caching, routing and cost attribution happen once, centrally, instead of in every app and harness. [[Uber]] runs one for 100M+ requests a day and puts an MCP gateway for tools beside it ([[2026-08-21 Building Blocks for Uber's Software Factory]]); [[Coder]] sells the same idea for agent security as a "model proxy" ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

## Explanation

### What it solves

- Uber's three problems: PII reaching third-party LLMs because "every app team rolls their own redaction — or skips it entirely"; safety checks that add seconds when a full moderation model runs on every request; and spend scattered across providers, teams and projects without central metering ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Coder's framing: an "intermediary layer between agents and LLM APIs that inspects, filters, and controls all AI reasoning"; it logs everything, can strip injections, and removes sensitive data such as a card number pasted into a prompt before it leaves for the provider ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]). See [[Lethal Trifecta]].

### Layers (Uber's design)

- Callers: internal use cases (agent harnesses, managed agents) and user-facing AI products all use one OpenAI- and Anthropic-compatible endpoint; an engineer sets a project ID on the vanilla client and needs "zero app-side config" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Middlewares, in order: identity (SPIFFE/SPIRE), data anonymizer (20+ PII types), AI Guard (five specialized safety and policy models), LLM cache, smart router. The whole guardrail chain is held under 100 ms, which is the design constraint: guardrails must be cheap enough to run on every request ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Management: project catalog, per-caller and per-user attribution (real time and in the data lake), spend tiers. Observability: audit log, session traces (fed into benchmarking and self-improvement work), cost reconciliation ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Providers behind it: OpenAI, Anthropic, Google and open-source models, hosted by Uber or vendors ([[2026-08-21 Building Blocks for Uber's Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-03-24.jpg]]

### The MCP gateway

- The same pattern for tools: one entry point for every MCP server, with auth, discovery, schema, routing and execution, rate limits, observability, a proxy MCP, a registry and a playground. A crawler turns internal APIs into MCP servers; SaaS MCPs are hosted centrally with token exchange, so engineers have "one common way to install any MCPs" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Because every call passes through one place, the gateway is also where the token cost of tools is cut: Omni MCP, CLI projection and a code mode skill gave more than 40% fleet-wide savings ([[2026-08-21 Building Blocks for Uber's Software Factory]]). See [[Model Context Protocol#Context cost and fixes]], [[Code Mode]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-05-28.jpg]]
- [[WorkOS]]'s MCP gateway, the "context engine" (July 2026): besides connecting internal systems it builds system prompts and tool descriptions on how and when to use each tool, for example which Snowflake semantic tables hold product utilization or customer conversations and when to query them. Cooke calls an internal MCP gateway the investment to make first for a factory; it is now used from Slack and by other internal tools, not only the coding agent ([[2026-09-27 No That's Not a Software Factory]]).
- Monzo (Oct 2026): an MCP gateway in front of internal tools and knowledge sources, with per-agent authn and authz, was the first "multiplier" behind its in-house agent ([[2026-10-20 A Bank Built Its Own Coding Agent]]).

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-06-16.jpg]]

## Examples

- Uber: 800+ active projects, 100M+ model requests a day through the model gateway; 1,000+ MCP tools behind the MCP gateway ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Coder: the model proxy is one of three guardrails, with cloud development environments and an agent firewall; no measurements of how well it strips injections are given ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- WorkOS: one MCP gateway serves TARS, Devin, local Claude Code and Slack users; no request or tool counts are given ([[2026-09-27 No That's Not a Software Factory]]).
- [[Revolut]]: its self-hosted GLM endpoints are exposed as an OpenAI-compatible API with the [[Responses API]], so OpenCode, Claude Code, Codex and the Codex app use them unchanged, with a local router for image tasks and OpenTelemetry logs for audits; the talk does not name a gateway product ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference]].
- [[Databricks]] lists an AI Gateway under "AI Governance" in its Agent Bricks platform, next to an Agent/Skill/MCP registry, Agent Observability and managed OAuth apps (vendor slide, June 2026) ([[2026-06-18 The Production AI Playbook]]).

- Swappability as a sovereignty test (deepset, May 2026): if switching provider needs code changes, a team is "technically" free but locked in; a consistent model interface lets a system move from a cloud API to a self-hosted model in a few lines ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]).
- Runlayer (vendor, October 2026) fronts its own 300+ agents with a gateway; it finds gateway policies "really tricky" because a tool's safety depends on context, so it layers inbound classifiers for injected instructions, outbound PII rules and blocks on reads from private sources, none fully effective ([[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]).

## Related Ideas

- [[Model Routing]]: Uber's smart router sits in the gateway, so "Engineers choose the task, not the model. Model routing is the platform's job" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- [[Prompt Caching]] and [[Token Efficiency]]: the gateway caches responses and tracks cost per project.
- [[Deterministic Agent Guardrails]]: a gateway enforces policy outside the model, like a hook or an agent firewall.
- [[Shadow AI]]: Inference: a gateway that is the easy path ("set the project ID") is one answer to teams calling vendors directly.
- [[Factory Metrics]]: per-project attribution is the raw data for cost per PR, which the wiki notes few organizations publish.
- LLM gateways (OpenRouter, LiteLLM) and their guardrails cover only traffic to the model provider, not the agent's calls to databases and infrastructure (Ryan Dahl, Deno, 2026) ([[2026-08-17 Security Firewall for Agents]]).

## Open Questions

- Neither source reports how often redaction or the guard models miss, or how the 100 ms budget is split across middlewares.
- How a gateway interacts with prompt caching at the provider (a cache in the gateway versus provider-side caching) is not discussed.
- What the MCP gateway is for: Uber stresses auth, discovery and token savings (40%+) ([[2026-08-21 Building Blocks for Uber's Software Factory]]); WorkOS stresses tool descriptions as context and reuse outside coding ([[2026-09-27 No That's Not a Software Factory]]). Inference: both are compatible roles of the same layer.
