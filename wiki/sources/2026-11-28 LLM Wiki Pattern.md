---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]"]
related: ["[[LLM Wiki]]", "[[Andrej Karpathy]]", "[[Retrieval-Augmented Generation]]", "[[Obsidian]]", "[[qmd]]", "[[Claude Code]]", "[[Codex]]", "[[Agent Instruction Files]]", "[[Hybrid Search]]"]
supersedes: []
superseded_by: []
tags: [knowledge-management, llm, llm-wiki]
---

Notes, read on 2026-11-28, on [[Andrej Karpathy]]'s "LLM Wiki" idea file (a GitHub gist). The idea: an LLM agent builds and maintains a persistent, linked markdown wiki between the user and the raw sources, so knowledge is compiled once and kept current instead of re-derived at every query ([[raw/llm-wiki-pattern-notes]]).

## Summary

- Origin: a gist by Andrej Karpathy, https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f. The notes do not give the gist's publication date ([[raw/llm-wiki-pattern-notes]]).
- The gist is an "idea file": text meant to be pasted into an LLM agent (Claude Code, Codex and similar) so that the agent builds a concrete setup together with the user. It stays abstract on purpose ([[raw/llm-wiki-pattern-notes]]).
- The [[LLM Wiki]] is positioned as an alternative to [[Retrieval-Augmented Generation]] ([[raw/llm-wiki-pattern-notes]]).

## Key Points

### LLM Wiki compared with RAG

- RAG retrieves raw chunks at query time and re-derives the answer every time ([[raw/llm-wiki-pattern-notes]]).
- In the LLM Wiki, the LLM builds and maintains a linked markdown wiki that sits between the user and the raw sources. Knowledge is compiled once and kept current ([[raw/llm-wiki-pattern-notes]]).
- Division of work: the user curates sources and asks questions. The LLM does the summarizing, cross-referencing, filing and bookkeeping. The user rarely writes the wiki ([[raw/llm-wiki-pattern-notes]]).
- Analogy: [[Obsidian]] is the IDE, the LLM is the programmer, the wiki is the codebase ([[raw/llm-wiki-pattern-notes]]).

### Three layers

1. Raw sources: immutable documents. The LLM reads them and never edits them ([[raw/llm-wiki-pattern-notes]]).
2. The wiki: LLM-generated markdown pages (summaries, entities, concepts, syntheses). The LLM owns it ([[raw/llm-wiki-pattern-notes]]).
3. The schema: an instruction file such as CLAUDE.md or AGENTS.md that defines structure, conventions and workflows. The user and the LLM evolve it over time ([[raw/llm-wiki-pattern-notes]]).

### Three operations

- Ingest: add a source; the LLM writes a summary page, updates related entity and concept pages, updates the index and appends to the log. One source can touch 10 to 15 pages. Karpathy prefers to ingest one source at a time and stay involved ([[raw/llm-wiki-pattern-notes]]).
- Query: the LLM reads the index, opens relevant pages and answers with citations. Good answers are filed back into the wiki, so exploration compounds ([[raw/llm-wiki-pattern-notes]]).
- Lint: a periodic health check for contradictions, stale claims, orphan pages, missing pages and missing cross-references ([[raw/llm-wiki-pattern-notes]]).

### Index and log

- `index.md` is a catalog of every page with a one-line summary. It works at moderate scale (about 100 sources, hundreds of pages) without embedding-based RAG ([[raw/llm-wiki-pattern-notes]]).
- `log.md` is a chronological, append-only record of ingests, queries and lint passes. A consistent line prefix makes it greppable ([[raw/llm-wiki-pattern-notes]]).

### Tools

- [[Obsidian]] is the viewer. Graph view shows hubs and orphans. Web Clipper turns articles into markdown. The attachment folder is set to `raw/assets/` so images are stored locally. Dataview can query YAML frontmatter. Marp makes slides ([[raw/llm-wiki-pattern-notes]]).
- [[qmd]] (https://github.com/tobi/qmd) is a local markdown search engine: hybrid BM25 and vector search with LLM re-ranking, on-device, with a CLI and an MCP server. It is recommended once the wiki outgrows the index file ([[raw/llm-wiki-pattern-notes]]).
- The wiki is a git repository of markdown files, so history and branching come free ([[raw/llm-wiki-pattern-notes]]).

### Why it works

- People abandon wikis because maintenance grows faster than value. An LLM makes maintenance nearly free ([[raw/llm-wiki-pattern-notes]]).
- Karpathy links the idea to Vannevar Bush's Memex (1945): a personal, curated store of documents with associative trails between them ([[raw/llm-wiki-pattern-notes]]).

## Entities

- [[Andrej Karpathy]]: author of the idea file ([[raw/llm-wiki-pattern-notes]]).
- [[Obsidian]]: the viewer ("the IDE") for the wiki ([[raw/llm-wiki-pattern-notes]]).
- [[qmd]]: local hybrid search engine for markdown, for when the index is not enough ([[raw/llm-wiki-pattern-notes]]).
- Passing mentions: Claude Code and Codex (agents that can receive the idea file), Vannevar Bush (author of the Memex idea), Obsidian Web Clipper, Dataview and Marp (Obsidian plugins) ([[raw/llm-wiki-pattern-notes]]).

## Concepts

- [[LLM Wiki]]: the pattern itself ([[raw/llm-wiki-pattern-notes]]).
- [[Retrieval-Augmented Generation]]: the query-time retrieval approach the pattern replaces at moderate scale ([[raw/llm-wiki-pattern-notes]]).
- Memex: the 1945 precursor Karpathy cites ([[raw/llm-wiki-pattern-notes]]).

## Notable Quotes

- "Obsidian is the IDE, the LLM is the programmer, the wiki is the codebase" (paraphrase in the notes) ([[raw/llm-wiki-pattern-notes]]).

## Open Questions

- The notes are a secondary summary of the gist. The gist's publication date and exact wording are not in the vault ([[raw/llm-wiki-pattern-notes]]).
