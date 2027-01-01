---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-04-04.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-12-30.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-16-02.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-25-10.jpg]]"]
related: ["[[Retrieval Engineering]]", "[[Entity Resolution]]", "[[Document Parsing]]", "[[Structured Outputs]]", "[[Context Graphs]]", "[[Graph RAG]]", "[[Model Context Protocol]]", "[[Agent Skills]]", "[[Human-in-the-Loop]]", "[[Sampled Review]]", "[[Ontology Engineering]]", "[[LLM Wiki]]", "[[Text-to-Query]]", "[[Retrieval-Augmented Generation]]", "[[Vector Databases]]", "[[Andrej Karpathy]]", "[[Claude Code]]", "[[Harvey]]", "[[Legora]]", "[[Memory Engineering]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, entity-resolution, knowledge-graphs, mcp]
aliases: [From Filesystems to Databases, Soal Labs System of Record Talk]
---

A 26-minute AI Engineer talk (posted 3 December 2026) by Joe Zein, co-founder of Soal Labs, a data and AI consultancy for private-capital firms, on turning 20 years of private-equity folders into a Postgres system of record that agents read through scoped MCP tools. The talk is a pipeline walkthrough: eight stages, cheapest method first (crawl, dedupe, classify, parse, extract, resolve, load, serve), with one human review screen under all of them, graphs used only as a compute step, and writes from the harness passing review. Consultancy talk; the percentages are as stated and no accuracy figures are given. Video: https://www.youtube.com/watch?v=EQHbmhPT4oY

## Key Points

### Why structure the archive

- The stack has five layers: harness, model, tools (MCP servers, connectors), skills and data. Zein says the first four are "rented" and improve every quarter for every firm; skills "are very thin" and commoditized (marketplaces, skills that write skills), so what is left is context (01:36–02:30) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Agent Skills]].
- His test: a credit managing director named customer concentration as his edge on a deal; a clean frontier-model session with no firm data flagged the same risk first. "Reasoning is commoditized"; what the model can derive from the internet is not an edge, while the firm's records, relationships and past decisions (including why it passed) are the one thing a competitor cannot rent (02:30–03:59) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).

### The road to a system of record

![[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-04-04.jpg]]

- Each earlier attempt "solved part of the problem" and hit the same wall (slide 04:04) (04:12–07:52) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]):
  - [[Retrieval-Augmented Generation|RAG]] (2023–24) gave grounding in documents but is read-only with no aggregation: it "can't add numbers up across a thousand files", and over a messy, duplicated file system the same question pulls different chunks on different days.
  - [[Model Context Protocol|MCP]] gave live access to the CRM, file share and warehouse, but in private capital those systems are "fragmented, messy and half empty", so the model does joins "in its head at runtime", misses obvious relationships and burns tokens.
  - [[Context Graphs]] (Foundation Capital, about December 2025) gave decision traces, "the right idea", but only going forward: a cold start with no schema, decision logs or history, so it "has remained quite theoretical".
  - Second brains ([[Andrej Karpathy]]'s markdown-folder idea, see [[LLM Wiki]]) compound beautifully for one person but not for a firm with no shared truth, permissions or aggregation.
  - Harnesses ([[Claude Code]], Claude Cowork) solved the loop, tools, skills and memory but have no source of truth to read or write, so they fall back to file search or computer use, "very slow and costly and inconsistent".
  - Where it landed: vertical harnesses on top of a system of record, one database per domain whose schema is similar across clients; examples named are [[Harvey]] and [[Legora]] in legal and a finance company heard as "Broco" [?].

### Target architecture and the three tiers of context

- Sources on the left (files, email, call transcripts, systems: CRM, iLevel, fund administrator), a pipeline in the middle that backfills the archive and then runs nightly, a system of record in Postgres, intake UIs that capture structure when a document arrives, and on the right a harness that reads through MCP and writes back only through human review (07:53–09:02) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).
- Five core entities fit most funds: people, accounts (organizations: LPs, sponsors, lenders, advisors), deals, industry, and metrics and financials. Each has a nominal home (a half-built CRM, DealCloud, data providers, iLevel or Chronograph for owned companies only), but the real record is 20+ years of folders, inboxes and transcripts (09:02–09:52) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Ontology Engineering]].
- "Context" made precise as institutional knowledge in three tiers, each built from the one below and traceable to documents: raw evidence (what was said), the system of record (facts and relationships, extracted and resolved), and derived knowledge (judgment, process, preferences). Judgment has three inputs kept apart: thesis asserted by partners, rules written down on purpose, learnings inferred from past deals (09:52–10:44) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).
- Tribal knowledge comes mostly from the same files: frameworks, IC memos (thesis and named risks), screening notes and emails that record what the firm said no to ("the most underused signal in any archive"), IC meeting transcripts (who objected and why), version history of financial models (which assumption moved) and board packs (outcomes, to grade the original thesis). Same pipeline, with schemas built to pull out judgment instead of numbers (10:44–11:38) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).

