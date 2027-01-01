---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]"]
related: ["[[Keycard]]", "[[Agent Identity]]", "[[Intent-Based Authorization]]", "[[Agent Security]]", "[[Brain and Hands Separation]]", "[[Agent Permissions]]", "[[Model Context Protocol]]", "[[Model Gateway]]", "[[Agent Observability]]", "[[2026-10-17 An AI Agent Got Its User Banned From Resy]]", "[[2026-06-01 What If the Network Was the Sandbox]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, identity]
aliases: [Agent Auth 101, Who Is Making This Request]
---

An 18-minute expo session at AI Engineer New York (13 October 2026; posted 28 October 2026) by Kamil Potrec of [[Keycard]]'s product team. He traces how agents get credentials today (a user's personal access token, static keys, over-privileged MCP service accounts), shows why nobody can then tell whether Alice or her agent sent an invoice, lists what proper agent auth has to deliver (per-agent identity, delegation, scoped short-lived credentials, federation, brokering, policy, audit), and compares client and server SDKs with a gateway that keeps credentials out of the agent's reach, including the gateway's costs. It is a vendor talk that ends in Keycard's product; the slides are diagrams and checklists, with no figures ([YouTube](https://www.youtube.com/watch?v=58ulJViGFgU)) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

## Key Points

### How agents get credentials today

- The running example: Alice (CLI client) asks her team's LangChain agent for her latest invoice; the agent calls a remote MCP server, which calls an Invoices API. Alice holds a personal access token (PAT) in a `.env` file; the agent holds an LLM API key plus Alice's PAT, a static key or OAuth for the MCP server; the MCP server uses its own service account, because it fronts back ends for many users and one user's token would limit it to that user's scope (00:43–02:48) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Whatever token reaches the MCP server, the server sees only the user: it cannot tell an agent from Alice's CLI or any other tool (01:59) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- What is new is the reasoning loop: the invoice comes back marked pending and "should be sent", and the agent, "either maliciously or is just too helpful", calls `send_invoice`. "Who is making this request? Was this Alice or was this the agent? We don't know" (02:48–03:46) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-03-20.jpg]]

### What's wrong with this picture

- Three problems on the slide: a long-lived secret that "sits on a laptop, rarely rotated, works from anywhere it leaks to" and has no easy revocation; a shared secret or passthrough ("A shared secret drops Alice. Forwarding her PAT hands every hop her full access"), with agents aggregating more keys as they do more; and an over-privileged service account ("The API sees svc-mcp-server. Every user gets its access; Alice's scope is gone") (03:46–04:28) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Why this was tolerated before: the industry accepted the risk because software was released by developers who were trusted to make it secure; agents are a new actor that behaves on your behalf, like a colleague using an unlocked laptop, except that "agents are basically doing this all the time" (04:28–05:14) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-04-28.jpg]]

### OAuth for agents: every hop knows the user and the agent

- The technology exists: servers advertise how to get access, clients request authorization from an external system, and dynamic credentials are scoped to one interaction and one tool and end when the task does. "OAuth as a technology allows us to do this" (05:15–06:00) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Make agents authenticate before they get any credential: workload identity federation, private-key authentication, certificates or URL-based identity; "the mechanism doesn't really matter as long as you use it". Then repeat the pattern per call: instead of persistent permissions on a service account, each hop determines what authorization the next server needs and obtains a token for it (06:00–06:52) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- The "right way" slide: Alice signs in once via OAuth and gets a 15-minute token ("no secret sits on disk"); the agent has its own workload identity and does "token exchange, not passthrough", getting a token with audience `mcp` for Alice plus the agent; the MCP server exchanges again for a token with audience `invoices` scoped to Alice only, "No service account". A runtime authorization service "issues + exchanges every token + audit" (06:52) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Take the reasoning loop out and an agent "is just software", so the same pattern serves legacy applications too (06:52–07:10) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-06-52.jpg]]

### Why it gets hard at scale

- "Every harness meets every resource": every user (plus autonomous runs) consents per agent, per resource; 100+ agents (LangChain, Pydantic AI, bought ones such as Claude Code that you cannot modify) built by every team with auth left to each; MCP and A2A hops where each hop is a client to the next and a resource to the last; 100+ resources with mixed auth (OAuth, PAT, API keys) behind 100+ authorization servers, "most without dynamic registration", so each needs a manual client. "It is never just Alice" (07:10–08:21) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-08-08.jpg]]

