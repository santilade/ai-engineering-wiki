---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/langchain-context-engineering-for-agents]]"]
related: ["[[LangChain]]", "[[LangGraph]]", "[[LangSmith]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Context Compaction]]", "[[Multi-Agent Systems]]", "[[Retrieval-Augmented Generation]]", "[[Agent Instruction Files]]", "[[Andrej Karpathy]]", "[[Claude Code]]", "[[Cursor]]", "[[Cognition]]", "[[Anthropic]]", "[[Tool Engineering]]", "[[Context Rot]]", "[[OpenAI]]", "[[Philipp Schmid]]", "[[Tool Search]]", "[[Context Failure Modes]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Hybrid Search]]", "[[Graph RAG]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, memory, langgraph]
---

LangChain blog post (The LangChain Team, 2025-07-02) that groups context engineering strategies into four buckets (write, select, compress, isolate) and maps each to LangGraph features ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

## Key Points

### Framing
- [[Context Engineering]] is filling the context window with just the right information at each step of an agent's trajectory ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Analogy credited to [[Andrej Karpathy]]: the LLM is a CPU, the context window is RAM; context engineering curates what fits, as an operating system curates RAM ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Three context types: instructions (prompts, memories, few-shot examples, tool descriptions), knowledge (facts, memories), tools (feedback from tool calls) ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Long-running agents accumulate tokens, which can exceed the window, raise cost and latency, or degrade performance ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Drew Breunig's long-context failure modes: context poisoning, distraction, confusion and clash (parts of the context disagree) ([[Context Rot]]) ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- [[Cognition]] calls context engineering the #1 job of agent engineers; [[Anthropic]] says agents in conversations of hundreds of turns need careful context management ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

### Write (save context outside the window)
- Scratchpads persist information during a task (a file-writing tool or a runtime state field); Anthropic's multi-agent researcher saves its plan to Memory because context over 200,000 tokens is truncated ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Memories persist across sessions ([[Memory Engineering|Agent Memory]]): Reflexion (reflection after each turn) and Generative Agents (periodically synthesized memories) introduced the ideas; ChatGPT, [[Cursor]] and Windsurf auto-generate long-term memories ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

### Select (pull context in)
- Scratchpad selection: read via a tool call, or the developer exposes chosen state fields each step ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Memory types: episodic (few-shot examples), procedural (instructions), semantic (facts); code agents always load a narrow set of files: [[Claude Code]] uses CLAUDE.md, Cursor and Windsurf use rules files ([[Agent Instruction Files]]) ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Selecting from large memory sets is hard even with embeddings and knowledge graphs; Simon Willison's example: ChatGPT injected Willison's remembered location into a requested image, so the context window felt like it no longer belonged to the user ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Tools ([[Tool Engineering|Agent Tool Design]]): overlapping tool descriptions confuse models; RAG over tool descriptions fetches only relevant tools, with papers reporting a 3-fold improvement in tool selection accuracy ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Knowledge ([[Retrieval-Augmented Generation]]): code agents are large-scale production examples; Windsurf's Varun says embedding search becomes unreliable as codebases grow, so they combine grep/file search, knowledge-graph retrieval and re-ranking ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

### Compress (keep only needed tokens)
- [[Context Compaction|Summarization]]: Claude Code runs auto-compact after 95% of the window, summarizing the whole trajectory; recursive or hierarchical summarization are options; summarization can also post-process heavy tool calls or shrink agent-to-agent hand-offs (Cognition uses a fine-tuned model) ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Trimming: prune by heuristics (drop older messages) or trained pruners such as Provence ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

### Isolate (split context)
- [[Multi-Agent Systems]] (OpenAI Swarm, separation of concerns) give each agent its own tools, instructions and window; Anthropic's researcher found isolated subagents outperformed a single agent, but multi-agent costs up to 15x more tokens than chat and needs careful coordination ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- Environments: Hugging Face's CodeAgent runs code in a sandbox and passes back only selected results, suiting heavy objects like images or audio ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- State: a runtime state schema exposes one field (for example messages) to the LLM and keeps others for selective use ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

### Tooling
- First have tracing to see token usage ([[LangSmith]]) and evaluation to test whether a change helps ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).
- [[LangGraph]] mapping: checkpointed thread-scoped short-term memory as scratchpad; long-term memory across sessions plus LangMem; per-node state access; Bigtool for semantic tool search; summarize/trim utilities; state schemas, sandboxes (E2B, Pyodide), supervisor and swarm libraries ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

## Entities

- [[LangChain]], [[LangGraph]], [[LangSmith]], [[Andrej Karpathy]], [[Claude Code]], [[Cursor]], [[Cognition]], [[Anthropic]]; Windsurf, Drew Breunig, Simon Willison, Hugging Face in passing ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

## Concepts

- [[Context Engineering]], [[Memory Engineering|Agent Memory]], [[Context Compaction]], [[Multi-Agent Systems]], [[Retrieval-Augmented Generation]], [[Agent Instruction Files]], [[Tool Engineering|Agent Tool Design]], [[Context Rot]] ([[raw/software-factories/web/langchain-context-engineering-for-agents]]).

## Notable Quotes

- "Writing context means saving it outside the context window to help an agent perform a task." ([[raw/software-factories/web/langchain-context-engineering-for-agents]])
- "Compressing context involves retaining only the tokens required to perform a task." ([[raw/software-factories/web/langchain-context-engineering-for-agents]])
- "Isolating context involves splitting it up to help an agent perform a task." ([[raw/software-factories/web/langchain-context-engineering-for-agents]])
