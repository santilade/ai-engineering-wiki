---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]"]
related: ["[[Bridgewater]]", "[[Aaron Linsky]]", "[[turbopuffer]]", "[[Metadata Filtering]]", "[[Vector Databases]]", "[[Retrieval Engineering]]", "[[Agent Security]]", "[[Agent Identity]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-03 Tethered Our Agents Are Us]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]"]
supersedes: []
superseded_by: []
tags: [security, retrieval, vector-search, enterprise-search, case-study, finance]
aliases: [Can Your AI Analyst Keep a Secret, Bridgewater turbopuffer Permissions Talk, Permission-Aware Vector Search Talk]
---

An 18-minute talk at AI Engineer New York 2026 (breakout session, 14 October 2026; posted 25 October 2026) by [[Aaron Linsky]], head of product engineering at [[Bridgewater]] Associates, and Nikhil Benesch, CTO of [[turbopuffer]]. An AI analyst that searches private documents must only see what the asking user may see, and every email, memo and report carries its own permissions; the Vault's first permission-filtered search "fell over" as documents grew, and turbopuffer's "native filtering" (use the vector index's clusters, skip clusters with no permitted document) is the fix, at a vendor-reported 120 ms P90 across about 400 million vectors ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]). Video: https://www.youtube.com/watch?v=u_jvuCjuvEk

## Key Points

### The permission problem

- An AI analyst takes a user's question, thinks, and searches for facts to ground its investigation. Public web documents carry no permissions and can be fed to the analyst whoever asks ("easy"); private documents each carry "complex permission sets" (groups, individual assignments), "a classically hard problem in information retrieval" (Benesch, 00:32–02:00) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).
- Inference: the analyst retrieves with the asking user's permissions, so the secret is kept by the search layer, not by the model; the talk does not discuss what the model may do with what it retrieves. Compare Two Sigma, whose agents run as the user ([[2026-09-03 Tethered Our Agents Are Us]]), and Legora, which isolates tenants by namespace rather than by filter ([[2026-09-16 Connect AI to Billions of Legal Documents]]).

### Bridgewater's research loop and the Vault

- For 50 years Bridgewater has encoded its understanding of markets as logic it can stress-test: the 1980 bond system was if-then rules on a yellow legal pad, later Excel, Scala and now Python (02:08–03:08) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).
- The "research circle" has five steps: perception, hypothesis, investigation, then systematize and integrate, then industrialize and trade daily. Run for 20 years with humans at the center, it is moving to machines at the center (03:08–03:43) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).
- Two data foundations: a bitemporal macro time-series database called "Delorean" (spelling as captioned) and the Vault for unstructured data (03:43–04:11) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

- The Vault: about 100 million documents, "indexed, organized, secured", from 135 external sources (each licensed, "a huge deal for both legal and our data team" to negotiate) plus internal writing, meeting recordings and reports. Many external sources are not open to everyone at Bridgewater. Investors and AI agents read from it and write new content back, so it keeps improving (04:12–05:12) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

### Modeling permissions, and where it broke

- The model ("incredibly simplified"): a user (ID 1) belongs to groups B and C; a document is permitted to users directly (`viewers`) or through groups. The query ranks by ANN vector distance, `top_k=10`, with the filter `viewers Contains 1 OR groups ContainsAny [B, C]`, AND `deleted Eq False` (slide) (05:14–05:42) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).
- The first implementation, without turbopuffer, "worked fine" until more documents arrived, then "fell over tremendously"; Linsky then tested other providers and chose turbopuffer (05:42–06:25) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

### Why brute force fails

- turbopuffer writes to object storage (S3, GCS, Azure Blob) and pulls data into SSD or memory only when queried: hot queries fast, cold ones tolerable, at about a tenth of the cost of disk-based systems (vendor claim); it offers vector, keyword and regex search (06:32–08:01) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

- Napkin math (slide "search over 100M docs: a hard systems problem"): at 1 kB per document ("very conservative"; a 1,024-dimension embedding at one byte per dimension) and a 100–200 ms target, a full scan of 100M documents (100 GB) takes 5 s from memory at 20 GiB/s, 12.5 s from SSD, 50 s from S3 with many parallel reads and 1,000 s from a single S3 stream; 10k documents take 0.5 ms, where "anything" is fast enough (08:01–09:43) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

### Filtering a vector index

- A vector index lets a search look only near the query vector (perhaps 10,000 vectors, a millisecond or two) instead of the whole space; but the nearest documents often fail the permission filter (09:43–12:19) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

- Bad strategy 1, post-filtering: take the nearest neighbours, then drop the non-matching ones. Fast and uses the index, but poor recall: a user who can see only a far corner of the space "spirals outwards" and gives up after seconds with 40 of the 100 results wanted, missing a document they know exists (12:19–13:20) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

