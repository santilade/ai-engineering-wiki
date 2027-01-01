---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-12-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-14-10.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-15-06.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]", "[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-10-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-11-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-13-32.jpg]]", "[[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]", "[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]", "[[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]", "[[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]", "[[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]", "[[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]", "[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]"]
related: ["[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[LlamaIndex]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[Structured Outputs]]", "[[Agent Benchmarks]]", "[[Agentic Search]]", "[[Model Routing]]", "[[IBM]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Mixedbread]]", "[[Chunking]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[Reducto]]", "[[Evaluation Engineering]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[2026-10-11 Parsing the Epstein Files for JMail]]", "[[2026-12-03 From Filesystems to Databases]]", "[[Entity Resolution]]", "[[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]", "[[2026-10-14 Your Fridge Is a Valid Payment Device]]", "[[2026-10-05 From Raw Documents to AI-Ready Data]]", "[[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]", "[[2026-06-28 Structuring the Unstructured]]", "[[Docling]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing]
aliases: [Document OCR, PDF Parsing, Document Intelligence, Document Understanding, Document Extraction, Document Ingestion, OCR, Agentic OCR, Document Processing]
---

Turning documents made for people (PDF, PowerPoint, Word, Excel, scans) into text, markdown, structure and metadata that an agent or a retrieval index can use, and extracting structured fields from them. It is the first layer under any RAG or agentic-search system over enterprise documents, because a raw PDF holds glyphs and line segments, not text and tables ([[2026-09-23 Building the Document Context Layer for AI Agents]]).

## Explanation

### Why it is hard

- PDFs are "designed for printing": text is individual glyphs with coordinates, tables are line segments with text drawn at cell positions, and the reading order of a multi-column page is not stored and must be inferred ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Word and PowerPoint are structured XML but full of tags an agent does not need; the parser must keep formatting and semantic metadata and render the page structure ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Jerry Liu ([[LlamaIndex]]) says about 90% of the world's data sits in unstructured documents, over 10 trillion pages, and that document OCR, around for 20+ years, is still "definitely not 100% solved" ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- **Redaction is a parsing hazard** (Reducto, JMail workshop, 2026): a black box drawn over a PDF often leaves the text in the file's text layer, so a parser that reads PDF metadata recovers what was meant to be hidden; the team building on the parsed corpus had to re-redact such content. Reading order on government cover sheets is "somewhat subjective", and handwritten logs are harder still ([[2026-10-11 Parsing the Epstein Files for JMail]]).

### Three approaches

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-12-14.jpg]]

| Approach | How | Strengths | Weaknesses |
|---|---|---|---|
| Deterministic pipeline | heuristics and ML models in independent stages: text direction, character recognition, layout analysis (PyPDF, PyMuPDF) | fast, cheap | stages do not share context |
| Vision model (VLM one-shot) | page image to structured output in one model call | reads visual structure | hallucinates on text-only pages, expensive, slow, weak grounding |
| Hybrid | layout detection, cheap text extraction for body text, VLM for tables and charts, agentic validation, markdown plus metadata and bounding boxes | claimed Pareto frontier of cost and accuracy | vendor claim |

Source for the table: Liu's "Evolution of Approaches" slide ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Skip parsing in the index path (Mixedbread, October 2026): embed each page image directly with a multimodal late-interaction model and return OCR and layout only for downstream models that need text; on a customer's table and chart questions this reports 100% (top five) against 58% over the customer's own parsed markdown, "the parser was the ceiling" (vendor-reported) ([[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]).

### Decompose the pipeline: CV plus VLM

- Adit Abraham ([[Reducto]], World's Fair 2026) argues for the same hybrid from the other leading vendor: VLMs are "fundamentally horizontal" and read the long tail (handwriting) where traditional OCR failed, but at hundreds of millions of documents determinism and efficiency matter, so small object-detection models find layout on CPU and say per region what is hard, and VLMs add semantics where needed. His first recommendation: "Hybrid CV + VLM approaches outperform monolithic models. Specialization wins on the long tail" ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Before VLMs, PDF processing was OCR plus NLP post-processing, workable only for fixed layouts you can template, such as a W-2 ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- PDFs are "fundamentally an image format with a broad range of encodings": the same extension holds mixed text, charts and tables, forms with handwritten annotations, scans with merged cells and dense tables ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-06-04.jpg]]

### Agentic OCR: verification and token-level correction

- Reducto's "agentic OCR" replaces the human review step after a CV + VLM parse with an agent that flags inconsistencies and corrects them, for "high-confidence output delivered at scale" ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Human-in-the-Loop]].
- Corrections are token-level edits (a zero for an O, a period for a comma), like Cursor-style fast apply with speculative decoding, not a VLM rewrite of the OCR text: regeneration lets a capable model "correct" the document unfaithfully, for example recomputing a total the human got wrong ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Speculative Decoding]].
- This matches the "agentic validation" stage at the end of [[LlamaIndex]]'s hybrid pipeline ([[2026-09-23 Building the Document Context Layer for AI Agents]]); Inference: both leading vendors now put an agent after the parse rather than a human.

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-10-28.jpg]]

### Accuracy, cost and latency regimes

- High accuracy (99%+) for regulated finance and insurance, where a wrong number breaks a financial model; pay for deeper agentic reasoning per page ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Low cost for indexing a million documents a day for RAG; a messy parse is tolerable when the agent can reopen the document ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Low latency for real-time uploads (a thousand files in a minute), where VLM parsing is too slow; a fast model-free parser does a first pass and a VLM parser is a tool the agent calls on hard pages ([[2026-09-23 Building the Document Context Layer for AI Agents]]).

### Extraction

- Schema-based structured extraction (invoices, claims, receipts, contracts) with citations back to the source cell or word and calibrated confidence scores to flag uncertain values before they reach a downstream system ([[2026-09-23 Building the Document Context Layer for AI Agents]]). See [[Structured Outputs]].

- Extraction harnesses ([[Reducto]]): a parent agent sets validation criteria; sub-agents extract schema fields, verify against checkable values ("like a subtotal") and correct until criteria hold. For forms with tens of thousands of fields the failures are silent (dropped rows). Abraham summarises micro1's LongExtractionBench: frontier models at max reasoning are precise but drop rows (low recall), dedicated document services the reverse, and only a harness got Reducto both (no numbers shown) ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Charts: no model turns a line chart into its data table in one shot; an agent with a code interpreter that plots its reconstruction and compares it with the chart iterates to the table ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

### Formatting for the consumer

- The same parsed data needs different representations per consumer, chosen per region: markdown for simple tables (token-efficient), HTML for complex ones (merged cells, rowspans, nested headers), and natural-language prose for the embedding model, because embedding models fail to match "how did revenue change over time" to a blob of HTML tags and numbers. The prose goes to the index, the HTML to the LLM ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Chunking]].
- Output splits into content the agent reads and metadata (bounding boxes for citations) ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-11-32.jpg]]

