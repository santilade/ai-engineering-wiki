---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]"]
related: ["[[Docling]]", "[[Document Parsing]]", "[[Agentic Search]]", "[[Progressive Disclosure]]", "[[Chunking]]", "[[Structured Outputs]]", "[[Model Context Protocol]]", "[[Retrieval-Augmented Generation]]", "[[Retrieval Engineering]]", "[[IBM]]", "[[Hugging Face]]", "[[Ollama]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, docling, open-source, mcp]
aliases: [Structuring the Unstructured, Advanced Document Parsing for AI Workflows]
---

A 21-minute recorded AI Engineer 2026 session (posted 28 June 2026) by Cedric Clyburn, senior developer advocate at Red Hat, on Docling, the open-source document converter in the Linux Foundation's AI and Data foundation. He contrasts a simple PDF parser (fast but broken tables, headers and columns) with a frontier model (good but expensive and inconsistent), then demos Docling's conversion, table export, image extraction and VLM picture descriptions, a "chunkless RAG" agent that reads a document outline instead of a vector index, docling-serve as a REST service, and the Docling MCP server. Video: https://www.youtube.com/watch?v=-x5GEVnkuRw

## Key Points

### Why parsing matters

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-03-42.jpg]]

- Data processing decides whether an answer is right, whatever the model (RAG or fine-tuning). His example (slide 03:42): about 20 scientific papers now use the nonsense term "vegetative electron microscopy", because an AI misread a scanned 1959 article and merged words from two columns; the papers are being cited (02:07–03:42) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]). See [[Document Parsing]].

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-04-46.jpg]]

- A simple PDF parser (slide 04:46) is very fast and cheap but incomplete, loses structure and is noisy: undesired page headers, tables not understood, image content missing, line wraps not understood, multi-column text in the wrong order (03:42–04:54) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).
- A frontier model (slide 05:40) gives good quality but is expensive (he cites about $30 per million output tokens across thousands of PDFs), makes consistent structured output hard (a model version deprecated between releases changes results), and can hallucinate (04:54–05:40) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).

### Docling as the middle ground

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-06-42.jpg]]

- [[Docling]] is a local CLI and library (`pip install docling`) that converts PDFs, websites and other formats to markdown, JSON or a Pydantic `DoclingDocument`, keeping page layout, using OCR plus vision models for layout and tables; slide 06:42: good quality, fast and cheap, fully local, structured output, cost-effective at scale with consistent representation. Red Hat's team uses it on thousands of product-documentation PDFs; it suits air-gapped environments (05:40–07:13) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).
- Scale example: Leandro at [[Hugging Face]] ran Docling over Common Crawl PDFs for the FinePDFs dataset, on CPU, at what Clyburn calls a 50x cost saving over naive VLMs and OCR (as stated, no table shown) (07:13–08:26) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-09-04.jpg]]

- Beyond conversion: VLM descriptions of images (context that outlives the SME who made the diagram) and structured extraction from a schema, such as an invoice's bill number, total, currency and sender as JSON (slide 09:04) (08:26–09:36) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]). See [[Structured Outputs]].

### Demos

- Converting Docling's own eight-page paper: the result is a Pydantic document to inspect (pages, tables, pictures, items per page) and export to markdown, HTML or a dict; eight tables come out as pandas data frames; a PDF pipeline with image scaling extracts each picture with its caption and embedded text; a layout visualizer draws bounding boxes for section headers, text and pictures, which he suggests can also help locate PII to remove (09:40–13:02) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-13-46.jpg]]

- Picture enrichment: a pipeline calls a local Granite vision model through [[Ollama]]'s OpenAI-compatible endpoint with "give a detailed description of what is depicted in the image", replacing a bare caption with a description (13:02–14:04) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).

### Chunkless RAG

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-14-28.jpg]]

- "Chunkless" or agentic RAG (slides 14:28, 14:48): the index is the markdown outline of a `DoclingDocument` with one summary per section, written once offline by a `DoclingEnrichingAgent`. The loop: (1) select, the LLM picks the most relevant unvisited section from the outline and the query; (2) fetch the full text of that section's subtree; (3) attempt an answer, returning `{can_answer, response}`; (4) if it cannot, iterate with the visited section excluded. "No chunker, no embedding model, no vector store, no top-k"; "the retriever is the LLM itself" (14:04–15:08) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]). See [[Agentic Search]], [[Progressive Disclosure]].

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-14-48.jpg]]

- On the Docling tech report (20 sections) the question about its AI models converged in one iteration (layout model plus TableFormer); on IBM's 2025 annual report (418 sections) a question on Red Hat's revenue growth needs several iterations (15:08–16:42) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]). See [[Chunking]].

### Serving and agents

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-17-12.jpg]]

- docling-serve runs Docling as a REST API (container or Kubernetes) for hundreds of thousands of PDFs: `docling-serve run --port 5001`, a health check, and `POST /v1/convert/source` with options such as `do_ocr` and `pdf_backend`; OCR can be skipped for speed (16:43–17:31) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-18-12.jpg]]

- The docling-mcp server (launched with `uvx`) gives an agent conversion tools (convert a URL or file, a directory), generation tools (create a document, add titles, headings, paragraphs, lists, tables, export to markdown) and manipulation tools; his demo runs Qwen 3.6 on a local MLX server behind the Continue extension in VS Code, and the same config works for Claude Code, Codex or Cursor (17:31–19:28) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]). See [[Model Context Protocol]].

![[raw/assets/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat/00-19-44.jpg]]

- Behind the scenes (slide 19:44): a PDF pipeline (parse pages, OCR, layout analysis, table structure, assemble) and a simple pipeline for markup formats (DOCX, PPTX, XLSX, HTML) both build a `DoclingDocument`, optionally enriched, then export to JSON, markdown, HTML and figures, datasets, or chunks through the hybrid chunker; it integrates with RAG frameworks, agent systems and vector databases (19:28–20:04) ([[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]).

## Entities

- [[Docling]], [[IBM]] (Docling's origin; annual report demo), [[Hugging Face]] (FinePDFs), [[Ollama]]. Red Hat and Cedric Clyburn have no pages; Continue, MLX, Granite, TableFormer and Qwen 3.6 are plain mentions.

## Concepts

- [[Document Parsing]], [[Structured Outputs]], [[Chunking]], [[Agentic Search]], [[Progressive Disclosure]], [[Model Context Protocol]], [[Retrieval-Augmented Generation]], [[Retrieval Engineering]].

## Notable Quotes

- "Notice what's not in this picture: no chunker, no embedding model, no vector store, no top-k." (slide 14:48)

## Transcript Corrections

- 13:02 "Doc Lee", 14:04 onward "DocQuery", "DocLing", "docling" → Docling (title, slides)
- 13:24 "O llama" → Ollama (context)
- 15:56 "chunklist retrieval" → chunkless retrieval (slide)
- 17:36 "Claude Coder Continue", 18:38 "Claude Coder Codex" → Claude Code or Continue, Claude Code or Codex (Inference: context, the Continue extension on slide)
- 18:12 "Quinn 3.6" → Qwen 3.6 (slide "Qwen 3.6 (MLX)")
- 19:44 "Hybrid Chunkier" → hybrid chunker (context)
- 07:13 "Leandro at Hugging Face", "the fine PDFs export" → Leandro (Inference: Leandro von Werra) and the FinePDFs dataset (Inference: context)

## Open Questions

- The 50x saving for FinePDFs is quoted without the comparison table; the talk also does not compare Docling's output quality against the frontier model on the same PDF.
- Chunkless RAG reads one document's outline; how it scales across many documents (the 418-section report already needs several loops) is not shown.