### The eight-stage pipeline

![[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-12-30.jpg]]

- "Eight stages, cheapest first. Models only touch what the cheaper stages couldn't handle" (slide 12:30); one HITL review screen covers dedupe clusters, classes, extracted fields and entity merges. Much of the toolkit comes from the knowledge-graph world, but "everything lands in tables" (11:39–12:27) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).
- **Crawl and dedupe** (zero model calls): the crawl reads metadata only through the file provider's API (Egnyte API, MS Graph on the slide); libmagic reads each file's first bytes for its real type. "Metadata is surprisingly predictive": sheet names tell a model from a contact list, folder size tells a real diligence from a teaser. Dedupe runs twice: SHA-256 hashes (hashlib) catch exact copies, about 25–35% of files as stated; MinHash over five-word shingles with locality-sensitive hashing (datasketch) catches near-duplicates, and timestamps and names order each cluster into a version chain, another 25–40%. Old versions that dropped content go to review, not the bin (12:31–13:41) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).
- **Classify** for three reasons: exclude (code, binaries, logs, logos, empty templates, data-room dumps never reach a model), extract less (a teaser gets a light pass, only CIMs and IC decks get deep extraction) and extract differently (class and origin pick the schema: an internal IC memo yields judgment, a received CIM yields financials; "a thousand received CIMs in a sector is deal flow, 10 internal IC decks is actually expertise"). Rules do most of the work (extension, path, file name, sheet names); only leftovers go to a cheap model (Haiku 4.5 on the slide) reading one page. Classes are set with the fund's team; about 10 exclusive classes beats 50 or 100 (13:46–14:57) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Document Parsing#Classify and split before parsing]].
- **Parse**, "see, then read": PyMuPDF triages each page (text layer, embedded images); text without images is read directly, pdfplumber keeps character positions when layout matters; otherwise a small VLM (SmolVLM) labels the page thumbnail. Scans go to OCR (Tesseract, or PaddleOCR for messy layouts), tables and charts to a stronger VLM (Claude or Qwen) that writes markdown so the financials survive, boilerplate is skipped; Excel skips this step and is read cell by cell with openpyxl, including sheet names and formulas (14:57–16:04) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Document Parsing]].

![[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-16-02.jpg]]

- **Extract** as a cascade, "route each field to the cheapest method that can fill it. Only the residue reaches the LLM" (slide 16:02): map what is already structured (CRM, iLevel, DealCloud APIs); chunk long documents (LangChain's recursive splitter, 4,000 characters, about 1,000 tokens, 10% overlap); tag standard types on CPU with spaCy (deterministic); find custom zero-shot labels (sponsor, lender, covenant) with GLiNER; only fields still empty go to Claude, as a Pydantic schema passed as a forced tool so the answer is JSON that fits. Every field records source page, confidence and extraction run; low-confidence fields go to review (16:04–17:30) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Structured Outputs]].
- Where it parts with the knowledge-graph playbook: instead of subject-relation-object triples, the extraction schema mirrors the tables (person, company, role, start date, source page, confidence lands as a row in a join table). Provenance is enforced by the database: a NOT NULL source column and a foreign key to a document that must exist. For open-ended discovery REBEL proposes triples, which still land in typed tables (17:30–18:14) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).
- **Resolve** is "where most of the work is": 20 years of mentions become one record per company, person and fund. Hard cases: GS vs The Goldman Sachs Group, two unrelated companies called Vertex, Fund III vs its co-invest vehicle, a company renamed after an acquisition, parent vs child. Steps: coreference within each document (coreferee, fastcoref), normalize (cleanco strips legal suffixes, nameparser, libpostal for addresses), block (exact keys first: web domain, CRM ID, aliases, the 20-character LEI; then pg_trgm and pgvector inside Postgres), score, cluster, and send anything ambiguous to a person (18:15–19:38) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Entity Resolution]].
- Scoring and clustering: a co-occurrence graph is "where a graph earns its place", because names cannot tell whether two mentions are one person but their neighborhoods can. Edges come from the mention table (two entities in the same document, weighted by shared documents), loaded into NetworkX; neighborhood overlap is scored with Jaccard (3 shared of 5 distinct neighbors = 0.6) or Adamic-Adar, which weights rare shared neighbors more ("sharing an obscure portfolio company means more than sharing Goldman Sachs"). Splink (UK Ministry of Justice) learns per-field match and chance-agreement probabilities by expectation maximization with no labeled set, on DuckDB or Spark, using Jaro-Winkler and RapidFuzz. Thresholds: above 0.95 auto-merge with spot checks, 0.5–0.95 to a person, below 0.5 apart. Connected components form entities, oversized clusters are split with Leiden, survivorship builds the golden record (CRM beats internal documents beats received CIMs, newest wins ties), and every merge is logged and reversible (19:42–22:14) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).

