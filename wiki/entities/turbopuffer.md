---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]", "[[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-06-30.jpg]]", "[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-10-20.jpg]]", "[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-16-44.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-07-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-15-38.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-19-16.jpg]]", "[[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]", "[[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]"]
related: ["[[2026-06-09 RAG Is Dead Right]]", "[[Cursor]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Retrieval-Augmented Generation]]", "[[Retrieval Engineering]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[Bridgewater]]", "[[Metadata Filtering]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Legora]]", "[[Vector Databases]]", "[[2026-09-16 Where RL Will Take Search]]", "[[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]", "[[Kuba Rogut]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]", "[[Aaron Linsky]]", "[[Agent Security]]"]
supersedes: []
superseded_by: []
tags: [retrieval, company, search-engine, vector-search, security]
aliases: [Turbopuffer, turbopuffer.com, Turbo Puffer, tpuf, TurboPuffer, Turbo Buffer]
---

turbopuffer is "a full text search and vector search database built from first principles on top of object storage", in the words of its Deployed Engineer [[Kuba Rogut]] ([[2026-06-09 RAG Is Dead Right]]). Its public argument in the "RAG is dead" debate: retrieval is a toolset (vector, BM25, grep, glob, regex, filters) used iteratively by agents, and an embedding index is cached compute worth paying for when many sessions query the same corpus ([[2026-06-09 RAG Is Dead Right]]).

## Details

- Product: full-text (BM25) and vector search in one database, on object storage (AI Engineer Europe 2026). The talk gives no architecture, latency or price details ([[2026-06-09 RAG Is Dead Right]]). See [[Hybrid Search]].
- Customers (vendor-reported): [[Cursor]], "one of turbopuffer's very first customers", which uses it for codebase semantic search and, per Rogut, to share indexes between teammates securely; some customers store "trillions of tokens" in turbopuffer ([[2026-06-09 RAG Is Dead Right]]).
- Position: "RAG" means retrieval with any tool plus generation in an LLM harness, and agentic search means "giving agents a set of tools to progressively find and reason over external context", so the two are not opposites; one-shot vector search ("retrieve once, stuff the prompt, cross fingers") is the 2023 pattern its sophisticated customers have left behind ([[2026-06-09 RAG Is Dead Right]]). See [[Retrieval-Augmented Generation]], [[Agentic Search]].
- "Embeddings are cached compute": the slide's illustration puts a grep-and-read discovery at 6,314 tokens per session against 424 tokens for one indexed query, with indexing a one-time cost "amortized across all sessions" (illustrative numbers) ([[2026-06-09 RAG Is Dead Right]]).

![[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-06-30.jpg]]
- Customer case ([[Bridgewater]], self-reported): Bridgewater tried, then switched to, turbopuffer for filtered vector search over its 100-million-document Vault. Its "native filtering" looks only in the nearest clusters that contain matches and scores just those, which Bridgewater describes as fast like post-filtering with close to the recall of pre-filtering; it also "handled easily" agent load of 100+ queries a second ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). See [[Metadata Filtering]].

- Native filtering explained by CTO Nikhil Benesch (AI Engineer New York 2026, vendor claims) ([[2026-10-25 Can Your AI Analyst Keep a Secret]]):
  - Attribute indexes map each filter value (a viewer, a group) to the vector clusters holding matching documents; the query plan finds clusters with at least one match, evaluates matching candidates in the closest ones, sorts by distance and returns top k. Slide: "~95% recall", "index-aware filter evaluation". Clusters hold about 200 documents, a number still being tuned.
  - Bridgewater result: ~100 million documents as ~400 million vectors at 120 ms P90 across namespaces.
  - Limitations (slide): nested groups cause amplification and require pushing metadata updates to turbopuffer; a group membership change means rewriting all affected documents, which is slow.
  - "Isolation-native" search in four layers: org (IP allowlisting, SSO, API keys), cluster (encryption at rest and cache encryption, private networking, single-tenant compute, regional residency, BYOC, BYOB, namespace isolation), namespace (CMEK) and document (permission filters).
  - Cost claim: terabytes that "would cost tens of millions of dollars in other systems" at "often a tenth of the cost", with comparable performance once data is hot.

- Backend for [[LlamaIndex]]'s index (George He, 2026): object storage first (S3, ~$0.02/GB) with an SSD/RAM cache for the vectors being queried, one namespace per index, "~50× less than all-in-memory" at rest, hybrid search and permission filters in the store; "the store is pluggable ... turbopuffer is one backend" (LlamaIndex's slide, not turbopuffer's numbers) ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).

- Architecture, from CEO and co-founder Simon Eskildsen (World's Fair 2026, vendor claims) ([[2026-09-16 Connect AI to Billions of Legal Documents]]):
  - Writes go directly to object storage (S3) into a write-ahead log, with "no disk replication ... no Paxos", so a write takes hundreds of milliseconds: "the fundamental trade-off", fine for search, wrong for transactions. Indexers build vector, text and other indexes in the background; all query nodes are read replicas with memory and NVMe caches, and queries are routed to the node most likely to have the namespace cached.
  - A namespace is its table, "a directory on S3 that's isolated from everything else"; it is also the unit of encryption key, bucket and placement, which is how turbopuffer meets customer-managed-key and physical-isolation demands.
  - Design goal: as few round trips as possible (about three), because S3's P99 for a 1 MB object is about 200 ms; data is "puffed" up and down the memory hierarchy, one explanation of the name.
  - Vector search is a tree of clusters of clusters ("a very very complicated B-tree"), not a graph index: root centroids stay in DRAM, leaves on SSD, one round trip at the end; "fundamentally the cheapest way that you can run a database". Full-text search is an inverted index with BM25 scoring and max-score pruning; text search at web scale is "more computationally expensive than doing vector search".

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-07-28.jpg]]

