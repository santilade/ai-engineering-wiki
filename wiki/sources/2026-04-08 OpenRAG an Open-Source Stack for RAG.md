---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]"]
related: ["[[OpenRAG]]", "[[Docling]]", "[[IBM]]", "[[Retrieval-Augmented Generation]]", "[[Retrieval Engineering]]", "[[Agentic Search]]", "[[Hybrid Search]]", "[[Vector Databases]]", "[[Metadata Filtering]]", "[[Document Parsing]]", "[[Chunking]]", "[[Ollama]]", "[[Model Context Protocol]]", "[[Long Context]]"]
supersedes: []
superseded_by: []
tags: [retrieval, rag, open-source, agentic-search, vendor]
aliases: [OpenRAG Talk, OpenRAG an Open-Source Stack for RAG]
---

A 16-minute recorded AI Engineer talk (posted 8 April 2026) by Phil Nash, developer relations engineer at IBM, introducing OpenRAG (version 0.4.0), IBM's opinionated open-source RAG stack: Docling for parsing, OpenSearch for hybrid search, Langflow for orchestration and the agent, with local or hosted models. His frame: RAG is not dead but not "solved" either, so a strong baseline you can tune beats starting from scratch. A demo shows agentic retrieval, knowledge filters, cloud connectors, settings, and adding guardrails to the agent flow in Langflow. Video: https://www.youtube.com/watch?v=4TxOBhDRRCM

## Key Points

### RAG is hard, not dead

- "If every business has less than a million tokens worth of data then sure, RAG is dead", and not everyone wants to pay for a million input tokens per question. The usual recipe (extract, chunk, embed, top-k) hides many variables: PDFs, chunking strategies that are hard to change and test, embeddings that age within six months to a year, and tweaks such as chunk summaries, chunk expansion, cross-encoder reranking and query rewriting (00:02–02:09) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]). See [[Long Context]], [[Retrieval-Augmented Generation]].

### Ingestion: Docling

![[raw/assets/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash/00-03-28.jpg]]

- [[Docling]] (built at IBM Research Zurich) has pipelines per input type: a simple pipeline for markdown, HTML and Word; an ASR pipeline for audio and video; and two for PDFs, the standard one (small focused models for layout, tables, images and picture descriptions, with a choice of OCR backend for scans) and a newer VLM pipeline using the Granite-Docling-258M model in one pass. Output is a `DoclingDocument` in an XML-like format called DocTags, exported to markdown, HTML or JSON; its chunker uses that hierarchy to produce hierarchy-aware chunks (02:51–05:14) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]). See [[Document Parsing]], [[Chunking]].

### Indexing: OpenSearch and JVector

- Embeddings are "your choice" (slide 05:30): OpenAI, watsonx.ai or [[Ollama]] locally, so the whole stack can run offline and air-gapped. OpenSearch, the open-source fork of Elasticsearch, does hybrid vector plus keyword search with filtering and aggregation, and supports vector search over several embedding models at once, slower but useful for migrating embedding models (05:14–06:24) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash/00-06-32.jpg]]

- The "secret fourth" project: instead of OpenSearch's default k-NN plugin (HNSW or IVF), OpenRAG uses the JVector k-NN plugin, which offers live indexing and, being DiskANN-based, does not need the whole index in memory (06:24–07:07) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]). See [[Vector Databases]].

### Generation: agentic retrieval in Langflow

- Langflow, a drag-and-drop editor for AI flows, wires ingestion (Docling, OpenSearch, embedding models, enrichment) and generation. Retrieval is agentic: instead of one embed-and-top-k step, an agent with instructions and tools decides what searches to run and what to do with results (07:12–08:25) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash/00-08-28.jpg]]

- Demo (Granite 4 3B and Qwen3-Embedding-0.6B on Ollama): the answer to "what is OpenRAG" sits in the agent prompt, so it called no search, only a current-date tool; the chat suggests follow-up "nudges". The knowledge section uploads files or folders, shows chunks, and creates knowledge filters on OpenSearch metadata to talk to specific documents. Settings cover cloud connectors (Google Drive, SharePoint, OneDrive, needing an OAuth client), model providers and system prompt, chunk size and overlap, Docling options (table structure on, OCR and picture descriptions off for speed), and API keys for using the search or agent from your own app (08:25–12:05) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]). See [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash/00-12-24.jpg]]

- "Edit in Langflow" opens the generation flow: chat input → prompt template (adds knowledge filters) → agent with tools: a URL-ingestor MCP server (itself another flow), a calculator ("they're language models, not math models") and the OpenSearch multi-model embedding search. Unlocking the flow, he adds a guardrails component and a parser before the prompt template, with failures routed to an error message (12:05–13:51) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]).

![[raw/assets/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash/00-13-52.jpg]]

- OpenRAG also exposes an API and an MCP server so other agents can use it; the front end is Next.js, the rest Python (13:52–15:16) ([[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]). See [[Model Context Protocol]].

## Entities

- [[OpenRAG]], [[Docling]], [[IBM]], [[Ollama]]. Phil Nash has no page. OpenSearch, Langflow, JVector, watsonx.ai, Granite and Qwen are plain mentions.

## Concepts

- [[Retrieval-Augmented Generation]], [[Retrieval Engineering]], [[Document Parsing]], [[Chunking]], [[Hybrid Search]], [[Vector Databases]], [[Metadata Filtering]], [[Agentic Search]], [[Model Context Protocol]], [[Long Context]].

## Notable Quotes

- "If every business has less than a million tokens worth of data then sure, RAG is dead." (00:18)

## Transcript Corrections

- 00:02 "Ash", 15:16 "Tom Nash" → Phil Nash (title, slide)
- 01:13 "a crossing coder" → a cross-encoder (context; VOCABULARY.md)
- 02:09 "open rag", "OpenRag" → OpenRAG (slide, VOCABULARY.md)
- 02:24 "open search" → OpenSearch (VOCABULARY.md); "LangFlow" → Langflow
- 04:23 "granite docling 258 million" → Granite-Docling-258M (Inference: model name)
- 04:53 "doc tags" → DocTags; "generated by the pauses" → generated by the parser (context)
- 05:14 "what's next AI", 07:37 "What's Next AI" → watsonx.ai (slide 05:30 "Watsonx.AI")
- 06:32 "disk KNN architecture" → DiskANN architecture (context)
- 11:14 "Queen 3 embedding 0.6B" → Qwen3-Embedding-0.6B (context)

## Open Questions

- No evaluation numbers are shown; the description promises tuning and evaluating outcomes, but the talk covers the baseline only.
