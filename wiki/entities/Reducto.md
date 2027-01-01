---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-14-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-17-50.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]", "[[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]", "[[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]"]
related: ["[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[Document Parsing]]", "[[Retrieval Engineering]]", "[[LlamaIndex]]", "[[Structured Outputs]]", "[[Agent Benchmarks]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[Harvey]]", "[[2026-10-11 Parsing the Epstein Files for JMail]]", "[[Docling]]", "[[2026-10-08 Why We Deleted Our MCP Server and Rebuilt It]]", "[[Model Context Protocol]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, companies, tools]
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
- **A public-records corpus at speed** (World's Fair workshop, June 2026, self-reported): Reducto parsed over three million pages of the released Epstein files (scans, redacted PDFs, handwriting, forms) for the JMail apps; each app got its own extraction schema (one for all flight documentation), checked in Reducto Studio and deployed as an API or pipeline snippet. Studio features shown: quick and content-informed ("enhanced") schema generation, schemas up to four or five nesting levels (a customer schema had 156 fields), hybrid OCR that chooses between OCR output and the PDF's text layer, a separate citation model, and agentic VLM passes per block type (figure, chart, table, text, layout) that raise cost and latency ([[2026-10-11 Parsing the Epstein Files for JMail]]).
- **Its MCP server, deleted and rebuilt** (Abhi Arya, product, World's Fair 2026): v1 gave every API endpoint a tool in one file and broke when the whole team used it (confident, unexplainable pipelines); v2 has fewer workflow-shaped tools (a classify-to-extract tool, next-step guidance, automatic chaining), a snapshot tool for live pipeline state with specific error codes, confidence scores fed back to improve schemas, an agent rewarded for asking instead of guessing, and logged sessions that feed the server's long-term guidance. The sales team adopted it unasked through Claude Enterprise ([[2026-10-08 Why We Deleted Our MCP Server and Rebuilt It]]).

## Relationships

- Competes with [[LlamaIndex]] (LlamaParse). On LlamaIndex's ParseBench chart, Reducto (agentic) scores about 73% at about 4.8 cents a page, against LlamaParse agentic at about 85% at about 1.2 cents (vendor-run by LlamaIndex) ([[2026-09-23 Building the Document Context Layer for AI Agents]]).

## Open Questions

- Each vendor's benchmark favours its own parser: LlamaIndex's ParseBench ranks Reducto below LlamaParse ([[2026-09-23 Building the Document Context Layer for AI Agents]]); Reducto reports end-task gains on GDP.pdf with its own rerun ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). No independent comparison is in the wiki.
- Documents processed: "2B+" on the JMail workshop slide ([[2026-10-11 Parsing the Epstein Files for JMail]]) versus "4,000,000,000+" on the company slide in [[2026-09-23 From Ingestion to Agents Document Intelligence]], both June 2026.
- The same World's Fair (30 June 2026) also gave "over 3 billion" and "3B+" documents in Arya's talk ([[2026-10-08 Why We Deleted Our MCP Server and Rebuilt It]]), a third figure next to 2B+ and 4B+.
