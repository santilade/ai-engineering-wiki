---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/karpathy-context-engineering-post]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-18-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-22-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]", "[[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]"]
related: ["[[Context Engineering]]", "[[LLM Wiki]]", "[[qmd]]", "[[Progressive Disclosure]]", "[[Tool Search]]", "[[Context Rot]]", "[[Context Failure Modes]]", "[[Ontology Engineering]]", "[[Claude Code]]", "[[Andrej Karpathy]]", "[[Anthropic]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[Semantic Layer]]", "[[Tool Engineering]]", "[[Agentic Search]]", "[[Thariq Shihipar]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[IBM]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Oracle]]", "[[Continual Learning]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-06-18 The Production AI Playbook]]", "[[Agent Observability]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[Jess Wang]]", "[[Braintrust]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[LLM-as-Judge]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-wiki, ai-engineering, llm-agents, evals, retrieval]
aliases: [RAG, GraphRAG]
---

Retrieving relevant documents, chunks or tool definitions at query time and inserting them into the model's context before it answers ([[2024-12-19 Building Effective Agents]]; [[2026-11-28 LLM Wiki Pattern]]). It is one of the "select" techniques of [[Context Engineering]] ([[2026-11-30 Context Engineering Research]]). Since 2025, coding agents have moved from embedding-based RAG toward agentic search with grep and file reads ([[2026-11-30 Context Engineering Research]]).

## Explanation

- Anthropic's "augmented LLM", the basic building block of agents, includes retrieval next to tools and memory ([[2024-12-19 Building Effective Agents]]).
- RAG is part of the "science" of context engineering in [[Andrej Karpathy]]'s list ([[2025-06-25 Karpathy Context Engineering Post]]); the AI Engineering Disciplines deck lists retrieval as the first method of context engineering ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Drew Breunig counts RAG as the "select" fix for long-context failures and says RAG is "very much alive" ([[2026-11-30 Context Engineering Research]]).
- Classic RAG retrieves raw chunks and re-derives the answer at every query ([[2026-11-28 LLM Wiki Pattern]]).

## Examples

- Agentic search in coding agents: Boris Cherny reportedly said early [[Claude Code]] used RAG with a vector index, but glob and grep worked better (index staleness, complexity, privacy), calling the evidence "mostly vibes". This is relayed by secondary sources. Claude Code and Codex favor grep and file reads ([[2026-11-30 Context Engineering Research]]).
- Windsurf: embedding search becomes unreliable as codebases grow, so it combines grep and file search, a knowledge graph and re-ranking ([[2025-07-02 LangChain Context Engineering for Agents]]).
- Anthropic: embedding-based retrieval before inference is being joined by just-in-time retrieval through tools ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- Anthropic's multi-agent research system contrasts its adaptive multi-step search with static RAG ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- RAG over tool descriptions: RAG-MCP (Gan and Sun, May 2025) cut prompt tokens by over 50% and raised tool selection accuracy from 13.62% to 43.13% on an MCP stress test. It is the academic version of [[Tool Search]] ([[2026-11-30 Tool Engineering Research]]).
- GraphRAG: vanilla RAG beats GraphRAG on single-hop detail questions, GraphRAG wins on multi-hop questions, and hybrid routing gave consistent gains (Han et al., KDD '26). GraphRAG-Bench (ICLR 2026) found GraphRAG "frequently underperforms vanilla RAG on many real-world tasks" ([[2026-11-30 Ontology Engineering Research]]).
- [[Thariq Shihipar]] ([[Anthropic]], late 2025): semantic search is "more brittle", needs indexing, and "the model's not trained on semantic search" as it is on grep; customers with 50M+ line codebases use good CLAUDE.md files and start in the right directory instead ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Agentic Search]].
- [[IBM]]'s OpenRAG, an open-source RAG distribution on OpenSearch, Langflow and Docling, is deployed in enterprises over Teams calls, PDFs and invoices; [[Tejas Kumar]] says "it has a hell of a harness that provides enterprise-level security" for questions over siloed data ([[2026-05-17 Harnesses in AI a Deep Dive]]).

- Retrieval ladder ([[Ignacio Martinez]], [[Oracle]], 2026): keyword (exact terms and identifiers), vector (cosine over HNSW), hybrid (reciprocal rank fusion, "no weight tuning"), rerank (a cross-encoder reads query and document together); embeddings computed inside the database by an ONNX model so nothing leaves the engine ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

![[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-22-24.jpg]]

- Data sprawl: a RAG pipeline tokenizes, embeds, deduplicates, normalizes and redacts PII, then stores text, JSON metadata and vectors, often in separate databases with "very high data synchronization logic overhead"; Oracle's pitch is one converged database ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- [[Greptile]] (October 2026) began in 2023 doing RAG over very large codebases and still indexes them for its reviewer, arguing that grep is imprecise and expensive ([[2026-10-26 How to Build an AI Code Review Agent]]). See [[Agentic Search]].
- Stale embeddings in production ([[Sandipan Bhaumik]], [[Databricks]], June 2026, vendor-reported): a bank chatbot's "versioned knowledge base" (RAG with metadata tagging; his slide prices a policy update at $50 vs $2K for fine-tuning) failed six weeks after launch when the bank changed an interest-rate policy but the new document's embeddings never reached the vector database. Accuracy fell from 87% to 81%; the eval dashboard flagged it in 4 hours, [[Agent Observability|traces]] found the stale policy document in 90 minutes, and the fix took 2 days plus 3 new test cases ([[2026-06-18 The Production AI Playbook]]). Inference: index freshness, the staleness Cherny cited against code RAG, is an operational risk outside code too.

- Vector search as the only search tool for a coding agent ([[Jess Wang]], [[Braintrust]], World's Fair 2026): code chunks embedded and stored in a vector database (she names Qdrant and Pinecone), the top N similar chunks returned per query. Forced on [[Claude Code]] for 10 bug-fix tasks, it matched agentic search at 70% but averaged 2.9M tokens and $4.40 per task against 946k and $1.58. Chunks lacked imports and calling code, so the agent searched again and again. She calls her implementation "relatively weak" and does not name the embedding model or chunking ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). See [[Agentic Search]].
- Boris Cherny's post (shown on Wang's slide) gives his reasons for dropping a local vector database from early Claude Code: agentic search "generally works better" and is simpler, without "the same issues around security, privacy, staleness, and reliability" ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). This is the primary wording behind the secondary report above.

