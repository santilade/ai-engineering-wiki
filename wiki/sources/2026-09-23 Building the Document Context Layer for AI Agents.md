---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-02-16.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-08-02.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-09-10.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-12-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-14-10.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-15-06.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-17-00.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-19-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-20-02.jpg]]"]
related: ["[[LlamaIndex]]", "[[Retrieval Engineering]]", "[[Document Parsing]]", "[[Retrieval-Augmented Generation]]", "[[Agentic Search]]", "[[Agent Benchmarks]]", "[[Structured Outputs]]", "[[Context Engineering]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Model Routing]]", "[[LLM Wiki]]", "[[Claude Code]]", "[[Codex]]", "[[OpenClaw]]", "[[Andrej Karpathy]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[Hybrid Search]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Mixedbread]]", "[[Chunking]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[Reducto]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, rag, agentic-search, benchmarks]
aliases: [Building the Document Context Layer for AI Agents, Jerry Liu LlamaIndex Talk, Document Context Layer Talk]
---

A 21-minute talk by Jerry Liu, co-founder and CEO of [[LlamaIndex]], at AI Engineer World's Fair (Track 2 "Vision & OCR", 30 June 2026; posted 23 September 2026). His frame: RAG in 2026 is "an agent harness plus a context layer"; retrieval complexity has moved into the agent, so what is left for a context company is turning the 10+ trillion pages locked in PDFs, slides, Word and Excel files into token-efficient markdown and metadata. He presents LlamaIndex's three-layer document platform, the ParseBench benchmark (about 2,000 human-verified pages; no parser close to 100%) and LiteParse, a free model-free parser meant as the fast first pass in an agent loop ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). Video: https://www.youtube.com/watch?v=RQi7x-navxU

This is a vendor talk: the benchmark, the Pareto chart and the parser comparisons are LlamaIndex's own.

## Key Points

### RAG in 2026: harness plus context layer

- Naive RAG (his 2023 snapshot, 01:40): chunk a corpus, embed it, put it in a vector database, do "naive top K retrieval" and generate; "all the steps are fixed" ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). See [[Retrieval-Augmented Generation]].
- Slide "The Modern Generalized Agent" (02:16), "Today's stack" ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]):
  1. **Retrieval complexity is in the agent layer**: "interleave simple tools (grep + CLI) with semantic search to achieve complex results". Instead of "a variety of hacks to really work around the limitations of naive top K retrieval", the agent reasons about the best keyword or search term and loops; "even if the retrieval tools are basic", the agent can issue the right queries ([02:48](https://www.youtube.com/watch?v=RQi7x-navxU&t=168s)). Examples named: [[Claude Code]], Claude Cowork, [[OpenClaw]], [[Codex]]. The slide shows Boris Cherny's post that early Claude Code "used RAG + a local vector db" before agentic search won, and [[Andrej Karpathy]]'s "LLM Knowledge Bases" post. See [[Agentic Search]], [[LLM Wiki]].
  2. **Context is moving up the stack**: from managing the context window (compaction, long context) to "configure the right MCP servers and skills" (03:11). See [[Context Engineering]].
  3. **Agent orchestration is moving up the stack**: 2023–2025 define programs through code; 2025–2026 define runbooks through English; 2026+ define goals and alignment, then "a goal and a scoring rubric", and the agent uses all available context (03:37–05:10).

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-02-16.jpg]]

### Context is everything: documents as containers

- "You could have infinitely smart agents", but the value depends on giving them the task, the goal and "the vast troves of organizational context": web search, MCP servers and skills, Snowflake or Databricks warehouses, and the documents in SharePoint, Box, Dropbox and S3 (05:34–06:30) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).
- Slide "Documents: Universal Containers for Unstructured Context" (06:50): over 10 trillion pages of human-native knowledge in PDF, PPTX, Word and XLSX; agents generate exponentially more agent-native content (markdown, HTML). The "Document OCR is Hard" slide says 90% of the world's data is in unstructured documents (08:40) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).

### Three layers of an agent-native document platform

Slide "Building an Agent-Native Document Platform" (08:02), "Document Context Layer" ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]):

| Layer | Today | Unexplored |
|---|---|---|
| Parsing layer | Document OCR | Agent-native document formats |
| Semantic and storage layer ("document management for humans and agents") | Document extraction, document search | Document versioning, editing, permissions and collaboration |
| Agentic layer | Document workflows (invoices, KYC, claims) | Hill-climbing-as-a-service, long-horizon agents |

- Repeatable workflows such as invoice processing, KYC or claims deserve "some sort of specialized workflow" tuned for cost and accuracy instead of always going to a generalized agent (07:22) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-08-02.jpg]]

### Why document parsing is hard

- An agent cannot make sense of a raw PDF binary: PDFs are "designed for printing". Text is glyphs with coordinates; tables are line segments with text drawn at cell positions; reading order of a multi-column page is not stored and "needs to be inferred" (08:40–10:06) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). See [[Document Parsing]].
- Word and PowerPoint are structured XML but full of "fluff": the parser must lift formatting and semantic metadata, ignore tags and render the page so the agent sees its structure; there is "a lot of uplift" from parsing instead of feeding the native OOXML to an agent (10:07–10:46) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-09-10.jpg]]

