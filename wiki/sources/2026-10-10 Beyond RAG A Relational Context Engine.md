---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-01-44.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-02-12.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-03-58.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-04-34.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-05-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-06-42.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-08-12.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-09-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-10-58.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-12-16.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-12-54.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-14-36.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-15-34.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-16-48.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-18-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-18-42.jpg]]"]
related: ["[[Text-to-Query]]", "[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Context Engineering]]", "[[Hybrid Search]]", "[[Metadata Filtering]]", "[[Validation Engineering]]", "[[Claude Code]]", "[[Semantic Layer]]", "[[Token Efficiency]]", "[[Prompt Injection]]", "[[Agentic Search]]", "[[Tool Engineering]]", "[[Entity Resolution]]", "[[2026-06-28 We Cut 94 Percent of AI Coding Tokens With a Local Code Index]]"]
supersedes: []
superseded_by: []
tags: [retrieval, context-engineering, text-to-query, coding-agents]
---

A 20-minute Expo Stage talk by Peter Werry, founding engineer at Unblocked, at the AI Engineer World's Fair (2 July 2026; posted 10 October 2026). Unblocked sells a "context engine" that merges code, PRs, docs, Slack and incident history into a task-specific bundle for coding agents; his demos claim about half the cost on one Claude session. His second point: retrieval has two halves, and vector search cannot answer structural questions such as "which PRs did I merge last week?"; those need natural language turned into a validated database query. He builds that half step by step in Unblocked's open-source document query engine: schema discovery, identity resolution, synthesis, validation, retries and full-text search ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]). Video: https://www.youtube.com/watch?v=ORVh4GivEU0; code: github.com/unblocked/document-query-engine.

A vendor talk: every number comes from single sessions or the vendor's own simulator.

## Key Points

### What a context engine is

- Before agents, "you were the context layer": a new hire digs through code, docs and incident history to learn how things work (01:10). Slide "Remember how you built context?" (01:44) shows the mess: outdated docs, conflicting info, tribal knowledge across GitHub, Notion, Slack, Jira, Datadog and Confluence ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).
- A context engine takes scattered institutional knowledge in and gives out "grounded context": interrelated, intent-specific, personalized and permissions-aware (01:44) ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).
- Slide "How the context engine works" (02:12): sources (code and PRs, planning tools, docs, conversations, incident management) feed the engine; workflows (coding agents, code review, messaging apps) reach it over MCP, CLI and API. Six properties: unified system context ("merges signals from all sources before delivery"), targeted retrieval ("only the information agents need from the graph"), conflict resolution ("recency + authority signals resolve contradictions automatically"), personalized relevance, token optimization ("ranked, compressed context") and permission enforcement ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]). See [[Context Engineering]].

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-02-12.jpg]]

### Demo: with and without context (vendor-reported)

- Task: plan an optimization of Unblocked's "source mark engine" in [[Claude Code]] (02:22). Without the engine, Claude explores the codebase like a new employee and "confidently projects that it's figured it out". With it, Claude calls the Unblocked context engine and gets a task-specific bundle citing source files, a Notion architecture proposal (2022), five PRs, a Slack deep-dive and a Linear ticket, as jump-off points for more fetching (03:16) ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).
- Cost: $1.29 and about 1.5 minutes with the engine against up to $2.60 and 3 minutes without, "a 50% reduction in cost" (03:58). One session pair, no repeats ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]). See [[Token Efficiency]].

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-03-58.jpg]]

- Tracing a regression (04:34): a colleague noticed Unblocked's code-review product surfacing fewer issues and asked Unblocked for a weekly ratio chart since January; it traced the drop to a switch from Opus 4.6 to Opus 4.8 ("the behavior characteristics behind the scenes"), then opened a fix PR whose description cited the PR that caused the regression and the Slack thread discussing it (05:20) ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-04-34.jpg]]

### Retrieval has two halves

- Slide "Context is everywhere: semantically queryable — but also structured" (06:42): "RAG nails the content part" (find the code, the PR that changed it, the Slack thread debating it), and in an agent loop with file-search tools "it can go really really far". It does not handle structural questions ("PRs that I merged last week", "who reviewed payments the most", "open PRs"): "these are queries. They're not semantic searches." A weekly ratio since January has a temporal element and is not encoded in a vector store (07:11) ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]). See [[Retrieval-Augmented Generation]].
- Slide "Structured query synthesis: the LLM doesn't answer. It writes the query" (08:12): NL → LLM → database query → execute → answer. "Generating the queries is actually the easy part. The hard part is the scaffolding": the schema, identity mapping, validation of untrusted output, and self-correction on errors (08:21) ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]). See [[Text-to-Query]].
- Target (slide "In practice", 09:20): "open prs by rashin" becomes a pipeline `{$match: {user.login: "rasharab", state: "open"}}, {$sort: {created_at: -1}}, {$limit: 50}`, with the name resolved, newest first, state open, capped ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-06-42.jpg]]

### Building the document query engine

- **Step 1, schema discovery** (10:31): sample documents from a schemaless store and derive the schema at runtime, including indexes. Inferring enums (slide, 10:58): show `a|b` instead of `string` only when a field has 2–8 distinct short string values that repeat (`count >= max(10, values.size * 3)`), so `state: closed|open` and review states `APPROVED|COMMENTED` appear though never declared. You can use an LLM "as a Thor hammer", but "you get really really far just using traditional procedural methods" ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-10-58.jpg]]

