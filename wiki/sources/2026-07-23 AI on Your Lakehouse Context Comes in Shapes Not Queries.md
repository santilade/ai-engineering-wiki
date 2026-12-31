---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-04-02.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-22-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-23-34.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-46-54.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-07-36.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-11-30.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-25-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-32-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-45-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-50-54.jpg]]"]
related: ["[[Neo4j]]", "[[Graph RAG]]", "[[Semantic Layer]]", "[[Ontology Engineering]]", "[[Agentic Search]]", "[[Hybrid Search]]", "[[Metadata Filtering]]", "[[Retrieval Engineering]]", "[[Databricks]]", "[[Claude Code]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Context Graphs]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[LLM Wiki]]", "[[Text-to-Query]]"]
supersedes: []
superseded_by: []
tags: [retrieval, graph-rag, knowledge-graphs, semantic-layer, workshop]
---

A two-hour hands-on workshop by Zach Blumenfeld, AI research engineer at [[Neo4j]], at the AI Engineer World's Fair (posted 23 July 2026). His claim: an agent on a lakehouse can already reach the data through vector search over documents and text-to-SQL over the warehouse, but each hands it "a slice", never the view of what is relevant or how facts connect: "a context problem, not a query problem". He builds three graph "shapes" for a fictional auto-repair chain (AutoFix: manuals, bulletins and recalls as PDFs, work orders in BigQuery): **connections** (a metadata graph of join paths over the warehouse), a **table of contents** (a deterministic containment-and-links tree over documents) and **themes** (Leiden communities over document links), served to [[Claude Code]] through scripts, a skill and MCP ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). Video: https://www.youtube.com/watch?v=kRkcNOsRyYg; course: graphacademy.neo4j.com/courses/workshop-lakehouse.

A vendor workshop on synthetic data (183 documents, six tables); he says he has run no benchmark of these shapes against vector search (01:55:32).

## Key Points

### The problem: slices, not context

- Slide "Reaching the data isn't the problem" (04:02): documents via vector search give the "right meaning, wrong shape: a pile of similar passages, not the relevant, connected answer"; the warehouse via Text2SQL is "quietly wrong: fine on a few tables, subtly wrong across many multi-hop joins". The big questions ("what's really going wrong, what we never wrote down, how it all connects") "get answered from a single slice. Confident, and wrong" ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).
- "Estate-level" questions are the hard ones (05:16): what documentation are we missing or not using ("proving a negative ... semantic search can only match similar things, it can't really find a negative example"), what patterns recur across everything, and how records relate in a large look-alike schema ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).
- The patterns are meant to carry over to Databricks and Snowflake as well as BigQuery; the repo has directions for loading the data into [[Databricks]] and comparing with Genie and AI search there (20:46) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-04-02.jpg]]

### Shape 1: connections, a semantic layer as a graph

- Course page (22:52): "It can write the join — it just guesses the keys. A modern Text2SQL system *can* write this join. The problem is reliability: on independent enterprise benchmarks, models hit a 78.57% error rate on queries touching four or more tables." The connections graph "does not make the join *possible*; it makes it *deterministic and auditable*" (the benchmark is cited as a footnote, not named on screen) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[Semantic Layer]].
- Neocarta, a Neo4j Labs project from its field team, reads only metadata from BigQuery over MCP (database, schema, tables, columns, optional representative values, join paths from the information schema's primary and foreign keys, or from query logs or manual definitions) into a metadata graph; no ETL of the data itself. In the demo, six tables and five reference join paths; the agent reads the graph, then writes SQL to answer "which vehicles received part IC-2042?" (24:39) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-22-52.jpg]]

- Three layers (course table, 23:34): **ontology**, "a model for what exists, what things mean, and how they relate", lets the agent interpret and reason rather than guess; **semantic layer**, "an abstraction that maps raw data sources to consistent, agreed-upon terms, metrics, and relationships", lets it query accurately in its own language; **virtual graph**, "a graph layer for schema, algorithms, and query execution", lets it query with traversals and algorithms (Neo4j's virtual graph, in preview, pushes Cypher down to the SQL store) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[Ontology Engineering]].

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-23-34.jpg]]

- Why not copy the warehouse into the graph (37:03): terabytes updated continuously need syncing and custom ETL, and security posture may forbid moving sensitive data. ETL pays when you need graph performance: deep recursive joins (supply-chain shortest paths), graph algorithms, graph embeddings, clustering, or when the data is unstructured and needs a structure ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

### Shape 2: a table of contents for documents

- Navigation, not only search: like a book's table of contents, and he points to PageIndex (45:25). "One document is one tree. A library is many trees": library, folders, documents, sections and sub-sections joined by one containment relationship, `HAS`, plus `NEXT_SECTION` for order and `LINKS_TO` for cross-references between documents, "sort of like you might see inside of an Obsidian vault" (49:28). Every node has a hierarchical URI (`technical-library/bulletins/tsb-20-501.pdf#cause`) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).
- The outline the agent sees (slide, 46:54): "Names on the left for a human to read; full URIs on the right that the agent copies back into a tool to drill in or pull the text." The `→` rows point into a different document, where "a plain tree runs out" ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[Progressive Disclosure]].

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-46-54.jpg]]

