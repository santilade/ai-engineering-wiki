---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]"]
related: ["[[2026-09-16 Stop Chunking Like It's 2022]]", "[[Chunking]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[Inference Engines]]", "[[KV Cache]]", "[[GPU Kernels]]", "[[Post-Training]]", "[[Self-Hosted Inference]]"]
supersedes: []
superseded_by: []
tags: [retrieval, companies, self-hosting]
aliases: [AI21, AI21 Labs research]
---

AI21 Labs describes itself as "essentially an AI research lab". In this wiki it is the source of multi-scale indexing, a chunking method that indexes a corpus at several chunk sizes and fuses the rankings, presented by Senior Developer Advocate Yuval Belfer at AI Engineer World's Fair 2026 ([[2026-09-16 Stop Chunking Like It's 2022]]). The results below are AI21's own.

## Details

- Research claim: "there is no right chunk size"; the best size depends on the query. An oracle that picks the size per query beats every fixed size by what Belfer calls 20–40% recall ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Chunking]].
- Multi-scale indexing: same sliding-window chunking at several sizes in separate indices, no learned chunking, no LLM enrichment, no retraining; all indices are queried, hits map to whole documents, and reciprocal rank fusion merges the lists. It matches or beats the best fixed size on QMSum, NarrativeQA, FinanceBench and Seinfeld, at 2–5x the chunks to embed and store ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Hybrid Search]].
- Seinfeld dataset: trivia questions over Seinfeld transcripts, built in-house as "a kind of a trolling data set" and published, with example code, on AI21's blog ([[2026-09-16 Stop Chunking Like It's 2022]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]

- Jamba: AI21's best-known foundation model, a hybrid of transformer attention and Mamba state-space layers. Inference engineer Asaf Gardin and Belfer described two vLLM bugs found while GRPO-training and serving it: decode run before prefill on a fresh request, and a 32-bit index overflow in the Mamba kernels; both fixed with small upstream changes ([[2026-09-19 Two Bugs That Hid in Plain Sight]]). See [[Inference Engines#Debugging engine correctness]].

## Relationships

- Argues against Jerry Liu's ([[LlamaIndex]]) "chunking is dead" post ([[2026-09-16 Stop Chunking Like It's 2022]]).

## Open Questions

- Its numbers are self-reported retrieval recall; the wiki has no independent replication or answer-quality result.
