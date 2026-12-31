---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]"]
related: ["[[LLM Wiki]]", "[[Memory Engineering]]", "[[Progressive Disclosure]]", "[[Retrieval-Augmented Generation]]", "[[Multi-Agent Systems]]", "[[Agent Skills]]", "[[Obsidian]]", "[[Token Efficiency]]", "[[OpenCode]]", "[[Pi Coding Agent]]", "[[Hermes Agent]]"]
supersedes: []
superseded_by: []
tags: [software-factories, retrieval, memory, llm-wiki, knowledge-management]
---

A 39-minute recorded workshop by Paul Iusztin (founder of Decoding AI, co-author of the LLM Engineer's Handbook) and Louis-François Bouchard (co-founder and CTO of Towards AI) for AI Engineer World's Fair 2026 (posted 26 June 2026). Their "AI research OS" turns a second brain (about 5,000 Obsidian notes plus 5,000 in Readwise, growing about 250 files a month) into agent memory through three versions: a deep-research loop producing a static research.md, the same loop aimed at personal sources, and finally deep research plus an LLM knowledge base (raw files, a YAML index, an LLM-written wiki and a log) queried by reading index, then summaries, then derivatives, then raw sources. Plain files, no vector or graph database. Open source as Claude Code and Codex skills ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]). Video: https://www.youtube.com/watch?v=ZRM_TfEZcIo; code: https://github.com/iusztinpaul/ai-research-os-workshop

## Key Points

### Why build one

- The problem: a reading list is "a graveyard"; when starting an article, project or feature they cannot recall or find the high-signal notes, and they want answers anchored in their own notes and views (00:00–01:32) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-00-20.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-01-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-01-44.jpg]]

- Which tool when: a quick question goes to Google or a chatbot; a one-off change or article to Codex or Claude Code; research that must stick and be built on needs memory. NotebookLM is powerful but not owned, not agent-native and weak for code; a RAG pipeline with a vector database suits products but needs infrastructure and is hard to inspect and edit by hand (03:31–07:08) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]). See [[Retrieval-Augmented Generation]].
- "Every research session starts from zero": give Codex links, repos, PDFs and videos and the next session you paste it all again; "Research doesn't need more context. It needs memory and context management (and personality)": not "can it answer once?" but "can it maintain research state over time?" (07:44–09:16) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]). See [[Memory Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-08-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-09-02.jpg]]

- Plain files as the memory layer (slide): `research-<topic>/` with `raw/` (immutable copies of every source), `index.yaml` (machine-readable catalog), `index.md` (human navigation), `wiki/` (synthesized knowledge) and `log.md` (append-only history). "The file system (your notes!!) becomes the memory. The agent becomes the operator on top of it." Bouchard moved years of notes, Granola meeting recaps, highlights and even his agent skills into Obsidian, "just a file hierarchy, shared across devices" (09:16–11:02) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]). See [[LLM Wiki]] and [[Obsidian]].

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-09-38.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-10-56.jpg]]

- The repo's skills: `/research` (init a topic, append sources, query the wiki), `/research-lint` (catch contradictions, orphans, broken links), `/research-render` (briefs, charts, slides), `/research-distill` (compress it all into one research.md); connectors for Obsidian, Readwise, NotebookLM, GitHub, YouTube transcripts and web links (11:02–12:28) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]). See [[Agent Skills]].

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-11-22.jpg]]

### Three versions

- v1, a topic in and research.md out: scrape hand-picked "golden links" as seed context; an orchestrator writes questions, one agent per question queries Google through Gemini grounding and summarizes each link, the orchestrator aggregates to protect its context; three rounds of six queries yield 40–50 links; rank each source against the topic, fully scrape only the top K and keep summaries for the rest; compile one flat file. It produced 35 course lessons quickly (12:58–15:45) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]). See [[Multi-Agent Systems]].

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-15-20.jpg]]

- v2, the same loop aimed at the second brain (Obsidian, Readwise, NotebookLM, GitHub, Gemini Deep Research) plus the web: the curated notes replace the golden links, so the input is only a topic. Still a static pile: a follow-up question or stale fact means rerunning an expensive loop from scratch (15:45–18:28) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-16-56.jpg]]

- v3, deep research plus an LLM knowledge base: sources in (including custom URLs parsed with Bright Data), each stored as an individual raw file, indexed, with a wiki generated on top (18:28–19:31) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).
- "Forget the infrastructure you think you need. No vector database. No knowledge graph. No semantic search. No text search." The agent reads `index.yaml` first (catalog plus per-source summaries and metadata: origin, title, authors, publication date); "the index is the retrieval layer" (19:31–21:26) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-19-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-21-02.jpg]]

