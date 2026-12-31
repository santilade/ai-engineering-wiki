---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-10-38.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-15-28.jpg]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]"]
related: ["[[Retrieval-Augmented Generation]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[Memory Engineering]]", "[[Context Graphs]]", "[[Ontology Engineering]]", "[[Long Context]]", "[[Neo4j]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Legora]]"]
supersedes: []
superseded_by: []
tags: [retrieval, graph-rag, knowledge-graphs, rag, memory]
aliases: [GraphRAG, Graph Retrieval-Augmented Generation, Knowledge Graph RAG, KG-RAG, Graph Memory, Knowledge Graph Memory, Graph-Based Retrieval]
---

Retrieval over a knowledge graph: entities as nodes and relationships as edges, usually with vector search to find starting nodes and graph traversal to collect the connected facts that go into context. Used for agent memory, it is "graph memory". Its case is multi-hop questions that similarity search cannot chain ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]); the research evidence says it wins on multi-hop and loses on single-hop detail questions ([[2026-11-30 Ontology Engineering Research]]).

## Explanation

- **Why not vectors alone** (Stephen Chin, [[Neo4j]], July 2026): "similarity in vector space is not the same as actual relationships". Embeddings know two things look alike, not that one caused, belongs to or connects to the other; similarity "hands you the nearest thing — never the path to it", and identity or ownership (`(Clawd)-[:OWNS]→(shell)`) is a relationship that ten 99%-similar candidates cannot settle ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Hybrid Search]].
- **Vector seeds, then traversal**: vector search picks seed nodes; the graph search pulls their neighbours and ranks them by relatedness; the winners go into context. Embeddings can be stored on graph nodes, so one store serves both ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- **Multi-hop in one traversal**: `Clawd -[:FRIENDS_WITH]→ Best Friend -[:LIKES]→ Clams -[:FOUND_AT]→ North reef` answers "Where should I take my friend to eat?"; such chains are, in Chin's words, "very expensive on traditional relational databases" ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- **Accurate, explainable, auditable**: the returned subgraph shows which facts produced an answer, so a developer can fix extraction or merge duplicate nodes when an answer is wrong (vendor claim) ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- **Building it**: Chin says Claude writes Cypher queries and entity extractors well enough that a non-expert can start, given a basic model of the domain ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). Modelling that domain is the work of [[Ontology Engineering]].

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-10-38.jpg]]

### Evidence by question type

- Han et al. (KDD '26): vanilla RAG beats GraphRAG on single-hop detail questions, GraphRAG wins on multi-hop, and hybrid routing by question type gave consistent gains ([[2026-11-30 Ontology Engineering Research]]).
- GraphRAG-Bench (ICLR 2026): GraphRAG "frequently underperforms vanilla RAG on many real-world tasks" ([[2026-11-30 Ontology Engineering Research]]).
- The research notes' summary: knowledge graph vs vector retrieval has "no consistent winner"; it depends on question type ([[2026-11-30 Ontology Engineering Research]]).

## Examples

- **CrabRAG** (Chin, live demo, July 2026): a digital twin of his home lab built from [[OpenClaw]]'s markdown notes, loaded once into a vector store (A) and once into a Cognee graph on Neo4j (B), both answering with GPT-4o-mini. On "which WAN-exposed guest runs end-of-life software?" the vector agent found no details and the graph agent named the guest and its Debian 8 OS; on exposed management ports the vector agent told him to inspect pfSense himself and the graph agent followed the router node to the exposed services. Two questions, one run, vendor-built ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- Windsurf combines grep and file search, knowledge-graph retrieval and reranking, because embedding search became unreliable as codebases grew ([[2025-07-02 LangChain Context Engineering for Agents]]).
- [[Uber]]'s context graph (June 2026) is an entity graph of 40M+ nodes and edges that its agents query; on one data question it cut 94 tool calls to 8 and $2.75 to $0.38 with the same answer ([[2026-08-21 Building Blocks for Uber's Software Factory]]). See [[Context Graphs]]. Inference: this is graph-backed context for an agent, compared with bash exploration rather than with vector retrieval.

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-15-28.jpg]]

- Legal research ([[Legora]], 2026): hierarchical, temporal and conditional links between laws and cases handled as "heavy filtering for graph-like retrieval" in a search engine rather than a graph database (self-reported) ([[2026-09-16 Connect AI to Billions of Legal Documents]]). See [[Metadata Filtering]].

## Related Ideas

- [[Retrieval-Augmented Generation]]: the general pattern; GraphRAG evidence is also noted there.
- [[Memory Engineering]]: graph memory as an alternative to flat markdown memory files.
- [[Context Graphs]]: decision traces and entity graphs as organisational memory.
- [[Ontology Engineering]]: the schema of entity and relation types a knowledge graph needs.
- [[Long Context]]: Chin's argument that memory beyond a 1M window needs structure, not more tokens.
- Not [[Graph Engineering]], which in this wiki means workflow graphs of agent steps.

## Open Questions

- Graph or vector? Chin's demo has the graph win both questions shown ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]); GraphRAG-Bench finds GraphRAG often worse than vanilla RAG, and Han et al. find it better only on multi-hop ([[2026-11-30 Ontology Engineering Research]]). Inference: both demo questions are multi-hop (guest → package → EOL status; router → rule → service), the case where the research also favours graphs.
- Graph or agentic file search? Chin compares graph memory with a vector store, not with an agent that greps the same markdown files, the approach coding-agent sources prefer ([[Agentic Search]]); [[Braintrust]]'s eval found vector-only search tied agentic search on accuracy for code ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). No source in the wiki compares graph and agentic search on one task.
- Graph memory or more tokens? Chin says data beyond the 1M window needs a better memory than markdown ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]); MiniMax argues for a functional 1M window and [[Letta]]'s filesystem agent did well on LoCoMo with plain files ([[Long Context]]; [[Memory Engineering]]).
- Graph database or filtered search? [[Legora]] calls legal research "graph-like retrieval" (authority hierarchy, temporal validity, exemptions in other documents) yet serves it with heavy metadata filtering and query fan-out over vector and BM25 namespaces in [[turbopuffer]], not a graph store ([[2026-09-16 Connect AI to Billions of Legal Documents]]). The talk reports latency and cost, not answer quality, so it does not show whether a graph would find more of the related documents.
- Cost and freshness: no source here reports what it costs to extract and maintain the graph, or how stale it gets; the context-graph sources warn of graphs "where everything is stored and nothing is maintained" ([[Context Graphs]]).