### Classify and split before parsing

- Classification (route each document type to its pipeline) and splitting (cut a pile such as a hundreds-of-pages paper-mail packet into its documents) are, for Abraham, the "underinvested stages": they give the LLM a focused problem, avoid the quality erosion of passing too much context, and make stage-level evaluation possible ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Context Rot]].
- Cheapest first (Soal Labs, private equity, 2026): before any model call, hash dedupe (SHA-256) and near-duplicate detection (MinHash plus LSH, version chains) remove, as stated, about 25–35% and another 25–40% of files; rules on extension, path, file name and sheet names classify most files, a small model reads one page of the leftovers; about 10 exclusive classes beat 50 or 100. Class and origin pick the extraction schema (an internal IC memo yields judgment, a received CIM financials) ([[2026-12-03 From Filesystems to Databases]]).

### Evaluating a document pipeline

- Evaluate each stage separately (parse, retrieval, format, agent output) and in production as well as on off-the-shelf sets: "End-to-end metrics can't tell you where things broke", and "even perfect parsing with a horrible retrieval pipeline is not going to help" ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). See [[Evaluation Engineering]].
- Two ways to score a parser in the wiki: [[LlamaIndex]]'s ParseBench scores the parse itself against rules ([[2026-09-23 Building the Document Context Layer for AI Agents]]); Reducto scores downstream answers with and without its parse ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

