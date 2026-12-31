---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]", "[[raw/assets/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai/00-00-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai/00-10-50.jpg]]"]
related: ["[[Reducto]]", "[[Document Parsing]]", "[[Retrieval Engineering]]", "[[Structured Outputs]]", "[[Eval Datasets]]", "[[Retrieval-Augmented Generation]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing]
aliases: [Parsing the Epstein Files for JMail, JMail Parsing Workshop]
---

A 29-minute World's Fair 2026 workshop (recorded late June 2026, posted 11 October 2026) by Palak Agarwal (developer relations lead) and Omar Alhait (founding engineer) of [[Reducto]] on how Reducto parsed the publicly released Epstein files, over three million pages of scanned, redacted and handwritten government documents, so that the JMail family of search apps could be built on top. This page compiles only the engineering: parse first, then schema-driven extraction per document family, inspect in the studio, deploy as an API, and handle broken redactions. Vendor talk; volumes and accuracy are self-reported, and the talk gives no accuracy numbers. Frames showing document contents, extracted records or sample résumés with personal data were dropped; only the company slide and the schema builder are kept. Video: https://www.youtube.com/watch?v=HGfsfKaVuGY

## Key Points

### The parsing problem

![[raw/assets/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai/00-00-52.jpg]]

- Reducto positions itself as the layer before the model: clean PDFs are easy for frontier models, but most enterprise documents are scanned, rotated or full of charts. It parses by rasterization ("look at your document like a human would") with an agentic OCR loop in which the model flags what it is unsure of and corrects it before moving on; five capabilities: parse, split, extract, edit, classify. Company slide (vendor-reported): $108M raised, 2B+ documents processed (00:16–02:02) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]). See [[Document Parsing#Agentic OCR: verification and token-level correction]].
- The corpus: over three million pages of redacted PDFs, scans and "messy government files", from complex forms and tables to handwriting by many different people. JMail, a Gmail-style interface over the released emails built within hours of the November release, grew into a suite of apps (drive, flights, calendar, photos and more) that by February had over 450 million visits and 18 million users (as stated); Reducto parsed all the documents (02:02–03:10) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).
- Why it was hard: on a typical cover sheet layouts are hard to understand and "the reading order of this is also somewhat subjective"; Alhait suggests sending such a page to a general chatbot to see how inaccurate it is. Handwritten logs were harder still (04:23–05:52) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).

### One extraction config per document family

- Each downstream app got its own extraction config: for the flights app, all flight documentation went through a separate schema that had to cover many variants and redactions in one extraction schema (05:52–07:41) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]). See [[Structured Outputs]].
- Workflow: parse first; in the studio, drop in documents, tune settings and check results in real time ("my canvas") as a quick accuracy check before scaling to a million documents; then deploy the configured pipeline as a direct API call or a pipeline code snippet. Parsing the whole drop quickly put enough load on Reducto's own infrastructure that the on-call engineer asked him to slow down (06:35–09:32) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).
- Once the parsed corpus served as ground truth, many products spun off from it (08:06–08:54) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).

### Schemas

![[raw/assets/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai/00-10-50.jpg]]

- "Your extract schema is sort of like the paintbrush": the demo generates a résumé schema (a `contactInfo` object with nested name, email, phone, LinkedIn, GitHub and location; summary; an `experience` array), then uploads documents to judge whether the schema gives what you actually want (10:14–12:09) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).
- Quick schema generation is a single LLM call that writes a JSON schema for exactly what you asked; enhanced schema generation parses the documents first and tailors field descriptions to their content, recommended when nuance matters (12:38–13:48) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).
- Scale of schemas: a customer schema with 156 fields; nesting up to about four or five levels (15:34–16:30) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).

### Redactions and PDF metadata

