---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]"]
related: ["[[Memory Engineering]]", "[[AI Engineering Disciplines]]", "[[Offline Memory Consolidation]]", "[[Letta]]", "[[Claude Code]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Google ADK]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Prompt Injection]]", "[[Simon Willison]]", "[[Prompt Engineering]]", "[[Tool Engineering]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[OpenAI Agents SDK]]", "[[Anthropic]]", "[[Worktree Isolation]]", "[[Progressive Disclosure]]", "[[LLM Wiki]]", "[[Agent Benchmarks]]", "[[Inner Loop and Outer Loop]]", "[[Context Rot]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Lance Martin]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Zep]]", "[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[Evaluation Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, memory-engineering, agent-memory, ai-engineering-disciplines, research-notes]
---

Research notes on the state of [[Memory Engineering]] for LLM agents in 2025-2026, compiled by Claude from web sources on 2026-11-30 as background for the [[AI Engineering Disciplines]] deck. Main message: memory shipped as a product and API feature, plain files proved competitive with specialized memory stores, offline consolidation became a named pattern, and memory poisoning became a security field ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

## Summary

- Secondary source: every claim in the raw notes links to a web page; original URLs are kept below where a claim depends on one. The notes say the vault already held LangChain's memory overview and Anthropic's long-running harness post ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Definition: memory engineering decides what to keep at the end of a session, where to keep it, how to find it again and when to delete it. The deck calls memory "context over time": memory controls what the system writes, context what it reads back ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Anthropic's post "The components of agent memory" (Lance Martin, 2026-11-06, [link](https://anthropic.com/engineering/components-of-agent-memory)) splits agent memory into four layers: transcripts (searchable event log), memory notes (rules, verified facts, tagged events written by the agent), memory representations (structured artifacts such as linked wikis) and injected context (a small layer loaded at every session start). It excludes weight changes, in-context learning inside one conversation, and compaction ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- The December 2025 survey "Memory in the Age of AI Agents" (47 authors, [arXiv 2512.13564](https://arxiv.org/abs/2512.13564v2)) classifies memory by form (token-level, parametric, latent), function (factual, experiential, working) and dynamics (formation, evolution, retrieval) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- [[Google ADK]] separates the per-call working context, the session (durable event log), memory (searchable, cross-session) and artifacts (large named files) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

## Key Points

### What changed in 2025-2026

- Consumer assistants: ChatGPT added "reference chat history" in April 2025 for Plus and Pro, rolled memory to free users from June 2025, and later added project-only memory. Claude memory launched for Team and Enterprise on 2025-09-11 and for Pro and Max on 2025-10-23, with one memory per project and an incognito mode that does not write memory ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Memory became an API primitive: Anthropic's memory tool (`memory_20250818`, launched 2025-09-29) is a client-side file directory under `/memories`; the developer owns storage. Google's Vertex AI Memory Bank extracts memories asynchronously into managed topics (USER_PERSONAL_INFO, USER_PREFERENCES, EXPLICIT_INSTRUCTIONS) or custom topics ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Coding agents got self-written memory: [[Claude Code]] has CLAUDE.md (written by the user, loaded every session) and auto memory (notes Claude writes from corrections; it loads the first 200 lines or 25 KB of `MEMORY.md`, per repository, shared across worktrees) ([Claude Code memory docs](https://code.claude.com/docs/en/memory)) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- "Files are enough": [[Letta]] (2025-08-12) put LoCoMo conversations in a plain file and reached 74.0% with GPT-4o mini, above Mem0's reported 68.5% for its best graph variant, because models are heavily trained on file operations ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- [[Offline Memory Consolidation]] became a named pattern: Letta shipped sleep-time agents in April 2025 (a second agent edits shared memory blocks in the background); Anthropic (November 2026) calls the same idea "dreaming": the agent reviews its logs offline to fix errors, write notes, build representations and decide what to preload ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Benchmarks moved from recall to learning: Letta's Context-Bench V2 (2026-07-28) scores memory usage (adherence, retrieval) and memory generation (generalizing feedback into rules, keeping memory clean) from scenarios mined from production traces. Letta's FrontierMemory (late October 2026) scores a memory folder by how much it helps a fresh agent on later tasks ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Memory poisoning became a research field: Dash et al. (June 2026, [arXiv 2606.04329](https://arxiv.org/abs/2606.04329)) found four memory write channels, nine structural weaknesses and six attack classes, and showed existing prompt-injection defenses do not cover memory poisoning (see [[Prompt Injection]]) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

### Core techniques

- Tell the agent what memory is for, not how to use it: a prescriptive "record only failures" rule cut the memory gain for Opus 5 by 0.234 and Opus 4.7 by 0.150. Weaker models still need explicit "read memory and test it" instructions: that nearly doubled Sonnet 4.6's score (Anthropic) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Check memory first: the Claude memory tool auto-adds "ALWAYS VIEW YOUR MEMORY DIRECTORY BEFORE DOING ANYTHING ELSE" and "ASSUME INTERRUPTION: Your context window might be reset at any moment." ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Keep the always-loaded layer small and push detail down with links (Claude Code loads only the first 200 lines / 25 KB of the memory index) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Store salient, non-derivable facts: in a Pokémon test, Sonnet 3.7 wrote 413 files in 225 folders and earned one badge; Fable 5 kept about 10 files and a `global.md` dashboard and earned four, storing strategy and plans, not state readable from the screen. The notes say the deck's waiter analogy (keep the usual order, not every word) matches this ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Transcript search as the base, curated representations on top: on a ~350,000-file corpus, wiki plus search reached 61% of graded criteria vs 53% for search alone and saved ~20,000 tokens per question ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- One writer per page; keep source text verbatim where accuracy matters: several agents writing to one shared table lost 41 of 57 facts; one agent per contract page, quoting terms verbatim, kept all 57 ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Consolidate offline: dreaming fixed a wrong landmark note against the transcript, and only the corrected run reached Cerulean City. Focus consolidation on facts likely to change; tune frequency to access rates ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Model time explicitly: Zep's Graphiti graph keeps two timelines (when a fact was true, when it was ingested) and keeps old facts with validity periods instead of overwriting them ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Extract and update facts, not raw logs: Mem0 extracts salient facts and updates them; its graph variant adds about 2% ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Scope memory per project (Claude, ChatGPT) to keep unrelated context out ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Initializer plus progress-log pattern for multi-session coding: the first session writes a progress log and feature checklist; each later session reads them first and updates them at the end; features are marked done only after end-to-end verification ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Hygiene: cap file sizes, page large views, expire files not accessed for a long time, strip sensitive data before writing ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

### Tools, frameworks and benchmarks

- Anthropic: memory tool (client-side, ZDR-eligible), Claude app memory, Claude Code CLAUDE.md and auto memory. OpenAI: ChatGPT saved memories, chat-history reference, project-only memory. Google: Vertex AI Agent Engine Memory Bank ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- [[Letta]] (MemGPT lineage): memory blocks, sleep-time agents, Context-Bench and FrontierMemory. Mem0: fact-extraction memory layer with optional graph memory. [[Zep]] / Graphiti: temporal knowledge-graph memory ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- No memory-specific standard exists; memory files ride on [[Agent Instruction Files|AGENTS.md]] / CLAUDE.md and [[Agent Skills]]. Inference (by the notes' author): the file system is the de facto interchange format ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Benchmarks: LoCoMo; LongMemEval (500 questions; five abilities: extraction, multi-session reasoning, temporal reasoning, knowledge updates, abstention); Context-Bench; FrontierMemory ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

### Numbers

- Anthropic CL-Bench database task, mean reward without vs with memory: Opus 5.5 0.655 to 0.838; Opus 5 0.564 to 0.828; Opus 4.7 0.383 to 0.700; Sonnet 4.6 0.330 to 0.364 (0.641 with refined prompting). Sonnet 5 reads its memory about 9 times in 10 without prompting; Sonnet 4.6 less than half ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Anthropic wiki memory: over 128 dreaming sessions, wiki-only accuracy rose from 13% to 48%; legal multi-document questions 87% (wiki) vs 73% (search); no clear gain on single-document tasks ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Anthropic memory tool plus context editing: +39% over baseline on an agentic search eval (context editing alone +29%) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- LongMemEval: commercial assistants and long-context LLMs drop 30% in accuracy on information spread across sustained interactions ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Mem0: +26% relative (LLM-as-judge) over OpenAI memory on LoCoMo; 91% lower p95 latency and over 90% token savings vs full context ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Zep: 94.8% vs 93.4% (MemGPT) on DMR; up to 18.5% accuracy gain and 90% lower latency on LongMemEval (vendor-reported) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- FrontierMemory 1.0 (15 tasks): Letta Dream 73.3%, OpenAI Agents SDK 40%, Claude Managed Agents 33.3%; with the same models Letta beat OpenAI Agents SDK 60% to 40%. One task moves a score ~6.7 points, the benchmark is Letta's own, and the notes read it via search excerpt ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

### Failure modes

- Wrong notes trusted later: an error written once is reused in every later session ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Drift and staleness: stored state goes out of date; Letta says repeated edits leave stale or contradictory content, so memory "rots" ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Over-logging clutters memory and wastes steps on maintenance ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Concurrent overwrites: parallel writers to one file erase each other (72% of facts lost) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Representation bloat: one wiki grew to 1.77x its source corpus with unlinked pages ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Unwanted carry-over: [[Simon Willison]] objected to ChatGPT's memory "dossier" because past chats leaked into unrelated prompts (a pelican image picked up a "Half Moon Bay" sign); Willison later welcomed project-only memory ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Memory poisoning: one adversarial write can have "long-term influence over agent behavior"; agents that write and retrieve memory more aggressively are more exploitable. Other 2026 preprints (sleeper memories, InjecMEM, MemPoison) report high attack success rates, not verified by the notes ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Path traversal: a path like `/memories/../../secrets.env` escapes the store; validate every path ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Injection cost: preloaded memory uses tokens, and longer instruction files reduce adherence ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

### Relation to the other disciplines

- [[Prompt Engineering]]: CLAUDE.md, AGENTS.md and the injected memory layer are persistent prompts ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- [[Context Engineering]]: memory is the write side, context the read side; memory preserves what [[Context Compaction]] would lose ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- [[Tool Engineering]]: memory is usually exposed as a tool with file commands (view, create, str_replace, insert, delete, rename) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- [[Loop Engineering]]: dreaming and sleep-time agents are a second, offline loop next to the task loop ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- [[Harness Engineering]]: memory writes are a security boundary ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Orchestration: shared memory between agents needs one writer per page. Ontology: linked wiki pages need one stable name per concept (inference by the notes' author). Evaluation: memory needs stateful, multi-session evals ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

## Entities

- [[Letta]], [[Claude Code]], [[Google ADK]], [[Agent Instruction Files|AGENTS.md]], [[Agent Skills]], [[Simon Willison]] ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Passing mentions: Mem0, Zep and Graphiti, Vertex AI Memory Bank, ChatGPT memory, Lance Martin, LoCoMo, LongMemEval ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

## Concepts

- [[Memory Engineering]], [[Offline Memory Consolidation]], [[Context Compaction]], [[Prompt Injection]], [[AI Engineering Disciplines]] ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

## Notable Quotes

- "ASSUME INTERRUPTION: Your context window might be reset at any moment." (Claude memory tool system instruction) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- One adversarial write can have "long-term influence over agent behavior" (Dash et al.) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).

## Open Questions

- Specialized stores vs plain files: Letta's filesystem result says files are enough for LoCoMo; Letta said Mem0 did not explain its numbers. A secondary commentary says Mem0 later published 92.5% on LoCoMo with a rewritten pipeline (not verified) ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Are the benchmarks valid? Critics say LoCoMo tests retrieval, not memory management or knowledge updates; most headline numbers are vendor-run (Mem0, Zep, Letta, Anthropic) with no independent replication ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Harness vs model: FrontierMemory suggests the harness matters about as much as the model; Anthropic's data shows newer models judge salience much better alone. Inference (by the notes' author): prescriptive harness rules help weak models and hurt strong ones ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Implicit vs explicit memory: consumer assistants remember automatically; critics want visible, controllable memory ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Is compaction memory? Anthropic says no (it is context management); Google ADK writes compaction summaries back into the durable session ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Memory vs weights: the survey lists parametric memory as a form; Anthropic excludes weight changes ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Deck vs notes: the deck says "Usually, a tool reads it back into the context." In Anthropic's four-layer model and in Claude Code, part of memory (the injected layer, CLAUDE.md, the first 200 lines of MEMORY.md) loads automatically at session start, without a tool call ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
- Deck vs notes: the deck calls memory "context over time", which can include compaction; Anthropic's definition excludes compaction from memory ([[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]).
