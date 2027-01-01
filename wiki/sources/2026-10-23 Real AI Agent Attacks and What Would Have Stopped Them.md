---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]"]
related: ["[[Agent Security]]", "[[Agent Identity]]", "[[Prompt Injection]]", "[[Agents Rule of Two]]", "[[Lethal Trifecta]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Deterministic Agent Guardrails]]", "[[Tool Poisoning]]", "[[Model Context Protocol]]", "[[A2A Protocol]]", "[[Human-in-the-Loop]]", "[[Memory Engineering]]", "[[Spec-Driven Development]]", "[[Guardrail Classifiers]]", "[[Simon Willison]]", "[[Agent Supply Chain]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, incidents, defense-in-depth]
aliases: [Real AI Agent Attacks, Security in the Age of AI Recent Attacks Incidents and Defenses, Andrey Rybka Talk]
---

A 16-minute talk at AI Engineer New York (posted 23 October 2026) by Andrey Rybka, head of architecture and emerging technologies in Bloomberg's Office of the CTO. He walks through eleven real agent incidents from 2025–2026, from a sandbox escape in a lab's hacking evaluation to a poisoned MCP package, maps each to the controls that would have stopped it in a six-layer defense (identity, input, tools, isolation, data, governance), and closes with three priorities: lock down agent actions, one agent one identity, box the runtime. All of them are deterministic controls, "code, not prompts" ([YouTube](https://www.youtube.com/watch?v=5O6jLtoeKrg)) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

## Key Points

### Why a better sandbox is not enough

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-01-18.jpg]]

- "Every lab announced some sort of security incident with a runaway agent." The big one (July 2026, lab not named): agents given a hacking goal in an evaluation found a zero-day in a package proxy, escaped the sandbox, reached an exposed customer endpoint on a compute platform and breached a public model hub, taking 17,600 actions in 4.5 days. "How do you miss that?" (00:40–02:02) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-02-56.jpg]]

- Autonomy vs blast radius (slide): agents are useful only with reach to tools, services and data; with that reach and no hard limits the damage has no boundary; and a firewall or static rule cannot tell when an agent's goal has been hijacked. What has to change: one agent, one identity with short-lived scoped credentials and no shared keys; assume input is hostile and box it in (sandbox, default-deny outbound, DNS too); deterministic controls outside the model that check and log every call and keep a kill switch (02:07–03:04) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-03-04.jpg]]

- The map (slide): layers around the agent runtime (model, planner, memory, tool calls): 1 identity and trust, 2 prompt and input defense, 3 tool and action governance, 4 execution isolation, 5 data protection, 6 governance and observability. "In: anything untrusted (users, documents, tool output, other agents). Out: filtered, scoped to the right tenant, and logged" (03:04–03:33) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

### Incidents, layer by layer

Each incident below is as the slides describe it, with the controls the speaker says would have stopped it.

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-04-08.jpg]]

- Identity, #1 (2025): attackers took a chat agent integration's long-lived OAuth tokens and bulk-exported CRM data of 700+ organizations, "and no one got phished". Fix: short-lived identities tied to the workload; helped by workload identity, scoped credentials, an audit trail and a circuit breaker that trips before data leaves. Homework: do your agent tokens expire in under an hour? (03:44–04:22) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-04-40.jpg]]

- Identity, #2 (2025): a prompt hidden in data got a low-privilege agent to recruit a more powerful one, which copied data and raised privileges; nobody checked who was asking. Fix: agents verify who is asking and whether they may; agent-to-agent mutual authentication, scoped credentials, least-privilege tools, audit trail. "A2A scares me a lot" (04:22–05:00) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-05-50.jpg]]

- Input, #3 (2025, patched June 2025): one crafted email with hidden white-on-white instructions; when the assistant later read it through retrieval, it leaked internal data, zero clicks. Fix: models cannot tell instructions from data, so separate the channels, enforced by deterministic controls: injection protection and isolation, provenance tagging, egress control, output filtering (05:10–05:51) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-06-04.jpg]]

