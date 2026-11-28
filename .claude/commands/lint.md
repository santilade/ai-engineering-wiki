---
description: Health-check the wiki, fix safe issues, list the rest
---

Run the **Lint** workflow from CLAUDE.md over every page in `wiki/`.

Run all checks in the workflow. Use scripts or `grep`/`find` for the mechanical checks (broken links, orphans, index coverage, frontmatter fields, name rules), and read the pages for the judgment checks (unsourced claims, outdated claims, contradictions, near-duplicates, missing pages).

Fix the safe issues listed in CLAUDE.md. Do not merge, rename, delete or resolve contradictions without asking. Never modify `raw/`.

Append one `lint` line to `wiki/log.md`.

Report in three parts:
1. Fixed: each fix, with the page.
2. For you to decide: each issue, with the page and a suggested action.
3. Clean checks: the checks that found nothing.
