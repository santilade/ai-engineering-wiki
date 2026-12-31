---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: low
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]", "[[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-02-38.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-04-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-07-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-10-38.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-14-46.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-15-28.jpg]]"]
related: ["[[Mixedbread]]", "[[Retrieval Engineering]]", "[[Agentic Search]]", "[[Hybrid Search]]", "[[Vector Databases]]", "[[Document Parsing]]", "[[Retrieval-Augmented Generation]]", "[[Metadata Filtering]]", "[[Token Efficiency]]", "[[Claude Code]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]"]
supersedes: []
superseded_by: []
tags: [retrieval, multimodal, search-engine, vendor-talk]
aliases: [Better Search Took This AI Agent From 36% to 98% Accuracy, Mixedbread 36 to 98]
---

A 16-minute Expo Session talk by Aamir Shakir, CEO of [[Mixedbread]], at AI Engineer New York (14 October 2026; posted 3 November 2026). His claim: agents are smart enough and the bottleneck is access to the data; grep cannot read PDFs, and the usual parse, OCR, chunk, embed, vector database and rerank pipeline loses information at every step, so agents over-query. Mixedbread's answer is multimodal, late-interaction retrieval over page images, with a hedge-fund customer moving from 36% to 98% answer accuracy after swapping only the search backend. Vendor talk; every number is vendor-reported and the customer study was unpublished at the time. Demo frames showing the speaker's account and workspace URL were dropped. Video: https://www.youtube.com/watch?v=3Ad73Onx3Aw

## Key Points

### Two default options and why they fail

![[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-02-38.jpg]]

- The running example: an equity analyst asks "Why does the new Intel D270 use LPDDR5 memory?" over a firm's private data (broker research, interviews, podcasts). Option 1, what [[Claude Code]] or Claude Cowork does with local files: grep. Terms like LPDDR5 give many hits with no relevance, so the model reads every document; Shakir puts the cost at $10–20 per basic query as documents grow, and "most PDFs sadly are not really greppable" (binary, scans, images): the slide's `grep -ri "LPDDR5" ./filings` returns nothing (01:30–03:30) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-04-08.jpg]]

- Option 2, the "Frankenstein stack": parse → OCR → chunk → embed → vector DB → rerank. "Every step loses information or adds a vendor" and "every update means running all of it again" (slide): tables and diagrams parsed badly lose information, chunk boundaries across figures and tables add noise, and a single embedding compresses rich content into one point. Teams spend 6–8 months evaluating vendors and four or five people to build it (03:48–05:35) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]). See [[Retrieval-Augmented Generation]], [[Document Parsing]].
- Single-vector embeddings cannot separate near-identical documents: Nvidia's earnings reports from 1996 and 2026 land at nearly the same point, so quality is good for tens or hundreds of documents and "will just degrade significantly" at production scale. The agent compensates by querying aggressively and spinning up tens of sub-agents, filling the context and multiplying cost as agent traffic grows (06:02–08:26) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]).

![[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-07-18.jpg]]

- "More data, more noise" (slide): old versions and duplicates crowd out the right page, parsing errors repeat across millions of pages, and the agent searches more and fills its context with noise. "Same model. More data. Worse answers. The bottleneck is access to knowledge." He expects "an unbundling of intelligence and data": swap models, keep access to your data (07:18–08:57) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]).

### Retrieval quality since BM25

![[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-10-38.jpg]]

- Mixedbread's chart "Retrieval quality across domains, 1994 to today" (average nDCG@10): BM25 46.6 (1994); Contriever 50.4 and GTR-XL 50.9 (2022, "+10.1, the first strong neural models", after 27 years); E5-large 56.7, E5-Mistral-7B 63.2, Linq-Embed-Mistral 67.0, Qwen3-Embedding-8B 67.8, Mixedbread's wholembed v3 70.8, Cohere Embed 5 Pro 73.3 ("+16.6, nearly four years of gains"); Mixedbread's Wholembed V4 (pre-release) 83.7, "+10.5, 13 days later". The benchmark set is not named on the slide (09:04–10:38) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]). See [[Hybrid Search#Vector search]].
- The step change, per Shakir, is a late-interaction model: several embeddings per document and per query, made in one pass so each is contextualized (an embedding for net income that also knows it is about Nvidia), which lets fine-grained facts on a page be told apart (09:42–10:38) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]). Inference: this is the ColBERT-style multi-vector approach, with page images as input.

### Product and demo

