---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]"]
related: ["[[Agent Security]]", "[[Agent Identity]]", "[[Agent Observability]]", "[[Agent Permissions]]", "[[Prompt Injection]]", "[[Lethal Trifecta]]", "[[Claude Code]]", "[[Gemini]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Agents as Distributed Systems]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, identity, enterprise, self-hosting]
aliases: [Tethered Our Agents Are Us, Two Sigma Agents Talk, Shu Fang Talk]
---

A 21-minute talk at AI Engineer World's Fair (Claws and Personal Agents track, 30 June 2026; posted 3 September 2026) by Shu Fang of Two Sigma, a 25-year-old quant fund in a heavily regulated industry, where every employee has a remote cloud agent that runs as their own identity. A separate agent identity per person collapsed (permission drift, double licenses, systems that refuse second identities), so agents run as the user in existing per-user Kubernetes namespaces. The two dangers that leaves are solved with an agent header propagated like a trace ID (attribution and provenance) and Google's Web Grounding for Enterprise inside the network boundary, with native web tools denied. Framed with the horror film *Us*, whose doubles are "the tethered" ([YouTube](https://www.youtube.com/watch?v=wCIYViPd4SU)) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

## Key Points

### Agents that run as you

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-01-42.jpg]]

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-02-54.jpg]]

- From June 2025 (Claude Code GA) agents ran locally: powerful but CLI-bound and tied to one machine. Two Sigma wanted agents usable from mobile, Slack and browsers but running remotely, partly because many people, technical or not, are not comfortable in a CLI (02:10–02:48) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-03-40.jpg]]

- "Separate agent identity collapses" (slide): the conventional "shu" plus "shu-agent" machine identity means permissions drift out of sync, two software seats at double cost, no second-identity support in some systems (Google Workspace, email), systems that block new identities by default, and agents stuck at public-only access. Running the agent as the user removes all of these constraints (02:48–04:00) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-04-42.jpg]]

- "We already had the infra. You probably do too": a Kubernetes namespace per user in every region, built earlier for automated jobs, code containers and research notebooks, where everything runs as the user (04:00–04:42) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-05-06.jpg]]

- A trigger asks the controller for compute; an identity sidecar in the pod pulls the user's identity from a platform identity service and mounts it, so the workload's code "just runs as you" (04:42–05:07) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

### Two dangers

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-05-52.jpg]]

- Danger 1, internal: "which one of us did that?" The user and the agent are the same identity, yet some actions must be audited, possibly blocked, and traced to human or agent (slide: "actor=shu DELETE orders ... 2.4M rows, gone") (05:17–05:53) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-07-00.jpg]]

- Danger 2, external, "web access is critical, but terrifying": models are point-in-time functions that need web search and fetch, but that is a two-way door: out, exfiltration of IP and sensitive data; in, prompt injection, malware and vulnerabilities; and licensed content used without rights. "Our biggest fear" (05:58–07:01) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).
- Read as a hedge fund would: capture as much value as possible while cutting risk, optimizing return over risk like a Sharpe ratio (07:07–07:54) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

### Fix 1: tag every action, end to end

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-08-56.jpg]]

- A header (slide: `X-TS-LLM-Agent: claude-code/version research/version batch-svc/version`) that every agent appends to, propagated like a trace ID through disparate systems. Two Sigma controls the call path (hooks, skills, MCP, HTTP clients), so the harness can force the header to be set and carried: "you have a lot more deterministic control over agents and the harnesses and the frameworks than you may think" (07:54–08:56) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).
- Beyond attribution it gives provenance: the whole multi-step chain behind a result can be replayed, which a separate "shu-agent" identity would not give, while "the actor is still me" (08:56–09:56) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).
- Q&A: anyone could write the header, but it only labels agent involvement; the originating identity comes from the identity ecosystem and cannot be mimicked, and RPC entry points populate the header as spans do with trace IDs (16:31–17:52) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

### Fix 2: web access inside the boundary

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-09-56.jpg]]

- Claude Code's native search uses the Brave index; Two Sigma uses Google's Web Grounding for Enterprise, offered for regulated industries: search and fetch over a cached Google index served inside the VPC Service Controls perimeter, so no traffic leaves Two Sigma's premises and the open internet is never reached. Cost: freshness, about 24 hours (about 6 hours for frequently updated sites), enough for most agent uses, and it removes the external egress vector (09:56–11:21) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-12-20.jpg]]

