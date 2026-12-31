---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-14-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-17-50.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]"]
related: ["[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[Document Parsing]]", "[[Retrieval Engineering]]", "[[LlamaIndex]]", "[[Structured Outputs]]", "[[Agent Benchmarks]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[Harvey]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, companies]
aliases: [Reducto AI, reducto.ai, Reducto Deep Extract, Deep Extract Harness]
---

Reducto is an "agentic document processing platform" founded in 2023, with Adit Abraham as co-founder and CEO: APIs that parse, split, extract from and edit PDFs, images and spreadsheets for AI applications and agents ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). Company numbers and benchmark runs here are the vendor's own.

## Details

- Company slide (June 2026, vendor-reported): $108M raised (a16z, Benchmark, First Round, Y Combinator), 4,000,000,000+ documents processed; anonymised customers such as a top-5 global hedge fund and a top-30 insurance broker, and AI startups Harvey, Rogo, Mercor, Scale and Vanta ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Products (slide): **Parse** ("intelligently understand and prepare data"), **Split** ("break down piles of documents"), **Extract** ("pull only the data you need according to a schema"), **Edit** ("detect fields and fill out forms automatically") ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-14-52.jpg]]

- Parsing approach: small CV object-detection models find layout on CPU, VLMs handle the long tail (handwriting) and add semantics, and an "agentic OCR" layer verifies and makes token-level corrections instead of regenerating the page ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Document Parsing]].
- Output formatting: markdown for simple tables, HTML for complex ones, and a natural-language rendering of tables for embedding retrieval, chosen per region and per consumer ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- **Deep Extract harness**: sub-agents extract schema fields, verify against checkable values (a subtotal) and correct until success criteria hold; a chart agent with a code interpreter rebuilds the data table behind a line chart ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Structured Outputs]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-17-50.jpg]]

- A CLI that lets an agent navigate parsed files as a file system, with a content field and separate metadata (bounding boxes for citations) ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Own benchmark claim (vendor-run, blog "Reducto Raises Frontier Model Accuracy"): on 100 documents of Surge AI's GDP.pdf, adding Reducto's parse to the PDF lifts Opus 4.8 from 23% to 34% and Gemini 3.1 Pro from 17% to 23%, above Fable 5 at 30%, with 13% fewer reasoning tokens ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Agent Benchmarks]].

## Relationships

- Competes with [[LlamaIndex]] (LlamaParse). On LlamaIndex's ParseBench chart, Reducto (agentic) scores about 73% at about 4.8 cents a page, against LlamaParse agentic at about 85% at about 1.2 cents (vendor-run by LlamaIndex) ([[2026-09-23 Building the Document Context Layer for AI Agents]]).

## Open Questions

- Each vendor's benchmark favours its own parser: LlamaIndex's ParseBench ranks Reducto below LlamaParse ([[2026-09-23 Building the Document Context Layer for AI Agents]]); Reducto reports end-task gains on GDP.pdf with its own rerun ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). No independent comparison is in the wiki.
