---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]"]
related: ["[[2026-06-18 The Production AI Playbook]]", "[[Databricks]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Orchestration Engineering]]"]
supersedes: []
superseded_by: []
tags: [evals, person, databricks, enterprise]
aliases: [Sandy Bhaumik, Sandy, Sandipan]
---

Technical lead for data and AI at [[Databricks]], previously a principal architect for data and AI at AWS for five years, who works with B2B software and financial-services customers on taking AI agents to production. He presented "The Production AI Playbook" (five pillars: evaluation, observability, data foundation, orchestration, governance) at AI Engineer Europe 2026 ([[2026-06-18 The Production AI Playbook]]).

## Details

- His framework comes from customer engagements over about two years, in which "every conversation started with let's choose the model"; his answer is to choose the model last, after the eval set, tracing and an automated eval pipeline exist ([[2026-06-18 The Production AI Playbook]]). See [[Evaluation Engineering]].
- Case study from his own engagement: a retail-bank chatbot where the model was chosen on day 43 of an 8-week engagement; six weeks after launch, tracing found a policy document whose embeddings had not been updated (vendor-reported numbers) ([[2026-06-18 The Production AI Playbook]]).
- Lessons he names: the test case library needs an owner, prompt versioning must log the intent and not only the diff, and behavioural (layer 3) evals cost about 3x what his team budgeted ([[2026-06-18 The Production AI Playbook]]). See [[Eval Datasets]].
- He gave a separate online-track talk on multi-agent orchestration ("From Chaos to Choreography: Multi-Agent Orchestration Patterns That Actually Work"), covering state management, fault tolerance (saga, compensation, circuit breaker) and scaling; it is not in this wiki ([[2026-06-18 The Production AI Playbook]]).
- He writes a weekly newsletter on production AI (newsletter.agentbuild.ai) ([[2026-06-18 The Production AI Playbook]]).

## Relationships

- Employer: [[Databricks]] ([[2026-06-18 The Production AI Playbook]]).
