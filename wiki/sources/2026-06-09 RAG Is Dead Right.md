---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]", "[[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-01-12.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-01-38.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-03-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-04-46.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-06-30.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-08-38.jpg]]"]
related: ["[[turbopuffer]]", "[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Agentic Search]]", "[[Hybrid Search]]", "[[Cursor]]", "[[Claude Code]]", "[[Long Context]]", "[[Token Efficiency]]", "[[Jason Liu]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[Metadata Filtering]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Vector Databases]]", "[[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]", "[[Kuba Rogut]]"]
supersedes: []
superseded_by: []
tags: [retrieval, rag, agentic-search, coding-agents, vector-search]
aliases: [RAG is dead right, RAG Is Dead Right Kuba Rogut, turbopuffer RAG Talk]
---

An 11-minute talk by [[Kuba Rogut]], Deployed Engineer at [[turbopuffer]] (a full-text and vector search database built on object storage), at AI Engineer Europe 2026 (posted 9 June 2026). His argument: "RAG is dead" posts attack a narrow definition. Retrieval was never only one vector-search call. It is vector, BM25, grep, glob, regex and filters, used again and again by an agent, and an embedding index is "cached compute" that pays off when many sessions ask about the same corpus ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]). Video: https://www.youtube.com/watch?v=UM6sFg_jdlE

This is a vendor talk: [[Cursor]], the main example, is a turbopuffer customer, and the Cursor numbers come from Cursor's own blog posts shown on the slides.

## Key Points

### "RAG is dead" against the usage curve

- Opening slide "RAG is dead" (00:50) collects posts from late 2025 and early 2026: [[Jason Liu]] (@jxnlco, 5 March): "Rag is dead. Spinning up 20 Codex spark subagents to search your filesystem is the solution"; swyx (13 Oct 2025): "relatively consensus now that 'traditional embeddings RAG' is dead", crediting Jerry Liu with calling it at the 2024 World's Fair ("Agentic RAG was clearly better in almost every way except speed"); Doug Turnbull, "RAG is dead again"; Eli Mernit's article "Agents Don't Need Databases"; and Boris Cherny's Claude Code post. Rogut sums them up as "RAG is dead, agentic file search is all we need" ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).
- Against that, Google Trends for "Retrieval Augmented Generation" (US, web search, Mar 2021 to 27 Feb 2026, slide 01:12): rises from 2023, flat through 2024, then a new inflection in mid 2025 and a peak at the end of the range. "So take that Twitter" ([01:12](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=72s)) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]). Inference: search interest measures attention to the term, not how many systems use RAG.

![[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-01-12.jpg]]

### RAG vs agentic search: what people think and what it is

Slide "Let's clarify: RAG vs Agentic Search" (01:38) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]):

| | What people think it is | What it actually is (turbopuffer's view) |
|---|---|---|
| RAG | Vector search: embed a corpus, embed the query, pass the hits to the LLM | **Retrieval** = vector, BM25, grep, glob, regex, filters...; **augmented generation** = the LLM and its harness |
| Agentic search | Filesystem grep, as in [[Claude Code]] and Codex | "Giving agents a set of tools to progressively find and reason over external context" |

- In this framing agentic search is not the opposite of RAG: grep is one of RAG's retrieval tools, and what makes search agentic is the loop. Claude Code greps, reads a file, decides it has not found what it needs and searches again until it is "happy" ([02:45](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=165s)) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]). See [[Agentic Search]], [[Retrieval-Augmented Generation]].

![[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-01-38.jpg]]

### Cursor: index once, share the index

- Rogut calls [[Cursor]] "one of turbopuffer's very first customers" and an example of agentic search done well (03:18). When you open a codebase or branch, Cursor parses, chunks and embeds it and makes it available for semantic search ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).
- Cursor blog "Securely indexing large codebases" (cursor.com/blog/secure-codebase-indexing, Jeremy Stribling, 27 Jan 2026, slide 03:18): large repositories with tens of thousands of files can take hours to index naively, and semantic search is not available until at least 80% of that work is done. "Clones of the same codebase average 92% similarity across users within an organization", so Cursor compares Merkle trees (hash trees of the file tree) between client and repository service, reuses a teammate's existing index securely and re-embeds only the files that changed; this "cuts time-to-first-query from hours to seconds on the largest repos". The diagram shows an indexing worker, an embedding model, a vector DB, a DynamoDB cache and secure index copies ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).
  - Rogut says turbopuffer is used to make this sharing secure (04:17); the slide's diagram does not name the vector DB. He says "99% of the time" teammates open the same codebase; the slide's figure is 92% similarity ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).

