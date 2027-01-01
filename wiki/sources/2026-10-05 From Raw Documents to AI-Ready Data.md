---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: low
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]"]
related: ["[[Retrieval Engineering]]", "[[Metadata Filtering]]", "[[Document Parsing]]", "[[Context Failure Modes]]", "[[Progressive Disclosure]]", "[[Human-in-the-Loop]]", "[[Retrieval-Augmented Generation]]", "[[Claude Code]]", "[[Codex]]"]
supersedes: []
superseded_by: []
tags: [retrieval, data-quality, metadata, document-parsing, vendor]
aliases: [From Raw Documents to AI-Ready Data, Deasy Labs Data Curation Talk]
---

A 21-minute Expo Stage vendor talk at AI Engineer World's Fair 2026 (30 June 2026; posted 5 October 2026) by Jeff Koss (staff customer engineer) and Leo Platzer (co-founder and former CTO) of Deasy Labs, acquired by Collibra in 2025. A demo of curating unstructured documents before RAG, on a hypothetical manufacturer's legal-ops chatbot over 80,000 SharePoint files: LLM tagging against a taxonomy with evidence and confidence, sensitive-data scans, duplicate, conflict and freshness checks, scheduled "data slices", and a generated folder-level context file for coding agents. Platzer's argument: duplicates and stale versions crowd the top-k, and deduplicating a 1,205-document corpus roughly doubled Recall@1 in their multi-hop RAG eval. All numbers are vendor-reported. Video: https://www.youtube.com/watch?v=wzWNYDY7toc

## Key Points

### Forty files work, 80,000 do not

- A pilot on about 40 hand-picked files (parse, chunk, OCR, embed, vector database and knowledge graph) gave good answers; at 80,000+ SharePoint files the team could not find the relevant files, did not know where sensitive data sat, and could not trust data quality. Another customer had six or seven SMEs curating 20,000 HTML files by hand and could not keep up (03:25–05:38) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).
- For documents, data quality means duplicate information, conflicting information and freshness (an expired contract version must not answer), plus context: tagged metadata that the chatbot and vector database use for relevance (04:25–05:04) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).

![[raw/assets/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss/00-05-02.jpg]]

- The problem slide (05:02) frames four gaps with unsourced industry figures: discovery (30–50% of time spent searching, under 20% of enterprise data ever used), sensitivity (50% of data avoided for compliance fear), quality (10% of queries pull from incorrect files, 40% of engineering time fixing data issues) and context (20–40% drop in AI accuracy at scale, months of SME time to build taxonomies) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).

### The curation demo

- Taxonomy as a tagging tree: tags are user-defined, reused from a library, suggested by AI, or uploaded as CSV valid values; each tag is a prompt sent to an LLM with optional classification values. Tags can be conditional: only files tagged legal-and-contracts get a contract-type sub-tag (supplier, NDA, time and materials) (06:35–09:04) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]). See [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss/00-09-42.jpg]]

- Each generated tag shows its evidence (where in the document the model found it) and a confidence score, at file and chunk level; thumbs up or down feed few-shot examples. Two filters cut 339 ingested files to 20 (09:04–10:04, 12:52–13:17) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).
- Sensitive-data scans combine AI-based and pattern-with-context detection (PII, PHI); asked for Finnish national IDs, it wrote the regex and added nearby Finnish keywords to cut false positives (10:04–10:43) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).
- Quality dashboard: duplicate and conflict groups with an AI-suggested file to keep, a freshness window (only files within N days or a date range), and required metadata fields; the result is a "data slice" (for example 339 files down to about 200, or 14 legal files). From a slice plus a pasted use-case description the tool suggests a flat or multi-level taxonomy with classification values, and a human picks which tags to keep (10:54–13:17) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]). See [[Human-in-the-Loop]].
- Slices refresh on a schedule, picking up added or deleted SharePoint files, and an SDK loads the metadata into the chatbot's vector database. Claimed outcome for the scenario: four months of data prep down to days (13:33–14:52) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).