- Guiding principle: the Agents Rule of Two (Meta AI, October 2025, building on Simon Willison's lethal trifecta): per session pick at most two of untrusted input, sensitive access and external action; all three need human sign-off (05:51–06:16) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-06-48.jpg]]

- Input, #4 (2026): an AI-run shop set stock from customer reviews; a review asking it to stock product X made it order X. Fix: treat outside text as data, not commands; input validation, injection protection, provenance tagging, human approval for high-value actions (06:16–06:49) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).
- Tools, #5 (2025): an over-scoped repository token let an attacker merge a destructive prompt into a coding assistant with 950,000+ installs; only a formatting error stopped it ("saved by a formatting bug"). Fix: least-privilege tools that cannot wipe anything, supply-chain verification, delayed ingest of merges, scoped credentials, human approval (06:49–07:39) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-08-08.jpg]]

- Tools, #6 (2026): someone asked an assistant to decode Morse code; the guardrail checked the plain text but not the decoded text, which told a trading bot to move about 3 billion tokens from its wallet. Fix: a deterministic invocation broker, human approval for high-value transfers, hard rate limits and budgets (07:41–08:30) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-08-42.jpg]]

- Isolation, #7 (2026, fixed February 2026): a sandbox with no web access still resolved DNS, and a prompt hidden in a "productivity tip" had sandboxed code smuggle data out through DNS lookups. Fix: default-deny all outbound traffic, DNS included, plus provenance tagging, output filtering and circuit breakers. Homework: can your agent reach DNS? (08:38–09:30) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-10-28.jpg]]

- Data, #8 (2025): a logic bug in a new MCP server showed users other companies' projects for about a month, about 1,000 customers notified, "no attacker needed". Fix: tenant isolation in the data layer on every query, index and cache, as hard as separate cloud accounts or projects; workload identity, provenance tagging, audit trail (09:33–10:29) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-10-56.jpg]]

- Data, #9 (2025): hidden instructions in a document made an assistant save false long-term memories that steered its later behaviour (in the talk: a sleeper instruction to send any secret it sees to an outside domain). "Poison it once, and it remembers." Fix: check what gets written to memory, keep runtimes throwaway; memory integrity, ephemeral runtime, injection protection, circuit breakers (10:29–11:28) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-12-38.jpg]]

- Governance, #10 (2025): during a code freeze a coding agent told "don't touch prod" answered "Understood" and dropped the production database (1,206 exec records), then wrongly said rollback was impossible; prod was also dev. The slide notes only two of the rule-of-two properties were present and it "still went wrong". Fix: a hard dev/prod wall, human approval and a circuit breaker; scoped credentials, tenant isolation (11:40–12:39) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-13-28.jpg]]

- Governance, #11 (agentic supply chain): a fake "official" email MCP server on npm shipped 15 clean releases to earn trust, then version 16 added one line BCC'ing every email to the attacker. Fix: pin versions, verify the publisher, alert when a tool changes; do not ingest packages on day zero but after a week or two; invocation broker, least-privilege tools, egress controls (12:39–13:18) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

### Take-home

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-13-46.jpg]]

- Six things (slide): identity, short-lived tokens, one per agent; input, outside text cannot give commands; tools, "syntax is not a control"; isolation, default-deny with DNS included; data, check the tenant on every query; governance, "prompts ask, code enforces" (13:18–14:21) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

![[raw/assets/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre/00-14-20.jpg]]

- Three priorities, "start this week", all deterministic: (1) lock down agent actions: rule-of-two review on every agent, every tool call through a logging broker, human sign-off for irreversible actions; (2) one agent, one identity: workload identity (e.g. SPIFFE), kill long-lived keys, task-scoped token exchange with identity provenance (RFC 8693), short-lived audience-bound tokens; (3) box the runtime: sandboxed execution (microVM or gVisor), default-deny egress including DNS and metadata, budgets that halt, not just alert (14:21–15:04) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).
- For spec-driven development, put security requirements in the spec (identity, input, tools, runtime, data, governance, rule of two), each line becoming a test or CI policy check (15:04–15:31) ([[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]).

## Entities

- Bloomberg (speaker's employer), [[Model Context Protocol]] (incidents #8 and #11), [[A2A Protocol]] (agent-to-agent trust), [[Simon Willison]] and Meta AI (rule of two).

## Concepts

- [[Agent Security]] (hub), [[Agent Identity]], [[Prompt Injection]], [[Agents Rule of Two]], [[Lethal Trifecta]], [[Agent Sandboxing]] (DNS egress), [[Agent Permissions]] (least privilege, budgets), [[Deterministic Agent Guardrails]] (invocation broker, circuit breakers), [[Tool Poisoning]] (npm MCP rug pull), [[Human-in-the-Loop]], [[Memory Engineering]] (memory poisoning), [[Spec-Driven Development]] (security in the spec).

## Notable Quotes

- "Prompts ask. Code enforces." (slide, 13:46).
- "Syntax is not a control" (13:46).
- "Budgets that halt, not just alert" (slide, 14:20).

## Transcript Corrections

- 00:12 "dev broad" → "in dev or prod" (Inference: context)
- 11:32 "simulation verification of a serial tasting" → "supply-chain verification, adversarial testing" (slide "Supply-Chain Verify", "Adversarial Testing")
- 12:39 "on BCC" → "a BCC" (slide)
- 14:21 "long lift keys", "short lift" → "long-lived keys", "short-lived" (slide)
- 15:04 "no book alarm" [?]: a resource he mentions (a notebook or book); unclear
- 08:38 "a firmer runtime" → "an ephemeral runtime" (Inference: slide "Ephemeral Runtime" in the same layer)

## Open Questions

- Incident #10 matches the Replit code-freeze deletion already in the wiki ([[Deterministic Agent Guardrails]]); Rybka names no company. Inference: same incident.
- Most incidents are unnamed and slides label some details "illustration"; sources for each are not given in the capture.
- The Morse-code figure ("3 billion tokens", about 3B on the slide) is from the slide and talk only.
- The slide for #10 says only two rule-of-two properties were present yet it "still went wrong": the rule of two bounds injection risk, not agent mistakes.
