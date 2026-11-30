# Context Engineering

- URL: https://www.langchain.com/blog/context-engineering-for-agents (old URL https://blog.langchain.com/context-engineering-for-agents/ redirects here)
- Author / org: The LangChain Team (LangChain)
- Published: 2025-07-02
- Fetched: 2026-11-29

## Key points
- Agents need context to perform tasks. Context engineering is filling the context window with just the right information at each step of an agent's trajectory. The post groups strategies into write, select, compress and isolate, and maps them to LangGraph.
- Analogy credited to Karpathy: the LLM is a CPU and the context window is RAM, the model's limited working memory. Context engineering curates what fits, as an operating system curates RAM.
- Context engineering is an umbrella over three context types: instructions (prompts, memories, few-shot examples, tool descriptions), knowledge (facts, memories) and tools (feedback from tool calls).
- Agents interleave LLM calls and tool calls on long-running tasks, so tokens accumulate. This can exceed the window, raise cost/latency, or degrade performance.
- Drew Breunig's failure modes of long context: context poisoning, distraction, confusion and clash.
- Cognition calls context engineering effectively the #1 job of engineers building agents; Anthropic says agents in conversations of hundreds of turns need careful context management.
- Write: save context outside the window. Scratchpads persist information during a task (a tool that writes a file, or a field in runtime state); Anthropic's multi-agent researcher saves its plan to Memory because context over 200,000 tokens is truncated.
- Write: memories persist across sessions. Reflexion (reflection after each turn) and Generative Agents (periodically synthesized memories) introduced the ideas; ChatGPT, Cursor and Windsurf auto-generate long-term memories.
- Select: pull context into the window. Scratchpad selection depends on implementation: read via a tool call, or the developer chooses which state fields to expose each step.
- Select memories: episodic (few-shot examples of desired behavior), procedural (instructions to steer behavior), semantic (task-relevant facts). Code agents always load a narrow set of files: Claude Code uses CLAUDE.md, Cursor and Windsurf use rules files.
- Selecting from large memory collections is harder; embeddings and knowledge graphs help but selection is still challenging. Simon Willison's example: ChatGPT injected his remembered location into a requested image, making users feel the context window no longer belongs to them.
- Select tools: too many overlapping tool descriptions confuse models; RAG over tool descriptions fetches only relevant tools, and recent papers report a 3-fold improvement in tool selection accuracy.
- Select knowledge: RAG is a central challenge; code agents are large-scale production examples. Windsurf's Varun: embedding search becomes unreliable as codebases grow, so they combine grep/file search, knowledge-graph retrieval and re-ranking.
- Compress: retain only the tokens required. Claude Code runs auto-compact after 95% of the window, summarizing the full trajectory; recursive or hierarchical summarization are options. Summarization can also post-process token-heavy tool calls or reduce tokens at agent-agent hand-offs (Cognition uses a fine-tuned model for this).
- Compress via trimming: filter or "prune" context with heuristics (dropping older messages) or trained pruners such as Provence.
- Isolate: split context up. Multi-agent systems (OpenAI Swarm, separation of concerns) give each agent its own tools, instructions and window. Anthropic's researcher found isolated-context subagents outperformed a single agent, but multi-agent costs up to 15x more tokens than chat and needs careful planning and coordination.
- Isolate with environments: Hugging Face's CodeAgent runs generated code in a sandbox and passes only selected results back, which suits token-heavy objects like images or audio.
- Isolate with state: a runtime state schema can expose one field (e.g. messages) to the LLM and keep other fields for selective use.
- Before applying these, have tracing/observability to see token usage (LangSmith) and evaluation to test whether a change helps or hurts.
- LangGraph mapping: checkpointed thread-scoped short-term memory as scratchpad; long-term memory across sessions (files or collections) plus LangMem; per-node state access; Bigtool for semantic tool search; summarize/trim utilities and summarization nodes; state schemas, sandboxes (E2B, Pyodide), supervisor and swarm libraries.

## Quotes
- "Agents need context to perform tasks."
- "Context engineering is the art and science of filling the context window with just the right information at each step of an agent’s trajectory."
- "Writing context means saving it outside the context window to help an agent perform a task."
- "Selecting context means pulling it into the context window to help an agent perform a task."
- "Compressing context involves retaining only the tokens required to perform a task."
- "Isolating context involves splitting it up to help an agent perform a task."
- "Context Clash: When parts of the context disagree"
