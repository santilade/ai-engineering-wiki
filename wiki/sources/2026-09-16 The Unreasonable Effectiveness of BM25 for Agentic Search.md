---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-02-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-03-30.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-04-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-06-46.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-08-12.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-08-36.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-09-50.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-10-50.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-12-06.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-14-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-15-34.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-17-46.jpg]]"]
related: ["[[Hornet]]", "[[Hybrid Search]]", "[[Retrieval Engineering]]", "[[Agentic Search]]", "[[Retrieval-Augmented Generation]]", "[[Agent Benchmarks]]", "[[Long Context]]", "[[Context Rot]]", "[[Progressive Disclosure]]", "[[Bash Is All You Need]]", "[[Code Mode]]", "[[Evaluation Engineering]]", "[[Tool Search]]", "[[qmd]]", "[[OpenAI]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Mixedbread]]", "[[Chunking]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[2026-09-16 Where RL Will Take Search]]"]
supersedes: []
superseded_by: []
tags: [retrieval, agentic-search, bm25, benchmarks, evals, talk]
aliases: [The Unreasonable Effectiveness of BM25 for Agentic Search, BM25 for Agentic Search, Jo Kristian Bergum Hornet Talk]
---

An 18-minute talk by Jo Kristian Bergum, CEO of [[Hornet]] (hornet.dev, "retrieval infrastructure for agents"), at the AI Engineer World's Fair (Track 3 "Search & Retrieval", 30 June 2026; posted 16 September 2026). His claim: BM25, a 30-year-old lexical scoring function, has not changed, but its user has. An LLM agent writes long, specific queries full of names, dates and operators, retries many times and can read why a result matched, so BM25 plus grep over a file-system workspace is a strong agentic search stack ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). Video: https://www.youtube.com/watch?v=fZH97QHHYjY

This is a vendor talk: Hornet sells a BM25 engine, and the performance chart compares it with anonymized engines. Most accuracy numbers come from cited papers (BrowseComp-Plus, Pi-Serini, DR-DCI), shown on his slides.

## Key Points

### Agentic search: search inside an agent loop

- Definition (01:07): agentic search is "search inside [an] agent loop". An agent working on a task (coding, question answering, deep research) has an information need along the way ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). See [[Agentic Search]].
- Three parts (slide, 02:26) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]):
  1. **Capable model (LLM)**: "chooses when to search and formulates queries".
  2. **Harness**: "runs the loop and define[s] the tool contract: e.g. `search(query)`, manages budgets (context, calls, cost)". The search functions can be exposed through tool calling or [[Code Mode]], which an earlier speaker ("Edo") had demonstrated (02:00).
  3. **Retrieval engine**: "implements retrieval. Ranks candidates cheaply, exposes results, and handles repeated searches", potentially over billion-document sets.

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-02-26.jpg]]

### BM25 is a scoring function

- BM25 stands for "Best Match 25": researchers ran many experiments and number 25 worked best (02:27). The slide (03:30) calls it "Okapi/TREC-era lexical ranking from the 1990s" ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- Scoring: `score(query, document)`, where "term rarity, term frequency, and document length normalization become one number" that should be a proxy for relevance ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- Serving is a separate problem: scoring every document and taking the top k works but is slow, and 30 to 40 years of research went into accelerating top-k retrieval. "The inverted index and algorithms like WAND skip most documents and return only the best candidates" (posting lists, upper bounds, skip candidates, top-k heap) ([03:02](https://www.youtube.com/watch?v=fZH97QHHYjY&t=182s)) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-03-30.jpg]]

### The function did not change, the user did

- LLMs carry general knowledge of entities, companies and dates in their parameters, so they "become very good at search" (03:37). BM25 used to be the baseline every IR paper beat with "fancy advanced neural" methods; the more capable user makes it relevant again ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- Human vs agent queries (08:37): Hornet studied GPT-5 search trajectories and compared them with the AOL query log (a large sample of web searches AOL accidentally published). Humans search with two or three terms, and recent logs he has seen look the same; GPT-5 writes much longer queries and uses web-search operators it learned, such as `site:` and quoted phrases. "This is a new type of workload." Hornet wrote it up on hornet.dev ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- Slide "One question becomes a query session" (08:36), one trajectory: search 1 `site:newsroom 2017 acquisition founder` (broad clue query), search 7 `"appointment" 2019 founder` (narrow after reading), search 24 `"person name" "role" "date"` (verify answer); "The agent keeps rewriting the query as it learns" ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-08-36.jpg]]