### Pipelines, one-shot VLMs and the hybrid

Slide "An Evolution of Approaches" (12:14) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]):

1. **Deterministic pipelines** (heuristics and ML models): page image → text direction → character recognition → layout analysis → output, "each stage independent". Open-source libraries such as PyPDF and PyMuPDF work this way.
2. **Vision models**: page image → VLM → structured output, "reasons about everything together". It reads visual structure well but "can hallucinate on text-only pages", "costs a ton of money" and lacks semantics and grounding (11:29).
3. **Hybrid (LlamaIndex's)**: PDF page → layout detection → text extraction for body text ("fast / $") and VLM processing for tables and charts → agentic validation → structured output (markdown plus metadata and bounding boxes).

- Claim: the Pareto frontier for document OCR "will always be much more accurate and cheap" than frontier models on document understanding, because it is one data type and the visual skills of Gemini, GPT and Opus can be distilled into a tailored workflow (12:15) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).
- LlamaParse, the commercial service: optimized PDF, Word and PowerPoint engines, an agentic harness that auto-routes between cheap specialized models and frontier models, and parameter-efficient fine-tuned document VLMs for element classes such as tables and charts (12:47) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). See [[Model Routing]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-12-14.jpg]]

### ParseBench

- Slide (14:10): "the most comprehensive enterprise document benchmark, for AI agents": about 2,000 human-verified pages, 167k+ test rules, five capability dimensions (tables: merged cells, hierarchical headers, cross-page continuity; charts: exact data-point extraction with series and axis labels; content faithfulness: omissions, hallucinations, reading order; semantic formatting: strikethrough, super/subscripts, bold, title hierarchy, links; visual grounding: element localization, classification, attribution), on insurance, finance and government documents. It "optimizes for semantic correctness instead of syntactic correctness" ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).
- Public at parsebench.ai, also on Hugging Face and Kaggle; about 50 frontier, open-weight and specialized OCR solutions benchmarked (14:10) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). See [[Agent Benchmarks]].
- Chart "Overall vs. Cost" (15:06, vendor-run): "No parser gets close to 100%, the benchmark is meant to be hard!" Read from the chart (approximate): LlamaParse "LP Agentic" about 85% at about 1.2 cents per page and "LP Cost-Eff" about 72% at about 0.4 cents; Gemini (high) about 75% at 2.4 cents; Reducto (agentic) about 73% at 4.8 cents; Gemini Pro about 69% at 8.5 cents; GPT-5.4 about 62%; Opus 4.6 about 54% at 5.8 cents; Azure DI about 60%; Google DocAI, Textract and LandingAI about 45–50% ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-15-06.jpg]]

### Three regimes: accuracy, cost, latency

- **High accuracy** (99 to almost 100%): regulated insurance and financial services, where a wrong extraction "completely mess[es] up your financial model" or gets you flagged for fraud; worth paying more per page for deeper agentic reasoning (15:08) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).
- **Low cost**: indexing a million-plus continually updated SharePoint documents a day for RAG knowledge-base search; "even if it's a little bit messed up, it's okay", because "a sufficiently good agent ... can always dive deeper into the document" with citations (15:35–16:02) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).
- **Low latency**: a user uploads a thousand documents to Claude Cowork and needs them processed within a minute; VLM-based parsing is "really tough for basically every single OCR service out there ... that includes ours" (16:02–16:41) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).

### LiteParse in the agent loop

- LiteParse (slide, 17:00): "an open-source, model-free, fast document parser": text and markdown output, CLI, Python, Node and WASM, one-click skills install, bounding boxes, Apache-2.0; https://github.com/run-llama/liteparse. He calls it "the fastest open-source parser out there" and "the most accurate markdown parser ... that doesn't use a VLM" ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).
- Slide tables (vendor-run, "times reported after 5 warmup runs, OCR disabled"): LiteParse v2 parses a 457-page PDF in 0.777 s (v1 2.695 s; pypdf 5.804 s; markitdown 39.3 s; pymupdf4llm 68.9 s); pymupdf is faster on mid-size files (0.809 s for 457 pages). Accuracy: overall 39.2% vs pymupdf4llm 32.9%, opendataloader 32.7%, pdf-inspector 30.5%, markitdown 28.7%; every parser scored 0% on arxiv_math and 13.3% on old scans ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).
- Pattern (17:34–18:02): use LiteParse as the default in the agent loop for a fast pass over all documents, and give the agent a VLM parser (LlamaParse or a frontier model) as a tool to "zoom in" on pages with tables and charts. It ships as an installable skill ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). See [[Agent Skills]], [[Progressive Disclosure]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-17-00.jpg]]

### Extraction and document search

