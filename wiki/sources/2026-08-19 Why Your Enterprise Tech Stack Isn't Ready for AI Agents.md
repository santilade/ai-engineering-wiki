---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]"]
related: ["[[Enterprise AI Adoption]]", "[[Chris Lovejoy]]", "[[Agents as Distributed Systems]]", "[[Agent Observability]]", "[[Lethal Trifecta]]", "[[Human-in-the-Loop]]", "[[Evaluation Engineering]]", "[[Agent Security]]", "[[Anthropic]]"]
supersedes: []
superseded_by: []
tags: [enterprise, healthcare, security, evals, distributed-systems]
aliases: [Enterprise Tech Stack Not Ready for AI Agents, Four Primitives for Regulated AI, Immutable Ledger of Actions]
---

A 19-minute AI Engineer World's Fair talk (2 July 2026, AI in Healthcare track, posted 19 August) by [[Chris Lovejoy]] (Member of Technical Staff, forward deployed engineer at [[Anthropic]]) and Saul Howard (VP of Engineering, Anterior, which sells agentic AI to US health insurers). A successful enterprise proof of concept stalls the next day on compliance questions, so they propose four architectural primitives for regulated industries: an immutable ledger of agent actions as the data store, orchestration-adjacent object storage for sensitive data, human-agent equivalency for escalation, and evals that fall out of the first three ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).

Video: https://www.youtube.com/watch?v=mav15aW9lLM

![[raw/assets/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri/00-01-50.jpg]]

## Key Points

### The proof of concept that stalls

- Healthcare is hard because of process, compliance and regulation and the direct impact on lives; the lessons carry to finance, defence and government, "anywhere where process is so important" (00:58–01:39) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- The scenario: a large health system, an administrative workflow, a POC scoped with metrics, "2 engineers, 4 weeks to build" (slide); it connects to the application layer (care management system, custom application, Salesforce), the control plane (AWS EventBridge, Lambdas), the data plane (S3, DynamoDB, Databricks) and an LLM API, with offline and online data pulls. It hits its metrics, and finance, the chief medical officer and sales are happy, "assuming that the hard part is done" (01:57–04:06) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- The next day's questions: can I see the audit trail? How is sensitive data passed to the agent? Who approves the decisions? Can untrusted data manipulate the model? How do we know it continues to perform well? How do we connect to Epic and Salesforce? The talk covers the first four and the eval one (04:06–05:22) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).

![[raw/assets/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri/00-02-30.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri/00-05-22.jpg]]

### 1. An immutable ledger of actions as the data store

- An audit trail is not a Datadog developer log: under SOC 2, HITRUST and HIPAA it must hold every action the agent took, every place it accessed data and the authorization for each, a "justifiable chain of evidence" that could stand up if a decision came to court (05:22–06:47) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- Design by choosing what to make easy. The finance-style transaction log, slide "One solution is using an immutable ledger of actions taken by the agents as your data store": append-only ("so you don't lose information"), comprehensive ("all inputs, tool calls, parameters, outputs are captured"), unified ("a single source of truth that agents can share between themselves"); references on the slide to Martin Fowler's "Event Sourcing" and Martin Kleppmann's "Logs for data infrastructure" (2015) (06:50–07:28) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- Auditability "falls out of your data storage paradigm": you can roll back time to any state. The trade-off: writes are easy, reads harder (rebuild views from events, helped by caching and snapshots); in healthcare this is a benefit, because later events change how earlier data should be read, and every view is an ephemeral projection of the log (07:28–08:46) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]). See [[Agents as Distributed Systems]].

![[raw/assets/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri/00-06-50.jpg]]

### 2. Orchestration-adjacent object storage

