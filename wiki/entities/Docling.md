---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]", "[[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]"]
related: ["[[2026-06-28 Structuring the Unstructured]]", "[[IBM]]", "[[Document Parsing]]", "[[Agentic Search]]", "[[Model Context Protocol]]", "[[Chunking]]", "[[Structured Outputs]]", "[[Hugging Face]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]", "[[OpenRAG]]", "[[LlamaIndex]]", "[[Reducto]]", "[[Retrieval Engineering]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, open-source, tools]
aliases: [docling-serve, docling-mcp, DoclingDocument]
---

Docling is an open-source document converter, started as an IBM research project and now part of the Linux Foundation's AI and Data foundation, that turns PDFs, office files, HTML and other inputs into markdown, JSON or a structured `DoclingDocument` for RAG, agents and datasets ([[2026-06-28 Structuring the Unstructured]]; [[2026-10-05 Evals in AI a Deep Dive]]).

## Details

- Pipelines: a PDF pipeline (parse pages, OCR, layout analysis, table structure, assemble) and a simple pipeline for markup formats (DOCX, PPTX, XLSX, HTML) both build a Pydantic `DoclingDocument`, optionally enriched (VLM picture descriptions), then export to JSON, markdown, HTML, figures, datasets, or chunks through its hybrid chunker ([[2026-06-28 Structuring the Unstructured]]).
- Runs locally on CPU, with no GPU needed; Tejas Kumar says it picks the right model backend for the platform (Apple Metal on a Mac, another on an Ubuntu CI box) and converts audio and video too ([[2026-06-28 Structuring the Unstructured]]; [[2026-10-05 Evals in AI a Deep Dive]]).
- Tables export to data frames, pictures come with captions and embedded text, and a layout visualizer shows bounding boxes per element ([[2026-06-28 Structuring the Unstructured]]).
- docling-serve runs it as a REST service (`POST /v1/convert/source`, options such as `do_ocr` and `pdf_backend`) for large batches; docling-mcp exposes conversion, generation and manipulation tools to agents ([[2026-06-28 Structuring the Unstructured]]). See [[Model Context Protocol]].
- "Chunkless RAG" on a `DoclingDocument`: an LLM reads the section outline with per-section summaries, fetches one section's full text, tries to answer, and iterates, with no chunker, embeddings or vector store ([[2026-06-28 Structuring the Unstructured]]). See [[Agentic Search]].
- Scale claim: Hugging Face's FinePDFs work ran it on CPU at what Cedric Clyburn (Red Hat) calls a 50x saving over naive VLMs and OCR (as stated) ([[2026-06-28 Structuring the Unstructured]]).
- Pipelines in more detail (Phil Nash, IBM, April 2026): a simple pipeline (markdown, HTML, Word), an ASR pipeline (audio, video), a standard PDF pipeline of small models with a choice of OCR backend, and a VLM pipeline using Granite-Docling-258M in one pass; the intermediate `DoclingDocument` is written in an XML-like format called DocTags, and its chunker follows that hierarchy ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]).

## Relationships

- Built at [[IBM]]; the parsing layer of IBM's [[OpenRAG]] distribution with OpenSearch and Langflow ([[2026-05-17 Harnesses in AI a Deep Dive]]; [[2026-10-05 Evals in AI a Deep Dive]]).
- Used by Red Hat on thousands of product-documentation PDFs ([[2026-06-28 Structuring the Unstructured]]).
- A local, open alternative to hosted parsers such as [[Reducto]] and LlamaParse from [[LlamaIndex]]; see [[Document Parsing]]. Inference: no source here compares their accuracy.
- See also: [[Retrieval Engineering]].
