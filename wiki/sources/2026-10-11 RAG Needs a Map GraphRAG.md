---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]"]
related: ["[[Graph RAG]]", "[[Neo4j]]", "[[Retrieval Engineering]]", "[[Ontology Engineering]]", "[[Text-to-Query]]", "[[Retrieval-Augmented Generation]]", "[[Chunking]]", "[[Structured Outputs]]", "[[Agent Observability]]", "[[Context Graphs]]", "[[Entity Resolution]]"]
supersedes: []
superseded_by: []
tags: [retrieval, graph-rag, knowledge-graphs, neo4j, vendor]
aliases: [RAG Needs a Map, Using GraphRAG to Retrieve Connected Context]
---

A 53-minute GraphRAG 101 workshop at AI Engineer World's Fair 2026 (posted 11 October 2026) by Nyah Macklin, senior software engineer and developer advocate at Neo4j, with Jeremy Adams-Casanas and Ryan Knight. It defines GraphRAG as RAG whose retrieval path includes a knowledge graph, argues for using vectors and a graph together, then builds one: the neo4j-graphrag Python package's pipeline extracts entities and relationships from GraphAcademy course PDFs under a fixed schema, and an Aura Agent gets a vector similarity tool whose Cypher retrieval query also returns connected entities, plus a text-to-Cypher tool. A wrong lesson count (30 instead of 15, after the builder ran twice) shows why the graph's evidence must stay inspectable. Vendor workshop. Video: https://www.youtube.com/watch?v=LJ2a9nX3vlo

## Key Points

### Why a graph next to vectors

![[raw/assets/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context/00-08-44.jpg]]

- "To overcome AI's black box problem we need knowledge to be transparent" (slide 08:44): the same apple as a vector (floats no human can read), as a human sees it, and as a knowledge graph (comes from a tree, is round, red, a fruit), which is readable by both people and machines (07:10–08:44) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]).
- Tables need many joins to recover how rows relate, which is slow; in a graph the agent hops node to node along relationships, so a past decision can be traced and explained, which matters in regulated domains such as finance, medicine and law ("nobody wants vibe banking") (09:13–11:38) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]). See [[Agent Observability]].

![[raw/assets/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context/00-12-44.jpg]]

- "GraphRAG is RAG where the retrieval path includes a knowledge graph" (slide 12:44); plain RAG chunks PDFs, embeds the chunks, fetches the top k and passes them to the LLM (11:38–13:00) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]). See [[Graph RAG]].
- When to use which, in her rule of thumb: if a search engine could answer it, vector RAG is usually enough; questions with multiple hops ("at least three hops"), source-code analysis, supply-chain questions, and anything needing aggregation across documents are where the graph helps. Her answer to "graph or vector" is both: the graph adds to the vector layer, it does not replace it (13:00–14:46) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]).

![[raw/assets/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context/00-17-04.jpg]]

- A retriever takes unstructured input (a question) and searches structured data for context; Neo4j supports full-text, vector and text-to-Cypher retrievers (slide 17:04). The course's example architecture combines a news API (latest articles), a knowledge graph (how topics relate historically) and a document database (16:11–18:39) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]). See [[Text-to-Query]].

### Building the knowledge graph

![[raw/assets/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context/00-20-54.jpg]]

- The construction pipeline: gather sources, chunk, embed each chunk, extract entities and relationships with an LLM prompted to return a JSON list of objects, parse the output, generate the graph with Cypher `MERGE` statements (the course example turns the Neo4j Wikipedia page into `Neo4j -[:DEVELOPED_BY]-> Neo4j Inc`, `-[:IMPLEMENTED_IN]-> Java`) (19:58–22:56) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]). See [[Structured Outputs]].

![[raw/assets/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context/00-22-28.jpg]]

- The hands-on build uses neo4j-graphrag (GraphRAG for Python) in a GitHub Codespace against a free Aura instance: `kg_structured_builder.py` runs a `SimpleKGPipeline` over the course PDFs and a CSV of lessons, with an OpenAI LLM (reasoning effort minimal), `text-embedding-3-small` embeddings and a `FixedSizeSplitter(chunk_size=500, chunk_overlap=100)` (slide 49:00) (28:40–30:53, 47:55–49:28) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]). See [[Chunking]].

![[raw/assets/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context/00-49-34.jpg]]

