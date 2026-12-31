---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-00-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-00-48.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-03-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-04-40.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-06-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-07-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-08-42.jpg]]"]
related: ["[[Agentic Search]]", "[[Post-Training]]", "[[Verifier's Law]]", "[[Bitter Lesson]]", "[[Multi-Agent Systems]]", "[[Context Rot]]", "[[Token Efficiency]]", "[[Hybrid Search]]", "[[Metadata Filtering]]", "[[Retrieval-Augmented Generation]]", "[[Retrieval Engineering]]", "[[Small Language Models]]", "[[turbopuffer]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-09-16 Design Agents as Knowledge Agents]]"]
supersedes: []
superseded_by: []
tags: [retrieval, agentic-search, reinforcement-learning, post-training]
---

A 10-minute talk by Maximilian-David Rumpf, founder and CEO of SID.ai, a "stealth-ish AI lab for search", in the Search & Retrieval track of the AI Engineer World's Fair (Track 3, 30 June 2026; posted 16 September 2026). His claim: agents find the right documents about twice as often as classical search but cost 100–1,000x more and take minutes, and agents spend 30–50% of their tokens searching. Classical pipelines freeze every decision at design time; search is verifiable and "grindable", so RL can train a small specialized search sub-agent. His model SID-1 reports frontier-level recall about 20x faster and more than 100x cheaper (vendor-reported) ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). Video: https://www.youtube.com/watch?v=iJVxxxHM_Oc

A short vendor talk: the benchmark is SID's mix of academic and internal tasks, unnamed per task, with no method details.

## Key Points

### Agentic search is better, and far more expensive

- Slide (00:48): agents give "much higher quality results → twice as likely to find the right document" but are "incredibly expensive → $.1–$1 / question"; he says 100–1,000x a classical query, and "minutes and not milliseconds like [turbopuffer]" ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Agentic Search]].
- "Agents spend 30 to 50% of their tokens on searching", usually at the start of a task, to find the context for the work (00:49). No source for the figure is given ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Token Efficiency]].
- The idea (01:14): hand search to a sub-agent and train a model to be a great sub-agent; then ask how much cheaper and faster RL makes it ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]).
- SID.ai's slide (00:28) says it is backed by researchers from OpenAI, Anthropic, DeepMind, xAI, Applied Compute, Cursor, Cognition and Prime Intellect, and by Jeff Dean ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-00-48.jpg]]

### Where the classical pipeline breaks

- Slide "Classical search" (03:14): question → optional LLM rewrite → search backend → optional reranker → results; "chained, locally-optimized models", "all decisions are baked in at design time", "fixed compute per question: can't react to unexpected questions". "Static pipelines accrue a long tail of failures", patched with edge cases that can never be exhaustive ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Retrieval-Augmented Generation]].
- "The re-ranker might know that the results are insufficient at answering the question, but the re-ranker can't take action. It can only essentially return the results even when they're bad" (02:42) ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-03-14.jpg]]

### Machine design beats human design, again

- The pattern (03:27): computer vision went from hand-written edge detection to narrow detectors ("the box around a dog") to VLMs; chess from IBM Deep Blue (largely human-written rules) through Stockfish to AlphaZero and MuZero. Search goes from BM25 and PageRank, through small task models (vectors, rerankers), to "pure RL where we actually don't bake any design decisions into the model" ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Bitter Lesson]].
- Slide "RL for search" (04:40): one model, SID-1, sends tool calls (BM25, ANN, etc.) to a search backend and gets content plus metadata back; it "can search, read results, iterate, search again", set metadata filters on the fly, and returns a ranked list. It can spend more compute on a harder question ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-04-40.jpg]]

### Why search suits RL

- Slide "Search is verifiable" (06:14): RL needs rewards that are **verifiable** ("For a given question, did you find the correct documents?") and **grindable** (the model can attempt a question thousands of times; for SID, thousands of attempts per second in a training run) ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Verifier's Law]] and [[Post-Training]].
- Specialize like hardware: "Most parts of a language model are not needed for search"; "a CPU can do anything a GPU does, but you wouldn't want to use one for LLM inference", so a specialized model is "much more effective" (CPU → GPU/ASIC) ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Small Language Models]].
- On an earlier task, search quality "increases very predictably with compute"; other rewards such as latency can be mixed in, and "we don't really tell the model what to do", so it discovers its own strategies, as AlphaZero did. "We're definitely not yet seeing a ceiling" (06:14) ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-06-14.jpg]]

### Results (vendor-reported)

