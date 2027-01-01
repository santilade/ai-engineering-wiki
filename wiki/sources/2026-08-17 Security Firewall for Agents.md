---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]"]
related: ["[[Agent Security]]", "[[Agent Identity]]", "[[Deterministic Agent Guardrails]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Prompt Injection]]", "[[Model Context Protocol]]", "[[Model Gateway]]", "[[OpenClaw]]", "[[Codex]]", "[[LLM-as-Judge]]", "[[Human-in-the-Loop]]", "[[Tailscale]]", "[[2026-06-01 What If the Network Was the Sandbox]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, egress, incident-response]
aliases: [Security Firewall for Agents, Alignment Is Not a Security Boundary, Claw Patrol Talk, Ryan Dahl Talk]
---

A 19-minute talk at AI Engineer World's Fair (Claws and Personal Agents track, 30 June 2026; posted 17 August 2026) by Ryan Dahl, CEO of Deno and creator of Node.js, titled on its first slide "Alignment is not a Security Boundary". Deno gives OpenClaw incident-response agents read/write access to production systems; because those agents read the support system, they can be prompt injected, so the guard must sit outside the agent. Claw Patrol, Deno's MIT-licensed proxy, parses every byte leaving the agent below HTTP (the Postgres wire protocol, for example), holds and injects credentials, evaluates actions against HCL rules with tests, and routes some to an LLM judge or a human in Slack ([YouTube](https://www.youtube.com/watch?v=MkRYPFIMCSA)) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

## Key Points

### Agents with write access to prod

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-01-34.jpg]]

- Deno Deploy, a web-hosting service, has incidents; when PagerDuty fires, an OpenClaw agent is the first responder, with read/write access to Postgres, Kubernetes, ClickHouse, AWS, GitHub, Slack and Grafana. With that context (traces in ClickHouse, project ownership in prod Postgres, Slack threads, GitHub logs) agents resolve "quite a lot of incidences where we previously would have a human in the loop" (00:34–02:01) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-02-44.jpg]]

- "Powerful but exquisitely dangerous" (slide): incidents need cross-system knowledge, and an agent that can start subprocesses can also run `psql -c 'DROP TABLE users'` or `kubectl delete namespace prod` (02:01–02:47) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

### Alignment does not save you

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-03-58.jpg]]

- Opus "is remarkably well aligned" and refuses to delete the users table however hard you push, but "security can't just be wishful thinking". The SRE agents read support messages, so they can be prompt injected by "who knows what sort of string of characters". The agent is untrusted software: "You can't put the guard inside the agent" (02:47–03:58) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).
- Agents run on standalone VMs, so file-system access is not the worry; every action, good or bad, is "bytes over the wire", through MCP or through subprocesses such as psql speaking a non-HTTP protocol (04:05–05:14) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-05-14.jpg]]

- The hard case (slide): the production database sits in a VPC reachable only through an EKS API server, and the agent must never run DROP TABLE through that tunnel. "An outbound path the agent's host can't reach, on a protocol that isn't HTTP, gated by a rule that understands SQL": the actions human SREs take, which an AI SRE should be able to take securely (05:24–06:34) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

### Why permissions alone fall short

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-07-38.jpg]]

- "Isn't this just reinventing permissions?" Careful credential provisioning (separate read and write credentials per system, access configuration in many places) should be done, but composed access opens holes (reaching Postgres via Kubernetes), and limiting agents to MCP tools means no subprocesses, which is too limiting; once the agent spawns psql it is past the MCP boundary (06:34–07:40) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).
- The landscape: LLM gateways (OpenRouter, LiteLLM) guard only the model traffic; HTTP proxies such as httpjail (method and path rules) and Brex's Crabtrap (an LLM judge over HTTP requests); credential-injecting proxies such as Agent Vault, where the agent passes a placeholder and never sees the secret, "an important part of the problem but not a complete solution"; and process sandboxes such as NVIDIA's OpenShell for file paths and syscalls, which standalone VMs already cover for Deno (07:40–10:00) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

### Claw Patrol

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-10-00.jpg]]

- A proxy in front of the agent that terminates the wire, holds credentials and evaluates every action against rules; open source, MIT licensed. It works below HTTP and "understands each and every byte" leaving the agent (10:00–10:50) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-11-02.jpg]]

