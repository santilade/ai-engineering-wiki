# LLM Wiki: Operating Instructions

This folder is a personal knowledge base that follows Andrej Karpathy's "LLM Wiki" pattern. It is opened in Obsidian as a vault. Obsidian is the viewer, Claude is the maintainer, and the wiki is the codebase. Knowledge is compiled once into linked pages and kept current, not re-derived from raw sources on every question.

## Layout

```
raw/                 Source material. Immutable. Read only.
raw/<line>/          One subfolder per line of investigation (for example raw/software-factories/).
raw/assets/          Images and attachments (Obsidian saves attachments here), in raw/assets/<line>/<source>/.
wiki/                Pages Claude writes and maintains.
wiki/sources/        One page per ingested source.
wiki/entities/       People, companies, organizations, products, tools.
wiki/concepts/       Ideas, methods, topics.
wiki/syntheses/      Analyses that combine several sources.
wiki/index.md        Catalog of every wiki page, one-line summary each.
wiki/log.md          Append-only history of every action.
outputs/             Answers and reports the user asks for that are not wiki pages.
.claude/commands/    Slash commands: /ingest, /query, /lint.
```

## Roles

- The user adds sources to `raw/` and asks questions.
- Claude writes and maintains everything in `wiki/` and writes requested reports to `outputs/`.
- Claude never edits, renames, moves or deletes anything in `raw/`. If a raw file looks wrong (bad encoding, truncated), tell the user.
- Exception: when the user points to files outside the vault (local folders, repositories, downloads), Claude copies them into `raw/<line>/` as a dated snapshot, then treats the copy as read only. For a repository or project, copy only the text that matters (markdown, docs, config; never secrets such as `.env`) and add a `SNAPSHOT.md` with the origin, commit and date. A newer snapshot goes in a new folder and supersedes the old one.

## Page format

Every page in `wiki/` (except `index.md` and `log.md`) starts with this YAML frontmatter:

```yaml
---
type: source | entity | concept | synthesis
created: YYYY-MM-DD
updated: YYYY-MM-DD
confidence: high | medium | low
status: current | superseded
sources: ["[[raw/...]]"]
related: []
supersedes: []
superseded_by: []
tags: []
---
```

Field rules:

- `type` matches the folder: `sources/` is `source`, `entities/` is `entity`, `concepts/` is `concept`, `syntheses/` is `synthesis`.
- `created` is set once. `updated` changes on every edit.
- `confidence`: `high` when a primary source or several agreeing sources support the page; `medium` when one secondary source supports it; `low` when it is inferred, speculative or unverified.
- `sources` lists the raw files behind the page as quoted wikilinks with the `raw/` path, for example `"[[raw/llm-wiki-pattern-notes]]"`. Markdown files have no extension in the link. Other files keep their extension: `"[[raw/paper.pdf]]"`.
- `related`, `supersedes`, `superseded_by` hold quoted wikilinks to wiki pages, for example `"[[Obsidian]]"` or `"[[LLM Wiki#Operations]]"`.
- `tags`: lowercase-hyphenated, no `#`, for example `[knowledge-management, llm]`. Tags go in frontmatter only, never inline in the body. Every page carries the tag of each line of investigation it belongs to (the `raw/<line>/` folder name, for example `software-factories`).
- Optional: `aliases: []` with synonyms and abbreviations (for example `[RAG]`). Obsidian uses aliases in link suggestions and search.
- Empty lists stay as `[]`. Never drop a field.

Body:

1. No H1 title (Obsidian shows the file name as the title).
2. A short summary first: one to three sentences.
3. Then the body in `##` sections.
4. Every factual claim cites its source with a wikilink at the end of the sentence or bullet, for example `([[2026-11-28 LLM Wiki Pattern]])`. Entity, concept and synthesis pages cite the source page in `wiki/sources/`. Source pages cite the raw file, for example `([[raw/llm-wiki-pattern-notes]])`. Use `[[Page#Heading]]` to cite a specific section.
5. A sub-bullet may use the citation of the bullet above it. It needs its own citation only if it comes from a different source.
6. Claude's own inferences that no source states are marked as such ("Inference:") and do not raise `confidence`.

