---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-12-32.jpg]]"]
related: ["[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[Graph RAG]]", "[[Memory Engineering]]", "[[Retrieval Engineering]]", "[[Context Graphs]]", "[[OpenClaw]]", "[[Vector Databases]]"]
supersedes: []
superseded_by: []
tags: [retrieval, graph-rag, knowledge-graphs, companies]
aliases: [Neo4J, neo4j, Cypher, GraphAcademy, Neo4j GraphAcademy]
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

## Relationships

- Positions graph memory against the markdown memory of [[OpenClaw]], [[Hermes Agent]] and goose and against vector-only stores such as pgvector and LanceDB ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- Backend for Cognee's graph memory in the demo ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- Its demo's pgvector seed store is the "extension in the OLTP database" option on [[Vector Databases]] ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).

## Open Questions

- All Neo4j claims in the wiki come from one vendor talk with a two-question demo; no independent comparison of graph and vector memory is in the wiki. See [[Graph RAG#Open Questions]].
