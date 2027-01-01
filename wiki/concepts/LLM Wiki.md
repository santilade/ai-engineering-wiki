---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]", "[[raw/software-factories/ai-engineer/2026-11-09-i-let-agents-refactor-my-codebase-for-3-weeks-then-i-read-th]]", "[[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]", "[[raw/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]"]
related: ["[[Andrej Karpathy]]", "[[Retrieval-Augmented Generation]]", "[[Obsidian]]", "[[qmd]]", "[[Memory Engineering]]", "[[Offline Memory Consolidation]]", "[[Agent Instruction Files]]", "[[Context Engineering]]", "[[Progressive Disclosure]]", "[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Jason Liu]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-04-17 State of the Claw]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[Retrieval Engineering]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]", "[[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]", "[[2026-06-26 Turn 10994 Notes Into Memory]]", "[[2026-12-03 From Filesystems to Databases]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]"]
supersedes: []
superseded_by: []
tags: [llm-wiki, knowledge-management, llm, software-factories, retrieval, enterprise]
aliases: [LLM Wiki Pattern, Karpathy LLM Wiki, Agent Wiki]
---

A pattern from [[Andrej Karpathy]] in which an LLM agent builds and maintains a persistent, linked markdown wiki between the user and the raw sources, so knowledge is compiled once and kept current instead of re-derived at every query ([[2026-11-28 LLM Wiki Pattern]]). [[Matt Pocock]]'s chief-of-staff skill uses the same pattern as agent memory ([[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

- Origin: Karpathy's "idea file", a GitHub gist meant to be pasted into an LLM agent (Claude Code, Codex) so it builds a concrete setup with the user. It stays abstract on purpose ([[2026-11-28 LLM Wiki Pattern]]).
- An alternative to [[Retrieval-Augmented Generation]]: RAG retrieves raw chunks and re-derives the answer at every query; the LLM Wiki compiles knowledge once into linked pages ([[2026-11-28 LLM Wiki Pattern]]).
- Roles: the user curates sources and asks questions; the LLM summarizes, cross-references, files and keeps the books. The user rarely writes the wiki ([[2026-11-28 LLM Wiki Pattern]]).
- Analogy: [[Obsidian]] is the IDE, the LLM is the programmer, the wiki is the codebase ([[2026-11-28 LLM Wiki Pattern]]).
- Why it works: people abandon wikis because maintenance grows faster than value, and an LLM makes maintenance nearly free ([[2026-11-28 LLM Wiki Pattern]]).
- Karpathy links it to Vannevar Bush's Memex (1945), a personal store of documents with associative trails ([[2026-11-28 LLM Wiki Pattern]]).

### Three layers

1. Raw sources: immutable; the LLM reads them and never edits them. ([[2026-11-28 LLM Wiki Pattern]])
2. The wiki: LLM-owned markdown pages (summaries, entities, concepts, syntheses). ([[2026-11-28 LLM Wiki Pattern]])
3. The schema: an instruction file such as CLAUDE.md or AGENTS.md (see [[Agent Instruction Files]]) that defines structure, conventions and workflows; the user and the LLM evolve it together. ([[2026-11-28 LLM Wiki Pattern]])

([[2026-11-28 LLM Wiki Pattern]])

### Three operations

- Ingest: write a summary page, update every related entity and concept page, update the index and append to the log. One source can touch 10 to 15 pages ([[2026-11-28 LLM Wiki Pattern]]).
- Query: read the index, open the relevant pages, answer with citations, and file good answers back so exploration compounds ([[2026-11-28 LLM Wiki Pattern]]).
- Lint: a periodic check for contradictions, stale claims, orphan pages, missing pages and missing cross-references ([[2026-11-28 LLM Wiki Pattern]]).

### Index, log and tools

- `index.md` lists every page with a one-line summary and works without embedding RAG up to about 100 sources and hundreds of pages. `log.md` is an append-only record with a greppable line prefix ([[2026-11-28 LLM Wiki Pattern]]).
- The wiki is a git repository of markdown, so history and branching come free ([[2026-11-28 LLM Wiki Pattern]]).
- [[qmd]] is recommended once the wiki outgrows its index ([[2026-11-28 LLM Wiki Pattern]]).

## Examples

- Pocock's chief-of-staff skill keeps its memory in a wiki: an `index.md` with one line per page, one page per thing (decision, recurring problem, subsystem, user preference), sources cited and never copied or edited. It uses the same three operations, and it looks for a shared wiki that the user or other agents already keep before creating its own ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock adds "write history, not the present": date every claim, cite the commit a code claim was true at, never write a bare "currently", and supersede rather than overwrite ([[2026-11-27 Matt Pocock Skills Repository]]).
- Anthropic's memory research counts linked wikis as "memory representations". On a ~350,000-file corpus, wiki plus search reached 61% of graded criteria vs 53% for search alone, saving ~20,000 tokens per question; on legal multi-document questions the wiki scored 87% vs 73% for search, with no clear gain on single-document tasks ([[2026-11-30 Memory Engineering Research]]).
- Failure modes from the same research: several agents writing to one page lose facts (one writer per page fixed this), and one wiki grew to 1.77x its source corpus with unlinked pages ([[2026-11-30 Memory Engineering Research]]).
- Inference: this vault follows the pattern (a CLAUDE.md schema, `raw/`, `wiki/`, `index.md`, `log.md`).
- Inference: [[Jason Liu]]'s personal monorepo is a close cousin: an agent maintains project and people pages from email, Slack and meetings, the vault is a git repo reviewed by diff, and he keeps [[Obsidian]] for viewing; he mentions an optional automation to "garden" the vault ([[2026-07-24 Setting Yourself Up for Success]]).

- [[OpenClaw]] (April 2026) lets users add a wiki as a memory plugin; asked about Karpathy's idea, [[Peter Steinberger]] said "wiki is more memory but like everything kind of blends a little bit together" ([[2026-04-17 State of the Claw]]).
- A living wiki for agents in production ([[Greptile]], October 2026): periodic crawls of the codebase, reverts and incidents, telemetry, docs and tickets feed a wiki that is "a sort of world model of how your company works", which the code review agent reads instead of each source; Gupta says it makes code search precise ([[2026-10-26 How to Build an AI Code Review Agent]]).

- Jerry Liu ([[LlamaIndex]]) shows [[Andrej Karpathy]]'s "LLM Knowledge Bases" post on his "Modern Generalized Agent" slide as an example of agents manipulating knowledge (markdown) instead of code ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- Agent-built wikis ([[Anthropic]], Nov 2026): with dreaming compute, a wiki Claude built over a company corpus grew from 103 pages and 766 links (2 sessions) to 222 pages and 12,893 links (128 sessions), and answered 48% of questions alone and 61% with a search tool ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).
- A personal research agent that grew into an LLM Wiki (Keiji Kanazawa, July 2026): skills for podcast transcripts and summaries, X threads, scheduled runs and an email inbox, later deep research and a daily self-reflection agent; a video deep-dive agent turns about 440 keyframes of a lecture into an explorable canvas of equations and explanations ([[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]).
- [[PostHog]] gives its larger scouts an LLM wiki of markdown files as long-term memory (November 2026) ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- AI research OS (Paul Iusztin and Louis-François Bouchard, World's Fair 2026): per-project folders with `raw/` (immutable sources), `index.yaml` (machine catalog with per-source summaries), `index.md`, `wiki/` (sources, concepts, entities, comparisons, notes, open questions) and an append-only `log.md`, maintained by Claude Code or Codex skills (`/research`, `/research-lint`, `/research-render`, `/research-distill`). A deep-research loop over the web and a personal second brain fills it; every question can add pages; the personal Obsidian vault stays an immutable snapshot the LLM never edits ([[2026-06-26 Turn 10994 Notes Into Memory]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-turn-10994-notes-into-memory-paul-iusztin-decoding-ai-louis/00-09-38.jpg]]
- A company-wide version (PromptQL): a wiki of about 5,000 linked markdown pages as the "company brain" for coding agents, with per-page read and write scopes, agent-suggested and human-accepted edits carrying the accepter's name, and the agent choosing files and links ([[2026-09-03 Your Company Brain Will Leak Secrets]]).

## Related Ideas

- [[Memory Engineering]]: an LLM Wiki is long-term memory with curated representations on top of the raw sources ([[2026-11-30 Memory Engineering Research]]).
- [[Offline Memory Consolidation]]: over 128 "dreaming" sessions, Anthropic's wiki-only accuracy rose from 13% to 48% ([[2026-11-30 Memory Engineering Research]]). Inference: lint is the human-triggered version of this maintenance pass.
- [[Context Engineering]]: the index acts as a short entry point the agent reads before opening pages, a form of [[Progressive Disclosure]]. Inference.

- Files versus databases: [[Ignacio Martinez]] argues files lack transactions, hybrid search and backups and suggests files only for what the agent sees and a database for what persists ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). Inference: an LLM Wiki avoids the transaction problem with a single writer, and gets history from git rather than database backups.

## Open Questions

- The vault's notes are a secondary summary of the gist; its publication date and exact wording are not in the vault ([[2026-11-28 LLM Wiki Pattern]]).
- At what size does the index stop working? Karpathy's notes say about 100 sources ([[2026-11-28 LLM Wiki Pattern]]); Anthropic's results suggest wiki plus search beats search at much larger scale ([[2026-11-30 Memory Engineering Research]]).
- Provenance in markdown: Daniel Chalef ([[Zep]]) says file-based memory "suffers from provenance" when lines mutate and many agents, users and sources write ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]). Inference: this wiki's per-claim citations, `sources` lists and append-only log are its answer; they trace a sentence to a raw file, not a merged entity to every source behind it.
- Drift and authority: Blumenfeld, who uses a linked-document graph for his own knowledge base, says the biggest problem is outdated or drifted documents and considers last-updated and "authoritative" flags; Obsidian-style link aliases help an agent see why a link exists ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]). Inference: this wiki's `status: superseded` and dated `updated` fields address the same problem.
- Scope instead of scale: Iusztin keeps 10,000+ notes as an untouched snapshot and builds a small wiki per project (the demo index: 10 sources, 38 wiki pages), reached through deep research ([[2026-06-26 Turn 10994 Notes Into Memory]]); one more way to stay under the size where an index stops working.
- Firm scale: Joe Zein (Soal Labs) says Karpathy-style second brains compound beautifully for one person but not for a firm with no shared truth, no permissions and no way to aggregate ([[2026-12-03 From Filesystems to Databases]]).
