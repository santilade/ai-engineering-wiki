---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]"]
related: ["[[Enterprise AI Adoption]]", "[[Factory AI]]", "[[AI Sovereignty]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Agent Identity]]", "[[Brain and Hands Separation]]", "[[Factory Missions]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]", "[[2026-09-03 Tethered Our Agents Are Us]]", "[[Modal]]"]
supersedes: []
superseded_by: []
tags: [enterprise, sandboxing, sovereignty, infrastructure, security]
aliases: [Your AI Agents Shouldn't Care Where They Run, OpenCompute, Decoupling Agents from Infrastructure]
---

A 17-minute AI Engineer New York expo talk (14 October 2026, posted 3 November) by Nikhil Harithas, who leads forward deployed engineering at [[Factory AI]], from deploying its coding agent Droid at Blackstone, where none of Factory's defaults worked. The two recurring questions were who an agent acts for and where it runs; Factory's answer is OpenCompute, a compute layer (to be open-sourced) that manages the lifecycle of computers in the customer's own cloud through drivers, with a compute gateway and a relay so the customer only ever makes outbound connections ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).

Video: https://www.youtube.com/watch?v=XIHZpZtYCzo

A vendor talk about Factory's own product; no deployment numbers are given.

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-00-28.jpg]]

## Key Points

### The customer and the two questions

- Forward deployed engineering as "the sensory nervous system of an engineering org": the hardest customers shape product strategy. Blackstone (slide: largest alternative asset manager, about $1T in assets) is "fractally complex": heavy regulation and security, opinionated about deploying non-deterministic software (00:28–01:26) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- "Every default got questioned" (slide): no agents on endpoints (laptops), bring your own compute, inference and identity, single-tenant everything. The use case was delegation: assign a Slack message or Jira ticket to Droid and get back a PR, which needs many permissions (01:26–02:44) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- "Agents can't keep borrowing your identity": many agent products of the last 18 months piggybacked on the user's identity inside a sandbox, which he calls a temporary idea; "agents are applications. Applications need infrastructure" (slide), so reuse decades of application practice rather than reinvent it (02:44–03:56) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]). See [[Agent Identity]].
- Mid-engagement Blackstone changed constraints, moving from a hosted sandbox provider to EC2; other customers want Kubernetes, EC2 or Google Cloud, so the product had to move between them (03:56–04:26) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-00-58.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-02-02.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-03-56.jpg]]

### A compute plane: gateway, relay, drivers

- An earlier bring-your-own-compute product that only installed the agent on a machine left customers with the compute lifecycle. OpenCompute abstracts that lifecycle for any agent, not only Droid, to give much of an on-prem deployment's control without porting the control layer: besides data and control planes, agents need a compute plane of their own (04:26–05:42) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- One session end to end (slide): (1) the CLI starts a session at the backend; (2) the backend asks the compute gateway to CreateComputer, sent down OpenCompute's socket; (3) a driver launches EC2 in the customer cloud; (4) the backend writes credentials, then a manifest (exec and file writes via SSM); (5) the agent daemon dials out to the relay; (6) the CLI joins; (7) "hello world" and (8) the streamed reply pass through the relay and "never touch OpenCompute"; the agent loop and tools run in the customer cloud, and model calls go to Factory's LLM proxy (05:42–09:34) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- A driver wraps one kind of compute (EC2, Kubernetes pods, sandbox providers such as Daytona or Modal). Customers are "nervous about ingress, but less nervous about egress", so once set up Factory never makes an inbound connection: the customer side opens outbound WebSockets (07:28–09:11) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- For mature organizations with their own lab contracts, bring-your-own-key model calls (e.g. via Bedrock) keep inference in the VPC too, so the non-deterministic part of the loop and its blast radius stay inside the customer's cloud; he expects large enterprises to want to own the whole stack (evals, models, compute, the hosted product) (09:34–11:20) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]). See [[AI Sovereignty]].

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-11-20.jpg]]

### Manage computers, not sessions