- The schema guides extraction: node types (Technology, Concept, Example, Process, Challenge, Benefit, Resource), relationship types (RELATED_TO, PART_OF, USED_IN, LEADS_TO, HAS_CHALLENGE, CITES) and allowed patterns such as `(Technology, RELATED_TO, Technology)` and `(Example, USED_IN, Technology)` (slide 49:34). Adams-Casanas: an LLM can help find the right schema for your documents, but once set "it won't just make up new node and relationship types" (49:28–50:58) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]). See [[Ontology Engineering]].

### An agent over graph and vectors

- In the Aura console: enable the generative AI assistance and Aura Agent settings, create a vector index on the chunk embeddings, then create an agent grounded in the course with two tools: a similarity search over lesson content (the `chunkEmbedding` index, top 5, OpenAI `text-embedding-3-small`, 1,536 dimensions) and a natural-language-to-Cypher tool (32:16–44:10) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]).

![[raw/assets/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context/00-43-44.jpg]]

- "Return connected graph data": the similarity tool gets a Cypher retrieval query appended to the vector search, which must use `node` and `score`; it walks from each matched chunk to its document and lesson, returns the chunk text, score and lesson URL, and collects the entities extracted from that chunk with their relationships to other entities (slide 43:44) (42:22–43:44) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]). See [[Graph RAG]].
- The agent answers "how does temperature affect an LLM" from course content and lists its sources (44:12–45:48) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]).
- Aggregation, and a check: asked how many lessons the course has, the agent said 30; the course has 15, and the graph held duplicates because she had run the builder twice. Querying the database directly (or clicking the Lesson label) showed the real count. Her point is that agents and RAG pipelines are often bad at aggregation and the graph makes it answerable; the episode also shows that the answer is only as good as the graph, which has to be checkable (45:48–47:19) ([[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]).

## Entities

- [[Neo4j]] (Aura, Aura Agent, GraphAcademy, neo4j-graphrag). Nyah Macklin, Jeremy Adams-Casanas and Ryan Knight have no pages. OpenAI embeddings and GitHub Codespaces are plain mentions.

## Concepts

- [[Graph RAG]], [[Retrieval-Augmented Generation]], [[Retrieval Engineering]], [[Ontology Engineering]], [[Text-to-Query]], [[Chunking]], [[Structured Outputs]], [[Agent Observability]], [[Context Graphs]] (the closing meetup was on context graphs).

## Notable Quotes

- "GraphRAG is RAG where the retrieval path includes a knowledge graph." (slide 12:44)
- "Using both is actually the key here. We want to use both graph and vector." (14:20)

## Transcript Corrections

- 01:00 "Ny Mlin", 23:56 "Nia" → Nyah Macklin (title, slide)
- 02:20 "Jeremy Adams Castanas" → Jeremy Adams-Casanas (slide 02:20)
- 02:50 onward "Neo Forj", "Neoforj", "NearJ", "doj", "ne4j" → Neo4j (title)
- 03:07 "Graph Academy", "Graphacademy" → GraphAcademy (slide)
- 11:38 "rack", "graph rack" → RAG, GraphRAG (VOCABULARY.md)
- 12:12 "for that poker usually" → "for folks usually" (Inference: context)
- 17:08 onward "cipher" → Cypher (slide)
- 24:20 "m.example", "M file", "av file" → `.env.example`, `.env` (slide)
- 28:40 "knowledgeraph builder", "knowledger graph" → knowledge graph builder (context)
- 29:37 "dduplication" → deduplication (context)
- 32:41 "Jedi capabilities", 35:57 "geni notes" → GenAI (slide "workshop-genai")
- 36:51 "vector insects" → vector indexes (context)
- 49:00 "choke overlap" → chunk overlap (slide)
- 51:59 "Emil Efim" → Emil Eifrem (Inference: Neo4j's founder and CEO)

## Open Questions

- Macklin puts the threshold at "at least three hops"; Han et al. (see [[Graph RAG#Evidence by question type]]) find GraphRAG better on multi-hop in general and worse on single-hop. No data is shown for the three-hop rule.
- The duplicate lessons came from rerunning the pipeline; the talk does not say how neo4j-graphrag's entity resolution handles reruns or near-duplicate entities. See [[Entity Resolution]].
- Frames showing a shared workshop OpenAI API key, `.env` credentials, an account email and a private console URL were dropped.