- Protected health information (PHI) carries legal limits beyond HIPAA: agents, like humans, may touch only what a task needs. Healthcare data is complex, non-hierarchical, partly unstructured, often over a megabyte per item, under strict RBAC, and some customers will not let it leave their own VPC (08:48–10:28) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- Schema-driven, immutable object storage beside the log: "the orchestrator's event log only contains metadata and pointers to that data" (slide), so you can still reconstruct what data the agent had at any moment (10:30–11:20) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- Developers can debug and observe what the agent did and see the shape of the data without access to the PHI itself, separating observability and orchestration from the data (11:20–11:46) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]). See [[Agent Observability]].
- Zero trust: agents bear tokens to access data at the point of use, so data does not flow around freely; this is their mitigation for the [[Lethal Trifecta]] (slide cites Simon Willison's lethal trifecta post and Colin Breck's "Predicting the future of distributed systems"): an agent given data at point A cannot reach other data in the same process (11:46–12:56) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).

![[raw/assets/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri/00-10-30.jpg]]

### 3. Human-agent equivalency for escalation

- Escalation is dynamic (the model is unsure, or a rule fires, e.g. a treatment above a threshold needs approval), and humans and LLMs consume context differently (12:57–13:46) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- Define "agent" to include both LLMs and humans: any action an LLM can take a human can take too, so any step can escalate and downstream steps do not care who acted; a shared definition of context is rendered as a prompt for the model or a UI for the human (13:46–14:42) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]). See [[Human-in-the-Loop]].

### 4. Evals as a by-product of the primitives

- Evals are hard: non-determinism, offline sets that do not represent production, and drift (14:49–15:36) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).
- Slide "Effective evals are a by-product of the right primitives, not something you bolt on the side": the ledger lets you replay any point and vary prompts, models and code to see the direct effect; human-agent equivalency lets both perform the same task, and "your difference is your eval"; object storage lets evals run on production data inside the customer's environment without exposing it (15:36–16:48) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]). See [[Evaluation Engineering]].

![[raw/assets/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri/00-15-36.jpg]]

### Takeaway

- These build on existing distributed-systems patterns from finance, defence and big tech. What goes wrong is growing the POC and "strapping on the enterprise requirements as you come across them", which ends brittle; what works is taking production constraints as the architectural principles from the start, then building back up to the POC's accuracy (16:48–18:53) ([[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]).

![[raw/assets/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri/00-16-48.jpg]]

## Entities

- [[Chris Lovejoy]] (Anthropic forward deployed engineer, formerly Anterior), Saul Howard (Anterior VP of Engineering; no page), Anterior (no page), [[Anthropic]]. Plain mentions: Epic, Salesforce, AWS, Databricks, Datadog.

## Concepts

- [[Enterprise AI Adoption]] (hub: POC to production), [[Agents as Distributed Systems]] (the immutable ledger), [[Agent Observability]] (debugging without PHI), [[Lethal Trifecta]] and [[Agent Security]] (zero trust on data access), [[Human-in-the-Loop]] (human-agent equivalency), [[Evaluation Engineering]] (evals from primitives).

## Notable Quotes

- "Everyone here is assuming that the hard part is done." (03:39)
- "Auditability becomes trivial. It falls out of your data storage paradigm." (07:28)
- "Your difference is your eval." (16:04)

## Transcript Corrections

- 00:18 "for deployed engineer" → "forward deployed engineer" (context)
- 00:32 "Aentic AI" → "agentic AI" (context)
- 01:39 "text stacks" → "tech stacks" (title)
- 01:57 "PC" → "POC" (slide "A successful POC?")
- 05:22 "SOCK 2, High Trust, HIPPA" → "SOC 2, HITRUST, HIPAA" (context; VOCABULARY.md)
- 05:22 "Data Dog" → "Datadog" (VOCABULARY.md)
- 07:03 "appendon" → "append-only" (slide)
- 09:49 "rback" → "RBAC" (context)
- 10:21 "on-rem VPC" → "on-prem VPC" (context)
- 10:30 "Schemadriven" → "schema-driven" (slide)
- 05:19 "Sol" → "Saul" (description)

## Open Questions

- No figures: the talk reports no latency, cost or audit outcomes for the pattern, and Anterior's deployment is described only in general terms.
- The read cost of event sourcing is acknowledged but not quantified; the healthcare "reinterpretation" benefit is asserted.
