---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-09-22.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-12-42.jpg]]", "[[raw/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami]]", "[[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-10-38.jpg]]"]
related: ["[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Multi-Agent Systems]]", "[[Agent Benchmarks]]", "[[Document Parsing]]", "[[Hornet]]", "[[LlamaIndex]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]", "[[Token Efficiency]]", "[[Metadata Filtering]]"]
supersedes: []
superseded_by: []
tags: [retrieval, company, search-engine, multimodal]
aliases: [Mixedbread AI, mixedbread.com, Mixedbread Search, Mixedbread Searcher Agent]
---

Mixedbread (mixedbread.com) is a retrieval company ("where we do retrieval"). Benjamin Clavié, MTS at Mixedbread, presented its multimodal search tool and a searcher-agent layer at the AI Engineer World's Fair 2026 as evidence that knowledge agents need better tools and better organization than coding agents ([[2026-09-16 Design Agents as Knowledge Agents]]).

## Details

- **Mixedbread Search**: a semantic search tool that is "fully multimodal": it reads PDFs with vision, tables included, instead of relying on OCR text ([[2026-09-16 Design Agents as Knowledge Agents]]).
- **Mixedbread Searcher Agent**: the main agent breaks a question into aspects and writes queries; searcher agents run them over the corpus and each returns a short memo, from which the main agent answers, modeled on partners and paralegals in a law firm ([[2026-09-16 Design Agents as Knowledge Agents]]). See [[Multi-Agent Systems]].
- Vendor-reported numbers (World's Fair 2026) ([[2026-09-16 Design Agents as Knowledge Agents]]):
  - BrowseComp-Plus, GPT-5, 100 random queries, average of 3 runs (the speaker's own run): Mixedbread Search 89.8% with 10.2 searches on average; lexical BM25 plus Mixedbread Search 90.2% with 8.6; tuned (Pyserini) BM25 73.2% with 13.4; Qwen3-Embed-8B 72.0% with 19.7.
  - MadQA (PDF enterprise QA, from the official leaderboard): Gemini 3.5 Flash with the Searcher Agent 93.4, with the Search Tool 88.9; Gemini 3 Pro + BM25 and a human + BM25 both 82.2; a human with oracle documents 99.4.

![[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-12-42.jpg]]
- **Wholembed** (AI Engineer New York, October 2026): CEO Aamir Shakir presents Mixedbread's own late-interaction embedding models (several contextualized embeddings per document and per query) over page images; on its chart of average nDCG@10, wholembed v3 scores 70.8 and the pre-release Wholembed V4 83.7, against Cohere Embed 5 Pro 73.3, Qwen3-Embedding-8B 67.8 and BM25 46.6 (vendor-reported, benchmark set not named) ([[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]).
- Product claims (same talk): own models and own database, no OCR or ingestion pipeline in the index path, every page indexed "as it looks", one search tool for the agent, bounding boxes for citation, and a trained agentic-search mode for complex queries said to match frontier systems at 40x lower cost and latency (vendor claim); SOC 2, ISO 27001, bring-your-own-bucket, zero data retention ([[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]).
- Customer result (vendor-reported, unpublished case study): a hedge fund's 55-question agent benchmark went from 36% to 98% answer accuracy when only the search backend was swapped; table and chart questions 29% → 100% in the top five, against 58% when Mixedbread searched the customer's own parsed markdown; 3x fewer LLM tokens ([[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]).

![[raw/assets/retrieval/ai-engineer/2026-11-03-better-search-took-this-ai-agent-from-36-to-98-accuracy-aami/00-10-38.jpg]]

## Relationships

- Takes the semantic and multimodal side of the line's BM25-vs-embeddings debate in [[Retrieval Engineering]], against [[Hornet]]'s "BM25 + grep is all you need", while agreeing with Hornet that untuned BM25 baselines mislead ([[2026-09-16 Design Agents as Knowledge Agents]]; [[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]). See [[Hybrid Search]].
- Searches PDF pages multimodally, where [[LlamaIndex]] parses documents into markdown first ([[2026-09-16 Design Agents as Knowledge Agents]]; [[2026-09-23 Building the Document Context Layer for AI Agents]]). See [[Document Parsing]].

## Open Questions

- All numbers above put Mixedbread on top and come from the vendor's talk; the BrowseComp-Plus run is its own, and no independent replication is in the wiki.
- The 36% → 98% customer result is one unpublished, vendor-run study on 55 questions; the 40x searcher claim has no benchmark shown ([[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]).
