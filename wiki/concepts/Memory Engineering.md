---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/langchain-memory-overview]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/web/anthropic-prompting-best-practices]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]"]
related: ["[[AI Engineering Disciplines]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Offline Memory Consolidation]]", "[[Letta]]", "[[LLM Wiki]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Prompt Injection]]", "[[Long-Running Agents]]", "[[Claude Code]]", "[[Google ADK]]", "[[LangGraph]]", "[[LangChain]]", "[[Anthropic]]", "[[Simon Willison]]", "[[pstack]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Memory Engineering Research]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2026-11-30 LangChain Memory Overview]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[LangSmith]]", "[[OpenAI Agents SDK]]", "[[Cursor]]", "[[Hermes Agent]]", "[[Durable Execution]]", "[[Ontology Engineering]]", "[[Code Mode]]", "[[Harness Engineering]]", "[[Agent Benchmarks]]", "[[Retrospective Loop]]", "[[Loop Engineering]]", "[[Context Graphs]]", "[[Tool Engineering]]", "[[Thariq Shihipar]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Bash Is All You Need]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Case Harness]]", "[[2026-05-18 Build Agents That Run for Hours]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Agent Memory, Long-Term Memory, Structured Note-Taking]
---

Deciding what an agent keeps at the end of a session, where it keeps it, how it finds it again and when it deletes it. It is discipline 04 of the [[AI Engineering Disciplines]] map, where memory is "context over time" ([[2026-11-03 AI Engineering Disciplines Deck]]). In 2025-2026 memory moved into products and APIs, and the evidence suggests plain files plus search work as well as specialized stores ([[2026-11-30 Memory Engineering Research]]).

## Explanation

### The deck's definition

- Definition: memory is context over time. Select what to keep at the end of a session, where to keep it, how to find it again and when to delete it. Usually a tool reads it back into the context ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question: "What must the model know in the next session?" Analogy: a good waiter's notebook holds your usual order, not every word you said ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Memory controls what the system writes; context controls what it reads back. "They are two sides of one window" ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Taxonomies

- Anthropic (Lance Martin, "The components of agent memory", 2026-11-06) gives four layers: transcripts (a searchable event log), memory notes (rules, verified facts, tagged events written by the agent), memory representations (structured artifacts such as linked wikis) and injected context (a small layer loaded at every session start). It excludes weight changes, in-context learning and compaction ([[2026-11-30 Memory Engineering Research]]).
- The survey "Memory in the Age of AI Agents" (Hu et al., December 2025) classifies memory by form (token-level, parametric, latent), function (factual, experiential, working) and dynamics (formation, evolution, retrieval) ([[2026-11-30 Memory Engineering Research]]).
- [[Google ADK]] tiers: working context, session (durable event log), memory (searchable, cross-session) and artifacts (large named files) ([[2026-11-30 Memory Engineering Research]]).
- [[LangChain]]: short-term (thread) memory vs long-term (cross-session, namespaced) memory, and three types from CoALA: semantic (facts), episodic (past actions and examples) and procedural (instructions and system prompt) ([[2026-11-30 LangChain Memory Overview]]; [[2025-07-02 LangChain Context Engineering for Agents]]).
- LangChain design choices: a profile (one JSON document, error-prone as it grows) vs a collection (many narrow documents, higher recall, harder updates); hot-path writes (immediate, but add latency) vs background writes (no latency, but staleness) ([[2026-11-30 LangChain Memory Overview]]).

### Products and APIs

- ChatGPT added chat-history reference (April 2025) and later project-only memory; Claude memory reached Team and Enterprise on 2025-09-11 and Pro and Max on 2025-10-23. The Anthropic memory tool (2025-09-29) is a client-side file directory under `/memories` whose storage the developer owns. Vertex AI Memory Bank extracts memories asynchronously into topics ([[2026-11-30 Memory Engineering Research]]).
- [[Claude Code]] has CLAUDE.md (written by the user, loaded every session) and auto memory (notes Claude writes from corrections, with the first 200 lines or 25 KB of `MEMORY.md` loaded) ([[2026-11-30 Memory Engineering Research]]).
- No memory-specific standard exists; memory rides on [[Agent Instruction Files]] and [[Agent Skills]]. The notes infer that the file system is the de facto interchange format ([[2026-11-30 Memory Engineering Research]]).

### Techniques

- Tell the agent what memory is for, not how to use it: a prescriptive "record only failures" rule cut gains for strong models, while weak models needed an explicit "read memory and test it" instruction ([[2026-11-30 Memory Engineering Research]]).
- Check memory first; keep the always-loaded layer small; store salient facts that cannot be derived; use transcript search as the base with curated representations on top; keep one writer per page; consolidate offline (see [[Offline Memory Consolidation]]); model time explicitly; scope memory per project; cap sizes, expire entries and strip sensitive data ([[2026-11-30 Memory Engineering Research]]).
- Structured note-taking: the agent writes notes outside the window (to-do lists, NOTES.md) and reads them back ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- Agents rarely change their weights or code but often edit their own prompts, which is procedural memory through reflection ([[2026-11-30 LangChain Memory Overview]]).

## Examples

- Deck, a personal assistant over three sessions: Monday "Always give me temperatures in Celsius" saves "prefers Celsius"; Wednesday "My flight to Lisbon is on the 14th" saves "trip, Lisbon, Oct 14" and nothing else; Friday "What is the weather for my trip?" is answered in °C for Lisbon on Oct 14 without questions ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Pokémon: Claude keeps tallies, maps and strategy notes across context resets ([[2025-09-29 Effective Context Engineering for AI Agents]]). An older model wrote 413 files in 225 folders and earned one badge; a newer one kept about 10 files and a `global.md` dashboard and earned four ([[2026-11-30 Memory Engineering Research]]).
- Anthropic's numbers (vendor-run): on a database task, memory raised Opus 5.5 from 0.655 to 0.838 and Opus 4.7 from 0.383 to 0.700, but Sonnet 4.6 only from 0.330 to 0.364 (0.641 with refined prompting). On ~350,000 files, wiki plus search reached 61% vs 53% for search alone and saved ~20,000 tokens per question ([[2026-11-30 Memory Engineering Research]]).
- Shared writers: several agents writing to one table lost 41 of 57 facts; one agent per page quoting verbatim kept all 57 ([[2026-11-30 Memory Engineering Research]]).
- "Files are enough": a [[Letta]] filesystem agent scored 74.0% on LoCoMo vs Mem0's reported 68.5% ([[2026-11-30 Memory Engineering Research]]).
- Anthropic's research lead agent saves its plan to memory because context beyond 200,000 tokens is truncated ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- Anthropic's long-running coding harness uses `claude-progress.txt` plus git history as cross-session memory ([[2025-11-26 Effective Harnesses for Long-Running Agents]]); the prompting guide suggests JSON for structured state, text for progress notes and git as log and checkpoint ([[2026-11-30 Claude Prompting Best Practices]]).
- ChatGPT, Cursor and Windsurf auto-generate memories; selection can go wrong, as when ChatGPT injected [[Simon Willison]]'s location into an image ([[2025-07-02 LangChain Context Engineering for Agents]]).
- [[pstack]]'s recall skill rebuilds recent context on a topic from past chats into a current-state brief, a form of cross-session memory ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- In the [[Claude Agent SDK]], [[Thariq Shihipar]] would "just create like a memories folder or something and tell it to write memories there"; Anthropic's memory tool also works on the file system ([[2026-01-05 Claude Agent SDK Workshop]]).
- Speaker notes on the workshop's resources slide: "The model is already good at leaving notes for its future self ... but for checking things off a list we recommend a structured format, like a JSON file" ([[2026-01-05 Claude Agent SDK Workshop]]).
- Warp's factory primitives put an agent data plane under the factory (artifacts, Warp Drive, skills, memory, knowledge bases, rules), "something that lets agents remember what they've done, learn, improve over time" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- [[Case Harness|Case]] keeps memory as markdown files, one general and one per framework (Next.js, TanStack Start); its retro agent routes each lesson to a file, and the user can add feedback; pruning is planned ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- Breadcrumbs for later sessions ([[Anthropic]] Applied AI, May 2026): prompt the harness to write learnings and state to a JSON file (the model overwrites JSON less than markdown), a timestamped log of tried, evaluated, bug found, fix implemented, worked, plus live high-level docs of the file structure; "those two files ... are more than enough for Claude Code and a human to come in and start iterating". Claude Code also gained auto memory that saves "little things as it goes" ([[2026-05-18 Build Agents That Run for Hours]]).

## Related Ideas

- [[Context Engineering]]: the read side of the same window ([[2026-11-03 AI Engineering Disciplines Deck]]).
- [[Context Compaction]]: memory preserves what compaction would lose ([[2026-11-30 Memory Engineering Research]]).
- [[LLM Wiki]]: a linked wiki is one form of Anthropic's "memory representations" layer ([[2026-11-30 Memory Engineering Research]]).
- [[Prompt Injection]]: memory poisoning and path traversal (`/memories/../../secrets.env`) are memory failure modes ([[2026-11-30 Memory Engineering Research]]).
- [[Long-Running Agents]] depend on memory in files and git to cross context windows ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).

## Open Questions

- Deck vs research notes: the deck says "Usually, a tool reads it back into the context"; in Anthropic's four-layer model and in Claude Code, part of memory (the injected layer, CLAUDE.md, the start of MEMORY.md) loads automatically at session start ([[2026-11-30 Memory Engineering Research]]).
- Deck vs research notes: the deck calls memory "context over time", while Anthropic excludes compaction from memory and Google ADK writes compaction summaries into the durable session ([[2026-11-30 Memory Engineering Research]]).
- Memory vs weights: the survey counts parametric memory; Anthropic excludes it ([[2026-11-30 Memory Engineering Research]]).
- Benchmark validity: all the headline numbers (Letta, Mem0, Zep) are vendor-run, and critics say LoCoMo tests retrieval, not memory management. Mem0 is reported to have later scored 92.5%, which is unverified ([[2026-11-30 Memory Engineering Research]]).
- Harness vs model: the notes infer prescriptive memory rules help weak models and hurt strong ones ([[2026-11-30 Memory Engineering Research]]).