- "How Mixedbread works" (slide 10:48): upload your data; Mixedbread indexes every page "as it looks" (multimodal embedding of the page screenshot, no OCR in the index path); your agent gets one search tool. Layout and OCR output are still returned for models that are not multimodal, and results carry bounding boxes so an analyst or agent can cite where a figure came from (10:38–13:18) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]).
- Demo over Intel earnings decks: "What was Intel Foundry's segment operating margin in Q2 2025?" retrieves the chart page, which OCR would have lost; normally "sub-20 milliseconds" (as stated) (11:40–13:08) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]).
- For "Is Intel Foundry's profitability improving, and what is driving it?" the system flags "This query looks complex" and runs agentic search: a trained searcher model making several `search_corpus` calls plus `grep` and `get_chunks` steps (10 spans in about 6 s on screen). Shakir says it is as good as two frontier systems ("Astra and Fable" [?]) while 40 times faster and cheaper (vendor claim, no benchmark shown). It is exposed as a primitive, so the agent can choose grep, normal search or agentic search by complexity (13:18–14:20) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]). See [[Agentic Search]].

### Customer result

![[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-14-46.jpg]]

- A large hedge fund with over a billion documents, onboarded in about a week and a half: on its own agent benchmark of 55 questions with expert-known answers, answer accuracy went from 36% (in-house OCR, chunking, embedding model, vector database) to 98% "with Mixedbread"; "they only swapped the search backend" (slide). Case study to be published later; vendor-reported (14:20–15:26) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]).

![[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-15-28.jpg]]

- "Tables and charts were the gap" (slide, answer in the top five): text questions 79% → 100%, table and chart questions 29% → 100%; "on their parsed markdown, Mixedbread reached only 58% on tables and charts. The parser was the ceiling." LLM spend fell 3x ("3x fewer tokens ... the agent needs fewer tool calls to find the evidence"), because most tokens go to finding, parsing and reading (15:26–15:56) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]). See [[Token Efficiency]].
- Company claims (slide 00:38): PDFs, spreadsheets, slides, images, video and audio in over 100 languages; own models and own database; no ingestion pipeline, no OCR; SOC 2, ISO 27001, bring-your-own-bucket, zero data retention; in production at banks and hedge funds with billions of documents (00:01–01:30) ([[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]).

## Entities

- [[Mixedbread]] (speaker's company). [[Claude Code]] (grep example). Aamir Shakir has no page. Intel, Nvidia, Pinecone, Elasticsearch, Cohere and the embedding models on the chart are plain mentions; Arize is the session's presenting sponsor.

## Concepts

- [[Retrieval Engineering]], [[Agentic Search]], [[Hybrid Search]], [[Vector Databases]], [[Document Parsing]], [[Retrieval-Augmented Generation]], [[Metadata Filtering]], [[Token Efficiency]].

## Notable Quotes

- "Most PDFs sadly are not really greppable." (03:14)
- "Same model. More data. Worse answers. The bottleneck is access to knowledge." (slide, 08:32)
- "The parser was the ceiling." (slide, 15:28)

## Transcript Corrections

- 00:01 "Mix bread", "Mixbread", "Mix Bread" → "Mixedbread" (slides)
- 01:08 "spring your own bucket", 15:56 "bring on bucket" → "bring your own bucket" (slide 00:38)
- 01:52 "D 2070", "D270" → "D270" (slide 01:52)
- 02:23 "Cloud Code or Cloud Coolwork" → "Claude Code or Claude Cowork" (VOCABULARY.md)
- 03:14 "grappable" → "greppable" (context)
- 03:38 "rag, which we will augment the generation" → "RAG, retrieval-augmented generation" (context); 05:35 "Rec" → "RAG"
- 09:42 "latent action model" → "late-interaction model" (description)
- 13:45 "genetic search" → "agentic search" (screen: "Running agentic search")
- 13:45 "Toast 1" kept as heard [?]: the name of Mixedbread's trained searcher model is unclear
- 13:52 "Astra and Fable" kept as heard [?]: the two systems compared against are unclear
- 10:38 chart model name "Wholembed" taken from the slide

## Open Questions

- All numbers are vendor-reported: the 36% → 98% study (55 questions, one customer, unpublished), the chart (benchmark set not named, Wholembed V4 pre-release) and the 40x and 3x claims. No independent replication is in the wiki.
- Grep for documents: Shakir says grep cannot read PDFs and drives $10–20 queries; George He ([[LlamaIndex]]) keeps grep plus read for tens to hundreds of parsed files ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]). Inference: they agree once PDFs are parsed to text; Shakir's case is raw binaries.
- Scale degradation of single-vector search (1996 vs 2026 reports) is the problem [[Bridgewater]] answers with a time-period metadata tag and filtering ([[Metadata Filtering]]); Shakir answers with multi-vector embeddings. Not compared.
- The model names "Toast 1" (searcher) and the comparison systems "Astra and Fable" (13:45) [?].
