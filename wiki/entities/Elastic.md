---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-42-24.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]", "[[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]"]
related: ["[[2026-05-08 Agentic Search for Context Engineering]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Agentic Search]]", "[[Vector Databases]]", "[[Hybrid Search]]", "[[Legora]]", "[[Retrieval Engineering]]", "[[Agent Skills]]", "[[Text-to-Query]]", "[[LangChain]]", "[[Bash Is All You Need]]", "[[Context Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Tool Engineering]]", "[[2026-10-11 Vector Isn't Enough Hybrid Search]]"]
supersedes: []
superseded_by: []
tags: [retrieval, search, companies]
aliases: [Elasticsearch, Elastic Search, ES|QL, ESQL, Jina AI, Jina, jina-grep, Jina Embeddings]
---

Elastic is the company behind Elasticsearch, the search engine, and ES|QL, its piped query language. In this wiki it appears as an agentic-search advocate (Leonie Monigatti's workshop on choosing search tools for agents) and as the search cluster [[Legora]] outgrew ([[2026-05-08 Agentic Search for Context Engineering]]; [[2026-09-16 Connect AI to Billions of Legal Documents]]).

## Details

- Elastic helps internal and external teams build agents over Elasticsearch data; its recurring failures are agents calling no tool, the wrong tool (web search instead of database search) or the right tool with wrong parameters (Monigatti, April 2026) ([[2026-05-08 Agentic Search for Context Engineering]]).
- ES|QL as an agent tool: a general-purpose `execute_esql_query` tool lets the agent filter and aggregate in one query, but models write SQL habits into it (`%` instead of ES|QL's `*` wildcard); a short ES|QL [[Agent Skills|agent skill]] fixed the demo, and official Elasticsearch agent skills exist ([[2026-05-08 Agentic Search for Context Engineering]]).
- Jina ("our own Jina", per Monigatti) ships `jina-grep`, a grep-compatible CLI for semantic search over files using `jina-embeddings-v5-nano` by default, with threshold, top-k and task options; Jina embeddings v5 also embed the workshop's Elasticsearch index ([[2026-05-08 Agentic Search for Context Engineering]]).
- Elastic acquired Jina: Vestal and Williams say the Elastic Inference Service runs "[Jina] models from an acquisition that we made", so Elastic now does its own model development, mostly dense-vector and reranking models (07:00) ([[2026-10-11 Vector Isn't Enough Hybrid Search]]).
- "Low floor, high ceiling": Elastic's framing for combining easy specialized tools with harder general-purpose ones ([[2026-05-08 Agentic Search for Context Engineering]]). See [[Agentic Search]].
- Elastic's internal testing found a stronger model cut parameter errors for general-purpose tools by "a very big amount" (no number given) ([[2026-05-08 Agentic Search for Context Engineering]]).
- Elasticsearch at Legora: one cluster for all tenants, then one per region for data residency, then dropped as "cost prohibitive with huge corpus" because everything must live in the cluster (Legora, self-reported) ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Vector Databases]].

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-42-24.jpg]]
- Hybrid search workshop (Jeff Vestal, James Williams, World's Fair 2026): Elastic's "core thesis" is BM25 plus dense vectors in one API call, with rerankers on top; inference runs inside Elasticsearch Serverless through the Elastic Inference Service with Jina embedding and reranker models; `semantic_text` defaults to 250-token chunks with one sentence of overlap; HNSW with int8 quantization by default, BBQ and DiskBBQ for less memory; Agent Builder exposes skills, ES|QL and index-search tools, workflows, and an MCP server from Kibana. They position Elasticsearch against graph databases on scale ([[2026-10-11 Vector Isn't Enough Hybrid Search]]).

## Relationships

- Competes with [[turbopuffer]] and Postgres-based search for multi-tenant retrieval; Legora moved from Elasticsearch to Postgres and then to turbopuffer ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- Its workshop demos run on [[LangChain]] ([[2026-05-08 Agentic Search for Context Engineering]]).
- See also: [[Bash Is All You Need]], [[Context Engineering]], [[Retrieval-Augmented Generation]], [[Tool Engineering]].

## Open Questions

- The "Jina" relationship rests on Monigatti's phrase "our own Jina"; the wiki has no source on the corporate details.
  - Resolved (2027-01-01): Elastic acquired Jina, per the hybrid search workshop (07:00); the date and terms are not given ([[2026-10-11 Vector Isn't Enough Hybrid Search]]).
