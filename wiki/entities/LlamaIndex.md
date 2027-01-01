---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-17-00.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]", "[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-09-00.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]"]
related: ["[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[Document Parsing]]", "[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Agent Benchmarks]]", "[[2026-09-14 Agents Without Code]]", "[[2026-05-14 Ship Real Agents]]", "[[Hybrid Search]]", "[[Hornet]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Mixedbread]]", "[[Chunking]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[Reducto]]", "[[Vector Databases]]", "[[Agentic Search]]", "[[Structured Outputs]]", "[[Docling]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, companies]
aliases: [Llama Index, LlamaParse, LiteParse, LightParse, ParseBench, run-llama]
---

LlamaIndex began in 2023 as a RAG framework ("created a lot of techniques around like advanced RAG") and now calls itself "the main document infrastructure for AI agents": parsing, extraction, search and workflows over PDFs, slides, Word and Excel files. Its CEO is co-founder Jerry Liu ([[2026-09-23 Building the Document Context Layer for AI Agents]]). Product descriptions and benchmark numbers here are the vendor's own.

## Details

- Company slide (June 2026, vendor-reported): 30M+ monthly downloads, 41K+ GitHub stars, 300K+ users, 1B+ pages processed; backed by Norwest and Greylock ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- **LlamaParse**: commercial parsing and extraction service. A hybrid pipeline (layout detection, cheap text extraction for body text, VLM processing for tables and charts, agentic validation) with an agentic harness that routes between cheap specialized models, fine-tuned document VLMs and frontier models. Extraction returns schema-based structured output with cell- and word-level citations and calibrated confidence scores ([[2026-09-23 Building the Document Context Layer for AI Agents]]). See [[Document Parsing]].
- **LiteParse**: free, Apache-2.0, model-free Rust parser (github.com/run-llama/liteparse) with CLI, Python, Node and WASM bindings and a one-click skill; meant as the fast first pass in an agent loop, with a VLM parser as a "zoom-in" tool ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- **ParseBench**: public benchmark (parsebench.ai, Hugging Face, Kaggle) of about 2,000 human-verified enterprise pages and 167k+ test rules over tables, charts, content faithfulness, semantic formatting and visual grounding; about 50 parsers and models scored. LlamaParse's agentic mode tops LlamaIndex's own chart at about 85% ([[2026-09-23 Building the Document Context Layer for AI Agents]]). See [[Agent Benchmarks]].
- Posts shown on Yuval Belfer's slides ([[AI21 Labs]], 2026): LlamaIndex, "RAG is dead, long live agentic retrieval!"; Jerry Liu (16 January 2026), "RAG/retrieval might not be dead. But chunking is dead. There is no point overthinking your chunk size if the agent can dynamically expand context around a file" ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Chunking]].
- **LlamaParse Index** (retrieval product, shown by head of engineering George He, World's Fair 2026): syncs sources such as Google Drive in three incremental jobs (ingest changes, parse with LlamaParse, chunk-embed-export), stores vectors with access lists on disk-backed storage ([[turbopuffer]] is one backend) and gives an agent five tools: hybrid retrieval, list files, grep, read and page screenshots; demo over 135 Alphabet filings. He calls LlamaIndex "a series A startup" ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-09-00.jpg]]

- Earlier wiki mentions: listed among agent frameworks on a slide ([[2026-09-14 Agents Without Code]]) and among frameworks with an OpenInference instrumentor ([[2026-05-14 Ship Real Agents]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-17-00.jpg]]

## Relationships

- Competes in document parsing with [[Reducto]], Azure Document Intelligence, Google DocAI, Textract, LandingAI and Extend, all plotted on its ParseBench chart ([[2026-09-23 Building the Document Context Layer for AI Agents]]).

- Contrasts with [[Mixedbread]], which searches PDF pages multimodally instead of relying on parsed OCR text ([[2026-09-16 Design Agents as Knowledge Agents]]).

- Argued against by [[AI21 Labs]], whose talk measures a recall cost from any fixed chunk size ([[2026-09-16 Stop Chunking Like It's 2022]]).

- Uses [[turbopuffer]] as one vector-store backend ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).

- Competes most directly with [[Reducto]]: both pitch a hybrid CV/layout plus VLM parser with an agentic verification stage; ParseBench ranks LlamaParse above Reducto, while Reducto's talk argues from end-task gains on GDP.pdf ([[2026-09-23 Building the Document Context Layer for AI Agents]]; [[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Its object-storage-first, namespace-per-index store is one of the designs compared on [[Vector Databases]] ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- See also: [[Structured Outputs]].

## Open Questions

- ParseBench is vendor-built and vendor-scored; the wiki has no independent result for it.
- ParseBench scores "14 parsers" on George He's slide and about 50 solutions in Jerry Liu's talk; the difference is not explained ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- The company's own pipeline chunks and embeds at export (He) while Liu's post called chunking dead ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]). See [[Chunking#Open Questions]].
- Is chunking dead? Liu's post says yes for agents that expand context; AI21's vendor-run experiments say a fixed chunk size costs 20–40% recall in one-shot retrieval ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Chunking#Open Questions]].
- Vendor benchmarks disagree in kind: ParseBench scores parse fidelity and puts LlamaParse first; [[Reducto]] scores downstream answers on GDP.pdf with its own parse ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Document Parsing#Open Questions]].
