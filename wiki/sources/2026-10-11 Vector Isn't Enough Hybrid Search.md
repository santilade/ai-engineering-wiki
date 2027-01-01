---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]"]
related: ["[[Hybrid Search]]", "[[Elastic]]", "[[Retrieval Engineering]]", "[[Chunking]]", "[[Vector Databases]]", "[[Quantization]]", "[[Metadata Filtering]]", "[[Eval Datasets]]", "[[Agentic Search]]", "[[Text-to-Query]]", "[[Agent Skills]]", "[[Graph RAG]]", "[[Model Context Protocol]]", "[[Retrieval-Augmented Generation]]"]
supersedes: []
superseded_by: []
tags: [retrieval, hybrid-search, bm25, reranking, elasticsearch, vendor]
aliases: [Vector Isn't Enough, Hybrid Search and Retrieval Workshop]
---

A 76-minute hands-on workshop at AI Engineer World's Fair 2026 (29 June 2026; posted 11 October 2026) by Jeff Vestal (AI architect) and James Williams (search solutions architect) of Elastic. Labs in Elasticsearch Serverless walk from semantic search through BM25 to hybrid retrieval (RRF and linear combination), filtering, an Agent Builder agent that diagnoses exit code 137 with cited sources, and a bonus on pointwise vs listwise reranking. The thesis on the title slide: "The model didn't get dumber. The retrieval got worse." Much of the Q&A is Elastic's own positioning (inference inside the database, quantization, no graph store). Video: https://www.youtube.com/watch?v=ksjwtQop4os

## Key Points

![[raw/assets/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james/00-11-20.jpg]]

### Why retrieval still matters

- "RAG didn't go away; it moved into the background, and agents made it matter more" (slide 11:20): models still need time-based, proprietary and price data, and fed "garbage data" with confidence, they believe it; "prove retrieval, not the model, is the ceiling on answer quality", and fixing retrieval is "cheaper, faster, higher ROI" than waiting for the next model (02:04–03:14, 44:13–45:29) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Retrieval Engineering]].

### Semantic search and where it breaks

- A `semantic_text` field binds the inference endpoint to the field, so ingest and query always use the same embedding model (mixing models is "like me trying to speak Portuguese"); text is chunked, embedded by the Elastic Inference Service (Jina models, from Elastic's acquisition) or another provider, and searched with HNSW, with DiskANN as an alternative (14:24–17:08) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Vector Databases]].
- Default chunking for `semantic_text`: sentence boundaries, 250-token chunks with one sentence of overlap, configurable down to word, paragraph or page; Jina models support late chunking on long context windows (not yet exposed in the inference service); Williams sees no need for "exotic semantic chunking" beyond traditional chunking plus hybrid search (07:43–09:56) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Chunking]].
- Quantization: int8 by default for HNSW (float32 kept on disk, the quantized vector in memory), BBQ down to about one bit per dimension with high recall, and DiskBBQ, which largely removes the memory overhead (19:56–21:23) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Quantization]].

- "The core tension" (lab 2 summary, 30:40) on the workshop corpus: for `exit code 137` semantic was #1 by about 0.001 over a doc with no "137" (unreliable) while BM25 was decisive (rare token); `new_primaries` put the wrong doc first semantically and BM25 pinned it; `8.18 breaking changes` was right semantically while BM25 boosted a common-word title; a paraphrase ("notify me when something goes wrong") was #1 semantically and buried in BM25. "Neither retriever is safe alone" (17:08–17:35, 29:17–30:32) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]).
- BM25 usually has lower latency because no inference runs; end to end, the embedding call is often the bottleneck, which is Elastic's reason for running inference inside the data platform (30:39–31:35) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]).

### Hybrid: RRF, filters, linear combination

- BM25 scores run from zero to unbounded while vector similarity runs from zero to one, so a poor BM25 hit outscores a good semantic one if you add raw scores. RRF throws the scores away and fuses rank positions; it is the out-of-the-box start that needs no tuning "until it doesn't". `rank_constant` (default 60) sets how much rank position matters: 1 is winner-take-all, 60 blends ranks 1–20 almost equally, 100 favours consensus (37:00–39:40) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]).
- Filtering (keyword, geolocation, date, version, tenant) shrinks the candidate pool before fusion and usually helps more than tuning (39:40–40:37) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Metadata Filtering]].

- Linear combination normalizes both scores (MinMax to 0–1) and exposes weights; tune them against a judgment set (queries with the exact documents a human, or an LLM helping one, says should come back) and run experiments (40:37–41:52) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Eval Datasets]].

- Decision framework (slide 42:08): unknown query mix → RRF; mostly natural language → semantic (or RRF); mostly exact tokens (codes, keys, IDs) → BM25 (or RRF); scoped to a version, tenant or category → RRF plus filter; calibrated workload on a stable corpus → linear (MinMax); high precision and latency-tolerant → reranker on top of RRF; real-time personalization → linear with per-segment weights. "Start with RRF. Add filters when you have metadata scoping needs. Add a reranker when latency budget allows" (43:25–44:13) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]).
- Williams's rule of thumb: see what BM25 plus semantic achieves; if it meets the relevance target, stop, because anything on top adds latency; next comes a reranker. Some start with BM25 alone, but he wires dense vectors in from the start to avoid synonym lists and advanced lexical tuning (27:38–29:13) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]).
- Search templates as "poor man's autotuning": keep several strategies (RRF, linear, either plus a reranker) as templates and let an LLM prompt, or any classifier, route each query to one. Automatic weight tuning from click-through and thumbs telemetry is "hard to do" today; Elastic has not shipped it (33:52–37:00, 41:52–43:25) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]).