- Bad strategy 2, pre-filtering: find all documents that match the filter, then compute distance to each. 100% recall, but slow and "does not use the vector index": a user with access to 50 million of the 100 million documents is back at the napkin-math scan (13:20–14:09) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

- Good strategy, native filtering ("both"): the index clusters similar vectors, and attribute indexes map each viewer and group to the clusters holding their documents (slide: `group = B → [4:0]`). Query plan: find clusters with at least one match, evaluate the matching candidates in the closest of them, sort by distance, return top k. Slide: "fast, uses the vector index", "~95% recall", "index-aware filter evaluation". Clusters hold about 200 documents today, a number turbopuffer keeps tuning and expects to raise for throughput (14:09–15:23) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).
- Result (vendor-reported): the 100 million Vault documents become about 400 million vectors, searched at 120 ms P90 across all namespaces (15:23–15:47) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

### The takeaway and its limits

- "You express permissions as filters → we make the filters fast at 100M+ scale" (slide): the customer translates its permission model into turbopuffer's filter language, and the query planner hides the systems work (15:47–16:27) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).
- Limitations (slide): nested groups cause amplification and force the customer to push metadata updates to turbopuffer; a group membership change means rewriting all of that group's documents, which is slow. Benesch calls nested groups "tricky" and asks customers with them to come talk (16:27–17:00) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

### Isolation beyond permissions

- Permission filters are the innermost of four layers turbopuffer calls "isolation-native" search (slide): org (IP allowlisting, SSO, API keys); cluster (encryption at rest and of the cache, private networking, single-tenant or dedicated compute, regional data residency, BYOC, BYOB, namespace isolation); namespace (CMEK, keys the customer, or the customer's own customers, control); document (permission filters) (17:00–17:44) ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).

## Entities

- [[Bridgewater]]: the Vault, the research circle, the permission model and the earlier implementation that broke.
- [[Aaron Linsky]]: Bridgewater's head of product engineering; his second talk in the wiki.
- [[turbopuffer]]: native filtering, the latency result and the isolation layers. Nikhil Benesch (CTO) is mentioned in plain text; this is his only talk in the wiki.

## Concepts

- [[Metadata Filtering]]: permission-aware retrieval as a filter on vector search; post-, pre- and native filtering with the query plans.
- [[Vector Databases]]: cluster indexes and the isolation layers of a search engine.
- [[Agent Security]]: data protection for agents that read private corpora; permissions enforced below the model.
- [[Agent Identity]]: the search runs with the asking user's identity and groups.
- [[Retrieval Engineering]]: storage and serving at 100M-document scale.

## Notable Quotes

- "Every public web document can be immediately fed into the AI analyst, no matter who's asking the question." (Benesch, 01:05)
- "When we first implemented this without [turbopuffer], we thought it worked fine. But then, pretty quickly as we started to add more and more documents to the [Vault], it fell over tremendously." (Linsky, 05:42)
- "The trick is to combine pre and post filtering into what we [call] native filtering." (Benesch, 15:15)
- "Permission filters are really just the tip of the iceberg." (Benesch, 17:00)

## Transcript Corrections

- 00:01 "Nick Hill, CTO of Turbo Puffer" → "Nikhil Benesch, CTO of turbopuffer" (description, title slide)
- throughout "Turbo Puffer", "Turbo puffer", "TurboPuffer", "Turbo Buffer" → "turbopuffer" (slides, VOCABULARY.md)
- 03:43 "by temporal time macro time series database" → "bitemporal macro time series database" (Inference: context)
- 03:43 "Delorean": name of the time-series database, spelling unverified (no slide)
- 15:15 "what we we native filtering" → "what we [call] native filtering" (context, slide "native filtering")
- 16:00 "viewers contains ones viewers contains one groups contains any BC" → `viewers Contains 1`, `groups ContainsAny [B, C]` (slide)
- 16:27 "1 to 200 milliseconds" → "100 to 200 milliseconds" (Inference: napkin-math slide "target latency 100-200ms")

## Open Questions

- Numbers are vendor-reported: 120 ms P90 and "~95% recall" come from turbopuffer's slides, with no recall measurement method, top-k or per-user access share given. They partly answer the earlier gap (the [[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge|Bridgewater Vault talk]] gave no numbers for native filtering), but they are not an independent benchmark.
- Vector count: Benesch first says "across 450 million vectors", then "those 100 million documents turn into 400 million vectors"; the description says 400 million ([[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]).
- Post-filtering recall: the Bridgewater Vault talk's slide gives "~10%" (illustrative); this talk gives no figure, only an example of 40 of 100 results found ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- How Bridgewater handles nested groups and membership changes (the slide's limitations), and how fast a permission change reaches the index, is not said; LlamaIndex's George He names the same ACL-sync problem ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- The talk covers what the analyst can retrieve, not what an agent can do with retrieved secrets (summaries written back to the Vault, outputs shown to other users, exfiltration); whether Vault content written back by agents inherits the source documents' permissions is not said.
