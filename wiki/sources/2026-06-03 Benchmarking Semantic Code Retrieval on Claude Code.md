---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]", "[[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-00-44.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-02-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-04-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-07-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-09-18.jpg]]"]
related: ["[[turbopuffer]]", "[[Kuba Rogut]]", "[[Agentic Search]]", "[[Claude Code]]", "[[Cursor]]", "[[Hybrid Search]]", "[[Retrieval Engineering]]", "[[Agent Benchmarks]]", "[[Token Efficiency]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-06-28 We Cut 94 Percent of AI Coding Tokens With a Local Code Index]]", "[[Retrieval-Augmented Generation]]"]
supersedes: []
superseded_by: []
tags: [retrieval, agentic-search, coding-agents, vector-search, benchmarks]
aliases: [Benchmarking Semantic Code Retrieval on Claude Code, turbogrep Benchmark]
---

A 16-minute talk by [[Kuba Rogut]] ([[turbopuffer]]) at AI Engineer Europe 2026 (posted 3 June 2026) that measures not whether [[Claude Code]] solves a task but whether it reads the right files, lines and symbols along the way. On 50 ContextBench tasks he compares raw Claude Code, Claude Code with reads capped at 50 lines ("windowed grep") and windowed grep plus a semantic search CLI backed by turbopuffer: file precision rises from 65% to 81% to 87%, while recall is mixed, with semantic search winning on behavior-adjacent files and grep on import tracing. Vendor-run benchmark by a vector-database company; no task-success or token numbers are given. Video: https://www.youtube.com/watch?v=zKk7sDMGDEQ

## Key Points

### Why benchmark it

![[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-00-44.jpg]]

- Claude Code does not use semantic code search by default: Boris Cherny's post (31 Jan 2026, on the slide) says early versions used "RAG + a local vector db", but agentic search "generally works better" and is simpler, without the issues "around security, privacy, staleness, and reliability" (00:40–01:04) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]). See [[Agentic Search#Grep vs semantic search]].
- [[Cursor]], one of turbopuffer's first customers, does index codebases into turbopuffer. Its blog (slide 02:32, vendor-reported): relative improvement in answer accuracy on Cursor Context Bench from semantic search of 23.5% (Composer), 14.7% (Sonnet 4.5), 11.9% (Grok Code), 8.7% (Gemini 2.5 Pro), 6.5% (GPT-5); in an online A/B test +0.3% code retention, +2.6% in large codebases, −2.2% dissatisfied user requests. The online numbers look small because most queries never need semantic search (01:04–02:33) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]). The same slides appear in [[2026-06-09 RAG Is Dead Right]].

![[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-02-32.jpg]]

- "Embeddings are cached compute": a Claude Code trace greps, reads, and greps again on every session and every agent (about 6,000 tokens in his example), while a Cursor-style trace pays once to chunk, embed and index and then answers "how is metadata filtered" with one query; small per session, but "we're not really running one agent anymore" (02:33–04:08) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]). See [[Token Efficiency]].

### The tool and the method

![[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-04-08.jpg]]

- turbogrep: a CLI for Claude Code that walks the file system, chunks code with tree-sitter, embeds with Voyage's code model (voyage-code-3, per the Q&A) and uploads to turbopuffer; the agent calls `tpuf search "..." --hybrid --json`. V1 is open source and V2 was to follow; the slide shows a Rust layout with a TUI, branch overlay logic and project detection (04:08–05:00) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]). Demo on the Django repository: "How does Django handle password reset token generation and validation?" finds `django/contrib/auth/tokens.py` (04:40) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]).
- ContextBench, a public paper (Cursor has its own internal Context Bench), scores the process, not the outcome: a human-labeled set of the files, lines and symbols an agent should look at to complete each task well (05:00–05:53) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]). See [[Agent Benchmarks]].
- Three conditions on 50 tasks: raw Claude Code; Claude Code with at most 50-line reads; and the same plus the turbopuffer search tool. The 50-line cap exists because whole-file reads of thousand-line files made the line metrics too noisy to compare (05:53–06:24) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]).

### Results

![[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-07-32.jpg]]

