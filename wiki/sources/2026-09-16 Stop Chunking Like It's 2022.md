---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-01-16.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-01-46.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-07-02.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-09-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-13-04.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-15-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-16-10.jpg]]"]
related: ["[[AI21 Labs]]", "[[Chunking]]", "[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[LlamaIndex]]", "[[Jason Liu]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]"]
supersedes: []
superseded_by: []
tags: [retrieval, chunking, rag, benchmarks, talk]
aliases: [Stop Chunking Like It's 2022, Yuval Belfer AI21 Talk, Multi-Scale Indexing Talk]
---

An 18-minute talk by Yuval Belfer, Senior Developer Advocate at [[AI21 Labs]], at AI Engineer World's Fair (Track 3 "Search & Retrieval", 30 June 2026; posted 16 September 2026). His claim: there is no right chunk size, because the best size depends on the query, which you do not know at indexing time; on AI21's experiments a per-query oracle beats every fixed size by a wide recall margin, and "multi-scale indexing" (index the corpus at several chunk sizes, query all indices, return whole documents and merge the rankings with reciprocal rank fusion) recovers part of that gap for 2–5x the storage ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]). Video: https://www.youtube.com/watch?v=r9OwPx_HoV0

This is a vendor research talk: the experiments, datasets and numbers are AI21's own.

## Key Points

### "Chunking is dead" and why he disagrees

- Opening slides (00:52–01:24) collect "RAG is dead" posts: [[Jason Liu]] (@jxnlco, 5 March): "Rag is dead. Spinning up 20 Codex spark subagents to search your filesystem is the solution"; [[LlamaIndex]]: "RAG is dead, long live agentic retrieval!"; and Jerry Liu, LlamaIndex CEO (16 January 2026): "RAG/retrieval might not be dead. But chunking is dead. There is no point overthinking your chunk size if the agent can dynamically expand context around a file" ([01:02](https://www.youtube.com/watch?v=r9OwPx_HoV0&t=62s)) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-01-16.jpg]]

- People call chunking dead "because everybody is using agentic search now": grep, ls, find. Belfer: these are "still not enough if you have a lot of data and you have various amount of queries" (01:24) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]). See [[Agentic Search]].
- Two stages of RAG (slide "Index time and query time", 01:46 and 10:40): offline, once, **indexing** (documents → chunks → embeddings → index; "chunk size: locked"); online, every query, **retrieval** (query → search → ranked results). Indexing is "the boring one"; retrieval tuning (top-k, hybrid search) is easy to optimize against your queries and "much more fun" (01:46–02:40) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- "Agentic search killed retrieval tuning" (slide, 02:40), he concedes, but at scale it "costs a lot of money" (he cites token maxing), and if the data is not organized the right way in folders, the agent is still inefficient (02:52) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Example (03:23): a corpus filed by World Cup year cannot answer "which team won the most World Cups?" without opening every folder and aggregating. The slide's version: reports filed by company, then year; `grep -rl "revenue" reports/` for "companies with revenue > $100M" "must open every file, every year" ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-01-46.jpg]]

- Slide (04:10): "Retrieval didn't die. It got demoted to plumbing" ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

### Fixed chunking is lossy compression

- "Day one of every RAG project: someone picked 512" (04:18), with 10–20% overlap, then the setting is forgotten ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Slide "A fixed chunking is lossy compression" (05:06): big chunks give context but no detail (and, he says, less meaningful embeddings); small chunks give detail but no context ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]). See [[Chunking]].
- "There is no right chunk size" (05:14). Teams believe they tuned it for their corpus; Belfer says it cannot be optimized per dataset because "it is query dependent" (05:41) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

### The experiment: one corpus, six chunk sizes

