---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]"]
related: ["[[Mike Chambers]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Kiro]]", "[[Harness Engineering]]", "[[Memory Engineering]]", "[[Agent Sandboxing]]", "[[Evaluation Engineering]]", "[[Model Context Protocol]]", "[[2026-09-14 Agents Without Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, aws, products]
aliases: [AgentCore, Bedrock AgentCore, AWS AgentCore, AgentCore CLI, AgentCore Memory, AgentCore Runtime, AgentCore Harness]
---

Amazon Bedrock AgentCore is AWS's set of composable services for running agents built with any framework and any model: runtime with multi-tenant isolation, memory, identity, gateway, built-in tools, payments, observability and evaluations, plus a CLI and a config-only "harness" agent type. The wiki's main source is an AWS developer advocate's demo, so everything here is the vendor's own account ([[2026-09-14 Building the Production Cage for Domain Agents]]).

## Details

### Components (slide, July 2026)

- "Agent - Any framework, any model, all popular protocols", across Build, Deploy and Assess. Three ways in: Harness (models, tools, skills, memory), CLI and SDK (both: Strands, models, tools, skills, memory) ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- Boxes: Built-in tools (Browser, Code interpreter, Knowledge Base, Search), Gateway (APIs, Lambda, configuration), Policy (inferred name), Runtime (Agents, tools), Identity (inbound and outbound authentication), Payments (automated microtransactions), Registry (inferred name; MCP servers, tools, skills), Memory (short and long term), Observability and Evaluations (batch evaluations, online evaluation configurations, custom evaluators) ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- [[Mike Chambers]] maps every item on his harness slide for agents you build (loop, scaling, payments, memory, identity, skills, runtime, context management, observability, evaluations) to an AgentCore capability. They are composable: an agent already in production can adopt only the serverless long-term memory ([[2026-09-14 Building the Production Cage for Domain Agents]]). See [[Harness Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-19-50.jpg]]

### The CLI

- `agentcore create` walks through Name, Type (agent or harness), Language (Python or TypeScript), Build (direct code deploy or a Docker container), Protocol (HTTP, MCP or AG-UI), Framework, Model, Memory and Advanced, and writes a hello-world agent ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- The model picker lists Amazon Bedrock, the Anthropic API, OpenAI and Google Gemini; "we don't have to use the ones from Amazon Bedrock" ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- `agentcore dev` runs the agent locally behind a browser "agent inspector" with live reload, a Local/Deployed switch and tabs for resources, traces and memories; `agentcore deploy` deploys the agent, memory and runtime with infrastructure as code ([[2026-09-14 Building the Production Cage for Domain Agents]]).

### Runtime and memory

- Agent code adds `BedrockAgentCoreApp` from `bedrock_agentcore.runtime`; Chambers says that is "pretty much" all an agent written for one user needs to scale out with multi-tenant isolation, without multi-tenant code of your own. The generated code caches one agent per session and actor ID ([[2026-09-14 Building the Production Cage for Domain Agents]]). See [[Agent Sandboxing]].
- Memory options: none, short-term ("Context within a session") or long-term and short-term ("Persists across sessions"). Long-term memory runs as separate cloud infrastructure, asynchronous from the agent; the demo's memory resource lists the strategies SEMANTIC, USER_PREFERENCE, SUMMARIZATION and EPISODIC ([[2026-09-14 Building the Production Cage for Domain Agents]]). See [[Memory Engineering]].
- Earlier source (November 2025): Al Harris's [[Kiro]] spec agent built session persistence for an AgentCore agent as a custom S3 checkpointer and did not find AgentCore Memory through the AWS docs MCP; his steering doc `agentcore-langgraph-workflow.md` records how to deploy to AgentCore ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).

### Harness: an agent without code

- The harness type is a `harness.json` (name, model provider and ID, tools, skills, `"memory": {"mode": "managed"}`) plus a `system-prompt.md`, deployed with `agentcore deploy`: "at this point we don't have even any agentic code". Chambers's case for it: maybe 80% of agent development needs only a system prompt and MCP tools ([[2026-09-14 Building the Production Cage for Domain Agents]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-18-12.jpg]]

### Strands Agents SDK

- AWS's open-source agent framework, which Chambers calls "a model first framework" and uses in every demo: `Agent` plus a `@tool` decorator, tools from `strands_tools` (`calculator`, `file_read`, `file_write`), `FileSessionManager` to rehydrate conversation history across restarts, and conversation managers such as `NullConversationManager`. The framework runs the agent loop ([[2026-09-14 Building the Production Cage for Domain Agents]]).

## Relationships

- Demoed by [[Mike Chambers]] (AWS), who writes his agents in [[Kiro]] ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- Inference: a hosted harness in the same family as [[Claude Managed Agents]] and Google's remote [[Antigravity]] agents ([[2026-09-14 Agents Without Code]]): loop, state, memory and sandbox run as a service, and the builder supplies prompt, tools and skills.

## Open Questions

- Only vendor sources describe it; no independent account of cost, isolation strength or memory quality is in the wiki ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- The isolation mechanism behind "multi-tenant isolation" is not stated in the talk ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- The CLI default model is Sonnet 4.5 while the harness file uses Sonnet 4.6, in the same talk ([[2026-09-14 Building the Production Cage for Domain Agents]]).
