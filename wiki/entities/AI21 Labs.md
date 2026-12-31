---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]"]
related: ["[[2026-09-16 Stop Chunking Like It's 2022]]", "[[Chunking]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]"]
supersedes: []
superseded_by: []
tags: [retrieval, companies]
aliases: [AI21, AI21 Labs research]
---

AI21 Labs describes itself as "essentially an AI research lab". In this wiki it is the source of multi-scale indexing, a chunking method that indexes a corpus at several chunk sizes and fuses the rankings, presented by Senior Developer Advocate Yuval Belfer at AI Engineer World's Fair 2026 ([[2026-09-16 Stop Chunking Like It's 2022]]). The results below are AI21's own.

## Details

- Research claim: "there is no right chunk size"; the best size depends on the query. An oracle that picks the size per query beats every fixed size by what Belfer calls 20–40% recall ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Chunking]].
- Multi-scale indexing: same sliding-window chunking at several sizes in separate indices, no learned chunking, no LLM enrichment, no retraining; all indices are queried, hits map to whole documents, and reciprocal rank fusion merges the lists. It matches or beats the best fixed size on QMSum, NarrativeQA, FinanceBench and Seinfeld, at 2–5x the chunks to embed and store ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Hybrid Search]].
- Seinfeld dataset: trivia questions over Seinfeld transcripts, built in-house as "a kind of a trolling data set" and published, with example code, on AI21's blog ([[2026-09-16 Stop Chunking Like It's 2022]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]

## Relationships

- Argues against Jerry Liu's ([[LlamaIndex]]) "chunking is dead" post ([[2026-09-16 Stop Chunking Like It's 2022]]).

## Open Questions

- Its numbers are self-reported retrieval recall; the wiki has no independent replication or answer-quality result.
