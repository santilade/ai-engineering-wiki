---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]"]
related: ["[[Retrieval Engineering]]", "[[Chunking]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Document Parsing]]", "[[Metadata Filtering]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Structured Outputs]]", "[[Google ADK]]", "[[Retrieval-Augmented Generation]]", "[[Vector Databases]]"]
supersedes: []
superseded_by: []
tags: [retrieval, rag, chunking, hybrid-search, agentic-search, evals]
aliases: [Your Fridge Is a Valid Payment Device, Unremarkable RAG in Production]
---

A 25-minute AI Engineer talk (AI Engineer NYC 2026 on the title slide; posted 14 October 2026) by Nina Žižakić (AI engineer) and Eleonora Drykina (product engineer) of In The Pocket, a Belgian digital product studio, on a RAG assistant over the payment rulebooks of an anonymous Belgian fintech that runs the country's largest payment system. It is "unremarkable RAG in production": section-aware chunks with no overlap so sections can be rebuilt, tables converted to CSV, dense plus BM25 with RRF in Qdrant (hit rate 92% → 97% on 63 questions), a Google ADK agent with four retrieval tools from narrow to wide plus guardrails, streamed markdown with the source card added after, and Promptfoo evals that taught them LLM-judge noise. Video: https://www.youtube.com/watch?v=gonAewBZxfU

## Key Points

### The problem

- The corpus: about 270 PDF rulebooks, about 6,000 pages and about 3,000 tables; much of the key knowledge sits in tables, and rulebooks refer to each other constantly (02:25–03:16) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).
- Two requirements for a financial institution (slide 03:16): citations (every answer cites the exact rulebook, section and page) and grounding (the facts come from the rulebooks, not the LLM: knowing what a bank is is fine, but how other payment systems work or what they charge must not appear unless a rulebook says it) (03:16–04:34) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).
- The product answers in chat, renders a table when the answer is in one, and lists sources by rulebook, section and page; the title comes from a device-type table that lists refrigerators and washing machines as personalizable payment devices (code 3331, "Domestic Appliance") (00:10–05:16) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-05-16.jpg]]

- Architecture (slide 05:16): indexing runs offline once per corpus release (PDFs → text and tables with tables kept intact → section-aware chunks with metadata and an LLM rulebook summary → one dense and one BM25 embedding per chunk → Qdrant); serving runs per question (member portal → FastAPI as the HTTP and SSE layer → a [[Google ADK]] agent with four retrieval tools; reads use hybrid search with RRF fusion) (05:16–06:28) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).

### Indexing

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-06-38.jpg]]

- Split (slide 06:38): text per page, split into paragraphs, paragraphs packed into a chunk until it reaches about 2,000 characters; overlap none; tables never split. Section titles ("Chapter 3", "4.2.1") are found with regular expressions, so each chunk gets a section path. Because chunks do not overlap, a section is just its chunks in order and can be rebuilt exactly (06:39–07:56) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[Chunking]].

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-07-56.jpg]]

- Metadata per chunk (slide 07:56), each with its use: `document_name` (source card and PDF link), `page_numbers` (page on the card), `section_hierarchy` (citations and fetching a whole section), `chunk_index / total_chunks` (rebuilding a section in order), `rulebook_id` (rulebook list for the agent), `document_summary` (an LLM-written summary of the rulebook attached to each chunk, so the agent knows where it comes from) and business-logic fields (rulebook type, roles, whether it holds a table) returned with search results as agent hints (07:56–09:52) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[Metadata Filtering]].
- Tables: the first version pulled plain text from the PDF, which scrambled tables where a field spans several rows; for fees, the right row and column matter. Converting tables to CSV and duplicating merged cells into every row they cover lets the agent fetch the right row; this "made a real big difference in the accuracy of the answers" (no number). The index holds about 4,000 chunks (09:52–11:21) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[Document Parsing]].

### Retrieval

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-11-42.jpg]]

- Dense embeddings are good for meaning, but rulebook codes, message names and field identifiers look like noise to an embedding and are often exactly what the member asks about; BM25 is the mirror image (exact tokens yes, paraphrases no). Both run in one Qdrant query fused by reciprocal rank fusion: dense top 50 and BM25 top 50 → top 30 → reordered for section coherence → top 10 to the agent. RRF needs no score calibration between the two. On a retrieval-only eval of 63 questions, hit rate went from 92% (dense) to 97% (hybrid), with 0 questions lost that dense already found (slide 11:42) (11:42–13:11) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[Hybrid Search]].

### Agentic retrieval

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-14-22.jpg]]

- "No fixed retrieve-then-generate pipeline" (slide 14:22): rulebooks chain to each other and some questions need a lot of context (the fees for a transaction type never fit a top-10). Four tools from narrow to wide: `search_rulebooks` (10 chunks, always called first), `retrieve_rulebook_sections` (whole sections in order, by section path), `retrieve_full_rulebook` (only for small rulebooks), `list_available_rulebooks` (what exists) (13:11–14:22) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-15-56.jpg]]

