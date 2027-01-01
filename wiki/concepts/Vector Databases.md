---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-07-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-15-38.jpg]]", "[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-16-44.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]", "[[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]", "[[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]", "[[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]", "[[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]", "[[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]"]
related: ["[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[Metadata Filtering]]", "[[turbopuffer]]", "[[Legora]]", "[[LlamaIndex]]", "[[Oracle]]", "[[Bridgewater]]", "[[Neo4j]]", "[[Retrieval-Augmented Generation]]", "[[Agentic Search]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[2026-06-09 RAG Is Dead Right]]", "[[Elastic]]", "[[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]", "[[2026-12-03 From Filesystems to Databases]]", "[[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]", "[[2026-10-14 Your Fridge Is a Valid Payment Device]]", "[[2026-10-11 Vector Isn't Enough Hybrid Search]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]"]
supersedes: []
superseded_by: []
tags: [retrieval, vector-search, infrastructure, self-hosting]
aliases: [Vector Database, Vector DB, Vector Store, Vector Index, ANN Index, Approximate Nearest Neighbour Search, Object-Storage Search, Object-Storage-Native Search, Multi-Tenant Search, Namespace per Tenant]
---

The storage and serving layer under retrieval: where embeddings (and, in most 2026 engines, full-text indexes and metadata) live, how approximate nearest-neighbour (ANN) search is run over them, and how many tenants share the hardware. The wiki's sources split on where it belongs (inside a general-purpose database or in a dedicated engine) and on how it is laid out (in memory, or on object storage with caches) ([[2026-09-16 Connect AI to Billions of Legal Documents]]; [[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

## Explanation

### Where the index lives

| Option | Example in the wiki | Claimed trade-off |
|---|---|---|
| Extension in the OLTP database | Postgres with pgvector (DiskANN) and tsvector at [[Legora]]; pgvector as the seed store in [[Neo4j]]'s CrabRAG demo | "One operational world", isolation "for free"; at Legora it broke when the working set outgrew memory and tsvector is not BM25 ([[2026-09-16 Connect AI to Billions of Legal Documents]]; [[2026-07-22 CrabRAG Graph Memory Not More Tokens]]) |
| Converged database | [[Oracle]] AI Database 26ai: HNSW, Oracle Text, RRF and rerank in one engine | One engine, one query interface, no synchronisation between stores (vendor workshop) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]) |
| Search cluster | Elasticsearch ([[Elastic]]) at Legora, per region | Simple at first; "cost prohibitive with huge corpus" because everything must live in the cluster ([[2026-09-16 Connect AI to Billions of Legal Documents]]) |
| Object-storage-native engine | [[turbopuffer]]; [[LlamaIndex]]'s index store | Every vector in S3 with memory and SSD caches for what is queried; cheap at rest ("~50× less than all-in-memory", LlamaIndex slide), slow writes ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]; [[2026-09-16 Connect AI to Billions of Legal Documents]]) |

### Object-storage-native design

- Writes go straight to object storage into a write-ahead log, with no disk replication or consensus; a write takes hundreds of milliseconds, acceptable for search but not for transactions. Indexers build vector and text indexes in the background; stateless query nodes are read replicas with memory and NVMe caches, routed with cache affinity (Simon Eskildsen, [[turbopuffer]]) ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- Round trips are the cost model: S3's P99 is about 200 ms for a 1 MB object, so a query should need about three round trips; data is "puffed" up and down the memory hierarchy (registers, CPU caches, DRAM, NVMe, object storage) so the hot part sits high and most data sits on the cheapest tier ([[2026-09-16 Connect AI to Billions of Legal Documents]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-07-28.jpg]]

### Graph indexes and cluster trees

- Graph ANN indexes such as HNSW are walked hop by hop from an entry point; that suits memory, but on disk or object storage every hop is a round trip ([[2026-09-16 Connect AI to Billions of Legal Documents]]). [[Oracle]] runs cosine search over HNSW inside its database ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- A cluster tree (clusters of clusters, "a very very complicated B-tree") keeps root centroids in DRAM and leaves on SSD, so a search touches few objects; Eskildsen calls it "fundamentally the cheapest way that you can run a database" at tens to hundreds of billions of vectors (vendor claim) ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- Clusters also make filtering cheap: turbopuffer's native filtering looks only in the nearest clusters that contain matches ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). See [[Metadata Filtering]]. Its CTO Nikhil Benesch adds that attribute indexes map each filter value to clusters, that clusters hold about 200 documents, and quotes 120 ms P90 with permission filters over ~400 million vectors (vendor-reported) ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).
- Why an index at all (napkin math, turbopuffer slide): at 1 kB per document a brute-force scan of 100 million documents takes 5 s from memory, 12.5 s from SSD and 50–1,000 s from S3, against a 100–200 ms target; at 10k documents anything is fast enough ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-15-38.jpg]]

### Multi-tenancy: the namespace as the unit

- Isolation in layers (turbopuffer, AI Engineer New York 2026): org (IP allowlisting, SSO, API keys), cluster (encryption at rest and of the cache, private networking, single-tenant compute, data residency, BYOC, BYOB, namespace isolation), namespace (CMEK) and, innermost, document-level permission filters inside a namespace (vendor slide) ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).

