---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-06-04.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-09-30.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-10-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-11-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-13-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-13-40.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-14-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-14-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-17-06.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-17-50.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-20-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-21-04.jpg]]"]
related: ["[[Reducto]]", "[[Document Parsing]]", "[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Agentic Search]]", "[[Chunking]]", "[[Structured Outputs]]", "[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Generator-Evaluator Loop]]", "[[Harness Engineering]]", "[[Human-in-the-Loop]]", "[[Speculative Decoding]]", "[[Context Rot]]", "[[Fable]]", "[[LlamaIndex]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[Harvey]]", "[[2026-10-11 Parsing the Epstein Files for JMail]]", "[[2026-10-08 Why We Deleted Our MCP Server and Rebuilt It]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, rag, benchmarks, evals]
aliases: [From Ingestion to Agents, Adit Abraham Reducto Talk, Reducto Document Intelligence Talk]
---

A 22-minute talk by Adit Abraham, co-founder and CEO of [[Reducto]], at AI Engineer World's Fair (Track 2 "Vision & OCR", 30 June 2026; posted 23 September 2026). He presents lessons from processing billions of documents: decompose parsing (small CV models for layout, VLMs for the long tail), add an agentic verification layer that makes token-level corrections, format each table for its consumer (markdown, HTML, or prose for the embedding model), classify and split before parsing, wrap hard extractions in agent harnesses, and evaluate every pipeline stage ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). Video: https://www.youtube.com/watch?v=0I07YAuF8xA

This is a vendor talk: the benchmark runs, customer claims and company numbers are Reducto's own.

## Key Points

### From RAG to agents: bad inputs compound

- Reducto calls itself an "agentic document processing platform". The company slide (01:46, vendor-reported) claims $108M raised (a16z, Benchmark, First Round, Y Combinator), 4,000,000,000+ documents processed, and anonymised customers ("Top 5 Global Hedge Fund", "Top 30 Insurance Broker") next to Harvey, Rogo, Mercor, Scale and Vanta ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- AI applications have shifted from information synthesis (search, enterprise search, Q&A chatbots over files) to agents doing end-to-end white-collar work: making decisions and generating and modifying PDFs, not only answering questions about them (03:10–03:42) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Retrieval-Augmented Generation]].
- With question answering a bad parse risks one answer; when agents make several decisions that compound across files and data sources, "the risk of bad inputs becomes really, really pervasive in your pipeline" ([04:06](https://www.youtube.com/watch?v=0I07YAuF8xA&t=246s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- Enterprise data is unstructured, scattered across Google Drive, Box and elsewhere, and multimodal; the problems are parsing and extraction accuracy but also retrieving the right context and modifying it (04:48–05:15) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).

### Why PDFs are still hard

- Surge AI's GDP.pdf benchmark (Inference: name partly visible on a slide) asks models to make determinations from document contents; "even [[Fable]] ... is at about 30%" ([05:28](https://www.youtube.com/watch?v=0I07YAuF8xA&t=328s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- PDFs were built to print faithfully (he has met people who wrote printer drivers for PDFs in the early 1990s), while agents want something like markdown. Slide (06:04): "PDFs are fundamentally an image format with a broad range of encodings": handwritten text, large tables, poor scans, image content, challenging reading order; "same extension, wildly different internal representations" ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Document Parsing]].
- Humans encode meaning visually: banker slides, tables without grid lines and with merged cells, line charts, handwriting a human struggles to read (06:31–07:19) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-06-04.jpg]]

### Traditional CV and VLMs: each in its place

- Before 2023, PDF processing was an NLP pipeline: one OCR pass and post-processing, which works for consistent layouts ("a W-2 is always going to look like a W-2") you can template (07:23) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- VLMs are "fundamentally horizontal": they read a document as a human would and handle the long tail, such as handwriting, "in a way that traditional OCR just never was". But at hundreds of millions of documents, determinism and processing efficiency matter, so they are not "one-size-fits-all" (07:53) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- Object detection improved with autonomous-vehicle research; small models (heard as "subund million parameter", Inference: sub-100-million-parameter) detect document layout well and run on CPU at scale, telling you per region what is hard; VLMs add semantics to correct the pipeline's likely mistakes ([08:30](https://www.youtube.com/watch?v=0I07YAuF8xA&t=510s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).

### Agentic OCR: token-level corrections, not rewrites

