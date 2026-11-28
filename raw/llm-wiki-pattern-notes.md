# Notes: Karpathy's "LLM Wiki" idea file

Source: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
Author: Andrej Karpathy
Read on: 2026-11-28

## The idea

- An "idea file" meant to be pasted into an LLM agent (Claude Code, Codex, etc.) so the agent builds a concrete setup with you. It stays abstract on purpose.
- Alternative to RAG. RAG retrieves raw chunks at query time and re-derives answers every time. The LLM Wiki has the LLM build and maintain a persistent, linked markdown wiki between you and the raw sources. Knowledge is compiled once and kept current.
- You curate sources and ask questions. The LLM does the summarizing, cross-referencing, filing and bookkeeping. You rarely write the wiki yourself.
- Analogy: Obsidian is the IDE, the LLM is the programmer, the wiki is the codebase.

## Three layers

1. Raw sources: immutable source documents. The LLM reads them, never edits them.
2. The wiki: LLM-generated markdown pages (summaries, entities, concepts, syntheses). The LLM owns it.
3. The schema: an instruction file such as CLAUDE.md or AGENTS.md that defines structure, conventions and workflows. You and the LLM evolve it over time.

## Three operations

- Ingest: add a source, the LLM writes a summary page, updates related entity and concept pages, updates the index and appends to the log. One source can touch 10-15 pages. Karpathy prefers ingesting one source at a time and staying involved.
- Query: the LLM reads the index, opens relevant pages and answers with citations. Good answers get filed back into the wiki so exploration compounds.
- Lint: periodic health check for contradictions, stale claims, orphan pages, missing pages and missing cross-references.

## Index and log

- index.md: catalog of every page with a one-line summary. Works at moderate scale (about 100 sources, hundreds of pages) without embedding-based RAG.
- log.md: chronological, append-only record of ingests, queries and lint passes. A consistent line prefix makes it greppable.

## Tools

- Obsidian: viewer for the wiki. Graph view shows hubs and orphans. Web Clipper turns articles into markdown. Set the attachment folder to raw/assets/ so images are stored locally. Dataview can query YAML frontmatter. Marp makes slides.
- qmd (https://github.com/tobi/qmd): local markdown search engine, hybrid BM25 and vector search with LLM re-ranking, on-device. Has a CLI and an MCP server. Recommended once the wiki outgrows the index file.
- The wiki is a git repo of markdown files, so you get history and branching for free.

## Why it works

- People abandon wikis because maintenance grows faster than value. An LLM makes maintenance nearly free.
- Karpathy links the idea to Vannevar Bush's Memex (1945): a personal, curated store of documents with associative trails between them.
