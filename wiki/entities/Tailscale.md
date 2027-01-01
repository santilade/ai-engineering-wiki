---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]", "[[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]"]
related: ["[[2026-06-01 What If the Network Was the Sandbox]]", "[[2026-08-17 Security Firewall for Agents]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[EXO Labs]]", "[[Model Gateway]]", "[[Agent Identity]]", "[[Agent Sandboxing]]", "[[Deterministic Agent Guardrails]]", "[[Agent Observability]]", "[[Agent Security]]", "[[2026-04-27 Gateways Are All You Need]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, identity, self-hosting]
aliases: [Aperture, Tailscale Aperture, tailnet, tsnet]
---

Tailscale is a network company whose product builds private networks ("tailnets") on the WireGuard protocol and attaches a verified identity to every connection. In the wiki's sources it appears as the network that agents run inside (Deno), as remote access to a home cluster (EXO Labs), and, in its own talk, as the basis for Aperture, an LLM gateway that keeps provider keys out of agent sandboxes ([[2026-06-01 What If the Network Was the Sandbox]]).

## Details

- Identity on the network: WireGuard gives keys to every node; Tailscale adds identity, so each direct connection carries the logged-in user, SCIM-synced groups, or tags for non-human workloads such as a PR review bot in GitHub Actions. Access is governed by that identity, and the receiving service also reads it (Remy Guercio, AI Engineer Europe 2026) ([[2026-06-01 What If the Network Was the Sandbox]]).
- Policy: a tailnet policy (ACL) file says who can reach what; application capabilities in it send arbitrary metadata along with the identity, guaranteed by the control plane; visual editor, JSON and an API for GitOps ([[2026-06-01 What If the Network Was the Sandbox]]).
- Aperture (on the free plan as of the talk): an LLM gateway that runs as a tailnet node, stores one key per provider, applies grants (model access, quotas, MCP access through an MCP proxy, hooks, roles), budgets across providers and per-tool-call webhooks, and logs every request with tool calls extracted. Agents get a placeholder key and the gateway's base URL; workloads such as GitHub Actions runners join through federated OIDC and get a tag ([[2026-06-01 What If the Network Was the Sandbox]]). See [[Model Gateway]].
- tsnet: an open-source Go library that puts a program on the tailnet with the same identity information, for internal MCP servers or APIs that need to know who is calling without OAuth. Aperture is built only on these public primitives ([[2026-06-01 What If the Network Was the Sandbox]]).

## Relationships

- Deno runs its agents inside a Tailscale tailnet with its Claw Patrol proxy as exit node; Tailscale identity also authenticates Claw Patrol's dashboard, and Claw Patrol can inject Tailscale credentials ([[2026-08-17 Security Firewall for Agents]]). See [[Deterministic Agent Guardrails]].
- [[EXO Labs]] uses Tailscale for remote access to its device mesh instead of bundling its own ([[2026-05-26 Run Frontier AI at Home]]).

## Open Questions

- Aperture sees traffic to model providers; whether that covers what an agent actually executes is disputed (see [[2026-06-01 What If the Network Was the Sandbox#Open Questions]]).