### What proper agent auth has to deliver

- Agent identity: "a distinct identity per agent, often per run or session, separate from whoever launched it" (08:22) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Delegation: "a verifiable record that user X authorized agent Y to do Z", covering which users may use which agents and which agents may act for which users (08:22–08:47) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Scoped, short-lived credentials: limited to the tools, resources and time window the task needs; "No master key in a config file" (08:47) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Federation: trust identities across many authorization servers "without a new client at every integration point"; the hundred existing systems cannot all be rewritten, "LLMs are fast, but not that fast" (08:59) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Brokering: legacy software will never support OAuth, so an adaptive layer exchanges legacy credentials just in time (09:00–09:29) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Policy and audit: someone writes which actions need human approval and which agents run automatically, and because "things will go wrong", an audit log records who authorized each request (09:29–09:52) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-08-58.jpg]]

### One hop, many steps

- One agent-to-MCP-server call needs, on the client side: discover the authorization server from the 401, register as a client, sign the user in with PKCE, prove identity via workload identity, request audience and scopes, bind the token to the agent, attach it to the call, keep secrets out of the model's context, cache and refresh it, handle step-up consent. On the server side: publish protected-resource metadata, validate signature and keys, check issuer, expiry and audience, verify token binding, identify the user and the agent, enforce scopes per tool, sync policy and authorize locally, exchange for a downstream token, call downstream with the scoped token, emit an audit record (09:52–10:54) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- "Raise of hands who thinks LLMs can do this every single time perfectly?": nobody; hence shared libraries, middleware and SDKs, written once and verified by many (10:54–11:16) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-11-08.jpg]]

### Why SDKs are not enough

- Five challenges on the slide: every team has to adopt it ("400 repos, 400 rollouts"); every language needs a port (Python, TypeScript, Go, Java, and LLMs write the older languages worse); you cannot embed it everywhere, since Claude Code, Codex and SaaS MCP servers ship their own code; patches become migrations ("1 CVE → 400 PRs"); and credentials stay in the agent: the SDK runs in the agent's process, so its tokens "sit where the model and its tools can reach", exposed to prompt injection and token exfiltration (11:16–12:36) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- The first four problems predate agents; the fifth is new: agents are over-optimistic, can be manipulated and "proved to be very persistent in trying to bypass our controls", so a credential inside their execution environment is a problem however well it is cached (12:04–12:36) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-12-36.jpg]]

### Gateways: move the keys outside the agent's reach

- Credentials move out of the execution environment into a runtime authorization service ("policy · vault") holding PATs, API keys and OAuth tokens. The agent asks a gateway for a target (GitHub, say); the gateway authenticates the caller, checks policy with the authorization service, fetches the credential and injects it into the request (12:37–13:32) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).
- Five properties on the slide: keys out of reach ("Injected on the way out. Nothing to leak or reuse"); instant revocation, because even short-lived tokens expire only eventually and distributed revocation is unsolved, while a gateway checks every request ("The next request after the task is denied"); attenuation on every request, narrowing coarse legacy scopes to the task ("you can read my email, but you cannot send my email"); one audit trail with user and agent; no changes downstream (13:32–14:55) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-14-52.jpg]]

### Gateway tradeoffs

- Another hop on every call (added latency, a new single point of failure); traffic has to go through it, and local tools, stdio MCP servers and agent-to-agent calls route around it unless network controls force them; identity still has to arrive, since the gateway needs to know which agent for which user (subject and actor tokens); a new crown jewel that holds or fetches every credential ("Compromise it and you lose them all"); and TLS proxying, since injecting credentials means terminating TLS, so every client must trust its CA (cert pinning breaks). Plus operations: someone configures routes, policies and connectors for every agent-to-agent path, and someone runs it (14:55–16:24) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-15-58.jpg]]

### How Keycard approaches it (vendor pitch)

