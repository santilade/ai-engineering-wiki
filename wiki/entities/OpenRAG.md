---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]"]
related: ["[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]", "[[IBM]]", "[[Docling]]", "[[Retrieval-Augmented Generation]]", "[[Agentic Search]]", "[[Hybrid Search]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[Tejas Kumar]]", "[[Retrieval Engineering]]"]
supersedes: []
superseded_by: []
tags: [retrieval, rag, open-source, tools]
aliases: [Open RAG]
---

OpenRAG is IBM's opinionated open-source RAG stack (Apache-2.0, under the langflow-ai GitHub org), combining [[Docling]] for parsing, OpenSearch for hybrid search and Langflow for orchestration and an agent, with local or hosted models; it was at version 0.4.0 in April 2026 ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]; [[2026-05-17 Harnesses in AI a Deep Dive]]).

## Details

- Ingestion: Docling pipelines (simple, ASR, standard PDF, VLM with Granite-Docling-258M), embeddings from OpenAI, watsonx.ai or Ollama, indexed in OpenSearch with the JVector k-NN plugin (live indexing, DiskANN-based, index need not fit in memory); vector search can span several embedding models during a migration ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]).
- Retrieval is agentic: a Langflow agent with tools (OpenSearch multi-model search, a URL-ingestor MCP server, a calculator) decides what to search; knowledge filters on OpenSearch metadata scope a chat to specific documents; cloud connectors sync Google Drive, SharePoint and OneDrive ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]). See [[Agentic Search]], [[Hybrid Search]].
- Extensible in Langflow (for example, adding a guardrails component before the prompt), and usable from other apps through an API and an MCP server; Next.js front end, Python back end ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]).
- In enterprise use, per [[Tejas Kumar]]: deployed in data-sensitive areas for RAG over Teams calls, PDFs and invoices, with "a hell of a harness" for enterprise security ([[2026-05-17 Harnesses in AI a Deep Dive]]), and used as "the policy retriever for our evals", "purpose-built for LLM judges" ([[2026-10-05 Evals in AI a Deep Dive]]).

## Relationships

- Built by [[IBM]]; parsing by [[Docling]] ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]).
- See also: [[Retrieval Engineering]].

## Open Questions

- No source reports retrieval or answer quality for OpenRAG against other stacks.