- Document extraction (slide, 19:26): goal "schema-based structured extraction over any document regardless of document complexity or schema complexity"; use cases automate human data entry, batch ETL, add metadata for search; modalities fast and agentic extraction; "granular attribution" (citations back to the source for every extracted value, word- and cell-level) and "calibrated confidence scores" to flag uncertain values before they enter a system (18:56–20:00) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). See [[Structured Outputs]].
- Document search (slide, 20:02), "2026: Retrieval Harness": give the agent a full set of retrieval and filesystem tools: keyword search (BM25, grep), semantic search (vector), file operations (read, scroll), filesystem operations composed via pipes; "agents can iteratively crawl context and generate in a multi-turn fashion" ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]). See [[Retrieval Engineering]], [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu/00-20-02.jpg]]

- He skipped the "what's next" section (agent-native document formats, hill-climbing as a service) for time (18:46) ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]).

## Entities

- [[LlamaIndex]]: the speaker's company; LlamaParse, LiteParse, ParseBench. The company slide (01:32) claims 30M+ monthly downloads, 41K+ GitHub stars, 300K+ users and 1B+ pages processed (vendor-reported).
- [[Claude Code]], [[Codex]], [[OpenClaw]]: named as "modern generalized agents" that do their own retrieval. Claude Cowork is named twice (no page).
- [[Andrej Karpathy]]: his "LLM Knowledge Bases" post is on the 02:16 slide.
- Passing mentions: PyPDF, PyMuPDF, Snowflake, Databricks, SharePoint, Box, Dropbox, S3, Gemini, GPT, Opus; Reducto, Azure Document Intelligence, Google DocAI, Textract, LandingAI and Extend on the ParseBench chart.

## Concepts

- [[Retrieval Engineering]] (hub), [[Document Parsing]], [[Retrieval-Augmented Generation]], [[Agentic Search]], [[Agent Benchmarks]], [[Structured Outputs]], [[Context Engineering]], [[Agent Skills]], [[Progressive Disclosure]], [[Model Routing]], [[LLM Wiki]].

## Notable Quotes

- "Instead of coming up with a variety of hacks to really work around the limitations of naive top K retrieval, you can start getting the agent to really reason about ... the best keyword to search for" (02:48).
- "[PDFs are] designed for printing. So, basically text are represented as almost like individual glyphs with coordinates" (09:10).
- "In the end if you have a sufficiently good agent, it can always dive deeper into the document and surface the right information with the right citations and grounding" (16:02).

## Transcript Corrections

- 16:21, 17:00 "Light Parse" → "LiteParse" (slide title and GitHub URL `run-llama/liteparse`; the video description spells it "LightParse")
- 17:00, 17:34, 19:26 "Lama Parse", "Llama Parser" → "LlamaParse" (slide)
- 02:16, 16:21, 17:34 "Claude Code Work", "Cloud Co-work", "Quad Code Work" → "Claude Cowork" (VOCABULARY.md)
- 17:34 "Quad Code" → "Claude Code" (context)
- 02:16 "Open Claw" → "OpenClaw" (VOCABULARY.md)
- 15:35 "deeper agent tech reasoning" → "deeper agentic reasoning" (context)
- 10:46 "OXML" → "OOXML" (Office Open XML; Inference: context only)

## Open Questions

- Parse first or search page images? Benjamin Clavié ([[Mixedbread]]) presents a multimodal search tool that reads PDFs with vision instead of OCR text ([[2026-09-16 Design Agents as Knowledge Agents]]); see [[Document Parsing#Open Questions]].
- Low-cost indexing assumes a "sufficiently good agent" will dig into the original document to fix a messy parse ([[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]); no number on how often that fallback happens or what it costs.
- ParseBench is built and scored by a parser vendor whose product tops the chart; no independent replication is in the wiki.
- Chunking: Liu's January 2026 post ("chunking is dead ... if the agent can dynamically expand context around a file") is the target of Yuval Belfer's talk ([[AI21 Labs]]), which measures a recall cost from any fixed chunk size ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Chunking]].
- Liu keeps vector search in the 2026 retrieval harness next to BM25 and grep, while coding-agent sources drop it ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]); see [[Retrieval Engineering#Open Questions]].
- swyx credits Liu with calling "traditional embeddings RAG" dead at the 2024 World's Fair ("Agentic RAG was clearly better in almost every way except speed"), in a post shown by Kuba Rogut ([[turbopuffer]]), whose own definition of RAG, like Liu's harness, keeps vector search among the agent's tools ([[2026-06-09 RAG Is Dead Right]]).
- His head of engineering, George He, keeps chunking and embedding in LlamaIndex's export stage and counts ParseBench as 14 parsers, against Liu's "chunking is dead" post and about 50 solutions ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- A second parsing vendor, [[Reducto]], describes nearly the same hybrid (CV layout models plus VLMs plus agentic verification) but measures downstream answer accuracy on GDP.pdf instead of a parse benchmark, and says upstream parse errors compound even in strong harnesses, against Liu's tolerance of messy low-cost parses ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