### Postgres and graphs do different jobs

- "Graph or relational" is the question they always get; the answer is both, for different jobs. The record lives in Postgres: transactions (an update lands completely or not at all), row-level security (the deal team and IR see different rows of one table), next to dbt, the warehouse and BI, and "models write SQL far more fluently than they write Cypher" (22:18–22:49) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]).
- Graphs are "just a compute step": project the tables into NetworkX or igraph when an algorithm needs one (co-occurrence scoring, Leiden), write results back as rows. The traversal people ask for, "who do we know at this company within two hops", is a recursive CTE. A graph database would be "a second system of record to keep in sync for questions we can already answer", slower and costing more tokens (22:49–23:26) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Graph RAG#Open Questions]].

### Serving: scoped MCP tools and reviewed writes

- Neither one MCP server nor a whole custom harness: the agent loop is rented ([[Claude Code]] or any MCP client). They build a few domain MCP servers with the official MCP Python SDK (deals, people, portfolio, documents), split along permission boundaries, which keeps each tool menu small and lets IR and the deal team see different things. Thin, tightly scoped skills sit on top (deal screen, IC prep, LP update, covenant watch), and the agent picks up context from where it is invoked. Reads go straight to the system of record; writes are proposals that land in a review screen (23:32–24:30) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Model Context Protocol]], [[Agent Skills]].
- "Each tool is one SQL query behind a type signature": "who do we know at this company" becomes a tool taking a company ID and a two-hop limit. The model gets rows back, not pages of meeting notes: same query, same answer every run, small results that do not flood the window, each row traceable to the person who confirmed it, and new use cases reuse the tools "with nothing to really reindex". Outputs are flags, tasks, pointers to precedents, questions or drafts, each citing its records (24:30–25:10) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Text-to-Query]].

### Keeping it current

![[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-25-10.jpg]]

