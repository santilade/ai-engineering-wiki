---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]"]
related: ["[[LLM Wiki]]", "[[qmd]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Jason Liu]]", "[[Memory Engineering]]", "[[2026-10-06 Cooking with Codex]]", "[[Charlie Guo]]", "[[2026-06-26 Turn 10994 Notes Into Memory]]", "[[2026-07-08 Building an ACP-Compatible Agent Live]]"]
supersedes: []
superseded_by: []
tags: [llm-wiki, knowledge-management, tools, software-factories]
aliases: []
---

Markdown note app used as the viewer for an [[LLM Wiki]]. In Karpathy's analogy, Obsidian is the IDE, the LLM is the programmer and the wiki is the codebase ([[2026-11-28 LLM Wiki Pattern]]).

## Details

- Graph view shows hub pages and orphan pages ([[2026-11-28 LLM Wiki Pattern]]).
- The Web Clipper turns web articles into markdown files for the raw sources folder ([[2026-11-28 LLM Wiki Pattern]]).
- Setting the attachment folder to `raw/assets/` stores images locally next to the sources ([[2026-11-28 LLM Wiki Pattern]]).
- The Dataview plugin queries YAML frontmatter, and Marp makes slides from markdown ([[2026-11-28 LLM Wiki Pattern]]).
- [[Jason Liu]] ([[OpenAI]]) still uses Obsidian alongside his agent-maintained personal monorepo vault "because I still want to sort of like keep track of everything", and connects it to [[Codex]] as a plugin ([[2026-07-24 Setting Yourself Up for Success]]).
- Iusztin and Bouchard (June 2026) use Obsidian as the viewer and store for an agent-maintained research wiki and as an immutable PARA snapshot of personal notes; Bouchard moved meeting recaps, highlights and agent skills into it as "just a file hierarchy, shared across devices" ([[2026-06-26 Turn 10994 Notes Into Memory]]).
- Obsidian is listed among the 40+ [[Agent Client Protocol]] clients, so ACP agents can run inside it (Zed slide, April 2026) ([[2026-07-08 Building an ACP-Compatible Agent Live]]).

## Relationships

- [[qmd]] adds search over the same markdown files once the wiki outgrows its index ([[2026-11-28 LLM Wiki Pattern]]).
- This vault is opened in Obsidian. Inference from the vault's own setup.
- [[Charlie Guo]] ([[OpenAI]], June 2026) runs a [[Codex]] heartbeat that reads Slack, email and Linear and keeps daily notes and workstream notes in a local Obsidian vault current, so he can ask what changed since he last checked in ([[2026-10-06 Cooking with Codex]]).