### Agent Builder: retrieval as tools

- Elastic Agent Builder runs agents with skills and tools over Elasticsearch data; everything in the Kibana UI is also an API, so a prototype can move into an app, and Kibana exposes the tools as an MCP server. Skills explain how to do a task (the lab agent has one "diagnose and fix" skill); tools act: ES|QL tools run a specific parameterized query, index search tools describe an index and its fields (and how to join indices) so the agent does not burn tokens exploring mappings, workflows run ordered steps, and MCP tools call outside servers (45:32–57:57) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Agent Skills]], [[Model Context Protocol]].
- ES|QL, a piped SQL-like language, is pitched as the "happy path" for agentic search: parameterization fits the MCP tool-calling chain, and the agent's hybrid query runs as an ES|QL `FORK` of two searches merged by `FUSE` (59:21–01:03:13) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Text-to-Query]].

- The demo question "my Elasticsearch node keeps dying with exit code 137, why and how do I prevent it" is two questions; the agent loads the skill, searches over several loops, explains the Linux OOM killer and points to JVM heap settings, citing source URLs stored in the documents; every tool call is an inspectable audit trail, openable in Discover. Citing sources matters because a model can build "an extremely convincing" answer in the gap between facts it knows (50:16–01:05:12) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Agentic Search]].

### Reranking as a second stage

- First-stage retrieval embeds query and documents independently; a reranker reads query and document together, so it cannot be precomputed and costs inference at query time, which is why it runs only on a small candidate window. Worth it when the order at the very top matters: agentic search evals often score only the top one to three chunks, and with too much context "two or three answers look equally right to the LLM and it just picks one" (01:05:47–01:09:52) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Hybrid Search]].

- Pointwise (cross-encoder, Jina reranker v2) scores each (query, document) pair independently: cacheable, parallel, thresholdable, but blind to near-duplicates. Listwise (Jina reranker v3, GA October 2025) reads the whole candidate set jointly (cap about 64 documents) and resolves ties between near-duplicate candidates, at a larger single call. Default: start pointwise, move to listwise when you observe near-duplicates competing for the top. In production, `text_similarity_reranker` wraps the RRF retriever and reranks a `rank_window_size` of 50 in one `_search` call (01:09:59–01:13:06) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]).

### Graph retrieval, in Elastic's view

- "We are not a graph database": graphs have their place but carry "a lot of overhead to keep and maintain"; for most users, quantized search over large corpora, multi-round agent queries with filters, classification models and NER models run at query time cover the need. Williams knows of no graph database that scales to the multi-billion-vector sets Elastic targets (21:23–25:40) ([[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]). See [[Graph RAG#Open Questions]].

## Entities

- [[Elastic]] (Elasticsearch, Elastic Inference Service, Jina models, Agent Builder, ES|QL, Kibana). Jeff Vestal and James Williams have no pages. Instruqt (lab environment) is a plain mention.

## Concepts

- [[Hybrid Search]], [[Retrieval Engineering]], [[Retrieval-Augmented Generation]], [[Chunking]], [[Vector Databases]], [[Quantization]], [[Metadata Filtering]], [[Eval Datasets]], [[Agentic Search]], [[Text-to-Query]], [[Agent Skills]], [[Model Context Protocol]], [[Graph RAG]].

## Notable Quotes

- "The model didn't get dumber. The retrieval got worse." (title slide)
- "Start with RRF. Add filters when you have metadata scoping needs. Add a reranker when latency budget allows and precision matters more than throughput." (slide 42:08)

## Transcript Corrections

- 00:12 "Jeff Estle" → Jeff Vestal (title)
- 01:06 "an instruct environment" → an Instruqt environment (slide)
- 01:24 "ragbacked application" → RAG-backed application (context)
- 03:46 onward "RF" → RRF (slide, description)
- 07:00 "GINA", "Gina", 24:19 "genome models" → Jina models (VOCABULARY.md; Elastic page)
- 12:10 "VM25based search" → BM25-based search (context)
- 16:19 "HSW&N", "HSW" → HNSW; "disk ANN" → DiskANN (context)
- 20:57 "disbel", "disbrietary" → DiskBBQ and a proprietary variant (Inference: garbled passage, paraphrased)
- 24:46 "NE models", "name entity recognition" → NER models, named entity recognition (context)
- 28:09 "rebanker" → reranker (context)
- 34:29 "based on Mashra" [?] (unclear; left out)
- 46:26 "hotel trace data" → OTel trace data (Inference: OpenTelemetry)
- 47:36 "cabana" → Kibana (context)
- 55:23 "ESQL", "VSQL" → ES|QL (VOCABULARY.md, slide)

## Open Questions

- Elastic's claim that graph databases do not scale to multi-billion-vector sets and are rarely needed conflicts with Neo4j's GraphRAG case ([[2026-10-11 RAG Needs a Map GraphRAG]]); both are vendors, and no benchmark is given either way.
- Default chunking with one sentence of overlap here vs no overlap for reconstructable sections in [[2026-10-14 Your Fridge Is a Valid Payment Device]]; see [[Chunking#Open Questions]].
