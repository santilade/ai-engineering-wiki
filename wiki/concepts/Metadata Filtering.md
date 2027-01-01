---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-10-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-06-24.jpg]]", "[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]", "[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-17-24.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-12-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-13-26.jpg]]", "[[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-07-20.jpg]]", "[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]", "[[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]", "[[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]", "[[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]", "[[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]", "[[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]", "[[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]"]
related: ["[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[turbopuffer]]", "[[Bridgewater]]", "[[Ontology Engineering]]", "[[Agentic Search]]", "[[Retrieval-Augmented Generation]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Legora]]", "[[Vector Databases]]", "[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[Zep]]", "[[2026-05-08 Agentic Search for Context Engineering]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[Neo4j]]", "[[2026-10-10 Beyond RAG A Relational Context Engine]]", "[[Text-to-Query]]", "[[2026-09-16 Where RL Will Take Search]]", "[[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]", "[[2026-10-14 Your Fridge Is a Valid Payment Device]]", "[[2026-10-05 From Raw Documents to AI-Ready Data]]", "[[2026-10-11 Vector Isn't Enough Hybrid Search]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]", "[[Agent Security]]", "[[Aaron Linsky]]", "[[Mixedbread]]"]
supersedes: []
superseded_by: []
tags: [retrieval, vector-search, search, security]
aliases: [Permission-Aware Retrieval, ACL Filtering, Access Control Filtering, Filtered Vector Search, Filtered Search, Pre-filtering, Prefiltering, Post-filtering, Postfiltering, Native Filtering, Metadata Filters, Time-Aware Retrieval, Metadata Projection, Trust Filtering, Permission Filtering, Permission Filters, Entitlements Filtering]
---

Restricting a search to documents whose metadata (date, source, asset, country, author) match a condition, alongside or inside the relevance ranking. In vector search the hard part is combining the filter with approximate nearest-neighbour search without losing recall or speed ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).

## Explanation

### Why filters matter

- In [[Bridgewater]]'s production traces a query "almost always" carried a condition: as of a certain date, from a certain source, or about a specific asset ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- The filter is only as good as the metadata: Bridgewater tags every document with the countries, concepts, markets and, "most importantly", the time period it discusses, aligned to its ontology ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). See [[Ontology Engineering]].
- Time as part of the query: connected to the Vault, the agent reasons that a question about current market views needs data from October 1 to 8 and searches that window, where web search had answered from a three-month-old note ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- Filters are one of the retrieval tools an agent uses, next to vector, BM25, grep, glob and regex, in [[turbopuffer]]'s definition of retrieval ([[2026-06-09 RAG Is Dead Right]]).
- Graph-like legal retrieval as filtering ([[Legora]], 2026): legal research needs "heavy filtering for graph-like retrieval": authority hierarchy (statutes > federal case law > agency decision), temporal validity (is this overruled, explicitly or implicitly?) and conditional connections (exemptions and pre-conditions stated in other documents); each research question fans out into many filtered queries, up to 1k QPS (slide, self-reported) ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Graph RAG]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-12-18.jpg]]

### Three ways to filter a vector index

Linsky's comparison (slide marked "diagram is illustrative") ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]):

| Strategy | How | Speed | Recall |
|---|---|---|---|
| Post-filtering | Search the whole index, then filter the top n by metadata | Fast | Can be low (slide: "~10%"): the globally nearest results may not match the filter |
| Pre-filtering | Filter first, then compute distances for every match | Can be very slow | Very good |
| Native filtering ([[turbopuffer]]) | Look only in the nearest clusters that contain matches, score only those | Fast, like post-filtering | Close to pre-filtering |

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-10-20.jpg]]

- The query plans behind the table, from turbopuffer's CTO Nikhil Benesch (vendor slides) ([[2026-10-25 Can Your AI Analyst Keep a Secret]]):
  - Post-filtering: nearest neighbours, evaluate filter, sort, return top k. "Good: fast, uses vector index; bad: poor recall", because "the nearest neighbors don't match the filter": a user who sees only a far corner of the space spirals outwards and gives up with, say, 40 of the 100 results wanted.
  - Pre-filtering: find all documents matching the filter, compute distance to each. "Good: 100% recall; bad: slow; does not use vector index": a user allowed 50 million of 100 million documents is back to a near-full scan (5 s from memory at 100M documents on the napkin-math slide).
  - Native filtering: attribute indexes map each filter value to the clusters that hold matches; find clusters with at least one match, evaluate candidates in the closest, sort, return top k. "~95% recall", "index-aware filter evaluation"; clusters hold about 200 documents.

### Permissions as filters

- "Access control can't be bolted on later" (George He, [[LlamaIndex]], 2026): at ingest the connector reads each document's access list (groups and users) from the source, such as Google Drive or SharePoint; at export the list is written beside the vector as a filterable attribute in the same record; at query time the caller's groups are intersected with `allowed_groups`, and "the filter is pushed into the store, not applied after" (slide) ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- The same mechanism carries ordinary metadata such as year or company, tagged at ingest, "because when you have too many documents, you need to filter by metadata"; multi-tenancy is a namespace per index ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-17-24.jpg]]
- Keep the model away from the permission fields (Peter Werry, Unblocked, July 2026): in generated queries, tenant IDs and ACL fields are left out of what the model sees and synthesizes, and the server injects them on every query, so a model-written query cannot cross a tenant boundary ([[2026-10-10 Beyond RAG A Relational Context Engine]]).