### BrowseComp-Plus and why retrieval still matters

- BrowseComp-Plus (slide, 04:52; arXiv:2508.06600, August 2025) is a deep-research benchmark: 830 "riddle-like, multi-hop" questions ("think about it like a pub quiz") with a fixed answer set, over a fixed corpus of 100,195 web pages. The protocol: a GPT-5 agent gets one tool, `search(query)`, which returns BM25 top-5 snippets; the agent reads, reformulates and repeats "until enough evidence"; a judge scores the final answer ("score task success, not just one ranked list") ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). See [[Agent Benchmarks]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-04-52.jpg]]

- Context windows are floppy disks (06:08): a floppy held about 1.44 MB, and current models hold, in his opinion, about 350,000 tokens "before they start degrading in quality". The slide: the BrowseComp-Plus corpus is 736M tokens, so "~350K–370K LLM tokens" before [[Context Rot]] is about 0.05% of it (plain English is about 4 bytes per token). "Retrieval decides which floppy-sized slice the model gets to reason over" ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). See [[Long Context]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-06-46.jpg]]

- Reasoning is not the bottleneck (07:05): with the evidence documents stuffed into the context, accuracy is high, "even GPT-4"; with a search tool, accuracy falls because it now depends on the harness, the model's query formulation and the retriever. Slide (08:12, sources "BrowseComp-Plus ACL 2026 paper; Hornet trajectory analysis"): same agent loop with baseline retrieved evidence 55.9% (retriever A), with stronger retrieved evidence 70.1% (retriever B), with oracle evidence 93%: "Retrieval quality is core to answer quality." The slide does not name retrievers A and B ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- Even "AGI"-level models stay limited to "a context window that is approximately a floppy disk", so something must decide what goes in, and retrieval stays relevant ([07:37](https://www.youtube.com/watch?v=fZH97QHHYjY&t=457s)) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-08-12.jpg]]

### Which BM25 do you mean?

- BM25 has two hyperparameters (k1, b). The BrowseComp-Plus paper's BM25 baseline "turns out [to be] terrible", so in the original paper embedding models stand out as a much better retrieval paradigm (09:52). Later work found its parameters unsuited to long documents ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- Slide (09:50; source "Pi-Serini / arXiv:2605.10848, Table 3. gpt-5.4, 300s timeout"): on the same 100-query subset, default BM25 (k1=0.9, b=0.4) reached 64.0% answer accuracy and tuned BM25 (k1=25, b=1) 82.0%, +18 points; surfaced evidence recall went from 84.6% to 95.7% ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- The takeaway slide widens "which BM25" to the whole configuration: "parser / chunks / fields / k1 / b / top-k", plus implementation and performance differences ([17:07](https://www.youtube.com/watch?v=fZH97QHHYjY&t=1027s)) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-09-50.jpg]]

### Why BM25 suits the new user: exact, cheap, explainable

Slide "BM25 is more powerful with the new user" (10:50) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]):

- **Exact** (names, dates, IDs, phrases): the model knows names, entities, zip codes and SKUs, which are "not so easy to represent with an embedding model" that encodes tokens into a fixed vocabulary.
- **Cheap**: "no embedding inferencing"; some embedding models have about 8 billion parameters and need their own infrastructure, while BM25 tooling is mature and readily available.
- **Explain** (inspectable): the model can see the literal terms and phrases that matched, so "matched terms become the next move" when it reformulates. The takeaway slide adds "steerable in the loop".

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-10-50.jpg]]

### BM25 + grep is all you need: retrieved documents as a file system