- Precision ("did it only read files it needed?"): file 65% → 81% → 87%, line 33% → 42% → 47%, symbol 43% → 44% → 51% (baseline → windowed grep → plus semantic). In words: raw Claude Code wastes one file read in three, windowed grep one in five, semantic search "only 1 in 8". Claude Code is "really exploratory. It loves to read as much as it can" (06:28–07:30) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]).
- Recall ("how many of the needed files did it find?"): raw Claude Code wins file recall because it explores everything, but line recall drops because many of the files it reads hold few golden lines; windowed grep and windowed grep plus semantic search have about the same recall, with some decreases for semantic search (07:30–08:38) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]). The overall recall chart was not captured in the kept frames.

![[raw/assets/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog/00-09-18.jpg]]

- Recall deep dive (slide 09:18): on 8 tasks where semantic search "wins", file/line/symbol recall 39/29/33% with grep against 61/45/47% with grep plus semantic; on 7 tasks where grep "wins", 59/46/51% against 32/25/22%. Semantic search wins at "finding lots of behavior-adjacent files and modules" that share no keywords (an example handling many ORMs across libraries); grep wins at "tracing through imports" and "finding function names near bugs", when the keyword appears in the first or second call (08:38–09:48) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]).

### Conclusions and Q&A

- Why smaller gains than Cursor's 23.5%: Claude Code "is built for just grepping"; the search tool is "another tool in the list" ("you probably should use it sometimes"), while Cursor's Composer knows when and how to call its built-in semantic search. Long-term winners provide "lightweight tools to find the right context in various different ways" (09:48–11:01) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]). See [[Agentic Search]].
- Semantic search here means plain vector search: query embedded with voyage-code-3, raw code chunks, no query-side or parent-child preprocessing. It worked best on code with good inline comments ("comments above the function"), because "embedding it is not the hard part. It's figuring out what meaning really is of that chunk" (11:02–12:58) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]).
- On Cursor's own embedding model, Rogut believes, without first-hand knowledge, that Cursor injects generated comments on top of code before embedding to translate code toward human queries (13:40–14:08) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]).
- When a vector DB: grep is "zero cost" if everything fits on a local file system; vector databases are built for multiplayer use and hard-to-grep corpora such as a Notion-like knowledge base, and for multimodal data ("you can't really grep through a video file"); "at some sort of even miniature scale" an index offloads the work (14:39–15:44) ([[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]).

## Entities

- [[Kuba Rogut]], [[turbopuffer]], [[Claude Code]], [[Cursor]], Boris Cherny. Voyage AI (voyage-code-3), Django and ContextBench are plain mentions; turbopuffer customers named in the Q&A (Cursor, Anthropic, Notion) are vendor-reported.

## Concepts

- [[Agentic Search]], [[Hybrid Search]], [[Retrieval Engineering]], [[Agent Benchmarks]], [[Token Efficiency]].

## Notable Quotes

- "Claude Code, one in every three file reads is actually just a completely wasted file." (06:44)
- "Embedding it is not the hard part. It's figuring out what meaning really is of that chunk." (12:42)
- "You can't really grep through a video file." (15:08)

## Transcript Corrections

- 00:15 "cloud code", "Claude code" → "Claude Code" (title, VOCABULARY.md)
- 00:15 "Turbo Puffer", "T Puffer" → "turbopuffer", "tpuf" (slides; VOCABULARY.md)
- 04:08 "Turbo Grep" → "turbogrep" (slide 04:08)
- 04:08 "tree splitter library" → "tree-sitter" (slide 04:08)
- 04:08 "Voyage code model", 11:30 "Voyage code three" → "voyage-code-3" (context)
- 05:00 "context bench" → "ContextBench" (description)
- 10:14 "23 and 1/2 per uh percent" kept as 23.5% (slide 02:32)
- 10:42 "shrink down these billion context windows into the right million" kept as heard (meaning: billions of tokens into the right million)

## Open Questions

- Process metrics, not outcomes: the talk reports file, line and symbol precision and recall but no task success, tokens or time per condition, so it does not show whether the precision gain changes results. The Braintrust eval found a tie on outcomes when vectors replaced grep ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]); here semantic search was added next to grep. Both are single small studies.
- Windowed reads alone move file precision from 65% to 81%, more than semantic search adds after them (81% to 87%). Inference: much of the waste is how Claude Code reads, not how it searches.
- The 8 and 7 "win" tasks are subsets of 50 chosen after the fact; how the remaining 35 behaved is not shown.
- Cursor's comment-injection is Rogut's belief, not a cited source.
