---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-15-34.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]"]
related: ["[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Retrieval Engineering]]", "[[Agent Benchmarks]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Mixedbread]]", "[[LlamaIndex]]"]
supersedes: []
superseded_by: []
tags: [retrieval, company, search-engine, bm25]
aliases: [Hornet.dev, hornet.dev]
---

Hornet (hornet.dev) builds "retrieval infrastructure for agents", betting on BM25 as the core primitive for [[Agentic Search]]. Its CEO is Jo Kristian Bergum, who worked on search at FAST Search, Yahoo and Vespa before Hornet ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).

## Details

- Product: a BM25 retrieval engine meant to be "the best most efficient" way to run BM25, sold to companies building web search infrastructure for agents (billions of documents) ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).
- Performance claim (vendor-reported, World's Fair 2026): on 100M web documents on a single node, top-100, Hornet holds low latency past 2,000 QPS, while three anonymized engines saturate at roughly 250 to 650 QPS (read from the chart; latency units not shown) ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-15-34.jpg]]

- Research: Hornet analyzed GPT-5 search trajectories on BrowseComp-Plus and compared them with the AOL query log: the agent writes far longer queries with operators such as `site:` and quoted phrases, and rewrites them across dozens of searches; written up on hornet.dev ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).
- Position: tuned BM25 plus grep over a file-system workspace of retrieved candidates is "all you need" for agentic search; classical ranked-list IR evaluation (nDCG@10) gives way to task success, recall, calls, latency and cost per trajectory ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]). See [[Hybrid Search]].

## Relationships

- Contested by [[Mixedbread]], whose vendor-run GPT-5 comparison on BrowseComp-Plus puts tuned (Pyserini) BM25 at 73.2% against 89.8% for Mixedbread's semantic search; both vendors agree that untuned BM25 baselines mislead ([[2026-09-16 Design Agents as Knowledge Agents]]).
- Takes the lexical side of the grep-vs-embeddings debate in [[Retrieval Engineering]], against vendors that keep vector search in the agent's toolset ([[LlamaIndex]], [[Oracle]]) ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]; [[2026-09-23 Building the Document Context Layer for AI Agents]]; [[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

## Open Questions

- The throughput comparison is Hornet's own, against unnamed engines; no independent benchmark is in the wiki.