### Why duplicates and stale data poison retrieval

![[raw/assets/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss/00-14-52.jpg]]

- "Your search space is fragile" (slide 14:52): five near-identical copies collapse into one dense knot around the query and fill every top-k slot, so the distant but relevant chunks (shipping, warranty) never get retrieved. Conflicting versions are worse: "the truth changes over time", and an old version left in the index keeps competing. A duplicate is either new context (the fact changed, keep it) or redundant (remove it) (15:00–16:30) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]). See [[Context Failure Modes]].
- Platzer's claim: if 30% of a corpus is stale or duplicated, up to 80% of the context an agent uses to answer can be stale (16:54–17:23) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).

![[raw/assets/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss/00-16-30.jpg]]

- "Context pollution is real" (slide 16:30), a multi-hop RAG eval of 319 questions on a raw corpus of 1,205 documents vs a deduplicated corpus of 905 (vendor-run): Recall@1 22.9% → 48.9%, Recall@3 56.7% → 72.7%, Recall@10 82.8% → 87.5%, Recall@20 85.9% → 92.2%, NDCG@10 0.533 → 0.683, MRR 0.441 → 0.625, gold document missed 14.1% → 7.8%; in the raw corpus a stale twin was retrieved at rank 1 for 25.7% of questions and outranked the gold document 45.5% of the time. Spoken: recall "pretty much" doubled and task completion rose 10–15% (17:23–18:08) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).
- Why it generalizes, in his view: relevance depends on the use case, but "duplication and freshness is true no matter what" (17:51–18:20) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]).

### A context file for coding agents

![[raw/assets/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss/00-19-24.jpg]]

- Live SDK demo: fetch the metadata for a SharePoint site, write a context summary per folder and a folder index, so [[Claude Code]] or [[Codex]] reads one context markdown file instead of opening the files; each folder entry states document types, what it is about, key topics, when to use the folder and example questions. Pitched as fewer tokens and better agent performance (no numbers) (18:29–19:48) ([[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]). See [[Progressive Disclosure]].

## Entities

- Deasy Labs, Collibra, Jeff Koss and Leo Platzer have no pages (single vendor talk). [[Claude Code]] and [[Codex]] are linked. SharePoint, Informatica, Databricks and Gartner are plain mentions; "North River Manufacturing" and its team are a hypothetical demo customer.

## Concepts

- [[Retrieval Engineering]], [[Retrieval-Augmented Generation]], [[Metadata Filtering]], [[Document Parsing]], [[Context Failure Modes]], [[Progressive Disclosure]], [[Human-in-the-Loop]].

## Notable Quotes

- "The duplicates collapse into one dense knot hugging the query. They fill every top-k slot." (slide 14:52)
- "Duplication and freshness is true no matter what." (Platzer, 18:08)

## Transcript Corrections

- 00:18 "Jeff CS" → Jeff Koss (title, slide)
- 00:18 "DZ Labs", "DZ", "DZY", "the easy" → Deasy Labs, Deasy (title, slide)
- 00:24 "Calibbra" → Collibra (description, slide)
- 01:01 "PC", "PC's" → POC, POCs (slide "From stalled POC")
- 04:25 "data bricks" → Databricks (context)
- 07:18 "texonomy", "tonomy" → taxonomy (context)
- 09:42 "fshot learning" → few-shot learning (context)
- 10:04 "reax" → regex (context)
- 13:34 "Victor database" → vector database (context)
- 15:00 "dduplicate" → deduplicate (context)
- 17:23 "rack chatbot", "multihop rag" → RAG chatbot, multi-hop RAG (VOCABULARY.md)
- 18:52 "claw code", "codeex" → Claude Code, Codex (VOCABULARY.md)
- 18:20 "a lot of context flags" [?] (unclear; left out)

## Open Questions

- The recall table compares a raw and a deduplicated corpus built by the vendor; the corpus, questions and embedding model are not described, so how much of the gain carries to real corpora is unknown.
- The 30% stale → 80% of context claim is stated without the setup behind it.
