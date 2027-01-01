---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/langchain-memory-overview]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/langgraph-workflows-and-agents]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]", "[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]"]
related: ["[[LangGraph]]", "[[LangSmith]]", "[[LangChain Deep Agents]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Orchestration Engineering]]", "[[Graph Engineering]]", "[[Evaluation Engineering]]", "[[Multi-Agent Systems]]", "[[Cognition]]", "[[OpenAI Agents SDK]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-11-30 LangChain Memory Overview]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 LangGraph Workflows and Agents]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[Durable Execution]]", "[[Context Compaction]]", "[[Context Failure Modes]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Oracle]]", "[[2026-09-14 Agents Without Code]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Lance Martin]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[Agent Observability]]", "[[Continual Learning]]", "[[2026-05-08 Agentic Search for Context Engineering]]", "[[Elastic]]", "[[Bitter Lesson]]", "[[Fine-Tuning]]", "[[Self-Improvement Loop]]", "[[Harvey]]", "[[2026-10-08 Giving AI Agents Memory That Learns]]", "[[2026-10-19 The Model Swap Workshop]]", "[[2026-07-24 Everything Is a Rollout]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, llm-agents, evals]
aliases: []
---

LangChain is a company and open-source framework for LLM applications. It publishes [[LangGraph]], [[LangSmith]], LangMem and [[LangChain Deep Agents]], plus guides on context engineering, memory and multi-agent design ([[2025-07-02 LangChain Context Engineering for Agents]]; [[2026-11-30 LangChain Memory Overview]]; [[2026-11-30 Orchestration Engineering Research]]).

## Details

- Its blog groups context engineering into write, select, compress and isolate, and maps each to LangGraph features ([[2025-07-02 LangChain Context Engineering for Agents]]).
- Its docs define memory scopes (short-term per thread, long-term across sessions) and types (semantic, episodic, procedural) ([[2026-11-30 LangChain Memory Overview]]).
- Its docs build the standard workflow and agent patterns in LangGraph ([[2026-11-30 LangGraph Workflows and Agents]]).
- Harrison Chase (2025-04): workflows vs agents is a spectrum; most "agent frameworks" (for example the OpenAI Agents SDK) are agent abstractions, not orchestration layers; controlling the context at each step is a framework's core job ([[2026-11-30 Graph Engineering Research]]).
- Sydney Runkle (2026-01-14) names four multi-agent building blocks: subagents, skills, handoffs and router. On a repeat request, skills and handoffs saved 40% of model calls, router 25%, subagents 0%; on a three-domain query subagents used about 9K tokens vs 15K for skills ([[2026-11-30 Orchestration Engineering Research]]).
- "Many agentic tasks are best handled by a single agent with well-designed tools" ([[2026-11-30 Orchestration Engineering Research]]).
- Deep Agents (July 2025) packages planning, a filesystem, subagents through a `task` tool ("context quarantine") and detailed prompts ([[2026-11-30 Orchestration Engineering Research]]).
- State of Agent Engineering survey (1,300+ respondents, November-December 2025): 89% use observability, 52% use evals ([[2026-11-30 Evaluation Engineering Research]]).
- In a vendor comparison it argues Temporal's determinism forces workarounds for non-deterministic LLM behavior; Temporal answers that only orchestration code must be deterministic ([[2026-11-30 Graph Engineering Research]]).

- LangChain OracleDB integration (`OracleVS`) inserts into, searches and retrieves from Oracle's in-database vector store; used in [[Oracle]]'s 2026 agent-harness workshop ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

- Re-architected Open Deep Research three times in a year, one of [[Philipp Schmid]]'s bitter-lesson examples (slide, July 2026) ([[2026-09-14 Agents Without Code]]).

- Trace mining (World's Fair, July 2026): its applied research team sends agents to read other agents' traces, judges traces with open models (work with Harvey on the LAB legal benchmark, about 100x cheaper than frontier judges, vendor-reported), offers fine-tuning of open models as a service and sells the loop as [[LangSmith]] Engine ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).
- Agentic-search workshop on LangChain ([[Elastic]], April 2026): the `@tool` decorator turns a function's name and docstring into the tool name and description; a built-in shell tool with no safeguards by default (use a sandbox); boilerplate for a skill-loading tool and skill middleware ([[2026-05-08 Agentic Search for Context Engineering]]).

- LangChain v1 agent with middleware logging tool calls, used to compare GPT-5.5, Kimi K2.6, DeepSeek V4 Flash and Mistral Large 3 on a travel-planning task (Pamela Fox, June 2026) ([[2026-10-19 The Model Swap Workshop]]).
- Deep Agents and LangChain sandboxes integrated into [[Harbor]] (Alex Shaw, July 2026) ([[2026-07-24 Everything Is a Rollout]]).

## Relationships

- Makes [[LangGraph]] (graph runtime), [[LangSmith]] (tracing and evals) and [[LangChain Deep Agents]] (coding-agent harness) ([[2025-07-02 LangChain Context Engineering for Agents]]; [[2026-11-30 Harness Engineering Research]]).
- [[Lance Martin]] was on its early team before joining [[Anthropic]] ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Repeats [[Cognition]]'s view that context engineering is the #1 job of agent engineers ([[2025-07-02 LangChain Context Engineering for Agents]]).
- [[Vivek Trivedy]] leads applied research ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).
- See also: [[Bitter Lesson]], [[Fine-Tuning]], [[Self-Improvement Loop]].
