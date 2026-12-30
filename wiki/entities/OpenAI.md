---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[Codex]]", "[[OpenAI Agents SDK]]", "[[Harness Engineering]]", "[[Orchestration Engineering]]", "[[Graph Engineering]]", "[[Validation Engineering]]", "[[Evaluation Engineering]]", "[[Human-in-the-Loop]]", "[[Agent Benchmarks]]", "[[Multi-Agent Systems]]", "[[Anthropic]]", "[[Cognition]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[Agentic AI Foundation]]", "[[Agent Instruction Files]]", "[[Automatic Prompt Optimization]]", "[[Worktree Isolation]]", "[[Sampled Review]]", "[[Progressive Disclosure]]", "[[Prompt Caching]]", "[[Context Engineering]]", "[[Factory Metrics]]", "[[Context Rot]]", "[[Structured Outputs]]", "[[Gardening Loops]]", "[[Encode Lessons in Structure]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[Responses API]]", "[[Abhishek Bhardwaj]]", "[[2026-07-13 From Fork to Fleet]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-labs, llm-agents]
aliases: []
---

OpenAI is the AI company that makes [[Codex]] and the [[OpenAI Agents SDK]]. Its 2026-02 post on harness engineering reports building an internal product with Codex writing all the code ([[2026-02-11 OpenAI Harness Engineering]]).

## Details

- Ran a five-month internal experiment that built an internal beta product with 0 lines of manually written code; Codex wrote it ([[2026-02-11 OpenAI Harness Engineering]]). The post is by Ryan Lopopolo, Member of the Technical Staff ([[2026-02-11 OpenAI Harness Engineering]]).
- Orchestration guidance: "Start with one agent whenever you can"; the core choice is "who owns the reply" (handoffs vs agents-as-tools); "Splitting too early creates more prompts, more traces, and more approval surfaces" ([[2026-11-30 Orchestration Engineering Research]]).
- Guardrails and human review guide: for high-risk workflows, a separate reviewer, approval pauses, and "fail closed when review is unavailable" ([[2026-11-30 Validation Engineering Research]]).
- Agent Builder (2025-10-06) was a visual node canvas (Agent, Guardrails, MCP, If/else, While, Human approval and other nodes); OpenAI deprecated it and scheduled shutdown for 2026-11-30, with no replacement named ([[2026-11-30 Graph Engineering Research]]).
- Evals ([[2026-11-30 Evaluation Engineering Research]]):
  - stopped reporting SWE-bench Verified on 2026-02-23;
  - published GDPval and "Why language models hallucinate" (September 2025);
  - agreed to acquire Promptfoo (2026-03-09);
  - its hosted Evals product shuts down on 2026-11-30.
- OpenAI Swarm is named by [[Cognition]] as a library pushing multi-agent architectures ([[2025-06-12 Don't Build Multi-Agents]]) and by LangChain as an example of context isolation through multiple agents ([[2025-07-02 LangChain Context Engineering for Agents]]).
- Cited by [[Laurie Voss]] (October 2026, slides): "Humans may review pull requests, but aren't required to" (OpenAI's review policy), and Sean Grove of OpenAI (AI Engineer World's Fair 2025): "Whoever writes the spec ... is now the programmer" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Voss's earlier talk (July 2026) reads the zero-human-code experiment as review moved, not deleted: Codex reviews its own changes and calls more agents to review the reviews; the app boots per change so Codex can run a copy and check the UI; the logging stack is exposed to the agent; for a while humans spent every Friday cleaning up AI slop by hand until agents were trained to do it. He notes OpenAI did not say what the product does or release it with "this is how you should do it", which "suggests ... there are still holes in that strategy". He also cites CriticGPT (2024), a model trained to catch bugs in model-written code whose signal is now built into the models ([[2026-09-30 The Death of the Code Review]]).

- [[Dominik Kundel]] (July 2026): the [[Responses API]] (2025) is the agentic successor to Chat Completions; OpenAI worked with Ollama, LM Studio, Nvidia and others on an Open Responses schema with a governance body. It added WebSocket mode after GPT-5.3-Codex-Spark on Cerebras (over 1,000 tokens per second) made the network the bottleneck. OpenAI built its own open-source Windows sandbox for Codex (article by David Wiesen, 13 May 2026) and an auto-review mode partly because its own security team disliked full access ([[2026-08-10 How Codex Works]]).
- [[Abhishek Bhardwaj]] (July 2026), on OpenAI's RL and agent infrastructure team, describes the sandboxes behind RL training and behind ChatGPT and Codex web: research sandboxes optimize for throughput and must stop generated code from gaining root or reward hacking; product sandboxes optimize for latency and protect user data. He recommends microVMs, disk snapshots (incremental, block-level) and warm pools plus memory-snapshot restore for fast creation ([[2026-07-13 From Fork to Fleet]]). See [[Agent Sandboxing]], [[Sandbox Persistence]].

## Relationships

- Makes [[Codex]], the [[Responses API]] and the [[OpenAI Agents SDK]] ([[2026-11-30 Orchestration Engineering Research]]).
- Its harness-engineering post is a primary source for [[Harness Engineering]] ([[2026-02-11 OpenAI Harness Engineering]]).
- Agent Builder's shutdown is evidence for the research notes' inference that agent graphs moved from canvases into code ([[2026-11-30 Graph Engineering Research]]). See [[Graph Engineering]].
