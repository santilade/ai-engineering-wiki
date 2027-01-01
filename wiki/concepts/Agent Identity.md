---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]", "[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]", "[[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]", "[[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]"]
related: ["[[2026-08-22 Give the Agent a Budget Not a Token]]", "[[Agent Security]]", "[[Agent Permissions]]", "[[Deterministic Agent Guardrails]]", "[[Agent Observability]]", "[[Model Gateway]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]", "[[2026-08-17 Security Firewall for Agents]]", "[[2026-09-03 Tethered Our Agents Are Us]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, identity]
aliases: [Agent Identities, Identity Stamping, Agent Credentials, Agent Provenance, Non-Human Identity, Workload Identity, SPIFFE, Token Exchange, Agent-to-Agent Authentication, Credential Injection, Agents Run as the User, Agent Attribution Header]
---

Agent identity is the answer to "who is acting?" when an agent calls a system: which agent, on whose behalf, in which session. It is the key that rate limits, quotas, approvals, audit trails and alerts hang on, so it has to be set by infrastructure the agent cannot edit, not claimed by the agent in its request ([[2026-08-22 Give the Agent a Budget Not a Token]]).

## Explanation

- Borrowed tokens hide the actor: an agent running on its engineer's token "hadn't done anything that I couldn't have done", so its 200-workload delete looked like his; the failure was unbounded power, not the model (Sachin Malhotra, [[Anthropic]], July 2026) ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- Stamp at a proxy: each agent session has its own proxy that holds the real credentials and stamps every outbound call with the identity it knows plus a session ID. If the agent set its own identity header, hitting a limit would invite renaming itself for a fresh budget, leaving "just a suggestion" ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- The stamp travels: the cluster writes it onto a job as a label, child jobs inherit it, and ownership, quotas, rate limits, approvals and tripwires all read that one label; "the agent never holds the pen on its own provenance" ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- One agent, one identity (Andrey Rybka, Bloomberg, October 2026): workload identity (e.g. SPIFFE) instead of shared or long-lived keys, task-scoped token exchange with identity provenance (RFC 8693), short-lived audience-bound tokens; long-lived OAuth tokens taken from a chat-agent integration let attackers export CRM data of 700+ organizations "and no one got phished" ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).
- Agent-to-agent trust (Rybka): a prompt hidden in data got a low-privilege agent to recruit a more powerful one, which copied data and raised privileges; agents need mutual authentication and must check who is asking and whether they may ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).
- Credential injection (Deno's Claw Patrol, 2026): "agents should never see credentials"; the proxy holds them and injects them on the way out for databases, bearer tokens, cookies, mTLS, AI providers, AWS SigV4, GKE, SSH and SaaS APIs, like Agent Vault's placeholder scheme, so the agent only ever holds placeholders ([[2026-08-17 Security Firewall for Agents]]).
- Run as the user, tag the action (Shu Fang, Two Sigma, June 2026): a separate "shu-agent" identity collapsed (permission drift, two paid seats, systems without second-identity support or that block new identities), so every employee's cloud agent runs as that employee, via an identity sidecar in the user's Kubernetes namespace. To tell human from agent, every agent appends to an `X-TS-LLM-Agent` header carried like a trace ID, which also gives replayable provenance for the whole chain; the header can be written by anyone, but the identity underneath comes from the identity system ([[2026-09-03 Tethered Our Agents Are Us]]).

## Examples

- Anthropic's CI agents: the test-quarantine audit row and feature-flag actions carry the agent's stamped identity, not the engineer's who asked for the work ([[2026-08-22 Give the Agent a Budget Not a Token]]).

## Related Ideas

- [[Agent Permissions]]: budgets are keyed on identity; [[Agent Observability]]: traces and tripwires need an actor; [[Model Gateway]]: a central place to attach identity to model calls.

## Open Questions

- Separate identity or the user's? Rybka asks for one identity per agent ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]) and Malhotra stamps an agent identity at a proxy because self-set headers are "just a suggestion" ([[2026-08-22 Give the Agent a Budget Not a Token]]); Two Sigma runs agents as the user with a caller-propagated agent header and relies on infrastructure identity for the actor ([[2026-09-03 Tethered Our Agents Are Us]]). The sources differ on whether attribution needs a distinct identity or a label.