- Once the page is segmented and you know where the handwriting is, an agent replaces the human review team: slide (10:28) "Agentic OCR replaces human-in-the-loop with agent-in-the-loop": old flow document input → CV + VLM parse → human review → output "delivered after delay"; new flow document input → CV + VLM parse (candidate extractions) → verification and correction ("agent flags inconsistencies") → high-confidence output "delivered at scale" ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Human-in-the-Loop]].
- Do not send OCR to Gemini with a polite prompt asking it not to deviate: next-token regeneration "introduce[s] net new loss cases" where an intelligent model corrects things unfaithfully, for example adding up a table itself when it sees "total" and the human's total was wrong. Instead apply token-level edits, as [[Cursor]]-style fast apply uses speculative decoding: a period for a comma, a zero for an O ([09:30](https://www.youtube.com/watch?v=0I07YAuF8xA&t=570s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). Slide example: "Take 1O mL" corrected to "Take 10 mL". See [[Speculative Decoding]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-09-30.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-10-28.jpg]]

### Format data for its consumer

- Slide (11:32) "With high-fidelity data, formatting becomes the next lever": simple tables in markdown ("token-efficient ... good default for 2–3 column data"); complex tables in HTML ("preserves merged cells, rowspans, nested headers. Worth the tokens when structure matters"); for retrieval, natural language ("reformat structured data as prose so embedding models match on meaning, not syntax"). "Same underlying data, different representations — routed dynamically per region and per consumer" ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- LLMs reason well over an HTML table, but it wastes tokens; HTML for simple tables adds needless tags (11:02–11:32) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- Embedding models struggle to match a real user's query ("how did revenue change over time", which does not enumerate the table's values) to "this messy blob of HTML tags and numbers", while eval sets often phrase queries to do the work for the model. Reducto creates a natural-language rendering of the table for the embedding model and passes the HTML to the LLM for reasoning: "the best of both worlds", at "very little effort" ([12:00](https://www.youtube.com/watch?v=0I07YAuF8xA&t=720s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Chunking]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-11-32.jpg]]

### Better inputs lift frontier models (GDP.pdf rerun)

- Reducto's blog post "Reducto Raises Frontier Model Accuracy" (reducto.ai/blog/reducto-raises-frontier-model-accuracy, shown at 13:32–14:26, vendor-run): two arms over the same 100 documents and models, PDF only vs PDF plus Reducto's agentic parse as structured context ("layout, tables, and text already resolved"), graded with the same judge and rubric by DeepSeek V4 Pro; Gemini 3.1 Pro, GPT-5.5 and Claude Opus 4.8 at max reasoning and adaptive thinking "exactly as Surge did"; a GitHub repository for reproduction ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- Leaderboard as visible (13:32; rank 1 is cut off the frame): 2. Reducto + Opus 4.8 (Adaptive Max) 34%; 3. Fable 5 / Mythos 5 30%; 4. GPT-5.5 (High Reasoning) 25%; 5. Opus 4.8 (Adaptive Max) 23%; 6. Reducto + Gemini 3.1 Pro 23%; 7. Opus 4.7 21%; 8. Gemini 3.1 Pro 17%; 9. Gemini 3.5 Flash 14%; 10. Kimi K2.6 12%. He says GPT-5.5 and Opus with Reducto outperform Fable "out of the box"; Fable was not rerun because "our access was cut" ([13:40](https://www.youtube.com/watch?v=0I07YAuF8xA&t=820s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). Inference: the hidden rank 1 is probably Reducto + GPT-5.5.
- Tokens and latency (14:26, blog): input tokens grow 82% (75k to 136k per task), but reasoning tokens drop 13% (8.8k to 7.7k) and answer latency about 8% (120 s to 111 s); with prompt caching of a parse reused across queries, "the cost of the parse input approaches zero on repeat queries" ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). Example in the post: on the raw PDF Opus 4.8 placed a wire on the wrong wiring diagram; with the parse it scoped the answer correctly ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-13-32.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-13-40.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-14-26.jpg]]

### Classification and splitting as orchestration

- Section slide: "Effective ingestion pipelines are more than parse and extract. Classification and splitting are the underinvested stages that unlock real agent performance." Product slide (14:52): Parse, Split ("break down piles of documents"), Extract ("pull only the data you need according to a schema"), Edit ("detect fields and fill out forms") ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- Dumping all context may pass a needle-in-a-haystack test, but "there is erosion that you find in quality outside of just the token economics as a result of passing in too much"; classify documents to the right pipeline and pass only the relevant snippets of large documents ([15:18](https://www.youtube.com/watch?v=0I07YAuF8xA&t=918s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Context Rot]].
- Example: paper-mail packets hundreds of pages long with unknown, interleaved contents; making the extraction model sort them is "a distraction" from extracting, reasoning or deciding (15:44) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-14-52.jpg]]

### Agent harnesses: charts to tables, precision and recall

- Slide (17:06) "Harnesses let models repeatedly improve their own output": generate (initial extraction), evaluate (against defined criteria: consistency, completeness, structural correctness), refine (flagged issues trigger a targeted re-run; "each cycle raises confidence"); used for chart extraction and structured extraction, "and the pattern generalizes" ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Generator-Evaluator Loop]], [[Harness Engineering]].
- Line charts for hedge funds: a vision encoder gets "a rough plot" but not the data points, and "no model ... out of the box can do this as a single-shot problem". Reducto's agent has a code interpreter, can visualize the chart it generates, and iterates on mistakes until it reconstructs the markdown table behind the chart ([16:17](https://www.youtube.com/watch?v=0I07YAuF8xA&t=977s)–17:50) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- Slide (17:50) "Deep Extract Harness": extract (sub-agents pull the exact schema fields), verify (results compared against a verifiable value, "like a subtotal"), correct (until success criteria are met). A parent agent sets validation criteria for sub-agents; this matters for forms with tens of thousands of fields (heard as "CBP form" [?]), where failures are silent: dropped content and rows ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Structured Outputs]].
- micro1's LongExtractionBench (browser tab at 13:32; released "this morning"): frontier models at max reasoning are precise (an extracted row is rarely hallucinated) but "silently drop a lot of the contents" (poor recall); dedicated document-processing services trail on precision but close the gap on recall. Only with an agent harness did Reducto reach a "local maximum" of both ([18:20](https://www.youtube.com/watch?v=0I07YAuF8xA&t=1100s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). No numbers shown. See [[Agent Benchmarks]].

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-17-06.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-17-50.jpg]]

