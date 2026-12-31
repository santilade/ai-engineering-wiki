---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]"]
related: ["[[Sandipan Bhaumik]]", "[[2026-06-18 The Production AI Playbook]]", "[[Agent Observability]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Model Gateway]]", "[[Agent Sandboxing]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[Neo4j]]", "[[Patrick Debois]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]"]
supersedes: []
superseded_by: []
tags: [evals, company, databricks, enterprise, observability, retrieval]
aliases: [Agent Bricks, AgentBricks, MLflow, Unity Catalog, Databricks Genie, Zerobus, Mosaic AI]
---

Data and AI platform company built on open-source Apache Spark, MLflow and Delta Lake, running on Google Cloud, AWS and Azure. In this wiki it appears as the employer of [[Sandipan Bhaumik]], whose talk describes its agent stack (Agent Bricks, MLflow, Unity Catalog), and as the maker of Lakebase ([[2026-06-18 The Production AI Playbook]]) ([[2026-12-14 Multiplayer Software Factories]]).

## Details

All product descriptions below are the vendor's own, from a Databricks employee's talk.

- Data layers: cloud storage; Delta Lake adds database-like tables over raw files (manifest files, incremental loads); Unity Catalog is the data catalog for central permissions, Delta Sharing, discovery, ownership and metadata tags. Table and column descriptions and PII tags give AI agents context when they query tables ([[2026-06-18 The Production AI Playbook]]).
- On top: Mosaic AI (build and tune LLMs and AI apps), data warehousing and BI, Genie (natural language to SQL), Databricks Apps (custom UIs, which can be built with coding agents) ([[2026-06-18 The Production AI Playbook]]).
- Centralized observability: traces from agents on any cloud or framework go over OTEL to Zerobus into Unity Catalog tables, which feed dashboards, a risk and compliance view, an audit workspace, LLM-as-a-judge runs over traces and drift monitoring ([[2026-06-18 The Production AI Playbook]]). See [[Agent Observability]].
- MLflow offers automatic and custom LLM-as-a-judge scorers that run on traces ([[2026-06-18 The Production AI Playbook]]). See [[LLM-as-Judge]].
- Agent Bricks ("Production AI agents") is its agent platform: contextual reasoning agents (Knowledge Assistant, Supervisor Agent, Documents Agent, AI Functions), a developer platform (agent orchestration, runtime, memory, model capacity across providers) and AI governance (Agent/Skill/MCP registry, AI Gateway, Agent Observability, managed OAuth apps) ([[2026-06-18 The Production AI Playbook]]). Inference: its AI Gateway plays the role described on [[Model Gateway]].
- Lakebase gives each agent its own copy-on-write database branch, one of the isolation primitives in [[Patrick Debois]]'s multiplayer-factory talk ([[2026-12-14 Multiplayer Software Factories]]). See [[Agent Sandboxing]].
- Lakehouse comparison target: Blumenfeld's graph shapes (connections, table of contents, themes) are meant to port from BigQuery to Databricks and Snowflake, and his workshop repo has directions to load the data into Databricks and compare with Genie and its AI search, which in his view need many more vector hits for linked questions (Neo4j, vendor view) ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
- Mosaic Research (blog, 24 September 2025, shown by Lakshya Agrawal): GEPA prompt optimization let gpt-oss-120b beat unoptimized Claude Opus 4.1 on enterprise information extraction at about 90x lower serving cost; Opus itself gained even more from optimization ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).

## Relationships

- [[Sandipan Bhaumik]]: technical lead for data and AI ([[2026-06-18 The Production AI Playbook]]).
