# AI Engineering Wiki

A personal knowledge base on AI engineering, built with Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern.

I collect sources (blog posts, talks, docs, repositories, my own notes). An LLM agent (Claude Code) reads them and compiles them into a linked markdown wiki that I browse in [Obsidian](https://obsidian.md). The knowledge is compiled once and kept current. It is not re-derived from raw chunks for each question, as RAG does.

> Obsidian is the IDE, the LLM is the programmer, the wiki is the codebase.

## What is in it

The main line of investigation is **software factories**: how to make LLM coding agents reliable and how to scale them from one assistant to a factory of agents. Topics:

- **AI engineering disciplines**: prompt, context, tools, memory, loop, harness, validation, graph, orchestration, ontology and evaluation engineering.
- **Agent harnesses and loops**: Claude Code, Codex, Cursor, Ralph loops, long-running agents, compaction, sandboxing, permissions.
- **Skills and specs**: agent skill packs (Matt Pocock Skills, pstack, Addy Osmani Agent Skills, Superpowers) and spec-driven development (OpenSpec, Spec Kit, Kiro).
- **Verification and evals**: agent verification, code review agents, evals for agents, benchmarks.
- **Software factories**: Warp Factories, Insight Helios, StrongDM, Stripe Minions, and the counter-argument that the bitter lesson makes them obsolete.

Size at the time of writing: about 40 source pages, 60 entity pages, 95 concept pages and 3 synthesis pages.

## Layout

```
raw/                 Source material. Immutable. The agent reads it, never edits it.
raw/<line>/          One folder per line of investigation (for example raw/software-factories/).
raw/assets/          Images and attachments.
wiki/sources/        One page per ingested source.
wiki/entities/       People, companies, products, tools.
wiki/concepts/       Ideas, methods, topics.
wiki/syntheses/      Analyses that combine several sources.
wiki/index.md        Catalog of every page, with a one-line summary each.
wiki/log.md          Append-only history of every ingest, query and lint.
outputs/             Reports and answers that are not wiki pages.
CLAUDE.md            The schema: page format, linking rules, workflows.
marks/               Highlights from the video watch UI (one JSON file per video).
VOCABULARY.md        Terms speech-to-text gets wrong; grows with every transcript ingest.
tools/               Helper tools for adding sources (tools/video2raw: video -> transcript + key frames).
.claude/commands/    Slash commands: /ingest, /query, /lint.
.claude/skills/      Skills: video (/video, or paste a video link).
```

## How it works

Three layers:

1. **Raw sources** in `raw/`. I add them; nobody edits them after that.
2. **The wiki** in `wiki/`. The agent writes and maintains every page.
3. **The schema** in `CLAUDE.md`. It tells the agent how to structure pages, cite sources, link pages and handle outdated or conflicting claims. The agent and I change it as the wiki grows.

Three operations, run as Claude Code slash commands:

- `/ingest`: read a new source, write its source page, create or update every entity and concept page it touches, update the index and the log. One source often touches 10 or more pages.
- `/query`: answer a question from the wiki with wikilink citations. Answers worth keeping become synthesis pages, so exploration compounds.
- `/video <url>`: capture a video (YouTube or any site yt-dlp supports) as a raw source, with a timestamped transcript and key frames, then ingest it. To mark things while you watch, ask Claude to open the watch UI first (`video2raw watch <url>`): `H` highlights transcript text, `S` picks an exact frame, `N` adds a note. Highlights can also be typed: `/video <url> slide at 12:34, quote at 20:10`. See `tools/video2raw/README.md`.
- `/lint`: health check for broken links, orphan pages, missing index entries, unsourced claims, stale claims and contradictions.

## Conventions

- Every page has YAML frontmatter: `type`, `created`, `updated`, `confidence`, `status`, `sources`, `related`, `supersedes`, `superseded_by`, `tags`.
- Every factual claim cites its source with a `[[wikilink]]`. Inferences that no source states are marked "Inference:".
- Old claims are never deleted. When a newer source contradicts a claim, the old claim gets a "Superseded" callout and a link to the new one.
- My own projects (Kitchen Project, Factory Project, ai-code-review) are proofs of concept. The wiki records their decisions as dated POC choices, not as recommendations.

## Use it

1. Clone the repository and open the folder as a vault in Obsidian.
2. Start at `wiki/index.md`, or open the graph view to see the hubs.
3. To extend it, add a source to `raw/<line>/`, open Claude Code in the folder and run `/ingest`.