- Deterministic load instead of LLM entity extraction (49:28): GraphRAG usually extracts entities with an LLM and links them to chunks; here regex parsing of already well-structured manuals builds a "lexical or document structure graph". It is idempotent, faster and needs no LLM up front; messier documents may need GLiNER or LLMs (01:01:21) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[Graph RAG]].
- The outline tool is a variable-length Cypher path over `HAS*0..25` with a depth parameter and an optional starting URI, so the agent can expand one subtree at a time; with a few hundred documents the full outline fits, with a larger graph it would not (55:44) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-07-36.jpg]]

- Search beside navigation (01:09:24): a Lucene full-text index on document and section nodes in Neo4j, no vector search ("wiring options to work with six different vendors for vectors is kind of tough"). "The hierarchical URIs earn their keep here: one `STARTS WITH` turns any subtree into a search scope", applied as a post-filter (`--under technical-library/recalls`) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[Metadata Filtering]].
- "Semantic expansion is the agent's job" (slide, 01:11:30): "The index is lexical — 'stumble' never matches 'misfire'. The skill instructs your agent to rewrite thin queries with OR-alternates it knows" (`'misfire OR "rough idle"'`) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-11-30.jpg]]

- Not a replacement for semantic search (01:05:12): most users add hybrid vector or full-text retrieval; navigation is for questions semantic search answers badly, such as proving something does not exist ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).
- From his own knowledge base (01:16:53): the biggest problem is outdated or drifted documents (he has considered last-updated and "authoritative" flags); document and link names matter, and Obsidian-style link aliases tell the agent why a link exists. Partial updates must fix links that point at a renamed document ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[LLM Wiki]].
- Relationship naming is a trade-off (01:03:09): one short `HAS` keeps Cypher simple across levels; more granular names let the agent write more precise queries but grow the model past what fits in context with hundreds of relationship types ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

### Shape 3: themes, communities nobody named

- Documents that link to the same sections cluster (01:21:43): the electrical manuals, communication bulletins and wiring recalls all point at the CAN-bus diagnosis procedure; brake documents converge on pad-and-rotor procedures; almost nothing links electrical to brakes. Leiden community detection (Neo4j Graph Data Science, an in-memory projection that scales to millions or billions of nodes), "similar to Louvain", assigns community IDs so that links inside are dense and between are sparse. Section links are collapsed to the document level first ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).
- The themes view (01:25:26): 183 docs grouped into 13 themes, each with size, conductance ("tightly" or "loosely interlinked"), top shared link targets and the most-linked (most central) documents. `gamma` controls granularity (1 gave 13 groups, 2 gave 14) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-25-26.jpg]]

- No LLM names a theme: everything shown comes from document and link metadata, so the result is stable while the data is stable. Microsoft's GraphRAG uses the same Leiden step but adds heavy entity extraction and LLM summaries per community, which "costs more money, it's slower, and ... if you run it twice, it might not return the same thing"; the light version depends on well-labelled links and titles (01:33:51) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).
- Operations questions answered by the themes (01:32:18): where issues concentrate (the electrical/CAN-bus theme), where documentation is thin (strong shared targets, few member documents), where a new bulletin belongs (its links attach it to a theme "the moment it is loaded — no manual tagging"); joined to the warehouse, "which theme generates the most comebacks?" is one more hop. Re-running Leiden over time gives theme snapshots, as fraud and anti-money-laundering teams do (01:35:46) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-32-18.jpg]]

### Putting the shapes together

- Agentic coding of graph queries (17:02): nobody hand-writes Cypher; the Neo4j CLI lets the agent run queries and read the graph schema, and ships Cypher and GDS skills kept current by Neo4j (otherwise the model writes "outdated bad Cypher" from old Stack Overflow answers). He writes a spec for each shape (`outline-format.md`, `theme-format.md`) and has the agent fill in the query (54:31) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]). See [[Agent Skills]].
- One car (01:41:34): for a VIN with a misfire code, the agent full-text-searched with semantic expansion to ground the document, followed the tree's links to the diagnosis procedures, read the join paths, and queried work orders for parts that fixed the code (a revised ignition coil). With vector search alone it would need many more hits, "each of those is a chance" to miss or hallucinate ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).
- "The estate: proving a negative" (course page, 01:45:28): "A similarity tool *cannot* answer this honestly. Asked what is undocumented, it returns the nearest-looking sections and may conclude the codes are 'documented, just buried' — a confident, wrong claim, because similarity always returns *something* and can never prove absence. The tree shape enumerates: it walks every document and reports the codes with zero hits" ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-45-28.jpg]]