- Chart "Results" (07:18), recall against seconds per question on SID's benchmark across legal, finance, knowledge bases, science and email, read approximately: vector-only and reranker at about 0.45 near 0 s; GPT-5.1 (none) about 0.61 at about 4 s; Sonnet 4.5 about 0.64 at about 35 s; GPT-5 (auto) about 0.72 at about 40 s; GPT-5.1 (high) about 0.78 at about 130 s; Gemini 3 Pro about 0.66 at about 155 s; SID-1 about 0.77 and SID-1 with 4x parallel execution about 0.84, both near 5 s. "20x faster, >100x cheaper": about 5 seconds instead of about 2 minutes, "about a hundred times cheaper than using a frontier model". Not yet at vector-plus-reranker latency ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-07-18.jpg]]

### In production: keep bad results out of the main context

- In a usual agent trace the agent finds good and bad results, and "all of the bad stuff that it finds is essentially polluting its own context window"; a search sub-agent does the searching, thinking and iterating, and "the main agent only ever sees great results", so it is more likely correct, and the 30–50% of tokens move to a 100x cheaper model (07:36) ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]). See [[Multi-Agent Systems]] and [[Context Rot]].
- Where RL takes search (slide, 08:42): "Scaling RL will give us arbitrarily good search in any domain"; faster models for voice and e-commerce; cheaper still; better search unlocks more knowledge work, because the web is small next to private data: "how to run JP Morgan is nowhere on the web but it is deep inside of the databases at JP Morgan" ([[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-08-42.jpg]]

## Entities

- SID.ai: the speaker's search lab; SID-1 is its RL-trained search model. No page of its own (single source).
- [[turbopuffer]]: named as the millisecond-latency classical search reference.
- Plain mentions: [[OpenAI]] (GPT-5, GPT-5.1), Anthropic (Sonnet 4.5), Google (Gemini 2.5 Pro, Gemini 3 Pro), IBM Deep Blue, Stockfish, AlphaZero, MuZero, JP Morgan.

## Concepts

- [[Agentic Search]], [[Post-Training]] (RL with verifiable rewards), [[Verifier's Law]], [[Bitter Lesson]], [[Multi-Agent Systems]] (search sub-agent), [[Context Rot]], [[Token Efficiency]], [[Hybrid Search]] (rerankers), [[Metadata Filtering]] (filters set by the model), [[Retrieval-Augmented Generation]] (the classical pipeline), [[Small Language Models]] (specialized models), [[Retrieval Engineering]] (hub).

## Notable Quotes

- "The re-ranker might know that the results are insufficient ... but the re-ranker can't take action" (02:42).
- "Machine design outperforms human design" (03:27).
- "We don't actually need most of the parts of a language model to be extremely performant at search" (05:44).
- "How to run JP Morgan is nowhere on the web but it is deep inside of the databases at JP Morgan" (08:42).

## Transcript Corrections

- 00:18 "Citi" → "SID" (SID.ai; title, slide)
- 00:49 "turboroper" → "turbopuffer" (VOCABULARY.md, wiki page)
- 02:42 "acrrues" → "accrues" (slide "accrue")
- 03:55 "mu0ero" → "MuZero" (context)
- 05:44 "AS6" → "ASICs" (slide "GPU/ASIC")
- 06:46 "SID one" → "SID-1" (slide)

## Open Questions

- All results are vendor-run on SID's own benchmark (academic plus internal tasks, unnamed), recall only, with chart values read approximately; no task breakdown, no answer accuracy, no independent replication. The "30–50% of tokens on search" figure has no source in the talk.
- Train the searcher or tune the tools? Bergum gets BrowseComp-Plus gains from a tuned BM25 plus grep with a frontier model ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]); Clavié from better semantic search tools and searcher sub-agents ([[2026-09-16 Design Agents as Knowledge Agents]]); Rumpf from RL-training the searcher itself. Inference: the three are complementary (engine, tools, policy), but no source compares them on one benchmark.
- Clean context through a sub-agent: Rumpf says the main agent should see only good results; Linsky ([[Bridgewater]]) says agents are "far less sensitive to precision" ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]), and George He calls sub-agent search token- and latency-heavy ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]). Rumpf's answer to the cost side is a 100x cheaper sub-agent model.
- Rerankers that "can't take action": Legora runs BM25 plus vectors with a reranker at two billion documents ([[2026-09-16 Connect AI to Billions of Legal Documents]]); Rumpf does not say whether SID-1 replaces the reranker or calls it as a tool.
