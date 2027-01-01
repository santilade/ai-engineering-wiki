---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/web/langchain-memory-overview]]", "[[raw/software-factories/web/langgraph-workflows-and-agents]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]", "[[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]"]
related: ["[[LangChain]]", "[[LangGraph]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Software Factory]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 LangChain Memory Overview]]", "[[2026-11-30 LangGraph Workflows and Agents]]", "[[LangChain Deep Agents]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[Agent Observability]]", "[[Braintrust]]", "[[Langfuse]]", "[[Arize Phoenix]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]", "[[Error Analysis]]", "[[2026-10-08 Giving AI Agents Memory That Learns]]", "[[2026-07-25 Evals-Driven Development for a Mental Health AI Coach]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, observability, tools, evals]
aliases: []
---

LangSmith is [[LangChain]]'s tracing, observability and evaluation platform ([[2026-11-30 LangGraph Workflows and Agents]]) ([[2026-11-30 Evaluation Engineering Research]]). In the sources it appears as the default tracer for LangGraph agents and as a reference for the offline vs online eval split ([[2026-11-30 Evaluation Engineering Research]]).

## Details

- Recommended for tracing [[LangGraph]] workflow and agent patterns ([[2026-11-30 LangGraph Workflows and Agents]]).
- LangChain recommends tracing token usage first (with LangSmith) and having evaluation to test whether a context engineering change helps ([[2025-07-02 LangChain Context Engineering for Agents]]).
- A LangSmith Dataset can store episodic memory (examples) ([[2026-11-30 LangChain Memory Overview]]).
- Splits offline evals (curated datasets with reference outputs, before deploy) from online evals (live production traces, no references); online evals find issues, which become offline test cases ([[2026-11-30 Evaluation Engineering Research]]).
- Online evaluators can be filtered and sampled (for example 10% of traces) with a weekly cost cap ([[2026-11-30 Evaluation Engineering Research]]).
- Supports few-shot [[LLM-as-Judge]] calibration from human corrections ([[2026-11-30 Evaluation Engineering Research]]).
- A 2026 governance paper (secondary) lists LangSmith with online evals, next to Datadog ([[2026-11-30 Evaluation Engineering Research]]).
- Anthropic's eval guide lists it among eval frameworks with Harbor, Braintrust, [[Langfuse]] and [[Arize Phoenix]]/AX, noting that frameworks are only as good as the tasks run through them ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Matt Pocock's software-factory skill lists it as one LLM-tracing option for factory observability, with Langfuse, Phoenix and Braintrust ([[2026-11-27 Matt Pocock Skills Repository]]).

- LangSmith Engine (July 2026, vendor description): "Build an agentic system to regularly mine your traces for issues and make evals from them". It reads any volume of trace data, finds issues, searches agentically, generates evals and prepares datasets; the demo issue "Agent stuck in retriever tool-call loop, hitting max_iterations" links about 20 traces from one week, with actions to create an evaluator and copy a fix, and "Engine proposed 3 examples" ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). Presented by [[Vivek Trivedy]].

- [[Lyft]] (July 2026) traces its LangGraph customer-support agents in LangSmith and routes failed traces by rule into an annotation queue where PMs and QA label failure modes ([[2026-07-19 Build Evals That Actually Matter]]).
- Context Hub (July 2026, vendor description): a remote store of an agent's AGENTS.md, SKILL.md, policies and rules that the agent loads at the start of each run and that LangSmith Engine updates from trace signal (detect, diagnose, fix, evaluate) ([[2026-10-08 Giving AI Agents Memory That Learns]]).
- Clinician review queue (SonderMind, World's Fair 2026): a clinical SME annotates production conversations in a LangSmith annotation queue (`flag_for_eval`, `eval_type`, `expected_observation`, `turn_index`, note), and a script exports the annotations as typed evals ([[2026-07-25 Evals-Driven Development for a Mental Health AI Coach]]).

## Relationships

- Product of [[LangChain]]; traces [[LangGraph]] agents.
- Tool for [[Evaluation Engineering]] (offline and online evals) and [[LLM-as-Judge]] calibration.
- See also: [[Error Analysis]].