- AI21 indexed the same corpus six times with fixed sliding-window chunks of 50, 100, 200, 500, 1,000 and 2,000 tokens (slide, 05:58–06:34), on QMSum (meeting transcripts), NarrativeQA (novels) and Seinfeld ("trivia about nothing", an in-house dataset of trivia questions over Seinfeld transcripts that AI21 published) (06:34–07:02); FinanceBench joins in the results ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Seinfeld example (slide, 07:02): "What's the name for Jerry's favorite shirt?" sits in one short line ("I call him Golden Boy"): rank 1 with 100-token chunks, rank >50 with 500. "Who does Jerry describe as his nemesis and 'pure evil'?": the name Newman "is further down the scene; only the larger window reaches it": rank 38 at 100 tokens, rank 1 at 500. "No single size serves both" ([07:07](https://www.youtube.com/watch?v=r9OwPx_HoV0&t=427s)) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-07-02.jpg]]

### The oracle gap

- Oracle experiment (08:12): if a genie picked the best chunk size for each query, how much would recall improve? Not a system, a ceiling ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Chart "Chunk size performance vs. Oracle upper bound" (08:36–09:42): recall@K for K = 1–10 retrieved chunks, one line per fixed size, oracle in orange. On QMSum (read from the chart, approximate) the oracle starts near 77% at K=1 and reaches about 93% at K=10, while the fixed sizes start between about 49% and 59% and end between about 78% and 85%. On several datasets the fixed-size lines cross, so "no chunk size actually dominates" ([09:08](https://www.youtube.com/watch?v=r9OwPx_HoV0&t=548s)) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- He puts the gap at "something like 20 to 40%": "this is what the choice of 512 or 1,000 or whatever ... costs you" (09:30–09:54) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-09-08.jpg]]

### An information problem at both ends

- At indexing you control the chunk size but do not know the queries; at retrieval you have the query but the chunk size is fixed, and re-indexing per query is out ("We can't know the right size at query time. So stop choosing", slide 09:54) (09:59–10:40) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Prior work he set aside: Anthropic's Contextual Retrieval, which enriches every chunk, and methods that improve each chunk's latent representation; all of them "stayed in the model of ... a fixed chunk size" (10:41) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

### The fix: multi-scale indexing plus rank fusion

- Slide "Multi-scale indexing" (11:04): "Same sliding-window chunking. Multiple sizes. Separate indices." Tags: "No learned chunking", "No LLM enrichment", "No retraining". "Why commit to one where we can commit to several?" ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- At query time, every index is searched: n window sizes means n retrieval calls per query (11:33) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Merging problem: chunk rankings from different sizes are not comparable. So each hit returns its whole document, "pretty popular these days", which makes the n lists rankings of the same documents; retrieval becomes voting rather than re-ranking (11:59–12:58) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Slide "Why ranks, not scores" (13:04): "Similarity scores aren't comparable across indices. Ranks are." Reciprocal rank fusion, as written on the slide: S_I = Σ_w Σ_i 1 / (r_iw + 1), summing over window sizes w. "We tried several things. This worked the best"; "it's not a model ... just a simple script" ([13:05](https://www.youtube.com/watch?v=r9OwPx_HoV0&t=785s)) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-13-04.jpg]]

### Results (vendor-run)

- Slide "The receipts" (14:06): on FinanceBench, QMSum, NarrativeQA and Seinfeld the method "matches or beats the best fixed size. Often approaches the Oracle envelope" ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Heatmaps (14:58–15:28): rows are chunk sizes (50–1,000 tokens; 100–1,000 for NarrativeQA) plus "Ours", columns are correct-document recall at 1, 2, 3, 5 and 10. Read from the slide ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]):

| Dataset | Best fixed @1 | Ours @1 | Best fixed @10 | Ours @10 |
|---|---|---|---|---|
| QMSum | 0.58 (200) | 0.66 | 0.86 (500) | 0.92 |
| FinanceBench | 0.37 (1,000) | 0.47 | 0.95 (500, 1,000) | 1.00 |
| NarrativeQA | 0.65 (100, 500) | 0.67 | 0.85 (100, 500) | 0.87 |
| Seinfeld | 0.79 (100) | 0.76 | 0.91 (50, 100) | 0.94 |

- Inference: on these tables multi-scale beats the best fixed size by about 2 to 10 points, the largest relative gain being FinanceBench recall@1 (about 27%); it loses at Seinfeld recall@1 to 100-token chunks, consistent with "matches or beats" on the slide. The best fixed size also changes between datasets and between K values, which is the talk's point.
- He says the gains are "like 20, 30, 40% even in a lot of the things" (14:58) and that unshown MTEB results improve "somewhere between 10 to 40% depending on the data set", with details in AI21's blog (15:15) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-15-28.jpg]]

### Cost and future work

- Slide "What it costs you" (16:10): "2–5× the chunks to embed and store. More parallel queries at retrieval." He calls it a constant factor of extra memory; latency barely changes because the n retrievals run in parallel and RRF takes almost no time (15:28–16:10) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Open work he lists: how many chunk sizes, and which (50, 100, 200 ... "was pretty arbitrary"); fusion methods better than RRF (16:10–16:59) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).
- Closing slide (17:04): "Agents didn't kill retrieval. They made it infrastructure", but "infrastructure from 2022". AI21's blog has example code and the Seinfeld dataset (17:30) ([[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-16-10.jpg]]

## Entities

- [[AI21 Labs]]: the speaker's company ("essentially an AI research lab"); multi-scale indexing research and the Seinfeld dataset.
- Yuval Belfer: Senior Developer Advocate at AI21 Labs (title slide); x.com/yuvalinthedeep. No page.
- [[LlamaIndex]] and its CEO Jerry Liu: the "chunking is dead" post and "long live agentic retrieval".
- [[Jason Liu]]: the "Rag is dead" post.
- Anthropic: Contextual Retrieval, named as prior work (passing mention).
- Benchmarks named: QMSum, NarrativeQA, FinanceBench, MTEB (no pages).

## Concepts

- [[Chunking]], [[Retrieval Engineering]] (hub), [[Retrieval-Augmented Generation]], [[Hybrid Search]] (reciprocal rank fusion), [[Agentic Search]].

## Notable Quotes

- "Chunking is essentially a lossy compression. No matter what we're doing, we're losing something." (05:06)
- "There is no right chunk size." (05:15)
- "This number is just arbitrary. This is what it costs you." (09:42)
- "Agents didn't kill retrieval. Nothing died. Come on. It's just infrastructure." (16:59)

## Transcript Corrections

- 00:53, 01:16 "jason" → [[Jason Liu]] (@jxnlco on the slide; wiki page lists the handle); "Jerry, the CEO of LlamaIndex" → Jerry Liu (slide)
- 01:24 "grabs, ... LS, ... finds" → "grep, ls, find" (slide 01:46 shows grep; VOCABULARY.md)
- 01:46 "rug or files uh system" → "RAG or file [search] system" (Inference: context)
- 02:40, 02:52 "identic search" → "agentic search" (slide "Agentic search killed retrieval tuning")
- 10:41 "Entropic, contextual retrieval" → "Anthropic's Contextual Retrieval" (VOCABULARY.md; context)
- 13:50 "a QM sum, narrative QA, SciFeL, and also a finance bench" → "QMSum, NarrativeQA, Seinfeld and FinanceBench" (slide 14:06)
- 13:50 "it matches the best uh bits that best fixed uh size" → "it matches or beats the best fixed size" (slide 14:06)
- 15:15 "MTAB" → "MTEB" (Inference: context, the Massive Text Embedding Benchmark)
- 15:28 "two to five to O of one" → "2–5×, an O(1) constant" (slide 16:10)
- 17:30 "the sign for data set" → "the Seinfeld dataset" (slide; context)
- The video description says "Jerry's favorite church"; the slide and transcript say "shirt" (slide 07:02).

## Open Questions

- "Chunking is dead" (Jerry Liu, [[LlamaIndex]], post shown on the slide) against "there is no right chunk size, and the wrong one costs 20–40% recall" (Belfer). Liu's premise is an agent that expands context around a file; Belfer's results measure one-shot retrieval without an agent loop. Nothing in the wiki measures chunk size inside an agentic loop. See [[Chunking#Open Questions]].
- Size of the gain: the speaker says 20–40%, which matches the oracle gap he showed; the multi-scale heatmaps on his slides show about 2–10 points over the best fixed size (Inference, read from the tables). The MTEB results ("10 to 40%") were not shown.
- Recall of the correct document, not answer quality, is the metric. Returning whole documents also means more tokens per hit; the talk gives no token or answer-accuracy numbers.
- Is the best fixed size chosen per dataset and K in hindsight? In the tables it is the best row for each column, so a single chosen size would do worse than the "best fixed" column (Inference).
- How many sizes, which ones, and is RRF the best fusion? Open by the speaker's own account.
- Another answer to the same "RAG is dead" posts: Kuba Rogut ([[turbopuffer]]) shows several of them (including Jason Liu's) and, like Belfer, widens the term, here to every retrieval tool an agent uses iteratively ([[2026-06-09 RAG Is Dead Right]]).