## Examples

- ParseBench ([[LlamaIndex]], 2026): about 2,000 human-verified pages and 167k+ rules across tables, charts, content faithfulness, semantic formatting and visual grounding. On LlamaIndex's chart no parser gets close to 100%; LlamaParse agentic is about 85%, Gemini (high) about 75%, Reducto (agentic) about 73%, GPT-5.4 about 62%, Opus 4.6 about 54%, and Textract, Google DocAI and LandingAI under 50% (vendor-run) ([[2026-09-23 Building the Document Context Layer for AI Agents]]). See [[Agent Benchmarks]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-15-06.jpg]]

- LiteParse (LlamaIndex, open source): model-free, parses a 457-page PDF in 0.78 s and scores 39.2% overall on its accuracy table against 28.7–32.9% for markitdown, pymupdf4llm and opendataloader; every model-free parser scored 0% on math and 13.3% on old scans (vendor-run) ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Search over page images instead of parsed text ([[Mixedbread]], World's Fair 2026): Benjamin Clavié says models that read PDFs with vision mean search does not need to rely on OCR text. On MadQA, a PDF enterprise QA benchmark that ships OCR versions of its PDFs, BM25 capped a human and Gemini 3 Pro at 82.2, and Mixedbread's "fully multimodal" search tool, which keeps tables, lifted Gemini 3.5 Flash to 88.9 (vendor-reported) ([[2026-09-16 Design Agents as Knowledge Agents]]).
- [[IBM]]'s OpenRAG, an enterprise RAG distribution, is "powered by OpenSearch, Langflow, and Docling" ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Parsed text plus page screenshots (George He, [[LlamaIndex]], 2026): parse once (LlamaParse or LiteParse) into markdown that keeps tables and spatial structure, and store a screenshot of every rendered page, so the agent never re-sends binary documents and can call `get_page_screenshot` when layout or a chart matters. Ask of any OCR pipeline (Textract) or engine (Tesseract) whether it keeps table structure and layout, because the LLM downstream "is going to pay for it". His ParseBench slide: 14 parsers, LlamaParse Agentic first at 84.9%, five metrics (GTRM for tables, CFS, EPR, ChartDataPointMatch, SFS) because text similarity and TEDS fall short (vendor-run) ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).

- Parse as added context (Reducto, vendor-run rerun of Surge AI's GDP.pdf, 100 documents, one judge model): giving the model the PDF plus Reducto's parse lifts Opus 4.8 from 23% to 34% and Gemini 3.1 Pro from 17% to 23%, above Fable 5 at 30% on the PDF alone; input tokens rise 82% but reasoning tokens fall 13% and answer latency about 8% ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-13-32.jpg]]
- 10-K filings to SQL (Snorkel AI, June 2026): Qwen3-30B-A3B with constrained decoding plus programmatic methods turned raw HTML+XBRL from EDGAR into about 6,900 SQL tables with schemas and descriptions, as the substrate for an RL environment ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).
- Prompt optimization for OCR (Intrinsic Labs report, shown in the GEPA talk, 2026): GEPA-optimized prompts raised JSON extraction accuracy of Gemini 2.5 Pro, 2.5 Flash and 2.0 Flash, cutting error rates by almost 35% ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).
- Three million pages of public records ([[Reducto]], 2026): parse once, then one extraction schema per document family, inspected on a small set in the studio before scaling and exposed as an API; hybrid OCR picks OCR text or the PDF text layer per case, and a citation model maps each extracted value back to its location. Reducto's advice on evaluation: vibe-check a few documents, then build a systematic set of 100 to 1,000 of your own, since public benchmarks rarely match your documents ([[2026-10-11 Parsing the Epstein Files for JMail]]).
- A page-level parse triage and an extraction cascade over a private-equity archive: PyMuPDF and pdfplumber for text layers, SmolVLM page labels, Tesseract or PaddleOCR for scans, a stronger VLM for tables and charts as markdown, openpyxl for Excel; then CRM mapping, spaCy, GLiNER and only the residue to Claude with a Pydantic schema, each field with source page and confidence ([[2026-12-03 From Filesystems to Databases]]).
- Tables as CSV (In The Pocket, payment rulebooks, 2026): about 3,000 tables across 6,000 pages; plain PDF text scrambled fields that span rows, which matters for fees, so tables are converted to CSV with merged cells duplicated into each row, which "made a real big difference" to answer accuracy (no number) ([[2026-10-14 Your Fridge Is a Valid Payment Device]]).
- Curation before parsing (Deasy Labs, 2026, vendor demo): for a chatbot over 80,000 SharePoint files, classify files against a taxonomy, scan for PII and PHI, group duplicates and conflicting versions and keep one, and drop files outside a freshness window, so only a curated slice is parsed, chunked and embedded ([[2026-10-05 From Raw Documents to AI-Ready Data]]).
- Insurance claim files (Wisedocs, 2026): one record can exceed 50,000 pages, and one PDF in their database was 8 GB of images, X-ray and ultrasound reports. Their stack is OCR, then extraction models and classifiers, then a human-verified summary layer, then analysis, "an abstraction pattern that concentrates the density of information as you go up". Within a file it builds a document graph, so a progress note's referenced X-ray that is "not in file", or physiotherapy sessions billed without notes, get flagged ([[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]).
- The middle ground (Cedric Clyburn, Red Hat, 2026): a simple PDF parser is fast but drops headers, tables, images and column order, and a frontier model is good but costly (about $30 per million output tokens at thousands of PDFs) and inconsistent across versions; [[Docling]] runs locally on CPU with layout and table models and VLM picture descriptions. A parsing error has real reach: about 20 papers now use "vegetative electron microscopy", a term born from two merged columns in a scanned 1959 article ([[2026-06-28 Structuring the Unstructured]]).

