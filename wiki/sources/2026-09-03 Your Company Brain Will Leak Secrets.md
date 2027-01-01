---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]"]
related: ["[[Agent Security]]", "[[Enterprise AI Adoption]]", "[[Agent Identity]]", "[[Agent Permissions]]", "[[Memory Engineering]]", "[[LLM Wiki]]", "[[Claude Tag]]", "[[Hermes Agent]]", "[[OpenClaw]]", "[[Agent Sandboxing]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]", "[[2026-09-03 Tethered Our Agents Are Us]]", "[[2026-08-22 Give the Agent a Budget Not a Token]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]"]
supersedes: []
superseded_by: []
tags: [enterprise, security, memory, identity, knowledge-management]
aliases: [Your Company Brain Will Leak Secrets, Company Brain, PromptQL Company Brain, Scoped Company Wiki]
---

A 26-minute AI Engineer World's Fair talk (30 June 2026, Claws and Personal Agents track, posted 3 September) by Tanmai Gopal, CEO and co-founder of PromptQL and previously of the Hasura GraphQL engine, on why a shared "company brain" for agents leaks secrets and how PromptQL stopped it across 15 to 20 deployments, from AI-native startups to Fortune 100 banks. His design: one company-wide wiki of linked markdown pages with per-page read and write scopes, agents that suggest additions for a human to accept under their own name, and, for multiplayer work, no credentials in the sandbox: the user's credentials are injected at the HTTP and SQL layers ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).

Video: https://www.youtube.com/watch?v=0uC6u0lJJl4

A vendor talk: the architecture is PromptQL's, and the numbers (5,000 pages, about 300 updates a day) are its own usage.

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-00-20.jpg]]

## Key Points

### The fear and the setting

- The fear: an intern joins and "suddenly gets like comp details" for everybody; this is what holds back deploying [[OpenClaw]] and [[Hermes Agent]] "all over the place", and why he thinks [[Claude Tag]] did not become the company brain at its launch (00:20–01:06) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Background: Hasura's GraphQL engine gave the team "security chops with enterprise", used by about half of the Fortune 100 (slide); over a year PromptQL has deployed with 15 to 20 organizations of three kinds: AI-native companies ("do whatever as long as it works"), tech-forward ones such as Instacart, and Fortune banks with strict security (01:06–03:04) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Their own brain is a wiki of about 5,000 interconnected pages; it could equally be markdown on GitHub or a knowledge graph (03:04–03:41) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-01-12.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-03-04.jpg]]

### What a healthy brain's edit curve looks like

- A poll: would daily updates to a working company brain fall (built once, then neglected), fluctuate (an auto-learning agent adding memory as enthusiasm comes and goes) or rise? Their own two months of "wiki contributions per day" (slide "300 updates per day") kept rising gently: once a system works, people teach it more (query the data, then interpret it, then act, then A/B test), and since no learning is perfect each skill keeps its own steady correction rate, so the rates add up. He allows it may flatten later (03:41–06:34) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-05-18.jpg]]

### Two use cases and a definition

- Use case 1: personal recall of others' knowledge, e.g. answering a customer's security questionnaire from the brain. Use case 2: shared AI in multiplayer settings, e.g. collaborative incident management (fetch logs, investigate the codebase, raise a PR, set up an alert, deploy to everyone) (06:37–08:08) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- "What is a company brain? Shared context plus access to data and tools, for a coding agent" (slide): not a knowledge base wired to an LLM's tool calls but a general-purpose coding agent, the architecture of Claude Code, Claude Cowork and the Codex app; a giant knowledge graph secured after the fact "hasn't worked, won't work" (08:08–09:38) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Grow it, do not build it: no one builds a company brain for a 100-year-old company as a two-year project; design goal (slide): each person owns a little piece, self-serves and contributes incrementally, and is responsible for the security and quality of their piece, connecting their own data and tools and deciding how they are shared, "without writing a line of code", or you are back to a builder-user split with an admin (09:38–11:09) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-07-34.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-08-08.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-09-38.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-10-48.jpg]]

### Three options for sharing knowledge

- The demo: the agent answered a customer's security questionnaire from knowledge someone else had added (trust center, gateway) and sent the reply. The question is how that knowledge got there safely (11:09–12:33) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Option 1, everyone writes shared skills for each other on GitHub: after a painful questionnaire, nobody updates a shared skill for a colleague they have never met; the daily-updates curve falls (12:33–13:52) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Option 2, a team brain that auto-saves memory (e.g. Hermes in Slack, or Claude Tag's per-channel memory): "it's still isolated … it's like one more silo" (13:52–14:59) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Option 3 (slide): "All context goes into a wiki. Wiki pages have scopes that restrict read/write access. Instead of auto-adding, suggest an addition with scopes, and let the user confirm." Lighter than a GitHub PR, less "yolo" than auto-written memory; in the demo the agent offers bullet facts with "add to wiki", and the person checks only whether the facts are right and which scopes (finance, personal) apply, while the agent decides files and links (14:59–18:30) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]). See [[LLM Wiki]] and [[Memory Engineering]].

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-12-38.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-18-30.jpg]]

