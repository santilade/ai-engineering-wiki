---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]"]
related: ["[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[Amazon Bedrock AgentCore]]", "[[Kiro]]", "[[Agentic AI Foundation]]", "[[Model Context Protocol]]", "[[Harness Engineering]]", "[[Philipp Schmid]]", "[[Memory Engineering]]", "[[Birgitta Böckeler]]", "[[2026-09-14 Agents Without Code]]", "[[Agent Observability]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, aws, people]
aliases: [mikegchambers]
---

Mike Chambers is a senior AI specialist developer advocate at AWS (socials: mikegchambers; blog.mikegchambers.com). At AI Engineer World's Fair 2026 he defined the harness by subtraction (agent minus model) and argued that for agents you build, harness engineering means scaling each production component on its own ([[2026-09-14 Building the Production Cage for Domain Agents]]).

## Details

- Background (his slide): co-taught the DeepLearning.AI course "Generative AI with LLMs" with Andrew Ng (2023; 439,910 enrollments); created `mcp-lambda-handler` for serverless MCP serving (2025; about 35,000 downloads a month); works behind the scenes on the [[Agentic AI Foundation]], of which he says AWS is a founding member (2026) ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- Positions: two kinds of agents (used and built); "harness standards" as the successor of coding standards; "no more slop ops" (agents should write infrastructure as code, not click resources into existence); observability and evaluations should come first; "maybe 80%" of agent development needs only a system prompt and MCP tools ([[2026-09-14 Building the Production Cage for Domain Agents]]). See [[Harness Engineering#Production infrastructure for agents you build (Chambers)]].
- Uses [[Kiro]] as his IDE and the Strands Agents SDK for his agents, deployed on [[Amazon Bedrock AgentCore]] ([[2026-09-14 Building the Production Cage for Domain Agents]]).

## Relationships

- Shares the "agents we use vs agents we build" split with [[Philipp Schmid]] ([[2026-07-14 Don't Ship Skills Without Evals]]).
- Cites [[Birgitta Böckeler]]'s martinfowler.com article for the harness definition ([[2026-09-14 Building the Production Cage for Domain Agents]]).
