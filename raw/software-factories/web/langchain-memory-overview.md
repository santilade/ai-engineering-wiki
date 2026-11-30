# Memory overview

- URL: https://docs.langchain.com/oss/python/concepts/memory
- Author / org: LangChain documentation (Docs by LangChain, LangGraph/LangChain OSS); no individual author stated
- Published: not stated (page metadata dateModified 2026-11-13)
- Fetched: 2026-11-29

## Key points
- Memory is a system that remembers information about previous interactions. For agents it lets them remember interactions, learn from feedback and adapt to user preferences; it becomes essential as tasks grow complex.
- The guide splits memory by recall scope: short-term (thread-scoped) and long-term (across sessions and threads).
- Short-term memory tracks the ongoing conversation within a session (thread). LangGraph keeps it in agent state, persisted by a checkpointer so a thread can resume; state can include history, uploaded files, retrieved documents and generated artifacts, separated per thread.
- Conversation history is the most common short-term memory. A full history may not fit in the window (irrecoverable error); even when it fits, models perform poorly over long contexts, get distracted by stale or off-topic content, and are slower and costlier. Applications benefit from removing or forgetting stale information.
- Long-term memory stores user-specific or application-level data across sessions, can be recalled at any time in any thread, and is scoped to custom namespaces. LangGraph provides stores for it.
- Long-term memory has no one-size-fits-all solution. Two framing questions: what type of memory, and when to update it.
- Memory types, mapped from human memory (citing the CoALA paper): semantic = facts (agent: facts about a user); episodic = experiences (agent: past agent actions); procedural = instructions (agent: system prompt).
- Semantic memory (facts and concepts) is often used for personalization. It differs from "semantic search", which is a retrieval method.
- Semantic memory as a profile: one continuously updated JSON document; the model must regenerate or patch it each time, which gets error-prone as it grows.
- Semantic memory as a collection: many narrowly scoped documents, easier to generate and less likely to lose information, so higher recall downstream; but the model must delete/update items (some over-insert, some over-update), search becomes harder, and relationships between memories may be lost.
- Episodic memory recalls past events or actions, often to remember how to do a task. It is often implemented as few-shot example prompting; the challenge is selecting the most relevant examples. A LangSmith Dataset is an alternative store.
- Procedural memory holds rules for performing tasks. Agents rarely modify weights or code but more often modify their own prompts, e.g. via "Reflection" or meta-prompting on current instructions plus recent conversations or feedback. Example: a Tweet generator whose summarization prompt was refined from user critiques.
- Writing memories in the hot path (during runtime): memories are available immediately and users can be told when they are saved; but it can add complexity (a new tool to decide what to save), adds latency, and splits the agent's attention, which can affect memory quantity and quality. ChatGPT uses a tool to upsert memories as content strings.
- Writing memories in the background: no latency in the main app, memory logic separated from app logic, more focused work, flexible timing; but write frequency matters (stale context for other threads) and triggers must be chosen (time period with rescheduling, cron, or manual triggers).
- Storage: LangGraph stores long-term memories as JSON documents under a namespace (like a folder, often including user or org IDs) and a key (like a file name), enabling hierarchy; cross-namespace search uses content filters, and the store supports semantic search.
- Example code uses InMemoryStore; a DB-backed store is advised for production.

## Quotes
- "Memory is a system that remembers information about previous interactions."
- "Memories are scoped to any custom namespace, not just within a single thread ID."
- "Long-term memory is a complex challenge without a one-size-fits-all solution."
- "In practice, it is fairly uncommon for agents to modify their model weights or rewrite their code. However, it is more common for agents to modify their own prompts."
- "It’s easier for an LLM to generate new objects for new information than reconcile new information with an existing profile."
- "Finally, the agent must multitask between memory creation and its other responsibilities, potentially affecting the quantity and quality of memories created."
- "Creating memories as a separate background task offers several advantages."