![[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-03-18.jpg]]

### Cursor: what semantic search buys

Cursor blog "Improving agent with semantic search" (cursor.com/blog/semsearch, Stefan Heule, Emily Jia and Naman Jain, 6 Nov 2025, slide 04:46), vendor-reported; Cursor trained its own embedding model and indexing pipelines, and semantic search sits next to grep, not instead of it ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]):

| Model | Relative improvement with semantic search (Cursor Context Bench, internal) |
|---|---|
| Composer | 23.5% |
| Sonnet 4.5 | 14.7% |
| Grok Code | 11.9% |
| Gemini 2.5 Pro | 8.7% |
| GPT-5 | 6.5% |

- Average 12.5% higher answer accuracy (6.5%–23.5% depending on the model). Rogut says "12 and a half or 13 and a half percent" and that the benchmark is not public "but you can trust the numbers they give us" ([04:46](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=286s)) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).
- Online A/B test: code retention +0.3% overall and +2.6% in large codebases, dissatisfied user requests −2.2% (improvement of the same model with semantic search over without). These look small, he says, because the agent does not use semantic search on every query, so many of the sampled queries could not benefit ([05:19](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=319s)) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).

![[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-04-46.jpg]]

### Claude Code uses grep

- Slide "claude uses grep" (06:08): Ethan Lipnik (30 Jan 2026) asks why Codex and Claude do not use cloud-based embeddings like Cursor; Boris Cherny replies (31 Jan 2026): "Early versions of Claude Code used RAG + a local vector db, but we found pretty quickly that agentic search generally works better. It is also simpler and doesn't have the same issues around security, privacy, staleness, and reliability." ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]). The description calls Claude Code's choice "not wrong, it is a deliberate tradeoff" ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).

### Embeddings are cached compute

Slide "embeddings are cached compute" (06:30), a worked example for the question "how does metadata filtering work?" ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]):

| Per-session discovery (Claude Code-style) | Amortized understanding (Cursor-style) |
|---|---|
| Agent greps, reads, assesses, repeats: `grep "metadata filter"` +820 tokens, read `indexing.py` (wrong section) +2,106, `grep "ingest pipeline"` +640, read `api_client.ts:280-400` +1,450, read `types.ts` +1,298 | Index time: codebase chunked, embedded, indexed; "semantic meaning encoded upfront"; "model has already 'read' every file"; one-time cost, amortized across all sessions |
| "Repeated every session by every agent, across every task" | Runtime: one query, ranked chunks from `indexing.py` +142, `api_client.ts` +188, `types.ts` +94 |
| **6,314 tokens** | **424 tokens** |

- The token counts are an illustration on turbopuffer's slide, not a measurement. Rogut stresses that the 6,314 tokens are "one sub-step of an agent" and that 10 agents across 10 developers on 10 days repeat the same discovery ([07:07](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=427s)) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]). See [[Token Efficiency]].
- The description states the rule behind it: whether to cache depends on query volume ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]). Inference: the same frame explains Cherny's objections, because a cache has to be kept fresh (staleness) and stored somewhere (security, privacy).
- Anecdote, not data: several turbopuffer engineers who were heavy Claude Code users switched to Cursor for speed, "especially with their Composer 2 models", and its semantic understanding ([08:10](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=490s)) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).

![[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-06-30.jpg]]

### From RAG to agentic retrieval