- Reducto also parses PDF metadata, and "you can't just stick a box on a PDF and then expect it to actually be fully redacted": some files were redacted correctly, but in others the text under black boxes was still recoverable. That put the responsibility on the JMail team to re-redact whatever was intended to stay redacted; "our tool was working a little too well" (13:48–15:12) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]). See [[Document Parsing#Why it is hard]].
- Hybrid OCR: a configuration that decides per case whether to use strict OCR output or text from the PDF's own metadata layer; on screen the parse settings also offer an OCR system choice (standard multilingual or legacy), returning images per block type (figure, table, page) and embedding OCR metadata into the returned PDF (17:41–18:56) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).

### Post-processing, entities and citations

- Entity linking is done in post-processing after extraction, and a separate citation model determines where each extracted value came from in the document; Alhait points to an NVIDIA paper on fast citation lookup (name not given precisely) (16:30–17:25) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).
- Parse is the foundation: split works on parsed content (for example chapters of a textbook), then extraction runs per region; extraction is "not really needle in a haystack, it's all the needles in a haystack", and Reducto trains on document types where long-context recall is weak (19:23–21:19) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).
- Agentic enhancement (on screen at 26:44, frame not kept): VLM passes for figures (with an optional advanced chart agent at extra cost per page), tables (misaligned columns, merged cells), text (handwriting, faded scans, unusual fonts) and layout (multi-column, complex reading order), each with an optional custom prompt; "increases cost and latency" (26:12–27:50) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).

### Evaluating a parser

- Reducto promises public benchmarks, but "you typically have to make your own": customers run head-to-heads between document providers, often with a wrong config, so Reducto tunes trade-offs with them. Start with a small set and a vibe check in the studio, then scale to 100 or 1,000 documents and evaluate systematically (21:30–23:44) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]). See [[Document Parsing#Evaluating a document pipeline]], [[Eval Datasets]].
- New models rest on a data-labeling team sifting documents by hand, "a lot of hard menial annoying work" (25:05–26:12) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]).
- Product lesson: Alhait's first idea was a RAG chatbot over the emails, useful to a journalist; what drew the users was a familiar product on top of good extraction, "a one-two punch" (23:44–24:38) ([[raw/retrieval/ai-engineer/2026-10-11-parsing-the-epstein-files-for-jmail-palak-agarwal-omar-alhai]]). See [[Retrieval-Augmented Generation]].

## Entities

- [[Reducto]] (both speakers). Palak Agarwal and Omar Alhait have no pages. JMail and its builders, and NVIDIA (paper), are plain mentions.

## Concepts

- [[Document Parsing]], [[Retrieval Engineering]], [[Structured Outputs]], [[Eval Datasets]], [[Retrieval-Augmented Generation]].

## Notable Quotes

- "You can't just stick a box on a PDF and then expect it to actually be fully redacted." (14:12)
- "It's not really needle in a haystack. It's like all the needles in a haystack." (21:03)

## Transcript Corrections

- 00:12 "Ple" → Palak Agarwal (title, description)
- 00:16 "Reductto", "Redto", "Reduct" → "Reducto" (title, slide 00:52)
- 00:16 "ACCNC benchmark" → "a16z, Benchmark" (slide 00:52)
- 02:02 "Jmail", "Jail", "Gmail" (as the app) → "JMail" (title)
- 05:28 "JF flights", "Jlights" → "JFlights" (description)
- 15:34 "entity resolution" kept; 16:57 "find everything" → NVIDIA citation paper, exact title unclear [?]
- 23:18 "do your emails" → "do your evals" (context)

## Open Questions

- Documents processed: "2B+" on this talk's slide and in speech versus "4,000,000,000+" on the company slide in [[2026-09-23 From Ingestion to Agents Document Intelligence]], both shown in June 2026; one of the decks is older.
- No accuracy figures for the corpus (handwriting, redactions, reading order) are given; JMail's visit and user counts are as stated by the speakers.
- 16:57: the NVIDIA paper on citation lookup is named only as "find everything or something like that" [?].
- Ethics of redaction failures is outside the wiki's lines; noted only as a parsing hazard.