- Hash-partitioning many tenants into a few thousand shared partitions mixes hot and cold tenants, so every query drags cold data through memory; at Legora that thrashed Postgres's cache and took P99 from about 100 ms to 20 s (self-reported) ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- One namespace per tenant, project or jurisdiction ("a directory on S3 that's isolated from everything else") lets an idle namespace cost only storage and a hot one stay cached; LlamaIndex likewise uses one namespace per index, "millions of namespaces all walled off" ([[2026-09-16 Connect AI to Billions of Legal Documents]]; [[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- Regulated customers: per-namespace encryption keys (customer-managed, revocable), per-namespace buckets (even in the customer's cloud account), and per-region deployment for data residency; caches that hold plaintext (Legora's case: the NVMe cache) have to pass the same isolation review ([[2026-09-16 Connect AI to Billions of Legal Documents]]).

## Examples

- Legora: Elasticsearch → per-region Elasticsearch → partitioned Postgres → one turbopuffer namespace per project; median latencies down by about an order of magnitude (self-reported) ([[2026-09-16 Connect AI to Billions of Legal Documents]]).
- LlamaIndex's multi-tenant index for millions to tens of millions of documents, object storage first with an SSD/RAM cache, turbopuffer as one pluggable backend (self-reported) ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- Bridgewater's 100-million-document Vault on turbopuffer at 100+ agent queries a second (self-reported) ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- Cursor's codebase indexes on turbopuffer, with some customers storing "trillions of tokens" (vendor-reported) ([[2026-06-09 RAG Is Dead Right]]).
- Graded relevance in the embedding space (DoorDash, 2026): a two-tower encoder with multi-level supervised contrastive loss, then hard negatives and positives mined by ANN search, relabeled by an LLM and refined with multi-level circle loss, widened the relevance-2-vs-1 margin from 0.10 to 0.18 (self-reported) ([[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]).
- Inference inside the database (Elastic, 2026): binding the embedding endpoint to the field guarantees the same model at ingest and query, and keeps the embedding call, often the end-to-end bottleneck, inside the platform; indexes are HNSW (DiskANN as an option) with int8 quantization by default and BBQ or DiskBBQ to cut memory ([[2026-10-11 Vector Isn't Enough Hybrid Search]]).
- JVector in OpenSearch ([[OpenRAG]], 2026): replaces the default k-NN plugin (HNSW or IVF) with a DiskANN-based index that supports live indexing and does not need to fit in memory ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]).

## Related Ideas

- [[Hybrid Search]]: the lexical and vector indexes most engines now serve together.
- [[Metadata Filtering]]: filters and permissions pushed into the store.
- [[Retrieval Engineering]]: hub; this page is the storage part of its indexing layer.
- [[Agentic Search]]: agents issue tens to hundreds of queries per task, so per-query latency and QPS matter more than for one-shot RAG ([[2026-09-16 Connect AI to Billions of Legal Documents]]).

## Open Questions

- Converged or dedicated? [[Oracle]] argues for one engine for vectors, text and relational data ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]); [[Legora]] moved search into the Postgres it ran for OLTP for the same reason and left it when hot and cold tenants shared partitions ([[2026-09-16 Connect AI to Billions of Legal Documents]]). Legora's failure was its partitioning scheme and working set at hundreds of millions of documents; whether a converged database with per-tenant isolation would have held is not tested in the wiki.
- Graph or tree index? Eskildsen's case against graph indexes is about object storage and disk ([[2026-09-16 Connect AI to Billions of Legal Documents]]); in-memory HNSW is the default in Oracle's workshop ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). No source compares recall, latency and cost of the two at one scale.
- Cost numbers are vendor or customer claims: "~50× less than all-in-memory" is LlamaIndex's slide, the order-of-magnitude latency gain is Legora's dashboard, and "the cheapest way" is turbopuffer's CEO; no independent benchmark is in the wiki.
