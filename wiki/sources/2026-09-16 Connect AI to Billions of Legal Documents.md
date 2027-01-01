---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-04-58.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-05-46.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-07-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-11-42.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-12-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-13-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-14-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-15-38.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-19-16.jpg]]"]
related: ["[[Legora]]", "[[turbopuffer]]", "[[Vector Databases]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[Metadata Filtering]]", "[[Agentic Search]]", "[[Graph RAG]]", "[[Retrieval-Augmented Generation]]", "[[Oracle]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[Bridgewater]]", "[[Elastic]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]"]
supersedes: []
superseded_by: []
tags: [retrieval, vector-search, hybrid-search, multi-tenancy, case-study]
aliases: [Connect AI to Billions of Legal Documents, How to Connect AI to Billions of Legal Documents, Legora turbopuffer Talk]
---

A 20-minute joint talk by Jacob Lauritzen (engineer, [[Legora]]) and Simon Eskildsen (CEO and co-founder, [[turbopuffer]]) at AI Engineer World's Fair 2026 (Track 3, Search & Retrieval, 30 June 2026; posted 16 September 2026). Lauritzen walks Legora's search infrastructure from one Elasticsearch cluster, through one per region and a multi-tenant Postgres that broke at about 400 million documents, to one turbopuffer namespace per legal project; Eskildsen explains why an object-storage-native engine with the namespace as its unit of isolation suits regulated customers, and how its vector (cluster tree) and full-text (inverted index) search keep round trips to object storage few ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]). Video: https://www.youtube.com/watch?v=V-isu4eTHgw

This is a customer and vendor on one stage: Legora's latency numbers are self-reported from its own dashboard, and the architecture claims are turbopuffer's.

## Key Points

### Two kinds of legal search

- Legora is "a collaborative AI platform for legal work" for law firms and in-house legal teams: contract review at volume, drafting, legal research and collaboration (00:40) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- **Project search**: a project is the unit of work (his example: one acquisition, with all its employment agreements and supplier contracts uploaded), search is confined to the project, and projects range from tens to millions of documents (01:24) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- **Legal research**: "a deep research style workload" across laws, previous cases and regulations, used to answer how-do-I questions and to support litigation (01:50–02:32) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

### Project search: four architectures

Legora's corpus grew from hundreds of thousands to about two billion documents (slide chart up to roughly 2,000M documents by mid 2026) (02:40) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]):

| Stage | Setup | Why it changed |
|---|---|---|
| 01 Elastic, single region, single tenant | One blob store for raw documents, one Elasticsearch cluster for indexing and search, one index per tenant | "Super simple, worked relatively well initially" |
| 02 Elastic, multi-region, single tenant per region | The whole setup copied for EU, US and Asia Pacific | Data residency: US, EU and Australian customers each want processing to stay in their region; "lots of overhead" |
| 03 Postgres, multi-tenant | pgvector (DiskANN) and tsvector; chunk table hash-partitioned by project into about 4,000 partitions | Enterprise isolation demands plus one operational world; broke at scale |
| 04 turbopuffer | One namespace per project, one cluster | Current |