### Evals at every stage

- "Maybe the most important thing from this talk": evals underpin all decisions, on off-the-shelf datasets and in real-time production monitoring, "because your production data is going to differ" from a contrived set (18:57) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).
- The best teams evaluate each pipeline step: inputs and parsing, retrieval ("even perfect parsing with a horrible retrieval pipeline is not going to help"), formatting, and end-agent performance. Slide: "End-to-end metrics can't tell you where things broke. Instrument parse, retrieval, format, and agent output independently" ([19:26](https://www.youtube.com/watch?v=0I07YAuF8xA&t=1166s)) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Evaluation Engineering]].

### Where this heads: a file system and CLI for agents

- As agents improve, teams deviate from deterministic pipelines: customers build "effectively a file system for their agent" and let it choose tools. Slide (20:08) "File-based agent architectures reduce errors from embedding and retrieval": traditional RAG (documents → chunk "context lost at boundaries" → embed "domain semantics leak" → retrieve "wrong chunks, missing surround" → LLM "sees snippets only") vs agent plus file-based architecture (documents → parse "structure preserved" → classify "route per type" → agent navigates "CLI · real-time decisions" → full context "whole file, not snippets"). "We built a CLI to let the agent make decisions in real time ... Even strong harnesses compound mistakes from upstream inputs" ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]). See [[Agentic Search]].
- Parsed output splits into a content field the agent reads as needed and metadata such as bounding boxes for citations (20:36). He skipped document editing; Reducto will move toward document generation in coming months ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]).

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-20-08.jpg]]

### Six recommendations

