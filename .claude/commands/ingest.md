---
description: Ingest a source from raw/ into the wiki (no argument: all unprocessed raw files)
argument-hint: "[raw/file-path]"
---

Run the **Ingest** workflow from CLAUDE.md.

Argument: `$ARGUMENTS`

- If a path inside `raw/` is given, ingest that file or folder.
- If the path is outside the vault, copy it into `raw/<line>/` first, following the snapshot rule in CLAUDE.md, then ingest the copy.
- If no path is given, list every file in `raw/` (recursive, excluding `raw/assets/` and dotfiles) whose path, or a parent folder's path, does not appear in an `ingest` line of `wiki/log.md`. Ingest each one in turn. If there are none, say so and stop.
- If the file already appears in an ingest line of `wiki/log.md`, ask the user before ingesting it again.

Follow every step of the workflow: source page, entity and concept pages, links both ways, supersession and contradiction rules, `wiki/index.md`, one `wiki/log.md` line per file. Never modify `raw/`.

End with a concise report per file: pages created, pages updated, supersessions, contradictions and open questions.