- Retrieval for judges ([[Tejas Kumar]], [[IBM]], World's Fair 2026): a GPT-3.5 Turbo judge sided with a sycophantic or self-generated answer until the return policy was in its prompt, so "it's so important that [the judge] knows your policy". For policy that keeps changing he retrieves it with OpenRAG for both the judge and the production agent ("the policy must be one to one"); in the demo an uploaded `refund-policy.pdf` let the judge deny a 20-day return (vendor demo) ([[2026-10-05 Evals in AI a Deep Dive]]). See [[LLM-as-Judge]].

## Related Ideas

- [[LLM Wiki]]: framed as an alternative that compiles knowledge once into linked pages instead of re-deriving it per query. An `index.md` catalog works without embedding RAG up to about 100 sources and hundreds of pages; [[qmd]] adds hybrid search once the index is not enough ([[2026-11-28 LLM Wiki Pattern]]).
- [[Progressive Disclosure]]: just-in-time loading by the agent itself, instead of retrieval before the call ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[Context Rot]]: Chroma's data that longer input degrades quality even when the fact is present supports retrieval over long context ([[2026-11-30 Context Engineering Research]]).
- [[Agentic Search]]: the pull-based alternative, where the agent searches with grep, SQL or scripts ([[2026-01-05 Claude Agent SDK Workshop]]).

## Open Questions

- Vector RAG vs agentic search: coding agents prefer grep, but RAG supporters say this does not scale to non-code corpora ([[2026-11-30 Context Engineering Research]]).
- Long context vs retrieval: Chroma's evidence favors retrieval, but Chroma sells a retrieval database ([[2026-11-30 Context Engineering Research]]).
- Code RAG vs agentic search, measured once: in [[Braintrust]]'s small eval vector-only search tied agentic search on accuracy and cost about 3x more ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]), while [[Greptile]] keeps an index because it finds grep imprecise and expensive ([[2026-10-26 How to Build an AI Code Review Agent]]). Index design (raw chunks vs flows and file lists) differs between the two.