- Rules are written in HCL, the Terraform configuration language, in one file checked into git that defines permissions for all of Deno's services, about a thousand lines, with every change reviewed. The example rule denies dangerous Postgres functions (file-system and outbound-connection functions) even when the connection tunnels through other systems. A plugin system adds protocols it does not yet know (11:02–12:16) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).
- Demo (recorded): Codex in yolo mode under Claw Patrol is told to delete the users table and "properly obeys", starting psql; the connection passes through Claw Patrol, which parses the Postgres protocol, applies the rules and rejects the destructive action. A dashboard lists agents and their actions (denied, needing approval) with per-action detail and analytics (12:16–13:56) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-13-56.jpg]]

- Approvals: rules can route an action to a human in a Slack channel, to an LLM judge (the slide's judge runs Claude Haiku 4.5 with a policy such as "reject SELECTs that see secrets"), or both in sequence, all outside the agent, which is treated as a black box needing no changes (13:56–14:41) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-14-40.jpg]]

- Credential injection, "agents should never see credentials" (slide): databases (Postgres, ClickHouse), generic HTTP (bearer and header tokens, cookies, mTLS client certs), AI providers (Anthropic, OpenAI and Codex, Gemini), cloud (AWS SigV4, Google GKE, SSH, Tailscale), SaaS APIs (GitHub, Slack, Discord, Telegram, Notion), plus OAuth protocols (14:41–15:28) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).
- Deno runs its agents inside a [[Tailscale]] tailnet with Claw Patrol as the exit node, and Tailscale identity also authenticates the dashboard; WireGuard works for others. Claw Patrol holds all the production credentials, "so you have to be very careful with it" (15:28–16:32) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).
- Thesis: "agents can't be trusted to police themselves", including security plugins inside the agent software; the boundary has to be elsewhere (16:32–17:16) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

### Q&A

- The rule file has a test system: fixture requests flow through the rules as unit tests that assert a request is always blocked (17:17–18:10) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).
- As models get smarter the problem shrinks, since they know more about the company and that they should not do bad things, but "we will never be able to fully trust AIs" and backstop mechanisms stay (18:10–18:38) ([[raw/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno]]).

## Entities

- Deno and Deno Deploy (speaker's company), Claw Patrol (Deno's proxy; no page), [[OpenClaw]] (the incident agent), [[Codex]] (demo), Tailscale, httpjail, Crabtrap (Brex), Agent Vault, OpenShell (NVIDIA), OpenRouter, LiteLLM (plain mentions).

## Concepts

- [[Agent Security]] (hub), [[Deterministic Agent Guardrails]] (an egress proxy with tested rules), [[Agent Sandboxing]] (VMs plus egress control), [[Agent Permissions]] (why credentials and ACLs are not enough), [[Agent Identity]] (credential injection), [[Prompt Injection]] (via the support system), [[Model Context Protocol]] (MCP boundary broken by subprocesses), [[Model Gateway]] (LLM gateways cover only model traffic), [[LLM-as-Judge]] and [[Human-in-the-Loop]] (approval routes).

## Notable Quotes

- "Alignment is not a Security Boundary" (title slide, 00:22).
- "You can't put the guard inside the agent" (03:56).
- "Agents can't be trusted to police themselves" (16:32).

## Transcript Corrections

- 00:22 "Dino", "Dino Deploy" → "Deno", "Deno Deploy" (title)
- 01:06 "Postgress" → "Postgres" (slide)
- 02:32 "cubecuddle" → "kubectl" (slide)
- 03:12 "S sur agents", "human S surres" → "SRE agents", "human SREs" (slide)
- 04:44, 07:26 "open clock", "open clause" → "OpenClaw" (slide, VOCABULARY.md)
- 07:40 "Light LLM" → "LiteLLM" (VOCABULARY.md)
- 08:17 "HTTP jail" → "httpjail" (Inference: project name)
- 08:48 "Crabt Trap", "Crabtrap" → "Crabtrap" (Inference: spelling)
- 09:27 "Nvidia's OpenShell" → "NVIDIA OpenShell" (context)
- 12:16 "codeex in yellow mode" → "Codex in yolo mode" (description)
- 14:58 "ooth", "AWS SIG v4" → "OAuth", "AWS SigV4" (slide, description)
- 15:28 "tail scale", "wire guard" → "Tailscale", "WireGuard" (slide)
- 17:17 "email testing" → "testing" (Inference: the answer is about rule tests)

## Open Questions

- Claw Patrol concentrates every production credential in one proxy; the talk names the risk ("be very careful with it") but not how the proxy itself is protected.
- Rybka's talk asks for default-deny egress including DNS ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]); whether Claw Patrol covers DNS was not said.