- Enforcing it: block the network, and also deny the harness's built-in WebSearch and WebFetch tools so agents do not fail silently or get confused; web access is redirected through MCP, CLI and client code to the grounding index (11:21–12:21) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).
- On prompt injection, the index is curated for regulated industries and stays internal, so the risk is "much far reduced", though the curation itself could fail (17:52–18:24) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

### What it cost and bought

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-13-02.jpg]]

- "Kept the value, cut the risk" (slide): the index lags, but tagging gave far more observability than identity verification alone; he believes no expected value was lost while risk fell sharply (12:21–13:03) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-13-54.jpg]]

- "An individual can only avoid the risk. An enterprise can engineer it down" (slide): what scares security teams (an OpenClaw agent with full permissions on a laptop) can be made safe with enterprise resources (13:03–13:54) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

![[raw/assets/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma/00-20-42.jpg]]

- Shipped (2025): a managed cloud fleet of agents for every employee, reachable from many interfaces, plus the ability for anyone to deploy their own agent into their namespace as themselves. Agents that become company-wide go through the usual production-support and security review. Session data stays private to the user but is used to configure agents to each person's usage (13:54–14:51, 18:24–20:42) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).
- On local models (his personal view): self-managed inference is probably where much of Two Sigma's token use should go, because of cost, model deprecations and the degradation seen when a lab ships a new model, as open-weight models improve (15:26–16:31) ([[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]).

## Entities

- Two Sigma (speaker's firm; no page), [[Claude Code]] (the harness; its native web tools denied), [[Gemini]] (Gemini Enterprise web grounding), Google Web Grounding for Enterprise, Brave Search (plain mentions).

## Concepts

- [[Agent Security]] (hub), [[Agent Identity]] (agent runs as the user; header for attribution), [[Agent Observability]] (trace-ID-style provenance), [[Agent Permissions]] (deny native web tools), [[Prompt Injection]] and [[Lethal Trifecta]] (web access as the external leg), [[Agents as Distributed Systems]] (trace propagation), [[Self-Hosted Inference]] and [[Open-Weight Models]] (Q&A view).

## Notable Quotes

- "An individual can only avoid the risk. An enterprise can engineer it down." (slide, 13:54).
- "The actor is still me" (09:24).

## Transcript Corrections

- 00:23 "two sigas" → "two sigmas" (context)
- 01:44 "seen us" → "seen *Us*" (description: the film)
- 02:55 "a shoe and ... a shoe agent" → "a Shu and a Shu agent" (slide "shu", "shu-agent")
- 02:10, 09:56, 11:22 "cloud code" → "Claude Code" (slide, VOCABULARY.md)
- 05:58 "LOMs" → "LLMs" (context)
- 07:07 "sharp ratio" → "Sharpe ratio" (context)
- 08:04 "HP clients", "MCPS" → "HTTP clients", "MCPs" (slide "HTTP client", "MCP")
- 09:56 "Brave web browser" → "Brave Search" (Inference: Claude Code's web search uses Brave's index)
- 11:49 "hotness" → "harness" (context)
- 12:21 "ted your agents", "tar them" → "tether your agents", "tether them" (slide "Tether your agents!")
- 13:03 "open cloud agent" → "OpenClaw agent" (VOCABULARY.md)
- 17:04 "XSLm agent" → "X-TS-LLM-Agent" (slide)

## Open Questions

- Two views of agent identity: Two Sigma runs agents as the user and adds a header for attribution, while Sachin Malhotra (Anthropic) argues that identity must be stamped by a proxy, not set by the caller, since a self-set header is "just a suggestion" ([[2026-08-22 Give the Agent a Budget Not a Token]]), and Andrey Rybka (Bloomberg) asks for one identity per agent ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]). Fang's answer is that the header only labels agent involvement and the real identity comes from infrastructure; see [[Agent Identity#Open Questions]].
- Web-grounding freshness figures (24 h, 6 h) are "last I checked" and from the vendor's documentation as he recalls it.
