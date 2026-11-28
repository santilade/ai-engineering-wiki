---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]"]
related: ["[[LLM Wiki]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[Retrieval-Augmented Generation]]"]
supersedes: []
superseded_by: []
tags: [tool, search, markdown]
---
Local, on-device search engine for markdown files, suggested for an [[LLM Wiki]] that outgrows its index ([[2026-11-28 LLM Wiki Pattern]]).

## Details

- Hybrid BM25 and vector search with LLM re-ranking, all on-device ([[raw/llm-wiki-pattern-notes#Tools]]).
- Has a CLI and an MCP server, so an LLM agent can shell out to it or call it as a tool ([[raw/llm-wiki-pattern-notes#Tools]]).
- Project: https://github.com/tobi/qmd ([[raw/llm-wiki-pattern-notes#Tools]]).