- Slide "BM25 + grep Is All You Need", subtitled "SERP for agents - progressive disclosure" (12:06), after DR-DCI ("Scaling Direct Corpus Interaction via Dynamic Workspace Expansion", arXiv:2606.14885, June 2026), from Jimmy Lin's group at the University of Waterloo ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]):
  - A full corpus of "billions of docs" is "too large for context or broad shell scans", so BM25 "imports candidates" into a workspace.
  - The candidates are exposed in a virtual file system (VFS), "progressive disclosure, navigable": title and snippet first, the agent decides what to read in full.
  - In the agent loop ("inspect, narrow, verify") it uses simple bash tools: `rg`/grep, read lines, cat/sed, count/verify.
  - Numbers on the slide: "DCI read + grep" 61% vs a Qwen3 retrieval agent at 45%; "DR-DCI + reset dynamic workspace expansion on BrowseComp-Plus" 73.3%.
- He calls this "a search engine result page ... for agents", combining sandbox infrastructure, retrieval infrastructure, a VFS and bash, and the same mechanics as skills ([[Progressive Disclosure]]). Hornet works with companies building web search for agents (12:32) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).
- It is also "kind of a hack": frontier labs optimize models for coding, bash and tool use, so a task put on that trajectory improves with every new model; "might be that when we get AGI they can just use the browser" ([14:02](https://www.youtube.com/watch?v=fZH97QHHYjY&t=842s)) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). See [[Bash Is All You Need]].
- Why the pair works (17:07): BM25 and grep both deal in literal matches, so the model can explain and combine them ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-12-06.jpg]]

### Classical IR evaluation is dead

- Slide "Evaluate the agent + retriever as a system" (14:52): static IR scores one query's ranked list (nDCG@10); agentic search scores a trajectory by success, recall, calls, latency and cost. Because the agent reformulates, expands and issues more queries, "a lot of the classical information retrieval evaluation is now kind of dead"; check whether the model performs its task, for question answering whether it gets the answer right ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). See [[Evaluation Engineering]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-14-52.jpg]]

### Hornet's BM25 engine (vendor-reported)

- "We bet on BM25" (15:35): Hornet aims to be the most efficient way to run BM25. The chart compares Hornet with three anonymized engines on the same hardware, 100M web documents on a single node, top-100. Asked from the floor, he first said the y-axis was QPS, then corrected it: x is QPS, y is latency. Read from the chart (approximate, units not shown): Hornet stays near the floor past 2,000 QPS; engines A and B climb steeply at about 550 to 650 QPS; engine C sits above 1,000 latency and jumps near 250 QPS ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). See [[Hornet]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-15-34.jpg]]

### Four claims to remember

- Takeaway slide (16:40) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]):
  1. **The new user**: "GPT-5 searches with operators, years, phrases, retries"; it types and reads faster and has general knowledge, which makes simple tools like grep and BM25 more powerful.
  2. **Which BM25?** "parser / chunks / fields / k1 / b / top-k".
  3. **Why it is effective**: "exact, cheap, inspectable, steerable in the loop".
  4. **BM25 + grep is all you need**: "retrieve, inspect, narrow, verify, repeat".
- References slide (17:46): BrowseComp-Plus (arXiv:2508.06600, Aug 2025); "Rethinking Agentic Search with Pi-Serini: Is Lexical Retrieval Sufficient?" (arXiv:2605.10848, May 2026); "Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction" (arXiv:2605.05242, May 2026); "Towards Retrieving Interaction Spaces for Agentic Search" (arXiv:2606.06880, June 2026); DR-DCI (arXiv:2606.14885, June 2026) ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo/00-17-46.jpg]]

## Entities

- [[Hornet]]: the speaker's company, BM25 retrieval infrastructure for agents. Jo Kristian Bergum is its CEO; his about slide lists FAST Search, Yahoo and Vespa before Hornet, and he says he has worked on search for more than 20 years (no page of his own).
- [[OpenAI]]: GPT-5 is the agent in BrowseComp-Plus and in Hornet's trajectory study; the Pi-Serini table used gpt-5.4.
- Plain mentions: Jimmy Lin's group (University of Waterloo), the AOL query log, Qwen3 (the retrieval agent DR-DCI compares against), "Edo" (an earlier speaker who showed code mode; not identified further).

## Concepts

- [[Hybrid Search]] (BM25, keyword and vector search, fusion), [[Agentic Search]], [[Retrieval Engineering]] (hub), [[Retrieval-Augmented Generation]], [[Agent Benchmarks]] (BrowseComp-Plus), [[Long Context]], [[Context Rot]], [[Progressive Disclosure]], [[Bash Is All You Need]], [[Code Mode]], [[Evaluation Engineering]], [[Tool Search]] (BM25 variant of tool search; related only).