- Customer case ([[Legora]], self-reported): one namespace per legal project and per jurisdiction, replacing partitioned Postgres at about 400 million documents; median latencies fell about tenfold (insert 14.5 s → 294 ms, semantic search 1.34 s → 80.9 ms); the NVMe cache was disabled for workloads whose isolation review rejected it, and memory-cache-only performance was kept ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Vector Databases]].
- turbogrep (2026): Kuba Rogut's search CLI for Claude Code (tree-sitter chunks, voyage-code-3 embeddings, `tpuf search --hybrid`), V1 open source; on 50 ContextBench tasks it lifted file precision from 81% (windowed reads) to 87% (vendor-run). Rogut names Cursor, Anthropic and Notion as customers (vendor-reported) ([[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]).

## Relationships

- Supplier to [[Cursor]] ([[2026-06-09 RAG Is Dead Right]]).
- Sits with [[Mixedbread]] on the side that keeps vector search in the agent's toolset, against [[Hornet]]'s BM25-plus-grep position and Claude Code's grep-only choice ([[2026-06-09 RAG Is Dead Right]]; [[2026-09-16 Design Agents as Knowledge Agents]]; [[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]). See [[Retrieval Engineering#Open Questions]].
- Supplier to [[Bridgewater]] ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]); joint permissions talk with [[Aaron Linsky]] ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).
- Storage backend for [[LlamaIndex]] ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- Supplier to [[Legora]] ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- Its namespace-per-tenant, object-storage design is the dedicated-engine side of [[Vector Databases#Open Questions]], against [[Oracle]]'s converged database ([[2026-09-16 Connect AI to Billions of Legal Documents]]; [[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

## Open Questions

- The talk shows Cursor's numbers, not turbopuffer's own; the wiki has no benchmark of turbopuffer itself. Update (2026-12-31): Legora's dashboard adds a customer's latency numbers against its own degraded Postgres, not an independent benchmark ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- Bridgewater's account of native filtering is a customer's description with an illustrative slide; it gives no recall or latency numbers ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). Update (2027-01-01): turbopuffer's own slides give "~95% recall" and 120 ms P90 on Bridgewater's data, vendor-reported with no method, top-k or selectivity stated; Benesch says both "450 million" and "400 million" vectors ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).
