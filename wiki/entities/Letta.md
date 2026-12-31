---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]"]
related: ["[[Memory Engineering]]", "[[Offline Memory Consolidation]]", "[[OpenAI Agents SDK]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Oracle]]", "[[Claude Managed Agents]]", "[[Zep]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [MemGPT]
---

Agent-memory company and framework in the MemGPT lineage, known for memory blocks, sleep-time agents and its own memory benchmarks ([[2026-11-30 Memory Engineering Research]]).

## Details

- Letta comes from the MemGPT line of work and offers memory blocks and sleep-time agents (April 2025), where a second agent edits shared memory in the background ([[2026-11-30 Memory Engineering Research]]).
- "Benchmarking AI Agent Memory: Is a Filesystem All You Need?" (2025-08-12): plain file storage reached 74.0% on LoCoMo with GPT-4o mini, against Mem0's reported 68.5%. Letta's explanation: models are heavily trained on file operations. Letta also said Mem0 did not explain how its numbers were computed ([[2026-11-30 Memory Engineering Research]]).
- Context-Bench V2 (2026-07-28) scores memory usage (adherence, retrieval) and memory generation (turning feedback into rules, keeping memory clean) from production-trace scenarios. Letta says memory "rots" with repeated edits ([[2026-11-30 Memory Engineering Research]]).
- FrontierMemory (late October 2026, 15 tasks) scores a memory folder by how much it helps a fresh agent: Letta Dream 73.3%, [[OpenAI Agents SDK]] 40%, [[Claude Managed Agents]] 33.3%. With the same models, Letta beat the OpenAI Agents SDK 60% to 40%. One task moves a score by about 6.7 points ([[2026-11-30 Memory Engineering Research]]).

## Relationships

- Its filesystem result is the main evidence for the "files are enough" view in [[Memory Engineering]] ([[2026-11-30 Memory Engineering Research]]).
- Sleep-time agents are an early form of [[Offline Memory Consolidation]] ([[2026-11-30 Memory Engineering Research]]).
- [[Zep]] reported 94.8% vs 93.4% for MemGPT on the DMR benchmark ([[2026-11-30 Memory Engineering Research]]).

## Open Questions

- FrontierMemory is Letta's own benchmark, small and noisy, and Letta tops it ([[2026-11-30 Memory Engineering Research]]).
- Letta's 74.0% vs Mem0's 68.5% on LoCoMo conflicts with a secondary report that Mem0 later scored 92.5% with a rewritten pipeline (not verified). Critics say LoCoMo tests retrieval, not memory management ([[2026-11-30 Memory Engineering Research]]).
- "Is a filesystem all you need?" is contested by [[Ignacio Martinez]] ([[Oracle]], 2026): files lack transactional consistency, hybrid search and backups, and he recommends a database for what persists, with files only as the agent-facing interface ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Memory Engineering#Open Questions]].