## Related Ideas

- [[Retrieval Engineering]]: parsing is the ingestion layer of the retrieval stack.
- [[Retrieval-Augmented Generation]]: parse quality bounds what any retriever can find.
- [[Agentic Search]]: an agent that can reopen documents lowers the parse accuracy needed at index time ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- [[Chunking]]: the next step after parsing in classic RAG; chunks inherit whatever structure the parse kept.
- [[Model Routing]]: hybrid parsers route pages or elements between cheap and frontier models ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- See also: [[Agent Skills]], [[Progressive Disclosure]].

## Open Questions

- The only benchmark numbers in the wiki come from a parser vendor's own benchmark; independent comparisons are missing.
- ParseBench's size differs between two LlamaIndex talks: "14 parsers" on George He's slide, about 50 solutions in Jerry Liu's ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]; [[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Parse, or search the pages multimodally? [[LlamaIndex]] parses into markdown and metadata before indexing ([[2026-09-23 Building the Document Context Layer for AI Agents]]); [[Mixedbread]] searches PDFs with vision and treats OCR text as the ceiling to break ([[2026-09-16 Design Agents as Knowledge Agents]]). Both are vendors of their approach; no comparison on one corpus is in the wiki. A third option from LlamaIndex itself: George He's harness keeps both parsed text and page images and lets the agent choose ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- Benchmark rankings disagree by vendor: on LlamaIndex's ParseBench, Reducto (agentic) scores about 73% against LlamaParse agentic about 85% ([[2026-09-23 Building the Document Context Layer for AI Agents]]); Reducto shows no ParseBench result and reports its own end-task gains on GDP.pdf ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). The two measure different things (parse fidelity vs downstream answers), and both are vendor-run.
- Parse, page image or both? Reducto's GDP.pdf arms both keep the PDF and add the parse, so the measured gain is structure on top of the image, not parse instead of image ([[2026-09-23 From Ingestion to Agents Document Intelligence]]); this sits closer to George He's parsed text plus screenshots than to parse-only or image-only search.
- How much parse error is tolerable? Liu says low-cost indexing can live with messy parses because the agent can reopen the document ([[2026-09-23 Building the Document Context Layer for AI Agents]]); Abraham says bad inputs compound across an agent's steps and "even strong harnesses compound mistakes from upstream inputs" ([[2026-09-23 From Ingestion to Agents Document Intelligence]]). Neither measures it.
