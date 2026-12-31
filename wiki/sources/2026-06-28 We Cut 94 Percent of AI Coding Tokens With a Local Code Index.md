---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: low
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]", "[[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-01-48.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-02-46.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-03-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-04-40.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-06-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-07-22.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-10-04.jpg]]"]
related: ["[[Token Efficiency]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Model Context Protocol]]", "[[Retrieval Engineering]]", "[[Claude Code]]", "[[Cursor]]", "[[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]", "[[2026-10-10 Beyond RAG A Relational Context Engine]]"]
supersedes: []
superseded_by: []
tags: [retrieval, coding-agents, token-efficiency, hybrid-search, local-first]
aliases: [We Cut 94% of AI Coding Tokens With a Local Code Index, Code Context Engine Talk, CCE]
---

An 11-minute World's Fair 2026 talk (Search and Retrieval track, posted 28 June 2026) by Rajkumar Sakthivel (Tesco) on Code Context Engine (CCE, `elara-labs/code-context-engine`), an open-source local retrieval layer he co-built after an AI coding bill jumped from £15 to £200 in a month. It sits between a codebase and coding agents: tree-sitter chunks, hybrid vector plus BM25 retrieval fused with RRF, signature-only compression, a call and import graph and a heuristic confidence gate, in three SQLite files, served to several agents over MCP. The headline 94% token cut is against a full-file-read baseline, which the speaker says overstates real savings. Self-reported numbers from the tool's authors. Video: https://www.youtube.com/watch?v=dRmWYHuIJxM

## Key Points

### The problem is input, not output

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-02-46.jpg]]

- A typical query on their project sent about 45,000 tokens of context when about 5,000 mattered (slide 01:48: "Every AI coding tool we tried had the same assumption: send as much context as possible") (01:06–01:48) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]).
- Three fixes tried: shorter prompts (no effect, the 45,000 tokens are already sent), model settings such as max tokens and temperature (changes output, not input), and output compression (cut output 75%, but output is about 10% of the bill). "Where your tokens actually go": 90% input, so a 75% output cut saves about 8% of the total and a 94% input cut about 61% (01:49–03:13) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]). See [[Token Efficiency]].

### Architecture: five steps, all local

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-03-20.jpg]]

- Tree-sitter chunking (AST-aware splits into functions, classes and methods, 10 languages), hybrid retrieval (vector + BM25 + RRF), chunk compression (signatures and docstrings only; "cut 50-line function down to five lines"), a code graph of calls and imports to pull in related code, and confidence scoring as a threshold gate. "Everything runs locally. No cloud, no API calls. sqlite-vec + FTS5 + graph in three SQLite files" (slide) (03:20–04:40) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]).

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-04-40.jpg]]

- "Why not just vector search?" (slide): vector search with bge-small-en-v1.5 (384 dimensions) finds related code with different naming but misses exact names (searching `authenticate_user` returns a different auth function), recall 0.78; FTS5 BM25 catches identifiers but misses related ideas ("login flow" misses "sign in"), recall 0.72; Reciprocal Rank Fusion (k=60) of both, recall 0.90. "Neither retriever is good enough alone. Together they cover each other's blind spots" (04:40–05:31) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]). See [[Hybrid Search#Fusion and reranking]].

### Knowing when retrieval is wrong

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-06-32.jpg]]

- "The hardest problem wasn't retrieval. It was knowing when retrieval was wrong": ten results with none right give "confident wrong answer", worse than none. LLM-based relevance scoring was accurate but added 2–3 s and cost per query; a fixed threshold (cosine > 0.7) broke on short and long queries alike; what worked is a weighted blend, 50% similarity + 30% keyword + 20% recency, with an adaptive cut-off based on the current result set, in 0.4 ms with no API calls. "Don't reach for an LLM when a weighted average [will do]" (05:31–06:26) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]).

### Benchmarks and honest limits

- On FastAPI (53 files, 20 developer questions): 83K tokens per question with full-file reads, 4.9K with CCE (94% less), 523 with extra compression on top, while finding the right code about 90% of the time (recall@10 0.90 on the title slide); the test is public (06:33–07:22) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]).

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-07-22.jpg]]

- "What we're honest about" (slide): the 94% is against full-file reads, while [[Claude Code]] already uses grep and partial reads, so real savings are lower; full-file is the "reproducible baseline". Monorepos dilute recall: on Go's fiber (396 files) recall fell to 0.07@10, while one-feature-per-file repos reached 1.00 ("focused files retrieve best"). bge-small is fast, not state of the art; bigger models lift recall but add latency; re-index under a second at a 96% cache rate. "Simple heuristics over ML. SQLite over specialized DB. Hybrid over pure vector. Local-first" (07:22–08:35) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]).

### One index, shared memory

- Each coding tool (Claude Code for hard problems, [[Cursor]] for quick edits, Copilot for completions) starts fresh and explains the codebase to itself again. CCE gives one per-project index to all of them through an MCP server (five tools plus session memory; the slide lists Claude Code, Cursor, VS Code / Copilot, Codex CLI, Gemini CLI, Tabnine and OpenCode), and cross-session memory so decisions made in one tool surface in another (08:36–09:28) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]). See [[Memory Engineering]], [[Model Context Protocol]].

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-10-04.jpg]]

- Savings report on their own project (slide 10:04): 247 queries, 88% tokens saved, 12.4M input tokens and $186.00, output 48.2K tokens and $3.62; by bucket, retrieval 84% (10.4M, $156), chunk compression 3%, output compression under 1%. "Not estimates. Actual tokens served vs full-file baseline", priced at live model rates (09:29–10:04) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]).
- Takeaway: arguments over Opus or Sonnet miss that the model "may be 30% of the cost" and the other 70% "is what you feed it" (10:04–10:29) ([[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]).

## Entities

- [[Claude Code]], [[Cursor]], [[Model Context Protocol]]. Rajkumar Sakthivel, Tesco, Code Context Engine, FastAPI, Go fiber, sqlite-vec, SQLite FTS5 and bge-small-en-v1.5 are plain mentions (single talk).

## Concepts

- [[Token Efficiency]], [[Hybrid Search]], [[Agentic Search]], [[Context Engineering]], [[Memory Engineering]], [[Retrieval Engineering]].

## Notable Quotes

- "The hardest problem wasn't retrieval. It was knowing when retrieval was wrong." (slide, 06:32)
- "Simple formula beats the complex model most of the time." (06:26)

## Transcript Corrections

- 00:01 "Cloud code", "co-pilot", "code X" → "Claude Code", "Copilot", "Codex" (VOCABULARY.md; slide 09:28)
- 05:57 "We tried to fix the score limit" → "We tried a fixed score limit" (slide 06:32: "Fixed thresholds")
- 07:49 "The recall dropped almost zero" → recall dropped to 0.07@10 (slide 07:22)
- 09:29 "Nearly 186 not spent" → "nearly $186 not spent" (slide 10:04)
- 10:29 "CCE" kept: Code Context Engine (description, slide footer)

## Open Questions

- The headline 94% (and the 88% on their own project) is measured against full-file reads, which no current agent does by default; the speaker says real savings against Claude Code's grep and partial reads are lower and gives no number. Inference: a fair comparison needs the baseline in [[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]], where raw Claude Code already reads selectively.
- Recall of 0.07@10 on a 396-file monorepo against 1.00 on focused repos suggests the method depends on code organisation; no mid-size results are shown.
- Speech says model choice is "maybe 30%" of cost and the slide says 90% of tokens are input; these are framing figures, not measurements.
- Recency as 20% of the relevance score is a design choice with no ablation shown.
