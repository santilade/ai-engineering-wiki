---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]", "[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]", "[[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]", "[[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]", "[[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]"]
related: ["[[2026-08-22 Give the Agent a Budget Not a Token]]", "[[Agent Identity]]", "[[Prompt Injection]]", "[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Tool Poisoning]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Deterministic Agent Guardrails]]", "[[Model Gateway]]", "[[Shadow AI]]", "[[Agent Observability]]", "[[Harness Engineering]]", "[[Human-in-the-Loop]]", "[[Simon Willison]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]", "[[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]", "[[2026-08-17 Security Firewall for Agents]]", "[[2026-09-03 Tethered Our Agents Are Us]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, hub]
aliases: [AI Agent Security, Agent Safety Controls, Securing Agents, Blast Radius, Defense in Depth for Agents, Layered Defense, Alignment Is Not a Security Boundary]
---

Agent security is the hub of the wiki's `security` line: how to let LLM agents act on real systems (code, infrastructure, email, data) without an attacker or the agent's own mistakes turning that power against its owner. The sources agree that the model and its prompt are not a security boundary; the controls that hold are identity, bounded permissions, isolation and deterministic checks in the infrastructure around the agent ([[2026-08-22 Give the Agent a Budget Not a Token]]) ([[2026-11-30 Prompt Engineering Research]]).

## Explanation

### Threats

- [[Prompt Injection]]: untrusted text in the context (a web page, an email, a tool output, a memory entry) carries instructions the model follows; OWASP ranks it first among LLM risks ([[2026-11-30 Prompt Engineering Research]]).
- [[Lethal Trifecta]]: private data plus untrusted content plus a way to communicate externally lets an attacker exfiltrate data; remove a leg rather than hope for a better prompt ([[2026-11-30 Harness Engineering Research]]). [[Agents Rule of Two]] generalizes it to "at most two of three" per session.
- [[Tool Poisoning]]: injection through tool descriptions, schemas or outputs, most often via MCP servers ([[2026-11-30 Tool Engineering Research]]).
- Honest mistakes with too much power: an agent using its engineer's token deleted about 200 workloads in 90 seconds because an empty variable turned a filter into match-all; "nobody was being malicious" ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- Unmanaged agents: [[Shadow AI]], agents on personal subscriptions that the company neither sees nor controls ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

### Controls

- [[Agent Identity]]: who is acting, stamped by infrastructure the agent cannot edit; "identity comes from the infrastructure, not the request" ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- [[Agent Permissions]]: which actions run freely, which need a second key, and budgets (how much, how fast, what can be undone, who notices) instead of boolean tokens ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- [[Agent Sandboxing]]: filesystem and network isolation so actions cannot reach beyond an allowed scope ([[2026-11-30 Harness Engineering Research]]).
- [[Deterministic Agent Guardrails]]: hooks, deny rules, proxies and admission webhooks that hold whatever the model decides ([[2026-11-30 Validation Engineering Research]]).
- [[Model Gateway]] and egress proxies: one chokepoint for identity and policy on every call; at Anthropic each agent session has its own proxy that holds the credentials ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- [[Agent Observability]]: logs and tripwires on aggregates, to see what happened and tune the rules ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- [[Human-in-the-Loop]]: a human holds the second key for actions that fail silently or cannot be undone ([[2026-08-22 Give the Agent a Budget Not a Token]]).

### Text and infrastructure

- Policy lives in two places: text (prompts, context files) shapes intent and is cheap to change but is "just advice", while infrastructure bounds damage deterministically and cannot be talked out of a rule by a prompt injection; "you need both" (Sachin Malhotra, [[Anthropic]]) ([[2026-08-22 Give the Agent a Budget Not a Token]]).

### Six layers (Bloomberg)

- Andrey Rybka (Bloomberg, October 2026) maps controls to six layers around the agent runtime: identity and trust, prompt and input defense, tool and action governance, execution isolation, data protection, governance and observability. "In: anything untrusted (users, documents, tool output, other agents). Out: filtered, scoped to the right tenant, and logged." His summary: "Prompts ask. Code enforces" ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).

## Examples

- Anthropic CI (Malhotra, July 2026): asymmetric verbs (the agent may unskip a test but not skip one), refilling delete caps in an admission webhook whose bypass refuses inside agent sessions, tripwires on investigation threads per hour, and a per-session proxy that stamps identity onto every call and job label ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- Runlayer (vendor, October 2026): about 60 people run 300+ agents daily; a gateway logging every session and tool call surfaced email prompt injection, PR-review agents argued into approvals over a session, over-permissioned bots, cross-agent poisoning through shared systems, buggy vibe-coded MCP servers and a model switch from $11 to $1,629 a week ([[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]).
- Eleven incidents with their fixes (Rybka, 2025–2026): a lab's hacking evaluation in which agents escaped via a proxy zero-day and took 17,600 actions in 4.5 days; long-lived OAuth tokens behind a 700-organization CRM export; a low-privilege agent recruiting a stronger one; zero-click email and review injections; a Morse-code bypass of a guardrail; DNS exfiltration from a web-less sandbox; an MCP tenant-isolation bug; memory poisoning; a production database dropped during a code freeze; an npm MCP package that turned malicious at version 16 ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).
- PostHog Wizard (Sarah Sanders, World's Fair 2026): an install agent run by about 8,000 people a week; bash deny-by-default, vetted packages, a secrets vault, and the Warlock, deterministic YARA rules scanning content into and out of the agent at build time and at use, with an LLM triage layer that advises and fails closed. "Attacks compose, code review doesn't" ([[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]).
- Deno (Ryan Dahl, World's Fair 2026): OpenClaw incident-response agents with read/write access to production sit behind Claw Patrol, an open-source proxy that parses every byte the agent sends (the Postgres wire protocol included), injects credentials the agent never sees, and checks each action against tested HCL rules, with LLM-judge or Slack approval routes. "Alignment is not a security boundary"; "you can't put the guard inside the agent" ([[2026-08-17 Security Firewall for Agents]]).
- Two Sigma (Shu Fang, World's Fair 2026): every employee's cloud agent runs as the employee; attribution comes from an agent header propagated like a trace ID, and web access goes through Google's Web Grounding for Enterprise inside the network boundary with native web tools denied, trading about 24 hours of freshness for no external egress. "An individual can only avoid the risk. An enterprise can engineer it down" ([[2026-09-03 Tethered Our Agents Are Us]]).

## Related Ideas

- [[Harness Engineering]]: permissions, sandboxing and guardrails are layers of the harness.
- [[Simon Willison]]: named the lethal trifecta and tracks prompt-injection incidents.

## Open Questions

- The line is new in wave 3 (January 2027); most pages it links were written from software-factory sources and research notes, and the talks ingested into `raw/security/` will add incident reports and vendor controls.