## Notable Quotes

- "BM25 hasn't changed. It's the same scoring function, but the change here is really that we got a more powerful user" (03:30).
- "Reasoning is not the bottleneck" (07:05).
- "You still will be limited to a context window that is approximately a floppy disk, right? So you have to decide what goes into that context window" (07:37).
- "A lot of the classical information retrieval evaluation is now kind of dead" (14:53).

## Transcript Corrections

- 00:01 "Joe Bergam" → "Jo Kristian Bergum" (title, slide)
- 00:16 "Hornet Dev" → "Hornet.dev" / Hornet (slide)
- 01:07 "aentic dribble" → "agentic retrieval" (Inference: context)
- 03:02 "BM35" → "BM25" (context)
- 04:57, 06:47, 08:14, 09:52, 10:27 "browsecom plus", "browse plus", "browser comp plus", "browse comp plus" → "BrowseComp-Plus" (slide)
- 07:05 "the edit evidence" → "the evidence" (context)
- 09:28 "GPD5" → "GPT-5" (slide, VOCABULARY.md)
- 12:06 "Jimmy Lynn" → "Jimmy Lin" (Inference: context, IR researcher at Waterloo; DR-DCI paper on the slide)
- 12:06 "scaling direct corpus interaction via dynamic workspace expansion" → DR-DCI paper title (slide)
- 12:59 "SER" → "SERP" (slide "SERP for agents")
- 13:29, 16:40, 17:07 "GP", "rip gp", "said" → "grep", "ripgrep" (`rg`), "sed" (slide `rg / grep`, `cat / sed`)
- 14:13 "cool for coding" → "for coding" (context)
- 14:53 "NDG" → "nDCG" (slide `nDCG@10`)
- 15:35 "most efficient way to evaluate BM25" → "to execute BM25" (Inference: context; Hornet sells a BM25 engine and the next slide is throughput)
- 16:08 "y-axis is QPS" → x-axis QPS, y-axis latency (speaker's own correction, chart label)

## Open Questions

- Chunks are one of his "which BM25" knobs; AI21 shows the chunk size alone moves recall a lot and fuses several sizes with RRF ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Chunking]].
- BM25 alone or hybrid? Bergum argues that tuned BM25 plus grep is enough for agentic search; the BrowseComp-Plus paper's own comparison favored embeddings, with a BM25 baseline he calls badly configured ([[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]). [[2026-09-23 Building the Document Context Layer for AI Agents|Jerry Liu]] keeps vector search next to BM25 and grep, and [[2026-09-18 Total Recall Agent Memory and Harness Engineering|Ignacio Martinez]] puts hybrid fusion and reranking above keyword search. No tuned-BM25 vs tuned-hybrid comparison on the same agent is in the wiki. See [[Hybrid Search#Open Questions]].
- Later in the same track, Benjamin Clavié ([[Mixedbread]]) ran GPT-5 on 100 random BrowseComp-Plus queries: untuned BM25 59.8%, Pyserini BM25 73.2%, Mixedbread Search 89.8%, hybrid 90.2% (vendor-run). He agrees that BM25 baselines must be tuned but finds semantic search well ahead of tuned BM25 ([[2026-09-16 Design Agents as Knowledge Agents]]). See [[Hybrid Search#Open Questions]].
- The 64% → 82% gain from k1=25, b=1 is on a 100-query subset with one model (gpt-5.4); k1=25 is far outside usual BM25 ranges. Does it hold on the full 830 questions and on other corpora, such as company documents rather than web pages?
- Retrievers A and B on the 08:12 slide (55.9%, 70.1%) are not named; which retrievers they are matters for the BM25-vs-embeddings argument.
- Hornet's throughput chart is vendor-run against anonymized engines with no latency units; no independent check.
- The "350K tokens before quality degrades" figure is his opinion, not a measurement in the talk; see [[Long Context#Open Questions]].
- "Edo", the earlier speaker who demonstrated code mode for retrieval [?], is not identified in the capture.
