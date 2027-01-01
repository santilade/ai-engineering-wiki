---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-12-32.jpg]]", "[[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-23-34.jpg]]", "[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]"]
related: ["[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[Graph RAG]]", "[[Memory Engineering]]", "[[Retrieval Engineering]]", "[[Context Graphs]]", "[[OpenClaw]]", "[[Vector Databases]]", "[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[Zep]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[Semantic Layer]]", "[[Databricks]]", "[[Text-to-Query]]", "[[Agentic Search]]", "[[Hybrid Search]]", "[[Metadata Filtering]]", "[[Ontology Engineering]]", "[[Progressive Disclosure]]", "[[Retrieval-Augmented Generation]]", "[[2026-10-11 RAG Needs a Map GraphRAG]]"]
supersedes: []
superseded_by: []
tags: [retrieval, graph-rag, knowledge-graphs, companies]
aliases: [Neo4J, neo4j, Cypher, GraphAcademy, Neo4j GraphAcademy, Neocarta, Neo4j CLI, Neo4j Graph Data Science, GDS, Virtual Graph]
---

Neo4j is a graph database company ("Graph Intelligence Platform" on its slides) whose query language is Cypher. In this wiki it appears through its developer relations lead, Stephen Chin, who argues that agent memory should be a graph seeded by vector search rather than flat markdown files or a vector store ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).

## Details

- Stephen Chin, VP of Developer Relations, opened the Graphs track of AI Engineer World's Fair (Track 5, 2 July 2026), which he curated with his colleague Andreas Kollegger ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- Chin's CrabRAG demo stores a home-lab digital twin in Cognee, a memory startup, on a Neo4j backend; the graph agent answers with Cypher queries (13 and 15 in the two questions shown) over vector-seeded subgraphs ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Graph RAG]].
- Chin: "Claude can write Cypher better than I can", and can build entity extractors, so graph expertise is not a prerequisite ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- *GraphRAG: The Definitive Guide* (O'Reilly) by Chin, Michael Hunger and Jesús Barrasa, in early release in July 2026 (slide: September 2026, 300 pages): GraphRAG, building memory, industry use cases and agents ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- GraphAcademy: free online training (dev.neo4j.com/ga-rag) with courses on agent memory and context graphs ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Context Graphs]].
- A Neo4j author has an arXiv paper on "a graph for skills", unnamed in the talk ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-12-32.jpg]]
- Zach Blumenfeld, AI research engineer, ran a two-hour World's Fair workshop (July 2026) on three graph "shapes" over a lakehouse: a metadata graph of warehouse join paths, a table-of-contents graph over documents and Leiden communities over document links ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]). See [[Graph RAG#Document-structure graphs and communities]].
- Neocarta: a Neo4j Labs project from the field team that reads warehouse metadata (schemas, tables, columns, primary and foreign keys, query logs) over MCP into a metadata graph used as a [[Semantic Layer]], with no data copied; a Databricks connector was in progress (July 2026). Virtual graph (preview) gives a graph schema over a SQL store and pushes Cypher down to it ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
- Neo4j CLI and skills: the CLI lets an agent run Cypher and read the graph schema; Neo4j publishes Cypher, Graph Data Science, agent-memory, cloud and driver skills through it, so agents stop writing "outdated bad Cypher" from old Stack Overflow answers (Blumenfeld) ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
- Graph Data Science (GDS): algorithms such as Leiden run on an in-memory projection of part of the graph, which Blumenfeld says scales to millions or billions of nodes ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
- GraphRAG tooling (Nyah Macklin, World's Fair 2026): the open-source neo4j-graphrag Python package (`SimpleKGPipeline`, fixed-size splitter, OpenAI LLM and embeddings, schema of node types, relationship types and patterns), Aura Agent in the Aura console (similarity search tool with a Cypher retrieval query, text-to-Cypher tool), and the free GraphAcademy courses ([[2026-10-11 RAG Needs a Map GraphRAG]]).

## Relationships

- Positions graph memory against the markdown memory of [[OpenClaw]], [[Hermes Agent]] and goose and against vector-only stores such as pgvector and LanceDB ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- Backend for Cognee's graph memory in the demo ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- Its demo's pgvector seed store is the "extension in the OLTP database" option on [[Vector Databases]] ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- One of four graph backends for [[Zep]]'s Graphiti, next to FalkorDB, Amazon Neptune and Zep's Kőnig ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).
- See also: [[Agentic Search]], [[Hybrid Search]], [[Metadata Filtering]], [[Ontology Engineering]], [[Progressive Disclosure]], [[Retrieval-Augmented Generation]].

## Open Questions

- All Neo4j claims in the wiki come from one vendor talk with a two-question demo; no independent comparison of graph and vector memory is in the wiki. See [[Graph RAG#Open Questions]].
- Within Neo4j the two World's Fair talks pull in different directions: Chin's graph memory is built by LLM extraction (Cognee) ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]), Blumenfeld's document graph by deterministic parsing and his warehouse graph from metadata only, and he says no benchmark of his shapes against vector search was run ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
