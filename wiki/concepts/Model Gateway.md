---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-03-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-05-28.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]", "[[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]", "[[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]", "[[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]", "[[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]", "[[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]", "[[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]"]
related: ["[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Model Context Protocol]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[Deterministic Agent Guardrails]]", "[[Lethal Trifecta]]", "[[Coder]]", "[[Michael Patterson]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Shadow AI]]", "[[Factory Metrics]]", "[[Token Efficiency]]", "[[Software Factory]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Self-Hosted Inference]]", "[[Agent Observability]]", "[[Databricks]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[AI Sovereignty]]", "[[Agent Security]]", "[[Agent Identity]]", "[[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]", "[[2026-08-17 Security Firewall for Agents]]", "[[2026-10-28 Who Is Making This Request Agent Auth 101]]", "[[2026-06-01 What If the Network Was the Sandbox]]", "[[Tailscale]]", "[[Guardrail Classifiers]]", "[[Agent Tool Protocols]]", "[[2026-04-27 Gateways Are All You Need]]", "[[Cross-App Access]]", "[[2026-08-28 Productionizing LLM Gateways]]", "[[Enterprise AI Adoption]]", "[[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-infrastructure, agent-security, enterprise, self-hosting, evals, security, tools, product]
aliases: [AI Gateway, LLM Gateway, Model Proxy, MCP Gateway, LLM Proxy, MCP Control Plane]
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
- Anthropic's enterprise case (Karan Sampath, forward deployed engineer, April 2026): enterprises stay with a handful of MCP servers because observability, access control and security ("a three-headed hydra") are unsolved and registries do not solve them. "Don't hand-roll MCPs. Establish a root of trust": security blesses one platform, a gateway with an auth handler (plug in the IdP once), an RBAC engine, a proxy router (clients see only the gateway, servers trust only it), a tunnel handler, a subregistry and tooling (a gateway CLI and MCP server the team's coding agent uses to create new servers), so a legal team ships a server with only its business logic. Follow-ons: any surface (claude.ai, Claude Code, Cowork, IDEs, SDKs), secured hops, iteration without repeated security reviews, standard primitives, pluggable credentials, scale. In production at Anthropic and customers: [[Claude Managed Agents]] or a local [[Claude Agent SDK]] loop both reach enterprise servers through an MCP gateway in the customer VPC (vendor talk) ([[2026-04-27 Gateways Are All You Need]]).

### Production lessons (Twilio)

- Kanish Manuja (Twilio, World's Fair, June 2026) frames a gateway as a fight between availability, latency, guardrails and cost: under degradation you cannot maximize all four, so a gateway should expose the levers to its callers ([[2026-08-28 Productionizing LLM Gateways]]).
- Availability: prefer per-request fallback (provider A, then B) to retries and circuit breakers, which were built for fast, cheap calls; parallel requests to two providers only when latency matters more than double cost; cool a failing primary down and reintroduce it; choose between per-instance and fleet-wide failure counts (fleet-wide fails over faster; local counters change meaning with deployment size). Fallback is not transparent (tool-calling schemas, token limits and stop reasons differ), so normalize and test it, and give the fallback provider more headroom than the primary ([[2026-08-28 Productionizing LLM Gateways]]).
- Streaming trades away the levers: after the first token there is no fallback, retry or rewrite, which is why users see "Something went wrong, please try again" ([[2026-08-28 Productionizing LLM Gateways]]).
- Latency: track p99 per model and route, not gateway-wide (the illustrative slide blends 0.3 s embeddings and 38 s reasoning into about 9 s); set timeouts per model class per route, since a missing timeout is "the number one root cause of your silent outage"; fix the reasoning level per route and hedge the tail with a capped backup request ([[2026-08-28 Productionizing LLM Gateways]]).
- Guardrails are a dependency too: decide fail open or fail closed per guardrail ("the worst case that you can live with"), give each a time budget and a fallback, and place it as pre-hook, in parallel (his default) or post-hook; see [[Guardrail Classifiers]] ([[2026-08-28 Productionizing LLM Gateways]]).
- The gateway itself: segregate API keys per route and use case against noisy tenants; shed load with bounded queues and prioritization, because you cannot scale out of a retry storm; and centralize governance (cost tracking, rate limits) through plugins rather than routing the whole company's traffic through one deployment ([[2026-08-28 Productionizing LLM Gateways]]).

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-12-58.jpg]]

## Examples

- Uber: 800+ active projects, 100M+ model requests a day through the model gateway; 1,000+ MCP tools behind the MCP gateway ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Coder: the model proxy is one of three guardrails, with cloud development environments and an agent firewall; no measurements of how well it strips injections are given ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- WorkOS: one MCP gateway serves TARS, Devin, local Claude Code and Slack users; no request or tool counts are given ([[2026-09-27 No That's Not a Software Factory]]).
- [[Revolut]]: its self-hosted GLM endpoints are exposed as an OpenAI-compatible API with the [[Responses API]], so OpenCode, Claude Code, Codex and the Codex app use them unchanged, with a local router for image tasks and OpenTelemetry logs for audits; the talk does not name a gateway product ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference]].
- [[Databricks]] lists an AI Gateway under "AI Governance" in its Agent Bricks platform, next to an Agent/Skill/MCP registry, Agent Observability and managed OAuth apps (vendor slide, June 2026) ([[2026-06-18 The Production AI Playbook]]).

- Swappability as a sovereignty test (deepset, May 2026): if switching provider needs code changes, a team is "technically" free but locked in; a consistent model interface lets a system move from a cloud API to a self-hosted model in a few lines ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]).
- Runlayer (vendor, October 2026) fronts its own 300+ agents with a gateway; it finds gateway policies "really tricky" because a tool's safety depends on context, so it layers inbound classifiers for injected instructions, outbound PII rules and blocks on reads from private sources, none fully effective ([[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]).

- Credential-injecting gateway (Kamil Potrec, [[Keycard]], October 2026): a gateway in front of APIs the agent calls, which fetches credentials from a runtime authorization service and injects them, revokes per request and attenuates scopes; it costs a hop, a single point of failure and TLS interception, and stdio MCP servers and local tools route around it ([[2026-10-28 Who Is Making This Request Agent Auth 101]]). See [[Brain and Hands Separation]].

- [[Tailscale]] Aperture (AI Engineer Europe 2026, vendor talk): a gateway that is a node on a WireGuard tailnet, so it knows the caller's user, groups or agent tag from the connection; it holds one key per provider while agents get a placeholder key and the gateway's base URL, and it logs full requests, extracts tool calls (Bash, Read, Grep, MCP and so on), runs budgets and quotas across providers and per-tool-call webhooks. Grants were by model and provider, not yet per user and tool; transparent interception of the default base URL was rejected as too fragile ([[2026-06-01 What If the Network Was the Sandbox]]).

- Gateway as organizational bottleneck (Accenture, AI Engineer Europe 2026): integrating a client's centralized AI gateway meant manual review of every test configuration change; the gateway team was one of five teams whose alignment turned a 2-week build into 12 months to production ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]).

## Related Ideas

- [[Model Routing]]: Uber's smart router sits in the gateway, so "Engineers choose the task, not the model. Model routing is the platform's job" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- [[Prompt Caching]] and [[Token Efficiency]]: the gateway caches responses and tracks cost per project.
- [[Deterministic Agent Guardrails]]: a gateway enforces policy outside the model, like a hook or an agent firewall.
- [[Shadow AI]]: Inference: a gateway that is the easy path ("set the project ID") is one answer to teams calling vendors directly.
- [[Factory Metrics]]: per-project attribution is the raw data for cost per PR, which the wiki notes few organizations publish.
- LLM gateways (OpenRouter, LiteLLM) and their guardrails cover only traffic to the model provider, not the agent's calls to databases and infrastructure (Ryan Dahl, Deno, 2026) ([[2026-08-17 Security Firewall for Agents]]).

## Open Questions

- Does a model gateway see what the agent does? Remy Guercio (Tailscale) claims "a sort of a guarantee" of seeing every tool call at the LLM layer and chose it over an MCP-only gateway for that reason, while conceding obfuscated code run step by step ([[2026-06-01 What If the Network Was the Sandbox]]); Ryan Dahl (Deno) says LLM gateways cover only traffic to the provider, not the agent's calls to databases and infrastructure ([[2026-08-17 Security Firewall for Agents]]), and Kamil Potrec notes that stdio MCP servers and local tools route around a gateway ([[2026-10-28 Who Is Making This Request Agent Auth 101]]). Inference: the gateway sees the tool calls the model requests, not their execution.

- Neither source reports how often redaction or the guard models miss, or how the 100 ms budget is split across middlewares.
- How a gateway interacts with prompt caching at the provider (a cache in the gateway versus provider-side caching) is not discussed.
- What the MCP gateway is for: Uber stresses auth, discovery and token savings (40%+) ([[2026-08-21 Building Blocks for Uber's Software Factory]]); WorkOS stresses tool descriptions as context and reuse outside coding ([[2026-09-27 No That's Not a Software Factory]]). Inference: both are compatible roles of the same layer.
- MCP layer or LLM layer: Sampath (Anthropic, April 2026) argues for a gateway at the MCP layer as the root of trust ([[2026-04-27 Gateways Are All You Need]]), while Guercio (Tailscale) chose the LLM layer because agents increasingly run bash and code ([[2026-06-01 What If the Network Was the Sandbox]]). The two are not exclusive; neither source measures what each misses.
- One gateway or many: Manuja (Twilio) says most teams asking for a central gateway "want centralized governance" and advises against a single company-wide deployment ([[2026-08-28 Productionizing LLM Gateways]]); Uber runs one model gateway for 100M+ requests a day ([[2026-08-21 Building Blocks for Uber's Software Factory]]) and Sampath (Anthropic) argues for one gateway as the root of trust ([[2026-04-27 Gateways Are All You Need]]). Inference: they may agree on one governance plane and differ on deployment topology; none reports incidents caused by the gateway itself.
- Guardrail placement: Manuja prefers guardrails in parallel with the model, gating the response ([[2026-08-28 Productionizing LLM Gateways]]); Uber runs its middleware chain in series under a 100 ms budget ([[2026-08-21 Building Blocks for Uber's Software Factory]]). No source compares the two on latency or misses.