- Permissions as the filter the AI analyst always carries (Bridgewater and turbopuffer, AI Engineer New York 2026): public web documents need no permission check, but every private email, memo and report has its own permission set, so every Vault search runs with the asking user's filter, `viewers Contains 1 OR groups ContainsAny [B, C]` plus `deleted Eq False`. "You express permissions as filters, we make the filters fast at 100M+ scale" (slide); the result is 120 ms P90 over ~400 million vectors (vendor-reported) ([[2026-10-25 Can Your AI Analyst Keep a Secret]]). See [[Agent Security]], [[Agent Identity]].
- The cost sits in the write path: nested groups amplify into many per-document entries that the customer must push to the store, and a group membership change rewrites every affected document, which is slow (turbopuffer's "limitations" slide) ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).

### Namespaces as coarse filters

- Partitioning by namespace does part of a filter's job before search starts: Legora gives each legal project its own [[turbopuffer]] namespace, so project search never scans another tenant, and each jurisdiction its own namespace (EU, Germany, Bavaria, Munich ...), so hot jurisdictions stay cached and cold ones stay on object storage ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Vector Databases]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu/00-13-26.jpg]]

### Inherited trust tags (metadata projection)

- In an LLM-built knowledge graph the metadata has to follow derivation: [[Zep]]'s Graphiti tags a source episode once at ingestion (`source=EHR · verified=true`) and every entity and fact extracted from it inherits the tag, so "if the agent wants to retrieve only facts from verified clinical sources, it's very simple to filter for the appropriate tag as we walk the graph" ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).
- A fact with several parents can carry mixed tags. Chalef leaves the policy to the agent: for an allergy flag any one source should count, for a consent-on-file fact every source must be verified ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-07-20.jpg]]

## Examples

- Bridgewater's Vault entitlements: users and groups per document, filtered on every query; the first implementation "fell over" as documents grew, native filtering on turbopuffer replaced it ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).
- Bridgewater's Vault: about 100 million documents, filters by date, source and asset, served at agent scale (100+ queries a second) on turbopuffer after trying it against pre- and post-filtering (self-reported) ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- LlamaIndex's demo index: 135 Alphabet filings synced from Google Drive with source metadata (checksum, modified time, revision ID) that can be tagged by year or company for the agent to filter ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- Graphiti's patient graph: a `verified` tag on the EHR episode inherited by the allergy fact, against an unverified intake-chat parent ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).
- Filters and aggregations inside the query tool ([[Elastic]] workshop): "how many sessions are on April 8th?" became an ES|QL filter plus count (27), instead of returning every session and letting the model count, which fills the window and models do badly; metadata fields (day, time, room, speaker) were filterable but not embedded ([[2026-05-08 Agentic Search for Context Engineering]]).
- Hierarchical IDs as filters ([[Neo4j]] workshop, July 2026): every document and section node carries a URI path (`technical-library/recalls/...`), so "one `STARTS WITH` turns any subtree into a search scope", applied as a post-filter after Lucene full-text search ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
- Filters set by a trained searcher: SID-1 "can set metadata filters on the fly" and constrain its search while iterating, a policy learned with RL rather than designed (vendor claim) ([[2026-09-16 Where RL Will Take Search]]).
- Metadata as agent hints rather than filters (In The Pocket, 2026): each chunk carries document name and pages (source card), section hierarchy (citations, section fetch), chunk index (rebuild order), rulebook ID, an LLM-written rulebook summary and business-logic fields (rulebook type, roles, has-table), returned with search results so the agent decides what to fetch next ([[2026-10-14 Your Fridge Is a Valid Payment Device]]).
- LLM-generated tags as the filter source (Deasy Labs, 2026, vendor demo): a taxonomy of tags, each a prompt with optional valid values, some conditional on a parent tag (contract type only for legal files); every tag carries evidence and a confidence score, and two filters cut 339 files to 20 before anything reaches the vector database ([[2026-10-05 From Raw Documents to AI-Ready Data]]).

## Related Ideas

- [[Hybrid Search]]: filters apply to the lexical and the vector half alike.
- [[Agentic Search]]: the agent decides which filters to set, for example the date window.
- [[Vector Databases]]: where filters, permissions and namespaces are enforced.
- [[Agent Security]]: permission filters keep an agent that reads private corpora to what its user may see.
- [[Retrieval-Augmented Generation]]: stale or missing metadata, like stale embeddings, silently changes what retrieval returns.
- [[Graph RAG]]: tags inherited along lineage edges, so a filter can follow derivation ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).

## Open Questions

- The ~10% recall for post-filtering is illustrative; no measured recall or latency for the three strategies is in the wiki, and "native filtering" is described by a customer, not by turbopuffer ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). Update (2027-01-01): turbopuffer now describes it itself, with "~95% recall" and 120 ms P90 on its slides (vendor-reported, no method), and gives no post-filtering recall figure, only an example of 40 of 100 results ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).
- Who sets the filter: the agent from the question (Bridgewater's date window) or the application? The talk does not say how often the agent's chosen window is wrong ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- Filter or graph for legal relations? Legora describes overruling and exemptions as filtering problems ([[2026-09-16 Connect AI to Billions of Legal Documents]]), the multi-hop relations [[Graph RAG]] sources model as graph edges ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]); the talk does not show how the relations get into the metadata.
- ACL changes at scale: George He names pulling permission metadata from Google Drive or SharePoint "without reindexing and reparsing" as a hard production problem; the talk shows the record layout, not how fast an ACL change reaches the index ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]). turbopuffer lists the same problem as its own limitation: a group membership change means rewriting all affected documents ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).
- Filter or embed better? Near-identical documents from different years collapse to nearly one vector point (Shakir, [[Mixedbread]]), which Mixedbread answers with multi-vector embeddings ([[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]) and [[Bridgewater]] with a time-period tag in metadata. No source compares the two.