- Guardrails that made it work (slide 15:56): a rulebook over about 100k tokens makes the full-rulebook tool refuse and return the section list with a warning; a section name that does not match returns the available sections so the agent retries instead of giving up or inventing a name; "tool call discipline" in the prompt: most questions need 2–4 calls, and before a sixth the agent must ask "am I fetching something new, or rephrasing a search that already failed?", added after traces showed the agent repeating one search hoping for a different result (14:22–15:32) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).
- The cost is latency: median answer time 38 seconds, "a small research task, not a chat reply" (slide 15:56) (15:32–15:56) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).

### Streaming and UI

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-16-50.jpg]]

- The first version was a generated UI: UI components (source card, timeline, collapsible checklist) described to the agent as Pydantic models to use in its answer. But a partial Pydantic object cannot be streamed, since the JSON is valid only at the last token, so users saw 38 seconds of blank screen and then everything at once. The fix (slide 16:50): stream markdown token by token, styled live on the client, and attach the source card once retrieval is done, separate from the streamed text; a ready-made component is fine as long as it holds nothing the user needs before the answer has loaded (15:56–17:38) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[Structured Outputs]].
- Logging is Azure Table Storage: every question, tool call, answer and thumbs feedback, plus events such as source clicks and copied answers; conversation memory is deliberately the last 20 messages (17:38–18:29) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).

### Evaluation

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-18-28.jpg]]

- Questions come from two rounds of user testing with members, plus behavioural guidelines (no advice, stay neutral toward competitors, say when something is not in the rulebooks). About 86 end-to-end tests run in Promptfoo with the full agent, an LLM judge on a rubric plus a source-document match, alongside the retrieval-only eval (18:29–19:14) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[Eval Datasets]].

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-19-56.jpg]]

- "When to trust an eval result" (slide 19:56): find your noise floor, since LLM judges give slightly different scores each run, so rerun before trusting a change; 5 of their 12 "flips" did not reproduce on a second run. And sometimes the rubric is the bug: a "hallucinated" date the judge kept punishing turned out to be real text in the rulebook (19:14–19:58) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]). See [[LLM-as-Judge]].

### Usage

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-22-54.jpg]]

- Launched in June 2026 for the client's internal users, external members planned by year end. June to September (slide 22:54): 896 questions, 114 conversations, 34 people, 24 thumbs up and 9 down (32 of the 33 ratings in the first month), 91 source clicks, 18 answers copied (19:58–21:05) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).
- An LLM read the logs: in the first month 1 in 3 messages tried to break it or were off-topic, by the third month 93% were real questions; people pasted customer emails, raw protocol messages and tables to draft replies (long pasted messages went from 8 in three months to 21 in September); with thumbs gone quiet, follow-ups became the feedback signal (thanks or a new topic = positive, asking the same again = negative): 49 conversations went well, 6 did not (21:05–22:46) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).

### Lessons

- Keep document structure (sections for retrieval and a whole view), treat tables separately, give the agent several zoom levels and bound how much context it pulls; moving from a single LLM call to agentic retrieval raised the ratings "significantly" (no number); streaming made it usable, and structured components are added only where the UX needs them; test with real users early and turn those sessions into eval cases that decide whether a change is really an improvement (22:56–24:56) ([[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]).

## Entities

- In The Pocket, Nina Žižakić and Eleonora Drykina have no pages (single talk). [[Google ADK]] (agent) is linked; Qdrant, FastAPI, Pydantic, Promptfoo and Azure Table Storage are plain mentions.

## Concepts

- [[Retrieval Engineering]], [[Retrieval-Augmented Generation]], [[Chunking]], [[Metadata Filtering]], [[Document Parsing]], [[Hybrid Search]], [[Vector Databases]], [[Agentic Search]], [[Structured Outputs]], [[LLM-as-Judge]], [[Eval Datasets]].

## Notable Quotes

- "Am I fetching something new, or rephrasing a search that already failed?" (slide 15:56)
- "A small research task, not a chat reply." (slide 15:56, on the 38-second median)
- "Sometimes the rubric is the bug." (slide 19:56)

## Transcript Corrections

The auto-captions read like a machine translation of the talk (for example "grammar books" and "booklets" for rulebooks), so the page paraphrases and quotes only slides.

- 03:11 onward "grammar books", "booklet", "brochure" → rulebooks (slides, description)
- 06:02 "create the embeds" → embeddings (slide)
- 08:25 "partition paths", "parts index" → section paths, `chunk_index` (slide 07:56)
- 11:42 "dense implications" → dense embeddings (slide)
- 12:20 "(Quadrant)" → Qdrant (slide 05:16)
- 12:20 "cross-rank merging" → reciprocal rank fusion (RRF) (description, chapter title)
- 12:20 "feed into the dealer" → feed into the agent (Inference: context)
- 14:22 "more than 100,000 symbols" → about 100k tokens (slide)
- 14:47 "a tool called Discipline Instructions in the claim" → "tool call discipline" in the prompt (slide)
- 15:56 "Pydantic samples" → Pydantic models (context)
- 17:38 "registration" → logging (slide section "04 Logging")
- 19:14 "restart" → rerun (slide); "the standard template itself" → the rubric (slide)
- 19:43 "a fictitious history for which the resident was punished" → a "hallucinated" date the judge kept punishing (slide)

## Open Questions

- The 92% → 97% hit rate covers retrieval only (63 questions); no answer-correctness figure is given, and the CSV-table and agentic-retrieval gains are stated without numbers.
- Could a reranker replace the "reordered for section coherence" step, and how is that step done? Not explained.
