---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]"]
related: ["[[LLM Wiki]]", "[[Andrej Karpathy]]", "[[Obsidian]]", "[[qmd]]", "[[Retrieval-Augmented Generation]]", "[[Memex]]"]
supersedes: []
superseded_by: []
tags: [knowledge-management, llm, personal-wiki]
---
Notes on [[Andrej Karpathy]]'s "LLM Wiki" idea file: an LLM builds and maintains a persistent, linked markdown wiki from immutable raw sources, as an alternative to [[Retrieval-Augmented Generation]] ([[raw/llm-wiki-pattern-notes]]).

## Key Points

- The gist is an "idea file" to paste into an LLM agent such as Claude Code or Codex, so the agent builds a concrete setup with the user. It is abstract on purpose ([[raw/llm-wiki-pattern-notes#The idea]]).
- RAG retrieves raw chunks and re-derives answers at query time. The [[LLM Wiki]] compiles knowledge once into linked pages and keeps it current ([[raw/llm-wiki-pattern-notes#The idea]]).
- The user curates sources and asks questions. The LLM summarizes, cross-references, files and does the bookkeeping ([[raw/llm-wiki-pattern-notes#The idea]]).
- Analogy: [[Obsidian]] is the IDE, the LLM is the programmer, the wiki is the codebase ([[raw/llm-wiki-pattern-notes#The idea]]).
- Three layers: raw sources (immutable), the wiki (LLM-owned), and a schema file such as CLAUDE.md or AGENTS.md ([[raw/llm-wiki-pattern-notes#Three layers]]).
- Three operations: ingest, query, lint. One ingest can touch 10-15 pages. Karpathy prefers ingesting one source at a time ([[raw/llm-wiki-pattern-notes#Three operations]]).
- Good query answers get filed back into the wiki so exploration compounds ([[raw/llm-wiki-pattern-notes#Three operations]]).
- `index.md` (catalog) and `log.md` (append-only history) are enough at about 100 sources and hundreds of pages, with no embedding-based RAG ([[raw/llm-wiki-pattern-notes#Index and log]]).
- [[qmd]] is the suggested search tool once the wiki outgrows the index ([[raw/llm-wiki-pattern-notes#Tools]]).
- People abandon wikis because maintenance grows faster than value; an LLM makes maintenance nearly free ([[raw/llm-wiki-pattern-notes#Why it works]]).
- Karpathy links the idea to the [[Memex]] ([[raw/llm-wiki-pattern-notes#Why it works]]).

## Entities

- [[Andrej Karpathy]]: author.
- [[Obsidian]]: viewer for the wiki.
- [[qmd]]: local markdown search engine.

## Concepts

- [[LLM Wiki]]
- [[Retrieval-Augmented Generation]]
- [[Memex]]

## Open Questions

- The notes give no publication date for the gist. The page name uses the ingest date.
