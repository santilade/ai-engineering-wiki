---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-20-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-30-50.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]"]
related: ["[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Ignacio Martinez]]", "[[Memory Engineering]]", "[[Context Compaction]]", "[[Retrieval-Augmented Generation]]", "[[Semantic Layer]]", "[[LangChain]]", "[[Model Routing]]", "[[Harness Engineering]]", "[[Offline Memory Consolidation]]", "[[Letta]]", "[[Hybrid Search]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Vector Databases]]"]
supersedes: []
superseded_by: []
tags: [software-factories, companies, oracle, agent-memory, retrieval]
aliases: [Oracle AI Database, Oracle AI Database 26ai, OAMP, Oracle AI Agent Memory Package, Oracle Agent Memory Package, DBFS, Oracle Database File System, OCI Generative AI]
---

Database and cloud company. In this wiki it appears as a vendor of agent-memory infrastructure: a converged database (Oracle AI Database 26ai) that holds vectors, relational, JSON, graph and spatial data in one engine, a database-backed filesystem for agents (DBFS), and an agent memory library (OAMP), all presented by [[Ignacio Martinez]] in a 2026 workshop ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

## Details

- **Converged database**: one engine, query interface and development stack for every data type, pitched against the "data synchronization logic overhead" of a RAG stack spread over several specialized databases, and as one attack surface to secure ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- **Oracle Database File System (DBFS)**: "a filesystem interface agents already speak" (read, write, ls, grep through DBFS, POSIX or a FUSE mount) over SecureFile LOBs in Oracle AI Database 26ai, adding ACID plus high availability (Data Guard), AI Vector Search, relations and ranking, and scale, security and backup. Martinez's suggested use: short-term working memory as files, promoted on a schedule into long-term tables ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

![[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-20-40.jpg]]

- **In-database embeddings**: an ONNX embedding model (and an ONNX reranker) loaded into the database, reached through `OracleVS` in the LangChain OracleDB integration, so text is never sent to a third-party service to be vectorised. Retrieval offers Oracle Text keyword search, cosine over HNSW, hybrid reciprocal rank fusion and cross-encoder rerank ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- **Oracle AI Agent Memory Package (OAMP)**: `pip install oracleagentmemory`, a Python library with memory (facts, corrections, events), thread (scoped conversations) and scratchpad (ephemeral working state) stores. `mem.context_card(thread_id)` returns a bounded prompt block with topics, summary, relevant information (typed facts, preferences and episodic memories) and recent messages, replacing a hand-built summarizer and retrieval step ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Context Compaction]].
- **OCI Generative AI**: a managed inference service with partnerships with Google, Meta, OpenAI and xAI (as of the workshop); Martinez calls it "the enterprise OpenRouter" ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

## Relationships

- Its answer to the files-versus-database question in [[Memory Engineering]] is a hybrid: a file interface over a database ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- Integrates with [[LangChain]] through the LangChain OracleDB package ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- Its converged-database argument is one side of [[Vector Databases#Open Questions]]: [[Legora]] put search into the Postgres it already ran for OLTP and left it at scale for a dedicated engine ([[2026-09-16 Connect AI to Billions of Legal Documents]]).

## Open Questions

- Does one engine hold at hundreds of millions of multi-tenant documents? Legora's "one operational world" in Postgres broke when hot and cold tenants shared partitions ([[2026-09-16 Connect AI to Billions of Legal Documents]]); Oracle's workshop shows no workload at that scale ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- All the claims here come from an Oracle employee's workshop; none of the products is benchmarked against alternatives in the wiki ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
