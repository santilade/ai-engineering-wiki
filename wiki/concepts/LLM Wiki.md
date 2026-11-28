---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/mattpocock-skills/README]]"]
related: ["[[2026-11-28 LLM Wiki Pattern]]", "[[Andrej Karpathy]]", "[[Obsidian]]", "[[qmd]]", "[[Retrieval-Augmented Generation]]", "[[Memex]]", "[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[2026-11-27 Matt Pocock Skills Repo]]"]
supersedes: []
superseded_by: []
tags: [knowledge-management, llm, personal-wiki, software-factories]
aliases: [LLM Wiki Pattern]
---
A pattern where an LLM builds and maintains a persistent, linked markdown wiki from immutable raw sources, so knowledge is compiled once and kept current ([[2026-11-28 LLM Wiki Pattern]]).

## Explanation

- Proposed by [[Andrej Karpathy]] as an alternative to [[Retrieval-Augmented Generation]], which re-derives answers from raw chunks on every query ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- The human curates sources and asks questions; the LLM writes and maintains every page ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- [[Obsidian]] is the viewer: "Obsidian is the IDE, the LLM is the programmer, the wiki is the codebase" ([[2026-11-28 LLM Wiki Pattern#Key Points]]).

## Layers

- Raw sources: immutable; the LLM reads them and never edits them ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- The wiki: LLM-owned markdown pages ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- The schema: an instruction file (CLAUDE.md, AGENTS.md) that the human and the LLM evolve together ([[2026-11-28 LLM Wiki Pattern#Key Points]]).

## Operations

- Ingest: summarize a source, update entity and concept pages, update the index, append to the log. One source can touch 10-15 pages ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- Query: read the index, open pages, answer with citations, file good answers back into the wiki ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- Lint: check for contradictions, stale claims, orphans, missing pages and missing cross-references ([[raw/llm-wiki-pattern-notes#Three operations]]).

## Scaling

- An index file is enough at about 100 sources and hundreds of pages. Beyond that, a search tool such as [[qmd]] helps ([[2026-11-28 LLM Wiki Pattern#Key Points]]).

## Agent memory use

- [[Matt Pocock]]'s in-progress `chief-of-staff` skill uses the pattern as agent memory: it delegates work to fresh background subagents and remembers in a wiki of interlinked markdown pages with `index.md` and ingest, query and lint operations; the changelog calls it "an LLM wiki" ([[2026-11-27 Matt Pocock Skills Repo#Chief of staff (in-progress skill)]]).
- That wiki is "a historical record": every claim is dated, claims about code cite a commit, and a change adds a new claim and marks the old one superseded ([[2026-11-27 Matt Pocock Skills Repo#Chief of staff (in-progress skill)]]). Inference: this matches the supersede-not-delete rule of this vault's own schema.
- The skill is in progress (beta, not in the plugin) and "can change or disappear without warning" ([[2026-11-27 Matt Pocock Skills Repo#Open Questions]]).

## Related Ideas

- [[Memex]]: Karpathy names it as the idea's ancestor ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