- "Factory calls one API. Drivers implement another" (slide): the gateway spec covers the classic compute lifecycle (create, pause, resume, destroy, snapshot, fork) from templates that pin what is installed (11:21–12:24) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- Fork matters for fleets and swarms: snapshot, fork and hand a sub-task to another agent, recursively; snapshots could be stored in the customer's S3 or database and hydrated with secrets from the customer's secret store (12:24–13:28) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]). See [[Sandbox Persistence]].
- "The thing we manage is the computer" (slide): a build is a frozen environment (base image, repos at exact commits, setup scripts, pinned by digest); a computer is started from a build with its own timers, snapshots and forks; the session "stays in the agent": Factory attaches sessions to computers and OpenCompute never sees them, which keeps the layer product-neutral and easier for customers to host (13:28–14:22) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-13-34.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-14-14.jpg]]

### The hard parts

- "Provisioning isn't one API call" (slide): connections drop ("AWS says yes. The reply never arrives": now there may be a VM nobody knows about), providers throttle (retry later, by someone), processes restart (the server dies mid-request; the work can't be forgotten); the rule: save what you want, a loop keeps trying, when unsure keep the machine (14:22–15:17) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- What broke at Blackstone (slide): micro-VMs had an 8-hour session cap (ARM64 only, EFS too slow on metadata, rollover hard), a problem for multi-day [[Factory Missions]]; a custom base image (internal certs, Docker, internal tools; Droid now starts at boot and waits for its credentials); secrets would not inject (builds now fetch short-lived credentials and throw them away); everything had to be in Terraform (no manual steps; they got a versioned bundle). "We ran real work on EC2 while the other drivers caught up" (15:17–15:56) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- A spec-defined driver interface lets Droid write new drivers: the spec acts as its own test, "a very good version of test-driven and [spec-driven] development" (15:56–16:44) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).
- Close (slide): "Agents shouldn't care where they run. Put the lifecycle behind one interface and each provider behind a driver. Then a new customer's infrastructure is one more driver" (16:44–17:08) ([[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]).

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-14-46.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-15-24.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas/00-16-44.jpg]]

## Entities

- [[Factory AI]] (Droid, [[Factory Missions]], OpenCompute), Blackstone (customer; no page), Nikhil Harithas (no page, first source featuring him). Plain mentions: AWS EC2, EKS, SSM, Bedrock, Daytona, [[Modal]], Terraform.

## Concepts

- [[Enterprise AI Adoption]] (hub: what regulated buyers demand), [[AI Sovereignty]] (own the whole stack), [[Agent Sandboxing]] (a compute plane in the customer cloud), [[Sandbox Persistence]] (snapshots, forks, 8-hour caps), [[Agent Identity]] (agents should not borrow user identity), [[Brain and Hands Separation]] (session in the agent, computer managed separately).

## Notable Quotes

- "Agents can't just keep borrowing your identity and … they're just applications." (02:44)
- Customers are "nervous about ingress, but less nervous about egress." (08:33)
- "Agents shouldn't care where they run." (16:44)

## Transcript Corrections

- 04:26 "open compute" → "OpenCompute" (wiki page 2026-07-18 Inside the Software Factory)
- 05:00 "VBC" → "VPC" (context)
- 08:05 "Model" → "Modal" (context: sandbox providers; wiki page)
- 09:34 "bedrock" → "Bedrock" (Amazon Bedrock; context)
- 10:28 "owning your sovereign" → owning your sovereignty (Inference: context)
- 16:00 "spectrum development" → "spec-driven development" (VOCABULARY.md)
- 16:44 "where they're on" → "where they run" (title)

## Open Questions

- Identity conflict: Harithas says agents "can't keep borrowing your identity" and should be treated as applications, while PromptQL and Two Sigma give agents no identity of their own and act with the user's credentials ([[2026-09-03 Your Company Brain Will Leak Secrets]]; [[2026-09-03 Tethered Our Agents Are Us]]). The talk does not say which identity Droid used at Blackstone. See [[Agent Identity#Open Questions]].
- The session slide routes model calls through Factory's LLM proxy, while the speech offers bring-your-own-key calls that stay in the VPC; which applied at Blackstone is not stated.
- OpenCompute was "to be open sourced" in a few weeks at the talk; the wiki has no later source confirming the release.
