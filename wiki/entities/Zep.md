---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-01-54.jpg]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]"]
related: ["[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[2026-11-30 Memory Engineering Research]]", "[[Graph RAG]]", "[[Memory Engineering]]", "[[Neo4j]]", "[[Letta]]", "[[Retrieval Engineering]]", "[[Metadata Filtering]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]"]
supersedes: []
superseded_by: []
tags: [retrieval, memory, graph-rag, knowledge-graphs, companies]
aliases: [Zep AI, Graphiti, getzep, Kőnig]
---

Zep is an enterprise agent-memory company whose memory is built on Graphiti, its open-source framework for temporal knowledge graphs built by LLM extraction. Its founder Daniel Chalef argues that provenance for an LLM-built graph must itself be a graph: sources are stored verbatim as episodes and every derived node and edge links back to them ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).

## Details

- Graphiti (github getzep/graphiti, 28.2k stars on the July 2026 slide) runs on [[Neo4j]], FalkorDB, Amazon Neptune and Kőnig, Zep's own graph database. The lineage structure ships in Graphiti; the scoping patterns are Zep's, built on top ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).
- Two timelines: Graphiti keeps when a fact was true and when it was ingested, and keeps old facts with validity periods instead of overwriting them ([[2026-11-30 Memory Engineering Research]]); an invalidated edge gets `invalid_at` and a link to the episode that superseded it ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).
- Ingestion (`add_episode`): a single-shot LLM extraction of entities, relationships and subject-verb-object facts, then entity deduplication and fact deconfliction, using classic IR and NLP techniques (entropy, SimHash) instead of LLMs where it can, plus a reflection step ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).
- Retrieval: vector similarity, full-text search and graph operations such as BFS, with provenance reachable from any hit ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]). See [[Hybrid Search]].
- Provenance patterns: metadata projection (tag an episode at ingestion, everything derived inherits the tag), mixed-trust policies applied by the agent, and deletion that removes a fact only when no remaining episode supports it ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]). See [[Graph RAG#Provenance and lineage]].
- Benchmarks (vendor-reported): 94.8% vs 93.4% for MemGPT on DMR; up to 18.5% accuracy gain and 90% lower latency on LongMemEval ([[2026-11-30 Memory Engineering Research]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-01-54.jpg]]

## Relationships

- Competes with [[Letta]] (MemGPT) and Mem0 in agent memory; the benchmark numbers on both sides are vendor-run ([[2026-11-30 Memory Engineering Research]]).
- Graph-memory ally of [[Neo4j]] (a Graphiti backend), whose Stephen Chin opened the same World's Fair Graphs track ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).

## Open Questions

- Chalef calls graph construction with lineage "really expensive" and reports no cost or latency figures; the LongMemEval latency claim comes from an earlier vendor report ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]; [[2026-11-30 Memory Engineering Research]]).