- "The backfill ... is just what starts the system. It isn't the system." Four inputs keep it current: the historical backfill, a nightly batch over new files through provider batch APIs (a few hours of latency for about half the price), intake UIs that capture structure when a CIM arrives, and writes from the harness (learnings, corrections). Everything passes a confidence router: high band auto-accepted with sampling, middle band to a person, low band re-extracted. "A tool that's right 70% of the time gets 0% use" (Inference: reading of a garbled sentence), "which is why review is part of the product". Over time the work shifts from extracting documents to capturing data at the source (25:14–26:12) ([[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]). See [[Human-in-the-Loop]], [[Sampled Review]].

## Entities

- Soal Labs and Joe Zein have no pages (single talk). [[Model Context Protocol]], [[Claude Code]], [[Harvey]], [[Legora]], [[Andrej Karpathy]], [[LangChain]] (recursive splitter) are linked. Foundation Capital, Egnyte, Microsoft Graph, iLevel, Chronograph, DealCloud, Splink (UK Ministry of Justice), DuckDB, NetworkX, igraph, spaCy, GLiNER, REBEL, PyMuPDF, pdfplumber, SmolVLM, Tesseract, PaddleOCR, openpyxl, Qwen and Haiku 4.5 are plain mentions.

## Concepts

- [[Retrieval Engineering]], [[Entity Resolution]], [[Document Parsing]], [[Structured Outputs]], [[Context Graphs]], [[Graph RAG]], [[Ontology Engineering]], [[Text-to-Query]], [[Human-in-the-Loop]], [[Sampled Review]], [[Agent Skills]], [[LLM Wiki]], [[Retrieval-Augmented Generation]], [[Vector Databases]] (pgvector as a blocking step).

## Notable Quotes

- "Reasoning is commoditized." (03:26)
- "A graph database would be a second system of record to keep in sync for questions we can already answer." (23:15)
- "Each tool is one SQL query behind a type signature." (24:30)
- "The backfill we talked about is just what starts the system. It isn't the system." (25:10)

## Transcript Corrections

- 00:05 "Joe Zen", "Sol.Labs", "Solabs" → "Joe Zein", "Soal Labs" (title, slides)
- 00:30 "FDEs for deployed engineers" → "FDEs, forward-deployed engineers" (context)
- 01:36 "entropy" → "Anthropic" (VOCABULARY.md)
- 04:12 "retrieval of mental generation" → "retrieval-augmented generation" (context)
- 05:32 "context wraps" → "context graphs" (slide 04:04)
- 06:58 "Cloud code", "cloud co-work" → "Claude Code", "Claude Cowork" (VOCABULARY.md)
- 07:23 "Broco" kept as heard [?]; Inference: possibly Rogo, a finance AI company (context only)
- 08:19 "Intapp UI's" → "intake UIs" (slide 25:10)
- 09:02 "deal felt", 16:04 "Dcloud" → "DealCloud" (slide 16:02)
- 12:31 "Libmagic" kept; 12:58 "T-dupe", "data sketch", "Minhash" → "dedupe", "datasketch", "MinHash" (slide 12:30)
- 13:46 "SIMS", "SIMs" → "CIMs" (confidential information memoranda; context); "ICDEX" → "IC decks"; 10:44 "I see memos" → "IC memos"; 11:11 "ICMA meetings" → "IC meetings" (Inference: context)
- 14:15 "Haiku 5.5" → "Haiku 4.5" (slide 12:30)
- 14:57 "small VLM class" → "SmolVLM" (slide 12:30); "PDF plumber" → "pdfplumber"; 15:35 "Paddle OCR", "Openpyxl" → "PaddleOCR", "openpyxl"
- 16:35 "GLINER" → "GLiNER" (slide 16:02)
- 17:56 "Rebel" → "REBEL" (context)
- 18:15 "core reference", "core referee", "Fast core ref" → "coreference", "coreferee", "fastcoref" (context); "Cleanco", "Name parser", "Libpostal" → "cleanco", "nameparser", "libpostal"
- 19:14 "PG uh TRGM", "PG vector" → "pg_trgm", "pgvector" (slide 12:30; VOCABULARY.md)
- 20:07 "Dama Kedar" → "Adamic-Adar" (context)
- 21:14 "DogDB" → "DuckDB" (context)
- 21:42, 22:49 "leading" → "Leiden" (VOCABULARY.md)
- 22:18 "it has no transactions", "no role level security" → "it has transactions", "row-level security" (context: "an update lands completely or not at all"; "see different rows")
- 22:18 "DBTE" → "dbt" (context); 22:49 "network X", "I graph" → "NetworkX", "igraph"
- 23:32 "Claude Cloud Code" → "Claude, Claude Code" (slide 23:32)
- 25:14 "have the price" → "half the price" (context)
- 25:45 "a tool that writes 70% of the time" → "a tool that's right 70% of the time" (Inference: context)

## Open Questions

- No accuracy, cost or time numbers are given for the pipeline or the resolver; the dedupe percentages (25–35% exact, 25–40% near-duplicate) are as stated and their base is unclear.
- Graph store or relational: Zein keeps the record in Postgres and uses graphs only as a compute step, while [[Neo4j]] and [[Zep]] sources put the record in a graph ([[Graph RAG#Open Questions]]). No comparison on one corpus.
- "Broco" (07:23) as a finance vertical harness [?].
- The commoditized-skills claim contrasts with sources that treat skills as a team's accumulated know-how ([[Agent Skills]]); Zein's point is about thin playbooks, not encoded firm data.