- **Step 2, identity resolution** (12:16): "open PRs by Rashin" fails if GitHub knows him as `rasharab`. `resolveName(q)` scans a directory built at ingestion and matches if any rule fires: exact login, name contains, name-word prefix, or fuzzy login (substring or shared four-character prefix); it returns all matches as one person's alias set; "deterministic string rules — an LLM tiebreaker = sledgehammer", used only when needed ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-12-16.jpg]]

- **Step 3, synthesis** (12:54), "roughly the easiest part": pass the discovered schema, the current date and time and who is asking (so "my PRs" resolves), give `claude-haiku-4-5` one tool and force it (`tool_choice`) to emit a `QueryPlan` (collection plus pipeline), then execute ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-12-54.jpg]]

- **Step 4, validation**, "the most important thing" (14:36): "The pipeline is LLM output — untrusted. Check it before running." Block `$where` and `$function` (arbitrary JavaScript on the DB server), `$regex` on text (catastrophic backtracking, full collection scans), internal fields (`_id`, `metadata`); keep tenant and ACL fields out of synthesis entirely and inject them server-side on every query. The demo bounces "PRs with authentication in the title" because it produced a regex ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]). See [[Validation Engineering]] and [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-14-36.jpg]]

- **Step 5, retry loop** (15:34): "Don't trust the first attempt. Feed errors back so the model fixes its own query", a loop with a maximum retry count. The retried query used an exact title match and found nothing ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).
- **Step 6, full-text search** (16:36): "Filters can't match free text." Three small changes: a text index on title and body, `$text`/`$search` on the validator's allow-list, and a prompt rule "use `$text` for topics; never `$regex` on text". The same question went from NoResults to 8 rows (16:48) ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-16-48.jpg]]

- "What we built" (18:18): filtered, aggregated, time-scoped, full-text, validated every time, self-correcting, and it powers a chat agent that shows each query it creates ("what authentication-related things have we been working on last week?") ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).

### Context engine simulator

- An open-source simulator builds a context bundle per task locally and A/B-tests the same task with and without it (18:30). Its screen (18:42, run 2 June 2026, repo `unblocked`, agent Claude, model `claude-opus-4-8`): quality +7 (77 → 84 of 100), task speed −22% (8m 14s → 6m 24s), task cost −33% ($4.11 → $2.76). How quality is scored is not shown (vendor-run) ([[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]).

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-18-42.jpg]]

## Entities

- Unblocked (getunblocked.com): the speaker's company; context engine, code-review product, open-source document query engine and context engine simulator. No page of its own (single source).
- [[Claude Code]]: the agent in both demos; `claude-haiku-4-5` writes queries; Opus 4.6 → 4.8 switch as the traced regression.
- Plain mentions: GitHub, Notion, Slack, Linear, Jira, Datadog, Confluence (sources); MongoDB-style query operators (`$match`, `$where`, `$function`, `$regex`, `$text`).

## Concepts

- [[Text-to-Query]] (structured query synthesis and its scaffolding), [[Retrieval-Augmented Generation]] (the semantic half), [[Context Engineering]] (context bundles), [[Validation Engineering]] (validating untrusted queries), [[Metadata Filtering]] (tenant and ACL fields injected server-side), [[Hybrid Search]] (full-text index next to filters), [[Token Efficiency]] (the cost claim), [[Semantic Layer]] (schema discovery as a lightweight alternative), [[Prompt Injection]] (dangerous operators; related only), [[Retrieval Engineering]] (hub).

## Notable Quotes

- "These are queries. They're not semantic searches" (07:11).
- "Generating the queries is actually the easy part. The hard part is the scaffolding that sits around it" (08:21).
- "The pipeline is LLM output — untrusted. Check it before running" (slide, 14:36).

## Transcript Corrections

- 00:12 "Unblock", "on block", "on locked", "unblock context engine" → "Unblocked" (description, slide)
- 02:22, 03:16 "source mark engine" → "SourceMark engine" (frame: `SourceMarkEngine.ts`)
- 05:02 "Opus 48 or Opus 46 to Opus 48" → "Opus 4.6 to Opus 4.8" (context; simulator frame `claude-opus-4-8`)
- 02:49 "reps around" → "rips around" your codebase (Inference: context)
- 04:12 "260" → "$2.60" (Inference: context, next to $1.29 and "50% reduction")
- 08:46, 09:21 "Rashene", "machine" → "Rashin" (slide "open prs by rashin")
- 10:31 "schemalist" → "schemaless" (context)
- 12:16 "underneath the hooded unblocks" → "underneath the hood at Unblocked" (Inference: context)
- 19:04 "PR code" → "QR code" (Inference: frame shows a QR code)

## Open Questions

- The 50% cost cut is one session pair ($1.29 vs up to $2.60), and the simulator's +7 quality, −22% time and −33% cost are one vendor run with an unshown quality score; no repeated trials. Compare [[2026-10-05 Agentic Search vs Vector Search for Coding Agents]], where agentic search matched vector search at a third of the cost, a different comparison (context bundle vs none).
- Pre-gathered bundle vs agent search: Unblocked hands the agent a ranked bundle before it starts, while coding-agent sources let the agent search for itself ([[Agentic Search]]). Werry's own framing keeps both: RAG in an agent loop "can go really really far" for content, queries for structure.
- "Conflict resolution: recency + authority signals" is a slide claim; how authority is decided is not shown. See [[Graph RAG#Provenance and lineage]] for a source-lineage approach to the same trust question.