Slide "Key Recommendations" (21:04) ([[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]):

1. Decompose the parsing problem: "Hybrid CV + VLM approaches outperform monolithic models. Specialization wins on the long tail"; the right tool per task reaches the Pareto frontier of accuracy, cost and latency.
2. Agentic verification catches what models miss: "Speculative decoding and agent-in-the-loop beat human review at scale — and beat unchecked output on reliability."
3. Format data for its consumer: retrieval, generation and editing each want different representations.
4. Classify and split before you parse: routing and scoping "give the LLM a focused problem and unlock stage-level evaluation."
5. Evaluate every pipeline stage.
6. Agents need more than retrieval: "File-based architectures and bidirectional pipelines — read and write — are what separates a demo from a production agent."

![[raw/assets/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte/00-21-04.jpg]]

## Entities

- [[Reducto]]: the speaker's company; parse, split, extract and edit APIs, agentic OCR, Deep Extract harness, a CLI for agents.
- Adit Abraham: co-founder and CEO of Reducto (no page; one talk).
- [[Fable]]: Anthropic's frontier model at about 30% on GDP.pdf.
- [[LlamaIndex]]: not named in the talk; its ParseBench chart places Reducto (agentic) below LlamaParse ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- [[Cursor]]: its fast-apply edits are the analogy for agentic OCR.
- Passing mentions: Surge AI (data lab behind GDP.pdf), micro1 (LongExtractionBench), Harvey, Rogo, Mercor, Scale, Vanta (customers on the slide), Gemini, GPT-5.5, Opus 4.8, DeepSeek V4 Pro (judge), Kimi K2.6, Claude Code, Google Drive, Box, SoftBank.

## Concepts

- [[Document Parsing]], [[Retrieval Engineering]] (hub), [[Retrieval-Augmented Generation]], [[Agentic Search]], [[Chunking]], [[Structured Outputs]], [[Agent Benchmarks]], [[Evaluation Engineering]], [[Generator-Evaluator Loop]], [[Harness Engineering]], [[Human-in-the-Loop]], [[Speculative Decoding]], [[Context Rot]].

## Notable Quotes

- "When agents are making multiple decisions that compound ... the risk of bad inputs becomes really, really pervasive in your pipeline." (04:06)
- "Models that are really intelligent will start actually correcting things not faithfully to what was in the document." (09:30)
- "Embedding models really struggle to correlate that natural language human prompt with this messy blob of HTML tags and numbers." (12:26)
- "Even perfect parsing with a horrible retrieval pipeline is not going to help if you're not passing the right context." (19:26)

## Transcript Corrections

- 00:18 "De" → "Adit" (video title, speaker metadata)
- 00:18, 00:49, 01:46, 22:02 "Redducto", "Reduct", "reductto.ai" → "Reducto" (slides, title)
- 00:52 "the Harveys, the Lores, the Rogos" → Harvey, "Lores" [?], Rogo (customer slide shows Harvey, Rogo, Mercor, Scale, Vanta; "Lores" matches none)
- 02:31 "BLMs" → "VLMs" (slide "Traditional computer vision vs. VLMs")
- 03:10 "cloud code" → "Claude Code" (VOCABULARY.md)
- 05:28 "Serge" → "Surge" (Surge AI; blog text on the 13:40 frame, "exactly as Surge did")
- 05:28, 13:15 "GDP PDF", "GDF GDP PDF" → "GDP.pdf" (Inference: caption partly visible under the 13:32 chart; the exact spelling is not readable)
- 08:30 "subund million parameter models" → "sub-100-million-parameter models" (Inference: context)
- 09:30 "cursor" → "Cursor" (context)
- 10:29 "CD plus VLM parse" → "CV + VLM parse" (slide)
- 11:02 "LMS" → "LLMs" (context, slide)
- 13:40 "anthropic or openi", "opus" → "Anthropic or OpenAI", "Opus 4.8" (slide)
- 17:50 "micro one" → "micro1" (browser tab "LongExtractionBench | micro1")
- 17:50 "CBP form" kept as heard [?]
- 21:04 "perimeter frontier" → "Pareto frontier" (VOCABULARY.md, context)

## Open Questions

- Which forms are meant by "CBP form" [?] with "tens of thousands of fields"? Possibly a US Customs and Border Protection form; unconfirmed.
- Who are "the Lores" [?] among the named AI-native customers?
- Rank 1 on Reducto's GDP.pdf chart is outside the frame; the blog post would settle it. All GDP.pdf reruns are Reducto's, graded by one judge model on 100 documents.
- Benchmark rankings conflict across vendors: on [[LlamaIndex]]'s ParseBench, Reducto (agentic) scores about 73% against LlamaParse agentic about 85% ([[2026-09-23 Building the Document Context Layer for AI Agents]]); Reducto's talk shows no ParseBench result and measures downstream answer accuracy on GDP.pdf instead. Neither vendor's benchmark has an independent run in the wiki.
- Parse-first versus page images: Reducto sends the parse together with the original PDF to the model (both arms keep the PDF), so its gain is from added structure, not from replacing the image; [[Mixedbread]] argues for searching pages multimodally instead of OCR text ([[2026-09-16 Design Agents as Knowledge Agents]]). See [[Document Parsing#Open Questions]].
- The file-system architecture slide drops chunk, embed and retrieve, while the same talk recommends a prose rendering of tables for embedding retrieval; when each applies is not stated. See [[Chunking#Open Questions]].
- LongExtractionBench numbers (micro1) were not shown; the precision-recall split is the speaker's summary.