- The agent's answer (01:50:54): field codes P0335 and P0340 (crank and cam position sensor circuits; 241 and 232 work orders, 22% and 20% comebacks against 2–8% typical) are logged under the misfire procedure; the library documents the right sensor replacement, but no procedure names those codes, so technicians searching the code find nothing; of 48 distinct field DTC codes exactly these two lack code-level documentation. "The fix is a documentation/indexing gap, not a missing repair." It did not use the outline as instructed but a slower full-text crawl, still successful thanks to the hierarchical URIs and semantic expansion (synthetic data) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/01-50-54.jpg]]

- The structured and unstructured graphs are not linked: the agent extracts a part or code from one and joins in real time; linking them would give more deterministic mapping, left out for speed and model-agnosticism (01:57:14). He expects the agent to prefer free-form Cypher through the CLI over the prefixed shapes as text-to-Cypher and skills improve (01:47:46) ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]).

## Entities

- [[Neo4j]]: the speaker's company (graph database, Cypher, GDS, GraphAcademy, Neo4j CLI and skills, Neocarta, virtual graph). Zach Blumenfeld (AI research engineer), Ben Squire (senior developer advocate) and Ryan (partner architect) have no pages.
- [[Claude Code]]: the agent in the workshop (Opus 4.8), in GitHub Codespaces.
- [[Databricks]]: the patterns are said to port to it (Genie, AI search); Snowflake likewise.
- Plain mentions: Google BigQuery and Cloud Storage (the demo lakehouse), Microsoft (track sponsor; GraphRAG's Leiden summaries), PageIndex, GLiNER, Obsidian.

## Concepts

- [[Graph RAG]] (document-structure graphs, communities, global vs local), [[Semantic Layer]] (connections graph, join paths), [[Text-to-Query]] (join paths for text-to-SQL), [[Ontology Engineering]] (ontology vs semantic layer vs virtual graph), [[Agentic Search]] (outline navigation plus search), [[Hybrid Search]] (lexical index plus semantic expansion), [[Metadata Filtering]] (URI-prefix scoping), [[Progressive Disclosure]] (depth-limited outlines), [[Agent Skills]] (Cypher and GDS skills, spec-driven query writing), [[Context Graphs]], [[Retrieval Engineering]] (hub), [[LLM Wiki]] (his own linked knowledge base; related only).

## Notable Quotes

- "A context problem, not a query problem" (slide, 04:02).
- "We're not using the graph to copy the data over ... we're using the graph as a semantic layer" (27:10).
- "One document is one tree. A library is many trees" (course page, 46:54).
- "Similarity always returns *something* and can never prove absence" (course page, 01:45:28).

## Transcript Corrections

- 01:21 and throughout "Neo Forj", "Neoraj", "Neo for", "near forj" → "Neo4j" (slide, VOCABULARY.md)
- 17:02, 40:07 and throughout "cipher" → "Cypher" (wiki page, course pages)
- 17:02, 39:29 "Neo Forj CLY", "Neo forj Cly" → "Neo4j CLI" (course page)
- 22:52, 35:44, 43:16 "Neoarta", "neocarta", "Neo Carter", "Neil Carta", "NeoAR Carta" → "Neocarta" (Inference: context; Neo4j Labs project name, spelling not shown on the captured frames)
- 01:24:24 "lien", "liiden", "light in" → "Leiden" (course page)
- 01:24:24 "Louane", "Luane" → "Louvain" (context)
- 01:25:26 "conduance" → "conductance" (Inference: context, the clustering metric)
- 04:39, 14:13 "cloud code", "Cloud", "clouds" → "Claude Code", "Claude" (VOCABULARY.md)
- 01:22:20 "kaparthy style" → "Karpathy-style" knowledge bases (context, VOCABULARY.md)
- 01:01:21 "gler", "looms" → "GLiNER", "LLMs" (Inference: context)
- 01:09:24 "lucine" → "Lucene" (context)
- 20:46 "data bricks" → "Databricks" (description)
- 50:30 "item potent" → "idempotent" (context)
- 01:48:20 "Texas cipher" → "text-to-Cypher" (context)
- 01:42:27 "auto server skill" → "autofix-service-advisor" skill (frame: `.claude/skills/autofix-service-advisor`)

## Open Questions

- The 78.57% text-to-SQL error rate on four-plus-table queries is cited on a course page from an unnamed "independent enterprise benchmark"; the [[Semantic Layer]] page has dbt Labs' April 2026 rerun with text-to-SQL at 84–90% on a modeled project. Different benchmarks and setups; neither settles the other.
- Navigation vs semantic search: Blumenfeld says similarity "can never prove absence", so gap questions need enumeration over a structure ([[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]); in the demo the agent skipped the outline and still found the gap by a full-text crawl. Inference: enumeration, not the graph as such, is what answers a negative; a grep over every file enumerates too.
- Deterministic vs LLM-built graphs: his lexical document graph is cheap and stable but only as good as the links and titles; [[Zep]]'s LLM-extracted graph needs lineage and is "really expensive" ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]). No source compares their retrieval quality.
- No benchmark of the shapes against vector search is reported; customers run their own (01:55:32).
- The Neocarta spelling is inferred from the transcript; the captured frames do not show it.