Suggested sections:

- Source page: Summary, Key Points, Entities, Concepts, Notable Quotes (short), Open Questions.
- Entity page: Summary, Details, Relationships, Open Questions.
- Concept page: Summary, Explanation, Examples, Related Ideas, Open Questions.
- Synthesis page: Summary, Question, Analysis, Conclusion, Open Questions.

Drop sections that would be empty, except Open Questions when a contradiction exists.

## Linking rules (Obsidian-compatible)

- Link only with `[[Page Name]]` wikilinks. Never use `[text](path.md)` links to vault files.
- The link target must match an existing file name exactly, without `.md`. Wiki page names are unique across the vault, so plain names resolve. Use the `raw/` path form for raw files.
- Use `[[Page Name|alias]]` for different display text and `[[Page Name#Heading]]` for sections. The heading text must match exactly.
- Before creating a page, search for an existing page with a similar name, a synonym, an abbreviation or a different spelling: list `wiki/` file names, grep `aliases:` lines, and grep page bodies. If one exists, link to it (and add the new name to its `aliases`) instead of creating a duplicate.
- File names: Title Case, no special characters except hyphens and spaces (no `: / \ # ^ [ ] | ? * " < >`). Proper names keep their own spelling (for example `qmd`, `iPhone`). Source pages are named `YYYY-MM-DD Short Title`, where the date is the source's publication date if known, otherwise the ingest date.
- Typed relations go in frontmatter (`related`, `supersedes`, `superseded_by`, `sources`) as quoted wikilinks, so Obsidian counts them in backlinks and the graph.
- Links go both ways: when page A links to page B as a related page, add A to B's `related` list too. A source page links to every entity and concept it touches, and each of those pages cites the source page.
- `log.md` uses plain text page names, not wikilinks, so the log does not add backlinks.

## The vault owner's own projects are proofs of concept

The vault owner's projects (Kitchen Project, Factory Project, ai-code-review) are proofs of concept (POCs). None of the owner's decisions in them are final.

- Write a project decision as a POC choice with its date, for example "The factory POC uses a fixed worker pool (as of 2026-11-18)". Never write it as a settled design or a recommendation.
- A lesson from a POC is evidence from one experiment, not a general rule. Say what was measured and on what.
- Entity pages for these projects say in their summary that the project is a POC.
- When a later POC choice replaces an earlier one, apply the supersession rules below. Both choices stay visible as history.
- Tag these pages `poc`.

## Outdated or conflicting information

When new information contradicts an existing claim, do not delete the old claim.

- Whole page outdated: set the old page `status: superseded` and add `superseded_by: ["[[New Page]]"]`. On the new page add `supersedes: ["[[Old Page]]"]`. Add a callout at the top of the old page:
  `> [!warning] Superseded by [[New Page]] on YYYY-MM-DD.`
- One claim or section outdated: keep the old text and put a callout above it:
  `> [!warning] Superseded (YYYY-MM-DD): see [[New Source#Heading]].`
  Add `superseded_by: ["[[New Source#Heading]]"]` to the old page and `supersedes: ["[[Old Page#Heading]]"]` to the page with the new claim. The page `status` stays `current` because most of it is still valid. Write the current claim next to it, cited.
- Record each supersession in `log.md`.
- If it is unclear which claim is right, keep both claims with their citations, add the contradiction to an `## Open Questions` section on every affected page, lower `confidence` if needed, and tell the user.

## index.md

- One line per wiki page: `- [[Page Name]]: one-line summary`.
- Grouped by folder under `## Sources`, `## Entities`, `## Concepts`, `## Syntheses`, alphabetical within each group (sources sorted by date, newest first).
- Superseded pages stay listed, with `(superseded)` at the end of the line.
- Write `_None yet._` under an empty group.
- Update on every ingest and whenever a page is created, renamed or superseded.

## log.md

