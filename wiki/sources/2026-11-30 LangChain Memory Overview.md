---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/langchain-memory-overview]]"]
related: ["[[LangChain]]", "[[LangGraph]]", "[[LangSmith]]", "[[Memory Engineering]]", "[[Context Rot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, memory, langgraph]
---

LangChain OSS documentation page on agent memory (no author, no publication date; page metadata dateModified 2026-11-13): short-term vs long-term memory, semantic/episodic/procedural types, profile vs collection storage, and hot-path vs background writing ([[raw/software-factories/web/langchain-memory-overview]]).

## Key Points

### Scope
- Memory is a system that remembers information about previous interactions; for agents it lets them remember, learn from feedback and adapt to user preferences ([[Memory Engineering|Agent Memory]]) ([[raw/software-factories/web/langchain-memory-overview]]).
- Short-term (thread-scoped) memory tracks the ongoing conversation; [[LangGraph]] keeps it in agent state persisted by a checkpointer so a thread can resume; state can hold history, uploaded files, retrieved documents and artifacts, separated per thread ([[raw/software-factories/web/langchain-memory-overview]]).
- Full history may not fit (irrecoverable error); even when it fits, models do poorly over long contexts, get distracted by stale content, and are slower and costlier ([[Context Rot]]), so applications benefit from forgetting stale information ([[raw/software-factories/web/langchain-memory-overview]]).
- Long-term memory stores user or application data across sessions, recalled in any thread, scoped to custom namespaces; LangGraph provides stores for it; there is no one-size-fits-all solution ([[raw/software-factories/web/langchain-memory-overview]]).

### Memory types (from the CoALA paper)

| Type | Human | Agent |
|---|---|---|
| Semantic | Facts | Facts about a user |
| Episodic | Experiences | Past agent actions |
| Procedural | Instructions | System prompt |

([[raw/software-factories/web/langchain-memory-overview]])

- Semantic memory (facts and concepts) is often used for personalization; it differs from "semantic search", a retrieval method ([[raw/software-factories/web/langchain-memory-overview]]).
- Profile: one continuously updated JSON document the model must regenerate or patch, error-prone as it grows ([[raw/software-factories/web/langchain-memory-overview]]).
- Collection: many narrow documents, easier to generate and less lossy (higher recall), but the model must delete/update items (some over-insert, some over-update), search gets harder and relationships may be lost ([[raw/software-factories/web/langchain-memory-overview]]).
- Episodic memory recalls past events, often to remember how to do a task; often implemented as few-shot prompting, with the challenge of picking relevant examples; a [[LangSmith]] Dataset is an alternative store ([[raw/software-factories/web/langchain-memory-overview]]).
- Procedural memory holds rules; agents rarely change weights or code but often modify their own prompts via "Reflection" or meta-prompting on instructions plus recent feedback; example: a Tweet generator whose prompt was refined from user critiques ([[raw/software-factories/web/langchain-memory-overview]]).

### When to write
- Hot path (at runtime): memories available immediately, users can be told; but adds complexity (a tool to decide what to save), latency, and splits the agent's attention, affecting memory quantity and quality; ChatGPT upserts memories as content strings via a tool ([[raw/software-factories/web/langchain-memory-overview]]).
- Background: no latency, memory logic separate from app logic, flexible timing; but write frequency matters (stale context for other threads) and triggers must be chosen (time period, cron, manual) ([[raw/software-factories/web/langchain-memory-overview]]).

### Storage
- LangGraph stores long-term memories as JSON documents under a namespace (like a folder, often with user or org IDs) and a key (like a file name); cross-namespace search uses content filters; semantic search is supported; examples use InMemoryStore, a DB-backed store is advised for production ([[raw/software-factories/web/langchain-memory-overview]]).

## Entities

- [[LangChain]], [[LangGraph]], [[LangSmith]] ([[raw/software-factories/web/langchain-memory-overview]]).

## Concepts

- [[Memory Engineering|Agent Memory]], [[Context Rot]] ([[raw/software-factories/web/langchain-memory-overview]]).

## Notable Quotes

- "Long-term memory is a complex challenge without a one-size-fits-all solution." ([[raw/software-factories/web/langchain-memory-overview]])
- "In practice, it is fairly uncommon for agents to modify their model weights or rewrite their code. However, it is more common for agents to modify their own prompts." ([[raw/software-factories/web/langchain-memory-overview]])
- "It’s easier for an LLM to generate new objects for new information than reconcile new information with an existing profile." ([[raw/software-factories/web/langchain-memory-overview]])
