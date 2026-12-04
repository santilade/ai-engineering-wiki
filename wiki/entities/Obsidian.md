---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]"]
related: ["[[LLM Wiki]]", "[[qmd]]", "[[2026-11-28 LLM Wiki Pattern]]"]
supersedes: []
superseded_by: []
tags: [llm-wiki, knowledge-management, tools]
aliases: []
---

Markdown note app used as the viewer for an [[LLM Wiki]]. In Karpathy's analogy, Obsidian is the IDE, the LLM is the programmer and the wiki is the codebase ([[2026-11-28 LLM Wiki Pattern]]).

## Details

- Graph view shows hub pages and orphan pages ([[2026-11-28 LLM Wiki Pattern]]).
- The Web Clipper turns web articles into markdown files for the raw sources folder ([[2026-11-28 LLM Wiki Pattern]]).
- Setting the attachment folder to `raw/assets/` stores images locally next to the sources ([[2026-11-28 LLM Wiki Pattern]]).
- The Dataview plugin queries YAML frontmatter, and Marp makes slides from markdown ([[2026-11-28 LLM Wiki Pattern]]).

## Relationships

- [[qmd]] adds search over the same markdown files once the wiki outgrows its index ([[2026-11-28 LLM Wiki Pattern]]).
- This vault is opened in Obsidian. Inference from the vault's own setup.
