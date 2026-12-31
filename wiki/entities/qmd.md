---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]"]
related: ["[[LLM Wiki]]", "[[Obsidian]]", "[[Retrieval-Augmented Generation]]", "[[Model Context Protocol]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[Retrieval Engineering]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[Hybrid Search]]"]
supersedes: []
superseded_by: []
tags: [llm-wiki, knowledge-management, tools, retrieval]
aliases: []
---

Local, on-device search engine for markdown files by tobi (https://github.com/tobi/qmd), recommended for an [[LLM Wiki]] that outgrows its index file ([[2026-11-28 LLM Wiki Pattern]]).

## Details

- Hybrid search: BM25 keyword search plus vector search, with LLM re-ranking, all on-device ([[2026-11-28 LLM Wiki Pattern]]).
- Has a CLI and an MCP server, so an agent can call it as a tool ([[2026-11-28 LLM Wiki Pattern]]; see [[Model Context Protocol]]).
- Recommended once the wiki outgrows `index.md` (about 100 sources and hundreds of pages) ([[2026-11-28 LLM Wiki Pattern]]).

## Relationships

- An instance of [[Hybrid Search]]: lexical BM25 and vector retrieval fused and reranked ([[2026-11-28 LLM Wiki Pattern]]).
- It is a retrieval layer over compiled wiki pages, not over raw chunks, so it combines the [[LLM Wiki]] with [[Retrieval-Augmented Generation]]. Inference.
- Works next to [[Obsidian]] on the same markdown files ([[2026-11-28 LLM Wiki Pattern]]).
