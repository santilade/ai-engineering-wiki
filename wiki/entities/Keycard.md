---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]", "[[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]"]
related: ["[[2026-10-17 An AI Agent Got Its User Banned From Resy]]", "[[Intent-Based Authorization]]", "[[Agent Identity]]", "[[Agent Security]]", "[[Software Factory]]", "[[2026-10-28 Who Is Making This Request Agent Auth 101]]"]
supersedes: []
superseded_by: []
tags: [security, company, identity]
aliases: [Keycard AI, keycard.ai, Agent Baseline]
---

Keycard (keycard.ai) is a vendor of identity and runtime authorization for AI agents, working with financial and other regulated enterprises; it sells a control plane with client and server SDKs and a credential-injecting gateway ([[2026-10-28 Who Is Making This Request Agent Auth 101]]). Its CEO and co-founder is Ian Livingstone, and Allie Howe is on its technical staff; in the wiki it argues for [[Intent-Based Authorization]] ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).

## Details

- Hosted the "Intent Based Auth: The future of agent auth" keynote panel at AI Engineer New York (October 2026), moderated by Howe, with Livingstone, Michael Davis (JPMorgan Chase) and Dick Hardt (AAuth) ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- Stated approach (Livingstone): broad deterministic policy for what must never happen or always needs a human, plus a task layer that intersects the business's intent with the interaction's intent; bring the user into the loop only when "absolutely required" ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- Its customers' problem, as Livingstone describes it: a "hodgepodge" of identity islands across systems that an agent must navigate, in firms that put security and continuity before innovation ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- Published a secure software factory reference architecture in October 2026, spoken as hosted on "agentbaseline.org", with three factory levels (human-driven, workflow-driven, agent-driven) and runtime authorization as a core component ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]). See [[Software Factory]].

- Product framing (Kamil Potrec, product team, AI Engineer New York expo session, October 2026): one control plane for identity for every user and agent, short-lived credentials, federation, brokering, policy and audit, delivered as a client SDK "in your agent" (authorization-server discovery from the 401, PKCE sign-in, workload identity with no secrets, agent-bound scoped tokens, step-up), a server SDK "in your service" (resource metadata, binding verification, per-tool scopes, local authorization from synced policy) and a gateway "in front of what you can't change" (credential exchange and injection, no secrets in model context). Customers pick components; the company calls itself "fairly unopinionated" about the application ([[2026-10-28 Who Is Making This Request Agent Auth 101]]).
- The same talk names agentbaseline.org as Keycard's "software factory reference implementation" of these capabilities, confirming the spelling heard on the panel ([[2026-10-28 Who Is Making This Request Agent Auth 101]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-17-24.jpg]]

## Relationships

- Works on the problems of [[Agent Identity]] and [[Agent Permissions]]; its CEO places enforcement at an egress proxy outside the agent sandbox ([[Brain and Hands Separation]]).

## Open Questions

- Keycard's two 2026 talks pull in different directions on OAuth: the panel it hosted argues OAuth scopes are too coarse for agents ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]), while Potrec's talk builds on OAuth token exchange plus per-request attenuation at a gateway ([[2026-10-28 Who Is Making This Request Agent Auth 101]]). Inference: OAuth for identity and delegation, runtime decisions for scope; neither talk says so.
- Product details: the panel described none; Potrec's talk lists the components (SDKs, gateway, control plane) but not the policy format, integrations or how the vault and control plane are themselves protected ([[2026-10-28 Who Is Making This Request Agent Auth 101]]). The claims above are the company's own positions.