- Slide "from RAG to agentic retrieval" (08:38): old = "retrieve once, stuff the prompt, cross fingers"; new = "reason in steps, search as needed, fetch what is useful"; "Retrieval is now iterative with tools". The one-shot "Twitter RAG" worked in 2023 and early 2024; turbopuffer's more sophisticated customers now do agentic search, which he says gives "real big performance gains" and unlocks new products ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).
- Jeff Dean (Google), relayed by a post from @slow_developer on the same slide: bigger context windows alone are not enough; "what matters is staged retrieval: lightweight mechanisms that narrow a trillion tokens down to 10 million, then to the million you actually need"; "you don't need a trillion at once, you need the right million" ([09:44](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=584s)) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]). See [[Long Context]].
- Rogut (vendor-reported): turbopuffer customers store trillions of tokens, and the important part is getting down to the right 10,000, 100,000 or million tokens for the context window (10:18) ([[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]).

![[raw/assets/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer/00-08-38.jpg]]

## Entities

- [[turbopuffer]]: the speaker's company; full-text and vector search database on object storage.
- [[Cursor]]: turbopuffer customer; codebase indexing and semantic-search results.
- [[Claude Code]]: the grep-only counterexample; Boris Cherny's post.
- [[Jason Liu]]: one of the "RAG is dead" posts.
- Plain text (no page): Kuba Rogut (speaker), Boris Cherny, Ethan Lipnik, swyx, Jerry Liu (see [[LlamaIndex]]), Doug Turnbull, Eli Mernit, Jeff Dean, Google, Codex, Composer, Gemini 2.5 Pro, GPT-5, Grok Code, Sonnet 4.5, Jeremy Stribling, Stefan Heule, Emily Jia, Naman Jain, DynamoDB, AI Engineer Europe.

## Concepts

- [[Retrieval-Augmented Generation]]: redefined as any retrieval tool plus the LLM harness.
- [[Agentic Search]]: tools used progressively; grep-only vs indexed.
- [[Hybrid Search]]: vector and full-text search as tools of one agent.
- [[Token Efficiency]]: per-session discovery vs an amortized index.
- [[Long Context]]: staged retrieval instead of a trillion-token window.
- [[Retrieval Engineering]]: hub for the line.

## Notable Quotes

- "Retrieval is not just vector search." (02:00)
- "Embeddings and semantic search are kind of [cached] compute." (06:40)
- "Retrieval is no longer just this like simple one-time call to [a] vector DB. It's becoming super iterative." (09:11)
- "You don't need a trillion at once, you need the right million." (Jeff Dean, quoted at 10:18; on the slide)

## Transcript Corrections

- 00:20, 03:18, 04:46, 08:10, 10:18 "Turbo puffer", "Turbo Buffer", "Turbo" → "turbopuffer" (slide logo)
- 02:06, 06:08, 06:10, 07:07, 08:10 "Cloud Code" → "Claude Code" (slide "claude uses grep"; VOCABULARY.md)
- 06:10 "Boris Cherney" → "Boris Cherny" (slide; VOCABULARY.md)
- 06:40 "cash compute" → "cached compute" (slide title "embeddings are cached compute"; description)
- 08:10 "composer two models" → "Composer 2 models" (context; Composer on the 04:46 slide). Inference: Cursor's Composer 2 model.
- 09:44 "stage retrieval" → "staged retrieval" (slide)
- 04:46 "12 and a half or 13 and a half percent" is the speaker's hedge, not a recognition error; the slide says 12.5% on average.

## Open Questions

- Cursor's semantic-search gains (12.5% average accuracy, vendor-reported, internal benchmark) and Braintrust's small eval, where vector-only search tied agentic search on accuracy at about 3x the cost ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]), measure different things: Cursor adds semantic search to grep, Braintrust replaced grep with it. No source in the wiki tests grep plus semantic search against grep alone with an independent benchmark.
- The 6,314 vs 424 token example is illustrative. How often does an indexed lookup replace the grep-read loop rather than add to it, and what do index building and re-embedding cost per session at Cursor's scale?
- Rogut and Belfer both answer "RAG is dead" by widening the term (retrieval as plumbing or as the agent's toolset) ([[2026-09-16 Stop Chunking Like It's 2022]]); Cherny and Jason Liu use the narrow sense. Part of the debate is about the word, not the practice.
- Is the Jeff Dean quote exact? It reaches the talk through a post that paraphrases him; the original interview is not named.