- Append-only. Never edit or delete earlier lines. Add new lines at the end.
- One line per action: `YYYY-MM-DD | ingest/query/lint | what changed`.
- Ingest lines always name the raw file or folder path, so `/ingest` can find unprocessed files. A logged folder covers every file under it:
  `2026-11-28 | ingest | raw/llm-wiki-pattern-notes.md: created 2026-11-28 LLM Wiki Pattern, LLM Wiki; updated Obsidian`
- Query lines name the question and any page saved. Lint lines give counts of issues found and fixed.

## Workflows

### Ingest

Triggered when the user adds a file to `raw/` or says "ingest X".

1. Read the full source. For images in `raw/assets/` that the source references, read the text first, then view the images.
2. Search the wiki for existing pages on every entity and concept the source mentions (see linking rules).
3. Create the source page in `wiki/sources/` (`YYYY-MM-DD Short Title`), citing the raw file.
4. Create or update every entity and concept page the source touches. Add new facts with citations to the source page. Update `updated` and `sources`. Do not create pages for passing mentions with no substance; mention them in plain text.
5. Check new claims against existing ones. Apply the rules for outdated or conflicting information.
6. Add links both ways (body links, `related`, citations).
7. Update `wiki/index.md`.
8. Append one line to `wiki/log.md`.
9. Tell the user what changed: pages created, pages updated, supersessions, contradictions, open questions.

### Query

Triggered when the user asks a question.

1. Read `wiki/index.md`.
2. Open the relevant pages and follow their links as needed.
3. Answer with wikilink citations to wiki pages.
4. Say clearly where the wiki has no information or only low-confidence information. Do not fill gaps from general knowledge without labeling it as such.
5. If the answer is worth keeping, offer to save it as a synthesis page in `wiki/syntheses/` (then update `index.md`, add links both ways). If the user asks for a report or file, write it to `outputs/` as `YYYY-MM-DD Title.md`.
6. Append one line to `wiki/log.md`.

### Lint

Triggered when the user says "lint".

Check for:

1. Broken wikilinks: targets with no matching file (body and frontmatter, including `#Heading` targets with no matching heading).
2. Orphan pages: no inbound links from any wiki page other than `index.md`.
3. Pages missing from `index.md`, and index entries with no file.
4. Near-duplicate page names: same name ignoring case, plural forms, abbreviations, synonyms, aliases.
5. Pages missing frontmatter fields or with invalid values (wrong `type` for the folder, bad dates, tags not lowercase-hyphenated, unquoted wikilinks in frontmatter).
6. Factual claims without a source citation (a sub-bullet under a cited bullet counts as cited).
7. Outdated claims: claims that newer sources contradict but are not marked superseded; `supersedes`/`superseded_by` that do not link both ways.
8. Unresolved contradictions: open questions that a later source may answer.
9. Markdown links `[text](file.md)` to vault files, inline `#tags`, file names that break the naming rules.
10. Concepts or entities mentioned on several pages that have no page of their own; data gaps worth a new source.

Fix the safe ones: broken links with an obvious target (case or spelling), missing reverse links, missing index entries, missing frontmatter fields with an obvious value, `updated` dates, markdown links that convert to wikilinks.

List the rest for the user to decide: merges, renames, deletions, contradictions, unsourced claims, new pages to create, sources to look for.

Append one line to `wiki/log.md`. Report: issues found, issues fixed, issues for the user.

## Scaling

`index.md` is the navigation layer while the wiki is small. When the wiki passes about 150 pages, suggest adding a local search tool such as qmd (https://github.com/tobi/qmd: BM25 and vector search over markdown, with a CLI and an MCP server) instead of relying on `index.md` alone.

## Obsidian notes

- `.obsidian/app.json` saves new attachments to `raw/assets/`, uses wikilinks, and updates links when files are renamed. Rename pages in Obsidian, not in the shell, so links stay updated.
- Useful plugins (optional): Obsidian Web Clipper (save web articles to `raw/`), Dataview (query frontmatter), Marp (slides from wiki content). Graph view shows hubs and orphans.