- One control plane for identity for every user and agent, short-lived credentials, federation, brokering, policy and audit, with a client SDK "in your agent" (AS discovery from the 401, registration and PKCE sign-in, workload identity with no secrets, agent-bound scoped tokens, cache, refresh, step-up), a server SDK "in your service" (resource metadata, binding verification, user and agent identification, per-tool scopes, local authorization from synced policy) and a gateway "in front of what you can't change" (one credential for the agent, exchange for what the target accepts, identity carried across the hop, policy in front, no secrets in model context). Pick the components you need; Keycard calls itself "fairly unopinionated" about the application (16:24–17:24) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-17-24.jpg]]

### Takeaways

- Agent auth "isn't optional anymore"; use open standards and interoperate, "we're not going to win this game by playing alone"; do not YOLO it, because LLMs will not implement it for you, and check that any code written for it is secure. Keycard points to agentbaseline.org, a software factory reference implementation of these capabilities (17:26–18:30) ([[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]).

## Entities

- [[Keycard]]: the speaker's company; the talk is its product framing.
- [[Model Context Protocol]]: the MCP server is the middle hop in every diagram.
- Mentioned in passing: LangChain and Pydantic AI (agent frameworks), Claude Code and Codex (agents you cannot modify), GitHub (gateway target).

## Concepts

- [[Agent Identity]]: per-agent identity, delegation, token exchange instead of passthrough.
- [[Intent-Based Authorization]]: the runtime authorization service, policy and audit on each call.
- [[Brain and Hands Separation]]: the gateway that injects credentials outside the execution environment, and its tradeoffs.
- [[Agent Permissions]]: attenuation of coarse scopes per request.
- [[Agent Security]], [[Model Gateway]], [[Agent Observability]].

## Notable Quotes

- "Who is making this request? Was this Alice or was this the agent? We don't know." (03:20)
- "The mechanism doesn't really matter as long as you use it and make agents authenticate to the systems." (06:00)
- "Raise of hands who thinks LLMs can do this every single time perfectly?" (10:22)
- "[Agent auth] isn't optional anymore." (17:26)

## Transcript Corrections

- 00:01 "Key Card" → "Keycard" (slide, description, VOCABULARY.md)
- 01:59 "more and more use of all of kind of dynamic credentialing" → "OAuth, kind of dynamic credentialing" (Inference: context; the slide lists OAuth among the agent's credentials)
- 02:43 "one user's bot token" → "one user's PAT" (Inference: context; the same passage says PAT tokens)
- 07:40, 11:38 "cloud code", "cloud codes, your codex" → "Claude Code", "Codex" (slide "claude code · codex", VOCABULARY.md)
- 09:00 "LM are fast" → "LLMs are fast" (VOCABULARY.md, context)
- 09:10 "supporting all of anytime soon" → "supporting OAuth anytime soon" (Inference: context)
- 10:22 "check if the issue is trusted" → "check if the issuer is trusted" (slide "Check issuer, expiry, audience")
- 13:32 "unless it's going to be very deterministic and go try to hack our gateway" → "very determined" (Inference: context)
- 17:26 "agent off isn't option optional" → "agent auth isn't optional" (title, context)
- 17:52 "really don't yellow it" → "don't YOLO it" (Inference: context; VOCABULARY.md "yellow mode")
- 18:06 "agent baseline.org" → "agentbaseline.org" (description, slide)

## Open Questions

- The talk names token exchange, workload identity, PKCE, protected-resource metadata and subject and actor tokens but not the specifications; Inference: these match OAuth 2.0 Token Exchange (RFC 8693, which [[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]] cites) and the MCP authorization spec, but the talk does not say so.
- Separate agent identity or the user's? Potrec wants an identity "separate from whoever launched it", while Two Sigma runs every agent as its user with an agent header ([[2026-09-03 Tethered Our Agents Are Us]]). See [[Agent Identity#Open Questions]].
- Gateway versus agent-held credentials: Potrec calls the gateway "a new crown jewel" and notes that local tools and stdio MCP servers bypass it; how Keycard protects its own vault and control plane is not described.
- Keycard's panel (Dick Hardt) argued that OAuth scopes are too coarse for agents ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]), while this Keycard talk builds on OAuth plus attenuation at a gateway. Inference: the two fit (OAuth for identity and delegation, runtime decisions for scope), but neither talk reconciles them.
