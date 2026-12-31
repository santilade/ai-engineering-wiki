---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-05-46.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-11-42.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-12-18.jpg]]"]
related: ["[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[turbopuffer]]", "[[Vector Databases]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[Metadata Filtering]]", "[[Agentic Search]]", "[[Bridgewater]]", "[[Graph RAG]]", "[[Elastic]]", "[[2026-12-03 From Filesystems to Databases]]"]
supersedes: []
superseded_by: []
tags: [retrieval, company, legal, case-study]
aliases: [Legora AI]
---

Legora is "a collaborative AI platform for legal work" used by law firms and in-house legal teams for contract review, drafting, legal research and collaboration. In this wiki it is a practitioner case for retrieval at scale: a search stack that moved from Elasticsearch through multi-tenant Postgres to one [[turbopuffer]] namespace per legal project, over a corpus of about two billion project documents and 10B+ legal-research vectors (self-reported) ([[2026-09-16 Connect AI to Billions of Legal Documents]]).

## Details

- **Two search workloads** ([[2026-09-16 Connect AI to Billions of Legal Documents]]):
  - Project search, confined to one project (for example one acquisition's contracts); projects hold tens to millions of documents.
  - Legal research, a deep-research workload over laws, cases and regulations: 10B+ vectors, about 1B queries a month with spikes to 1k QPS from query fan-out, and "heavy filtering for graph-like retrieval" (authority hierarchy, temporal validity, exemptions stated elsewhere).
- **Architecture history for project search** ([[2026-09-16 Connect AI to Billions of Legal Documents]]):
  - One Elasticsearch cluster and one blob store for all tenants.
  - The same setup copied per region (EU, US, Asia Pacific) for data residency.
  - Postgres with pgvector (DiskANN) and tsvector, the chunk table hash-partitioned by project into about 4,000 partitions, chosen because Postgres already ran Legora's OLTP; hot and cold projects shared partitions, the working set no longer fit in memory, and P99 went from about 100 ms to about 20 s.
  - turbopuffer from about 400 million documents: one namespace per project in one cluster, "real BM25", cold projects left on object storage.
- **Pipeline** (slide): query expansion, query embedding, BM25 and vector search, reranker; ingest stores, parses, embeds and indexes chunks ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Hybrid Search]].
- **Enterprise requirements**: full physical isolation and customer-managed encryption keys (CMEK) for large banks and law firms, plus regional processing; on turbopuffer each namespace has its own key, and the NVMe disk cache was switched off for workloads that could not share it ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Vector Databases]].
- **Results** (Legora dashboard, self-reported): insert 14.5 s → 294 ms, semantic search 1.34 s → 80.9 ms, sparse search 817 ms → 78.2 ms, get chunks 255 ms → 105 ms, Postgres against turbopuffer; agents issuing 20 to 100 queries make the gap compound ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Agentic Search]].
- **Legal research layout**: one namespace per jurisdiction (EU, Germany, Bavaria, Munich ...); EU law is hot, small jurisdictions such as Danish law stay cold on blob storage, and 500 ms for a cold fetch is acceptable in deep research ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Metadata Filtering]].
- **People**: Jacob Lauritzen, engineer, presented at AI Engineer World's Fair 2026 with turbopuffer's CEO ([[2026-09-16 Connect AI to Billions of Legal Documents]]).

## Relationships

- Customer of [[turbopuffer]] for project search and legal research ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- A second enterprise case next to [[Bridgewater]] in [[Retrieval Engineering]]: both run filtered search on turbopuffer at agent query rates.

## Open Questions

- How the "graph-like" legal relations (overruling, exemptions) are represented, as metadata, links or agent reasoning, is not described ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Graph RAG#Open Questions]].
- No retrieval-quality numbers: the talk reports latency and cost, and says only that real BM25 gave "much better relevancy" than tsvector.
