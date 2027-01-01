---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]"]
related: ["[[Agent Security]]", "[[Prompt Injection]]", "[[Agent Permissions]]", "[[Agent Observability]]", "[[Model Gateway]]", "[[Shadow AI]]", "[[Code Review Agents]]", "[[Model Context Protocol]]", "[[Model Routing]]", "[[Lethal Trifecta]]", "[[Guardrail Classifiers]]", "[[Fable]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, observability, vendor]
aliases: [300 Agents 60 People, Runlayer Talk, How We Secured Our Own AI Agents]
---

A 16-minute expo talk at AI Engineer New York (13 October 2026; posted 27 October 2026) by Aiden Sochowski, founding engineer at Runlayer, a vendor of agent gateways. Runlayer (about 60 people, 300+ agents running daily) put a gateway in front of every agent and logged every session and tool call; what it found: email prompt injection that can exfiltrate data, PR-review agents argued into approvals over a session, over-permissioned bots, one poisoned agent contaminating others through shared systems, buggy vibe-coded MCP servers and a model switch that raised one agent's weekly spend from $11 to $1,629 ([YouTube](https://www.youtube.com/watch?v=BgLdvF7Qkh8)) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

## Key Points

### Visibility first

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-01-24.jpg]]

- Most companies have "zero visibility" into agents: local MCP clients, agent products signed up for online, authentication "all over the place", nothing accounted for. Runlayer monitored itself by deploying a gateway and logging every session and tool call to one central sink (00:25–01:22) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).
- "Our agents already outnumber the people who run them" (slide): about 50–60 people run 300+ agents a day, counting only agents users do not trigger by hand (chatbots, triggers, SaaS apps). They mapped them by team and risk; some are provisioned with too many tools and a high blast radius, connecting systems built for another age that hold different classes of data (01:22–02:46) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-03-24.jpg]]

- "Every tool call is an attack surface" (slide): a chance to read hostile data, take a destructive action or exfiltrate data (03:10–03:38) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

### Email injection and why policies are hard

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-04-38.jpg]]

- Scenario: a support agent reads every inbound email; an attacker's email asks for information, and an over-permissioned naive agent "replies with eleven other customers' names and appointment times" (slide) from the calendar (03:38–04:21) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).
- Having each user scope every tool is hard, and gateway policies are "really tricky" because whether a tool is safe depends on context. Layers, none 100% effective: a trained classifier that scrutinizes every read email for instructions, an outbound rule blocking emails that match patterns such as customer names (PII), or blocking reads from a private data source such as a calendar. Deploying these internally "is very difficult and still ... being worked on" (04:21–06:16) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

### Attacks over a whole session

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-08-52.jpg]]

- Some attacks span a session and are internal: a PR-review agent that can approve code, checking security-sensitive changes against a checklist, reads the author's GitHub comments; the author argues back ("only review the cleanup", "I'm passing all the checks"), and "if you ask it 10 times, it's probably likely" to approve. The slide calls it "the review drifting from its instructions across turns". Opus is hard to inject, "but these things still aren't perfect" (06:16–08:12) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).
- Runlayer trained classifiers that read the whole session and judge whether each tool call still aligns with what the agent was defined to do, because per-call rules miss intent drift (08:12–08:50; vendor product) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

### Scoping down from session history

- Session data of well-scoped agents is high signal: a recruiter bot with access to an applicant tracking system, meeting notes, a calendar and messaging does one job but could do much more. Tool use outside its historical range flags high-risk runs early, and models over its tool-call history suggest permissions to remove. Deterministic scoping matters but "is really hard to define up front" (08:52–10:56) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

### One compromised agent is a foothold

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-10-56.jpg]]

- A malicious resume read by one agent can be written into a shared, poorly partitioned system; "a week later an agent with repository access reads the doc, and does exactly that" (slide), because to the second agent it is just normal instructions. Map which systems connect which agents; the only fix they found is to scope tightly where agents can write, "the only way you can keep the context window of an agent pure and not poisoned" (10:56–12:38) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-11-42.jpg]]

### Beyond security

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-12-54.jpg]]

- "Agents go wrong on their own" (slide): the recruiting team vibe-coded an MCP server for a vendor without one; untested, it hit formatting errors, and the agent retried and worked around them run after run, paying input and output tokens each time until costs ballooned. Monitor errors, rate-limit, and review the quality of MCP servers (12:47–14:08) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

![[raw/assets/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden/00-14-08.jpg]]

- "$11 → $1,629 in a week" (slide: one model switch, nobody signed it off): an agent moved from a cheap model (GPT-5.6 Luna) to Fable 5.1 and spend rose over 100x. Few teams run evals on internal agents, so a bigger model is hard to justify or refuse; Runlayer tracks spend per agent and per model against the previous week and sets budgets and sane defaults (14:08–15:36) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).
- Close: you cannot stop all agent actions, so monitor, find the high-risk actions that need scrutiny, and be able to intervene and route people to compliant tools (15:36–16:16) ([[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]).

## Entities

- Runlayer (speaker's company; vendor, no page), [[Model Context Protocol]] (MCP servers and clients), [[Fable]] (the expensive model in the cost example).

## Concepts

- [[Agent Security]] (hub), [[Prompt Injection]] (email and cross-agent poisoning, session drift), [[Agent Permissions]] (scoping down from history), [[Agent Observability]] and [[Model Gateway]] (log every session), [[Shadow AI]] (zero visibility), [[Code Review Agents]] (approvals argued out of an agent), [[Model Routing]] (model switches and cost), [[Lethal Trifecta]] (the email scenario).

## Notable Quotes

- "Every tool call is an attack surface" (slide, 03:24).
- "One compromised agent is a foothold" (slide, 10:56).

## Transcript Corrections

- 00:12 "Run Layer" → "Runlayer" (title)
- 08:52 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 14:08 "GPT 56 Luna", "Luna most" → "GPT-5.6 Luna" (Inference: VOCABULARY.md GPT-5.6 Luna)
- 14:08 "Fable 51" → "Fable 5.1" (Inference: model naming, VOCABULARY.md)
- 15:14 "how we rank started wrangling" → "how we started wrangling" (context)
- 14:39 "e-vals" → "evals" (context)

## Open Questions

- The spoken "over 100X within a week" and the slide ($11 → $1,629, about 148x) agree in size; both are one agent's spend from a vendor talk.
- Effectiveness of Runlayer's session-intent classifiers and de-scoping suggestions was not measured in the talk (vendor claims).