- Enterprise requirements (04:00): the largest banks and law firms ask for "full physical isolation" (in practice "they want their own database") and customer-managed encryption keys: the customer holds the key in a key vault, grants Legora read access, Legora encrypts and decrypts their data at rest with it, and revoking access makes the data unreadable ([04:00](https://www.youtube.com/watch?v=V-isu4eTHgw&t=240s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- Why Postgres (04:48): Legora already ran per-region Postgres for OLTP, so moving search there gave "one operational world" and isolation "for free" (slide); "it actually worked surprisingly well". The query pipeline on the slide: expand query, embed queries, BM25 search and vector search, reranker, results; ingest: store document, parse, embed chunks, index chunks. Cost of the choice: tsvector, "not BM25", "we lost a little bit of retrieval performance there" ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-04-58.jpg]]

- How it broke (05:46): projects are worked hard for a while and then never opened again. Bin-packing projects into partitions by key put hot and cold projects in the same partitions, partitions grew large, and each query made Postgres pull a big partition into memory and evict the last, "thrash[ing] the cache all the time". Search and ingestion P99 went from about 100 ms to 20 seconds ([06:13](https://www.youtube.com/watch?v=V-isu4eTHgw&t=373s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]). The overlay slide adds: "With more data, PG died", "DiskANN indexes 4x the size of underlying data", "The working set across partition indexes couldn't fit in memory", "~20s p99 retrieval [and] insert latency (initially 100s of ms)" (05:46).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-05-46.jpg]]

- The move to turbopuffer came at about 400 million documents (06:40). One namespace per project gave "real BM25" and "much better relevancy", better latency, one cluster for all tenants instead of many Postgres instances, lower cost because the engine queries the blobs Legora stores anyway, and no partition problem: "if a project's not used it's just in blob" (06:45). Slide: "A single cluster across all tenants with native isolation (cold projects stay cold) => much lower cost => way simpler to operate" ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

### Writing straight to object storage

- Eskildsen (07:56): a write goes directly to object storage (S3), with "no disk replication ... no Paxos": hundreds of milliseconds per write. That is "the fundamental trade-off": wrong for a Shopify inventory reservation in a flash sale, fine for search, where slow writes are acceptable as long as reads are fast ([07:56](https://www.youtube.com/watch?v=V-isu4eTHgw&t=476s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- Writes land in a write-ahead log (think 1.json, 2.json, 3.json); in the background indexers build the vector, text and other indexes. A namespace is turbopuffer's table: "a directory on S3 that's isolated from everything else". All query nodes are read replicas; a query goes with affinity to the node most likely to have the namespace cached, checks the memory cache, then the NVMe SSD cache, then object storage (08:32–09:26). Slide: indexers and query nodes in a turbopuffer region, object storage holding an indexing queue and `/{org_id}/{namespace}/` with `/wal` and `/index`; "unlimited read replicas", "query-index separation" ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- Round trips dominate: S3's P99 for a 1 MB object is about 200 ms, so "everything in turbopuffer is optimized around doing as much work in as few round trips as possible", ideally about three; few round trips with high concurrency also use modern disks well (09:26) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-07-28.jpg]]

### The namespace as the unit of isolation and encryption

- With the namespace as "the atomic unit of separation", each namespace can use its own encryption key and its own bucket; some customers keep namespaces in thousands of buckets so their own customers have the bucket in their cloud account. Keys can be shared, rotated and namespaces re-encrypted or moved at namespace level (09:58–10:24) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- Object storage (S3, GCS, Azure Blob Storage) and the memory cache passed Legora's physical-separation review; the NVMe SSD cache did not, because turbopuffer treated it as volatile like memory and the customer did not. Instead of building encryption into the disk cache, they disabled it for those Legora workloads and found memory-cache-only performance good enough to keep (11:03); turbopuffer says it will support an encrypted disk cache for multi-tenancy later ([11:03](https://www.youtube.com/watch?v=V-isu4eTHgw&t=663s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

### Results: an order of magnitude

- Legora's dashboard (slide "Latencies improved by an order of magnitude", prod-eu, self-reported) (11:42) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]):

| Panel | Postgres | turbopuffer |
|---|---|---|
| Insert latency | 14.5 s | 294 ms |
| Semantic search latency | 1.34 s | 80.9 ms |
| Sparse search latency | 817 ms | 78.2 ms |
| Get chunks latency | 255 ms | 105 ms |

- Lauritzen calls these median latencies and says P99 improved even more; the dashboard panels are titled "Average" (11:42). Latency matters more for agents: one RAG-style lookup is tolerable, but "if you have an agent that does 20 queries, 100 queries these really really add up" ([12:07](https://www.youtube.com/watch?v=V-isu4eTHgw&t=727s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-11-42.jpg]]

### Legal research: ten billion vectors, graph-like filtering

- Slide "What makes it hard?" (12:18): "Huge scale: 10B+ vectors and growing quickly"; "High QPS: 1B queries/mo, spikes to 1k QPS", because each research query fans out into many queries; "Heavy filtering for graph-like retrieval": hierarchical (statutes > federal case law > agency decision), temporal validity ("are there other documents that explicitly or implicitly overrule this one?") and conditional connections (exemptions and pre-conditions stated in other documents). Finding one regulation means finding the others that modify it, which "explodes the search" ([12:44](https://www.youtube.com/watch?v=V-isu4eTHgw&t=764s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-12-18.jpg]]

- From Elasticsearch to turbopuffer (13:26): Elasticsearch became "cost prohibitive with huge corpus" because everything had to live in it; on turbopuffer each jurisdiction is a namespace (slide tree: EU > Germany, Denmark > Bavaria, Saxony > Munich, Nuremberg). Access is very imbalanced between jurisdictions and courts: EU law is queried constantly, Danish law rarely, so cold namespaces stay on blob storage, and for a deep-research workload 500 ms to fetch a cold namespace is acceptable ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-13-26.jpg]]

### The memory hierarchy

- "Puff up the memory hierarchy" (14:25): turbopuffer's skill is deciding which data sits at which level. Frequently queried namespaces such as EU law live near NVMe and memory; economics, latency and the right access pattern (round trips, random versus sequential reads) change at each level, and the goal is to push as much data as far down the hierarchy as possible for the best performance per cost ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- The pyramid on the slide, partly legible behind a transition: CPU registers, L1/L2/L3 cache, main memory (DRAM), NVMe SSD (direct I/O cache) and cloud object storage (S3, GCS, Azure Blob), from fastest and most expensive to cheapest and slowest, with object storage at petabytes to exabytes and about 1–10 GB/s (14:18) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-14-18.jpg]]

### Why a tree beats a graph on object storage

- Two ways to do vector search: navigate a graph or search a tree of clusters. A graph index is entered at a centre and walked node by node; on object storage each hop is a 200 ms P99 round trip, so graph tricks (shrinking the diameter) fight the fact that graphs suit the random-access trade-off of memory and registers, "but not further down the memory hierarchy" ([15:38](https://www.youtube.com/watch?v=V-isu4eTHgw&t=938s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- turbopuffer clusters vectors, then clusters the clusters, into a tree, "a very very complicated B-tree" over the vector space. The root centroids are read on every search and stay in DRAM; the leaves with the documents sit on SSD, one ~1 ms round trip at the end. "This is fundamentally the cheapest way that you can run a database, period", also for web search at tens to hundreds of billions of documents, which some customers index into turbopuffer (16:38–17:33) (vendor claim) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-15-38.jpg]]

### How full-text search works

- Full-text search is "a hashmap": each token of each document is a key, the value is the set of document IDs containing it. "New York population" looks up three sets and intersects them while scoring; a document with "york" counts more than one with "new" because "york" is rarer, and "when people say BM25, this is the scoring that they're referring to" (17:45–18:12) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).
- Round trips again: first fetch the relevant part of the dictionary (maybe one round trip before that to find it), then the posting lists, compressed to be small; intersect while using as little memory bandwidth as possible, and stop considering documents that can no longer reach the top (once enough high-scoring "population" and "york" documents are seen, documents with only "new" are irrelevant). The slide shows each term with a max score (new 2.0, population 4.0, york 5.0), its posting list and a top-3 heap (18:37) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]). Inference: this is max-score pruning of the WAND family described on [[Hybrid Search]].
- "Counterintuitively to most people, text search at web scale is more difficult and more computationally expensive than doing vector search" ([19:04](https://www.youtube.com/watch?v=V-isu4eTHgw&t=1144s)) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-19-16.jpg]]

### Legora's takeaways

- Retrieval is "key to legal reasoning"; turbopuffer is easy to operate with many tenants (separate Elasticsearch clusters per tenant "would be just hell"), supports data residency and CMEK natively, and is cost-efficient for workloads with "a long tail of cold indices" that can accept a small latency cost; the team now works on product rather than "scalability and infra" (19:16–20:14) ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]).

## Entities

- [[Legora]]: the customer; collaborative AI platform for legal work.
- [[turbopuffer]]: the search engine; Simon Eskildsen is its CEO and co-founder (no page; his substance here is turbopuffer's architecture, compiled on its page).
- Jacob Lauritzen: Legora engineer, the first speaker (no page; one talk).
- [[Oracle]]: not mentioned; its converged-database argument is the counter-position to Legora's Postgres lesson (see Open Questions).
- Passing mentions: Elasticsearch, Postgres (pgvector, DiskANN, tsvector), S3, GCS, Azure Blob Storage, Shopify (as a write-latency counter-example), Cursor (as a turbopuffer customer), Linear, Figma, Notion and GitHub (as analogies for Legora).

## Concepts

- [[Retrieval Engineering]] (hub), [[Vector Databases]], [[Hybrid Search]], [[Metadata Filtering]], [[Agentic Search]], [[Graph RAG]], [[Retrieval-Augmented Generation]].

## Notable Quotes

- "Why would you ever put your vectors into [Postgres]? It actually worked surprisingly well" (04:48), until hot and cold projects shared partitions.
- "If a project's not used it's just in blob" (06:45).
- "If you have an agent that does 20 queries, 100 queries, these really really add up" (12:07).
- "Everything in [turbopuffer] is optimized around doing as much work in as few round trips as possible" (09:26).
- "Text search at web scale is more difficult and more computationally expensive than doing vector search" (19:04).

## Transcript Corrections

- 00:30, 06:45, 07:28, 13:26, 19:41 "Turopuffer", "turbuffer", "turbo puffer", "Turboper", "turbo buffer", "Turbo" → "turbopuffer" (slides; VOCABULARY.md)
- 00:40, 01:07, 01:24, 09:58, 11:03, 19:16 "Lor", "Lorra", "Lora", "legora" → "Legora" (title, slides)
- 01:07 "a linearfigmas notion GitHub" → "a Linear, Figma, Notion, GitHub" (context)
- 02:52, 03:34, 13:26 "elastic search" → "Elasticsearch" (slides "Elastic", "ES")
- 04:48, 04:58, 06:13 "Postgress" → "Postgres" (slides "Postgres", "PG")
- 04:58 "OOLTP" → "OLTP" (slide 04:58)
- 04:58 "PG vector uh specifically disk NNN TS vector" → "pgvector, specifically DiskANN, [and] tsvector" (slide 04:58)
- 05:25 "binack them into the partitions" → "bin-pack them" (Inference: context; the description calls it "a packing problem")
- 04:00 "key volt" → "key vault" (Inference: context)
- 19:41 "cmech" → "CMEK" (customer-managed encryption keys, described at 04:00; Inference: context)
- 07:56 "obic storage" → "object storage" (slide 07:28)
- 07:56 "paxas" → "Paxos" (Inference: context, consensus replication)
- 08:32 "colmer indexes" → "ColBERT indexes" (Inference: context; late-interaction multi-vector index, listed next to vector and text indexes)
- 10:24 "Azure BOP stories" → "Azure Blob Storage" (slide 14:18 "Azure Blob")
- 09:26, 10:24 "NVME" → "NVMe" (slide 07:28)
- 11:03 "multi-tenency" → "multi-tenancy" (VOCABULARY.md)
- 16:38 "root centroidids" → "root centroids" (slide 15:38)
- 17:45 "fulltech search" → "full-text search" (context)
- 07:28 "Jake" = Jacob Lauritzen (description)

## Open Questions

- Converged database or dedicated search engine? Legora left Elasticsearch for the Postgres it already ran for OLTP ("one operational world") and then left Postgres when hot and cold tenants shared partitions ([[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]); Ignacio Martinez ([[Oracle]]) argues for one converged engine for vectors, text and relational data to avoid sync overhead ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). Legora's failure was partitioning and working-set size, not convergence as such, and its scale (hundreds of millions of documents) is not what Oracle's workshop showed. See [[Vector Databases#Open Questions]].
- Is BM25 cheap? Eskildsen says text search at web scale costs more than vector search; Bergum (Hornet) calls BM25 cheap because it needs no embedding inference ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]). Inference: they count different costs (query-time intersection over huge posting lists versus embedding models at ingest and query); neither gives numbers. See [[Hybrid Search#Open Questions]].
- Graph-like retrieval without a graph: Legora handles hierarchy, temporal validity and exemptions with heavy filtering and query fan-out over namespaces, not a graph database; the talk does not say how overruled cases or exemptions are found (metadata, links, or the agent). See [[Graph RAG#Open Questions]].
- Median or average? Lauritzen says the dashboard shows medians and that P99 improved even more; the panels say "Average" and no P99 is shown. The Postgres numbers are from the degraded period, so the comparison overstates the gap against a healthy Postgres.
- Tenant count at 19:16 is garbled ("70 plus tenants. We have 100, we have 200 tenants") [?]; the number of Legora tenants is unclear.
- Graph indexes versus trees: Eskildsen's argument concerns graph indexes on object storage or disk; [[Oracle]] (HNSW) and Neo4j's demo (pgvector) use graph or in-database indexes in memory-resident settings. No source in the wiki benchmarks the two index types at the same scale. See [[Vector Databases#Open Questions]].
- The disk-cache experiment has no numbers: "the performance ... was so good" with memory cache only, for some Legora workloads.
