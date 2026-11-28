---
description: Answer a question from the wiki, with wikilink citations
argument-hint: "<question>"
---

Run the **Query** workflow from CLAUDE.md.

Question: `$ARGUMENTS`

If no question is given, ask the user for one and stop.

1. Read `wiki/index.md`, then open the relevant pages and follow their links.
2. Answer with `[[Page Name]]` citations.
3. Say where the wiki has no information or only low-confidence information. Label anything that comes from general knowledge, not the wiki.
4. If the answer is worth keeping, offer to save it as a synthesis page in `wiki/syntheses/`. If the user asked for a report or file, write it to `outputs/YYYY-MM-DD Title.md`.
5. Append one `query` line to `wiki/log.md`.
