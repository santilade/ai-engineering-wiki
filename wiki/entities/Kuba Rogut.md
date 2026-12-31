---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-06-03-benchmarking-semantic-code-retrieval-on-claude-code-kuba-rog]]", "[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]"]
related: ["[[turbopuffer]]", "[[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]", "[[2026-06-09 RAG Is Dead Right]]", "[[Agentic Search]]", "[[Cursor]]", "[[Claude Code]]"]
supersedes: []
superseded_by: []
tags: [retrieval, person]
aliases: [Kuba, rogutkuba]
---

Kuba Rogut is a Deployed Engineer at [[turbopuffer]] who gave two AI Engineer Europe 2026 talks arguing that coding agents should get semantic search next to grep: one reframing "RAG is dead" and one benchmarking semantic code retrieval on [[Claude Code]] ([[2026-06-09 RAG Is Dead Right]]; [[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]).

## Details

- "RAG is dead" posts attack a narrow RAG; retrieval is vector, BM25, grep, glob, regex and filters used in an agent loop, and "embeddings are cached compute" ([[2026-06-09 RAG Is Dead Right]]).
- Built turbogrep, a tree-sitter, voyage-code-3 and turbopuffer search CLI for Claude Code, and measured it on 50 ContextBench tasks: file precision 65% (raw) → 81% (50-line reads) → 87% (plus semantic search), with recall mixed by task type ([[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]).
- Explains his smaller gains than [[Cursor]]'s by tool familiarity: Claude Code is "built for just grepping" and treats the search tool as one more option ([[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]).

## Relationships

- Works at [[turbopuffer]], whose customer [[Cursor]] is his main example in both talks; his numbers and Cursor's are vendor-side ([[2026-06-09 RAG Is Dead Right]]).
- Position in [[Agentic Search]]: semantic search next to grep, against Boris Cherny's grep-only Claude Code ([[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]).