### Rules and the read architecture

- Rule 1 (slide): "All context goes into a company-wide wiki. Must have a human's name attached": never "Claude added this" or "Hermes added this", so a leak traces to the person who allowed it and remedial action is possible. Rule 2 (slide thumbnail): wiki pages have scopes that users can control deterministically (18:34–19:26) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Architecture (slide): users, "each acts as themselves", drive an agent with "no credentials of its own"; the agent reads the shared-context wiki with the user's claims (a finance question reads with the finance claim), writes code into an agent-written sandbox and prompts an LLM "owned by an AI vendor"; a user directory of profiles and roles syncs from Okta or Google (19:26–20:02) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]). See [[Agent Identity]].

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-18-34.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-19-26.jpg]]

### The multiplayer case

- Where the best knowledge is made: in an internal incident, the agent, prompted by an engineer, found that a LIKE query should be an equality query and that a custom prefix on wiki page names broke lookups; then a second person argued the underlying technical decision was wrong, and the fix they agreed ("pages should not have a prefix") was better context than the agent's first learning. "When two people talk to each other and solve a problem, it creates the highest quality context" (20:06–23:06) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- The risk is privilege escalation: each person has different permissions on the same shared context (slide: view logs and code, engineer; merge PR, manager; create an alert, SRE; deploy to all customers, SRE manager), and an agent that can do everything lets the engineer deploy to production (23:06–23:43) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]).
- Fix: use user credentials not only to read context but when code executes tools: never store credentials in the sandbox; inject the acting user's credentials at the HTTP and SQL layers, so the AI behaves as that human in that interaction. Rule 4 (slide): "Virtualize tool, data calls to inject credentials. That users can control deterministically"; the user who adds a tool controls who may use it (23:43–24:48) ([[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]). See [[Agent Sandboxing]] and [[Agent Permissions]].

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-23-06.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b/00-24-34.jpg]]

## Entities

- PromptQL and Hasura (speaker's companies; no pages). Tanmai Gopal (no page, first source featuring him). [[Claude Tag]], [[Hermes Agent]], [[OpenClaw]] (the agents he contrasts). Plain mentions: Instacart, Stitch Fix, Okta, Claude Cowork, Codex app, Opus 4.5.

## Concepts

- [[Agent Security]] (security line hub: company-brain leaks), [[Enterprise AI Adoption]] (governing shared knowledge), [[Agent Identity]] (agent with no credentials of its own), [[Agent Permissions]] (per-page scopes, per-tool control), [[Agent Sandboxing]] (no credentials in the sandbox), [[Memory Engineering]] (human-confirmed writes, silos), [[LLM Wiki]] (a company-wide linked wiki). Compare [[2026-10-25 Can Your AI Analyst Keep a Secret]] (Bridgewater: search with the asking user's identity) and [[2026-09-03 Tethered Our Agents Are Us]] (Two Sigma: agents run as the employee).

## Notable Quotes

- "We're going to grow a company brain. We're not going to build one." (10:35)
- "You want to get the agent to suggest a change instead of doing the change." (18:30)
- "When two people talk to each other and solve a problem, it creates the highest quality context." (22:41)
- "Never store credentials in the sandbox." (23:43)

## Transcript Corrections

- 01:06, 25:15 "co founderql", "promqql", "PromQL" → "PromptQL" (title)
- 01:12 "hustra graph", "hassur graphql engine" → "Hasura GraphQL engine" (description, slide)
- 00:20 "openclaw and Hermes" → "OpenClaw and Hermes [Agent]" (wiki pages)
- 00:50, 07:05, 14:18 "Claude Tag", "cloud tag", "claw tag" → "Claude Tag" (VOCABULARY.md)
- 01:06, 18:45, 25:15 "Tan", "Tanme" → "Tanmai" (title)
- 09:14 "Cloud co-work", "codeex app" → "Claude Cowork", "Codex app" (VOCABULARY.md)
- 18:22 "artback" → "RBAC" (context)
- 11:14 "StitchFix" → "Stitch Fix" (spelling)
- 20:31 "SR situation" → "SRE situation" (Inference: context, the incident slide lists SRE roles)
- 03:14 "remember graph frag" [?]: unclear (possibly a vector store or graph RAG); not used
- 02:42 "a me level security" [?]: unclear; paraphrased as strict security
- 25:40 "prompt tag", "soul comes out" [?]: a PromptQL product announcement, unclear; not used

## Open Questions

- Conflict on agent identity: Gopal's agent has "no credentials of its own" and always acts with the user's claims, like Two Sigma's agents ([[2026-09-03 Tethered Our Agents Are Us]]), while [[Claude Tag]] has identity and credentials "not tied to a given user" and Anthropic's CI agent stamps its own identity ([[2026-08-22 Give the Agent a Budget Not a Token]]). See [[Agent Identity#Open Questions]].
- The rising edit curve is two months of one vendor's internal use; he notes it may flatten.
- How the scheme handles a human who accepts a fact with the wrong scope (the leak the talk opens with) is left to attribution and remedial action, not prevention.