- The wiki holds LLM-written derivatives: sources (an expanded executive summary per source, computed once at ingest), concepts, entities, comparisons, notes, repos, open questions, overview and synthesis, viewable as an Obsidian graph (21:26–22:49) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-21-26.jpg]]

- Querying is tiered so the context window "stays small": index summary, then the source wiki page, then wiki derivatives, and the raw source only if needed (22:49–23:46) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]). See [[Progressive Disclosure]] and [[Token Efficiency]].

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-23-46.jpg]]

- "Every question leaves a trace": a question can create a new concept, note or comparison page and is logged, so the wiki grows from conversations as well as from ingests and research rounds (24:01–25:01) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-24-42.jpg]]

### Scoping

- One immutable PARA snapshot (Tiago Forte's projects, areas, resources, archive): the Obsidian vault is personal notes "a LLM never touches"; each project (an article, a video, slides, a book, a course, a codebase) gets its own scoped wiki, filled by deep research over the snapshot or by ingesting repos, articles and notes. "The project is the work, and your second brain is the research" (25:01–27:04) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-25-38.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-26-16.jpg]]

### Demos

- Packaged as a Claude Code plugin. Demo 1: a brain dump plus known references on agentic harness engineering, research depth light (one round of three queries), fast (two rounds) or deep; light takes 10–20 minutes over Obsidian, Readwise and NotebookLM. The wiki gets comparisons (agentic RAG vs file systems; compaction vs recursive language models) and concept pages such as agent loop (27:04–31:58) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-27-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-31-14.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-31-52.jpg]]

- Demo 2: ingest three open-source harness repos ([[OpenCode]], [[Pi Coding Agent|Pi]], [[Hermes Agent]]) with no deep research; the agent clones them, writes per-repo notes on architecture, sub-agents, memory and the permission flow, then cross-repo comparisons, "useful if you want to write your own harness". Demo 3: ingest three web links with only git and curl, then ask a question (how remote sandboxing plugs into the harness) that updates the wiki (31:58–36:50) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-33-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-34-06.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-34-20.jpg]]

### Limits and next steps

- More connectors (Google Drive, Notion, Slack); no way yet to tell outdated, weak or strong sources apart; stronger linting, better memory compaction ("very complicated in general to manage memory correctly") and better source provenance to rank and trust sources (36:50–38:45) ([[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]).

## Entities

- [[Obsidian]], [[OpenCode]], [[Pi Coding Agent]], [[Hermes Agent]]. Paul Iusztin, Louis-François Bouchard, Decoding AI, Towards AI, NotebookLM, Readwise, Granola, Bright Data: no pages.

## Concepts

- [[LLM Wiki]], [[Memory Engineering]], [[Progressive Disclosure]], [[Token Efficiency]], [[Retrieval-Augmented Generation]], [[Multi-Agent Systems]], [[Agent Skills]].

## Notable Quotes

- "The file system (your notes!!) becomes the memory. The agent becomes the operator on top of it" (slide, 09:38).
- "Research doesn't need more context. It needs memory and context management" (slide, 09:02).
- "The project is the work, and your second brain is the research" (26:41).

## Transcript Corrections

- 00:38, 07:44, 08:02 "Codex Cloud", "Cloud Code", "Cloud", "cloud plugins", "Cloud Coder" → Codex, Claude Code, Claude (VOCABULARY.md)
- 01:44 "Paul Yushin" → Paul Iusztin (description)
- 01:44 "LM Engineers Handbook" → LLM Engineer's Handbook (slide)
- 02:05 "Luis François Bouchard" → Louis-François Bouchard (description; slide)
- 02:12 "Building AI systems for production" → Building LLMs for Production (slide; description)
- 05:18, 27:18 "Notebook LM", "notebook elements" → NotebookLM (slide)
- 19:04 "a Bright Data" → Bright Data (context)
- 30:10, 33:33 "open core repositories", "closed code" → OpenCode, Claude Code (slides; context; Inference)
- 31:14 "adjective rag" → agentic RAG (context)
- 01:18 "my personal faith" [?]: possibly "personal views"; unclear

## Open Questions

- The design is the [[LLM Wiki]] pattern (raw, index, wiki, log, lint), though the talk calls it an "LLM knowledge base" and never names its origin.
- Scale: the index-first design works on per-project wikis of tens of sources (the demo index lists 10 sources and 38 wiki pages), not on the 10,000-note vault itself, which stays an immutable snapshot reached only through deep research; that partly answers the LLM Wiki question of when an index stops working.
- Source authority and provenance are listed as open weaknesses, matching Chalef's critique of file memory on [[Memory Engineering]].
