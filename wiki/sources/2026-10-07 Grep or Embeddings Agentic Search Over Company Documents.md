---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-03-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-04-54.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-05-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-07-06.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-07-58.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-09-00.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-10-48.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-11-58.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-14-12.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-15-56.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-16-44.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-17-24.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-19-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-22-10.jpg]]"]
related: ["[[LlamaIndex]]", "[[Retrieval Engineering]]", "[[Agentic Search]]", "[[Hybrid Search]]", "[[Retrieval-Augmented Generation]]", "[[Document Parsing]]", "[[Metadata Filtering]]", "[[Chunking]]", "[[Long Context]]", "[[Multi-Agent Systems]]", "[[Harness Engineering]]", "[[turbopuffer]]", "[[Claude Code]]", "[[Agent Instruction Files]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Vector Databases]]", "[[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]"]
supersedes: []
superseded_by: []
tags: [retrieval, agentic-search, hybrid-search, document-parsing, rag]
aliases: [Grep or Embeddings, Grep or Embeddings Agentic Search Over Company Documents, George He LlamaIndex Talk]
---

A 23-minute talk by George He, head of engineering at [[LlamaIndex]], at AI Engineer World's Fair 2026 (Expo Stage, 2 July 2026; posted 7 October 2026). His answer to "grep or embeddings?" is "it was never either/or": grep and file reads suffice for code and for tens to hundreds of files, but company documents (millions of permissioned, multimodal, constantly changing files) need a pre-built index as a "compass", so he gives the agent a harness of five tools (hybrid retrieval, list files, grep, read, page screenshot) and lets it choose per question, then demos it building a cash-flow table from 135 Alphabet filings ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). Video: https://www.youtube.com/watch?v=X4w2Pkz5tDY

This is a vendor talk: the architecture is LlamaIndex's product (LlamaParse Index), and the corpus-size thresholds are the speaker's guidance, not measurements. The retrieval-quality chart is a third-party benchmark shown on his slide.

## Key Points

### Why grep worked for Claude Code

- [[Claude Code]] uses the local file system with grep, read and glob, which fits code: Boris Cherny's post says Claude Code tried a vector database and dropped it, which He reads as "practical scaling and maintenance reasons" more than performance: "it's hard to keep a pre-indexed vectorized index in sync especially as code keeps on updating" ([02:52](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=172s)) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Slide "But that only worked because it's code" (03:20): code is **small** ("a repo fits on one machine"), **structured** ("symbols, imports, paths"), **plain text** ("you know the words to search") and **on disk** ("already sitting in a folder"); it also leaves breadcrumbs (imports, tests) and a natural hierarchy for the agent to walk. "Lose any one of these and grep starts to struggle. Company documents lose all four at once" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-03-20.jpg]]

- Company data: images, PDFs and PowerPoints mixed together, "not really a folder to grep"; scale "at a completely different level", access control matters, formats are not standardized (complex PDFs, schematics, manufacturing diagrams), and it cannot run locally any more (03:59–04:52) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Slide "Anthropic's own playbook is already hybrid" (04:54) quotes Anthropic's "Effective Context Engineering" post (2025): "Claude Code employs this hybrid model: CLAUDE.md files are dropped into context up front, while glob and grep retrieve files just-in-time." His reading: "the win isn't a smarter search — it's the harness: hand the agent every tool, and let it choose per question." MCP servers, skills and instruction files are the other ways to tell an agent how to traverse a data source ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[2025-09-29 Effective Context Engineering for AI Agents]], [[Agent Instruction Files]].
  - Inference: "hybrid" on this slide means preloaded plus just-in-time context, not keyword plus vector search; his later "hybrid retrieval" slide is the other meaning.

### It depends on how much data you have

Slide "It mostly comes down to how much data you have" (05:20) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]):

| Corpus | Approach | Why |
|---|---|---|
| 10s–100s of files | grep + read | "Just list the files and read them. An index would only get in the way." |
| Thousands | hybrid | "Grep still works, but it starts missing things when questions are vague. Add semantic search." |
| Millions, multi-tenant | semantic-first | "Too big to walk. Now you need semantic search just to narrow it down." |

- "Same agent, same tools — the right approach shifts as the data grows. So don't lock one in. Let the agent decide." With 100 to 1,000 files the agent can manage in context without burning many tokens; with thousands or millions it needs "a rough compass on the direction you should be going" ([05:20](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=320s)) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). The thresholds are guidance; the talk gives no measurement behind them.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-05-20.jpg]]

### Bigger context and sub-agents are not free

- Slide "More context, bigger bills" (07:06): "Every token in the window costs GPU memory and compute — on every query. Stuffing the whole corpus into context is the most expensive way to retrieve." Cited on the slide: about 40 GB of GPU memory for one 128K context, growing with every token (NVIDIA); time to first token more than 2x slower for every 2x of context (Meta); and the cost is "re-sent each request — vs an index you build once". "Retrieval flips it: find the handful of chunks that matter and pay for those" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Long Context]].
- Context went from 100K to 200K to 1M tokens, but sending binary documents through the model "every single time" for it to render and extract is "extremely expensive" (06:32–07:06) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Sub-agents that absorb the "memory bloat" and return a response do not fix it: each needs full context, and even on cheaper models those environments are "rather token-heavy and latency-heavy", which is the case for a pre-indexing system that avoids re-processing documents each time ([07:12](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=432s)) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Multi-Agent Systems]].

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-07-06.jpg]]

### Build a harness and let the agent choose

- Slide "Build a harness — let the agent choose" (07:58): "Don't pick one method up front ... because neither works on its own." Semantic search alone: a query for "termination conditions in section 12" returns chunks 4 and 11, and the conditions list is cut off: "Fast first pass. Falls apart the moment an answer spans chunks." Grep alone: "section 12 termination conditions" gives 847 matches in 10,000 docs; truncating loses the right match, passing all 847 blows the token budget: "Finds everything. Brute-force crawling torches latency and token budgets." "The harness hands it both — search broadly, then grep + read to confirm. The agent decides how hard to look, question by question" (illustrative example) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Harness Engineering]].
- Semantic search down-scopes the files, then the agent's own traversal "dig[s] into the meat of the details so that you can actually ground your answers instead of hallucinating them" (08:22–08:57) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-07-58.jpg]]

### Five tools, five questions

Slide "Five tools, five questions" (09:00), for insurance, finance and healthcare corpora with "a ton of uncategorized or semi-labelled data" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]):

| Question | Tool | What it does | Kind |
|---|---|---|---|
| "Where do I even look?" | `retrieval` | Hybrid vector + keyword search across the whole index; the broad first pass | semantic, breadth |
| "What's in this folder?" | `list_files` | Lists files in a directory, with paging and name matching | filesystem |
| "Where's the exact line?" | `grep` | Regex search inside files, with surrounding context | lexical, proof |
| "What does it actually say?" | `read` | Reads a file in chunks by offset and says how much is left | lexical, proof |
| "What does the page look like?" | `get_page_screenshot` | Pulls up the page image when layout or a chart matters | multimodal |

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-09-00.jpg]]

- Chunk the rendering as well as the text: schematics, PDFs and PowerPoints are "not really built for pure machine consumption", so a pre-built index of page screenshots is "very useful as you're performing RAG" (09:37–10:46) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Chunking]].

### Tool 1: hybrid retrieval

- Of graph RAG, traditional RAG and BM25, LlamaIndex "usually recommend[s] a hybrid for enterprise use cases": keyword search for exact pre-indexed words, semantic similarity for meaning; fuse and weight the two, then rerank the top 100 with an LLM or "some other deeper process" (10:52–11:57) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Hybrid Search]].
- Slide "Inside the tool: vector + keyword" (10:48): vector search "finds meaning and paraphrase — but can miss an exact 'Section 7(b)'"; BM25 "nails exact terms — but ask for the 'refund window' when the file says 'returns in 30 days,' and it finds nothing". The `retrieval` tool runs both, blends them by reciprocal rank fusion and reranks the top. Chart "Retrieval quality · NDCG@3" (Azure AI Search benchmark, 2023, as shown on the slide): keyword 40.6, vector 43.8, + fusion 48.4, + rerank 60.1 (+48% over keyword). "This is hybrid search — both signals inside one tool. Different from the agent choosing retrieval vs grep; the pattern holds across Azure, BEIR & Cohere" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-10-48.jpg]]

### Tools 2–4: list, grep, read

- Slide "Sometimes you need the exact words" (11:58): "A relevant chunk is usually close enough. But for a clause or an exact number, the agent needs the literal text — so it reads the files." Example: `list_files(contains="refund")` → 3 files; `grep("refund.{0,20}days")` → `refund-policy.pdf:42`; `read(refund-policy.pdf, from_line=40)`. "Same primitives as a coding agent's grep — but server-side, and every call stays scoped to one project" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Retrieval gives the starting group of files and their metadata, which the agent may not know at the start; it then traverses the hierarchy and finds similar files the search did not return, to expand and then narrow its results. List, grep and read matter most on a shared, distributed file system "that you don't want to download onto your agent's context every single time" (11:58–12:42) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-11-58.jpg]]

### Tool 5 and parsing

- Charts, scans and schematics break the usual indexing and chunking workflow because they are "not a human read line of text"; pre-parse once so the agent does not "burn those binary encoded tokens every single time" (12:45–13:27) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- LlamaParse (commercial) and the open-source LiteParse handle structural extraction: tables, charts and segmented content as markdown or another form the agent can reason about spatially; in the same pass, store page screenshots as the pages are rendered, because "it's not always clear if something is text" and the two should be combined (13:27–14:12) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Document Parsing]].
- Measure parse quality on the dimensions that matter to your pipeline: does a traditional OCR pipeline (Textract) or engine (Tesseract) capture the table structure, and how faithful is it to the layout? If not, the LLM reading it later "is going to pay for it" (14:22–15:06) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Slide "How good is the parse, really?" (14:12, vendor-run): "ParseBench scores 14 parsers on what agents need — where text-similarity and TEDS fall short. LlamaParse Agentic leads at 84.9%." Five metrics: tables (GTRM, record-based table structure accuracy, because TEDS "overweights structure, underweights semantic header correctness"), content faithfulness (CFS), visual grounding (EPR), charts (ChartDataPointMatch) and semantic formatting (SFS); open benchmark of about 2,000 human-verified enterprise pages and 167k+ rules across finance, insurance and government (llamaindex.ai/blog/parsebench) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-14-12.jpg]]

### The enterprise tax: tenancy, permissions, freshness

- Production customers always raise multi-tenancy (can one person see another's data?), permission metadata (pulling ACLs from Google Drive or SharePoint "without causing the whole system to grind to a halt or without reindexing and reparsing the pipelines each time") and freshness. Freshness is "why Anthropic, a lot of other companies have kind of given up on trying to pre-index data" (15:17–15:56) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Slide "Syncing is three jobs, not one" (15:56): "Documents never stop changing, so a rebuild-everything index goes stale." Stage 1 **ingest**: "fingerprint the source; pull only what's new or changed"; stage 2 **parse**: run LlamaParse on just the changed files; stage 3 **export**: "chunk, embed, delete-then-insert into the index". "Three decoupled jobs, batched and checkpointed — a directory of millions of files stays current without ever rebuilding from scratch" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). Parsing converts everything to markdown or text in this talk; other formats suit purely multimodal use.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-15-56.jpg]]

- Slide "Storage that scales to every tenant" (16:44): an index holds vectors for thousands of tenants, most idle at once. "Object-storage-first, not memory-first": every vector in S3 ("durable, ~$0.02/GB", one namespace, just a prefix, per index), with an SSD/RAM cache holding only the vectors being queried and warming on demand. Claimed properties: cheap at rest ("~50× less than all-in-memory"), isolated per tenant (millions of namespaces "all walled off"), hybrid search built in ("vector + keyword, fused and reranked, where the data lives"). "The store is pluggable; for thousands of tenants we prefer disk-backed ([[turbopuffer]] is one backend.)" He says LlamaIndex runs this at the multi-tenant level for millions to tens of millions of documents (self-reported) (16:44–17:24) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-16-44.jpg]]

- Slide "Permissions ride with the vectors" (17:24): "Access control can't be bolted on later." (1) At ingest the connector reads each document's access list (groups and users) from the source; (2) at export the list is written beside the vector as a filterable attribute, same record and store as the embedding; (3) at retrieval the query carries the caller's groups and only chunks whose list overlaps are searched: "the filter is pushed into the store, not applied after". Example record: `vector`, `text "...full refund within 30 days..."`, `acl allowed_groups: [finance, legal]`; filter "caller's groups ∩ allowed_groups → match". Metadata such as year or company is tagged at ingest the same way, "because when you have too many documents, you need to filter by metadata" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). See [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-17-24.jpg]]

### Demo: 135 Alphabet filings

- The loop on the slide (17:48): search → grep → read → verify → respond + cite. "Verify — if the evidence is thin, it searches again or pulls up the page image"; "Respond — with citations you can click to check" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- The index: 135 files from Alphabet's financial reports (10-K and 10-Q filings as HTM files mixed with PDFs) synced from Google Drive; the merged file metadata shows the source URL, `source_type: google_drive`, an MD5 checksum, modified time and head revision ID, and can be tagged with year or company for filtering (18:21–19:06) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Hybrid retrieve with a keyword/semantic balance slider (he set 50/50), top K 10, for "cash flow": each of the 10 chunks comes with its source file, chunk number, page and a page screenshot, so the agent can "request context around that specific chunk in a much cleaner way than before" (19:14–19:38) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-19-28.jpg]]

- File grep with a regex, then file read by offset and max length (offset 500, next 1,000 characters of a 10-K): "your agent doesn't really need the files on a local file state anymore", it works against remote storage without downloading the data (20:07–20:47) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).
- Chat: "give me the cash flow ... as a table from 2021 to 2025". The live run was still thinking, so he showed a finished session: the agent searched, read the 10-K cash-flow tables (its trace notes that one table "shows 2020, 2021, and 2022" and reads further for the header), and answered with net cash from operating activities of $91,652M (2021), $91,495M, $101,746M, $125,299M and $164,713M (2025), plus investing and financing columns, pulled from several filings (21:14–22:38) ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]). The talk does not check the table against the filings or compare it with a grep-only or retrieval-only run.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-22-10.jpg]]

### Takeaway

- Closing slide (22:50): "Search finds it. The harness makes it a result you can trust." "It was never either/or. Let the amount of data decide." "Give the agent tools, not a recipe. Search broadly, grep and read to confirm." "The index handles the enterprise parts — tenancy, permissions, freshness, formats" ([[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]).

## Entities

- [[LlamaIndex]]: the speaker's company ("a series A startup" focused on document parsing, orchestration and knowledge management); LlamaParse, LiteParse, ParseBench and the LlamaParse Index retrieval product shown in the demo.
- George He: head of engineering at LlamaIndex, the speaker (no page; one talk).
- [[Claude Code]] and Boris Cherny's post on dropping its vector database; Anthropic's "Effective Context Engineering" post ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[turbopuffer]]: one storage backend of the index.
- Passing mentions: Textract, Tesseract, Google Drive, SharePoint, Azure AI Search, BEIR, Cohere, NVIDIA and Meta (as sources on slides), Alphabet (demo corpus).

## Concepts

- [[Retrieval Engineering]] (hub), [[Agentic Search]], [[Hybrid Search]], [[Retrieval-Augmented Generation]], [[Document Parsing]], [[Metadata Filtering]], [[Chunking]], [[Long Context]], [[Multi-Agent Systems]], [[Harness Engineering]], [[Agent Instruction Files]].

## Notable Quotes

- "There's not really a folder to grep" (03:59).
- "You want to have some needle in the haystack sense of roughly where you're looking ... It's a rough compass on the direction you should be going" (05:54).
- "Search helps you find information and the harness gives you the results that you can trust" (22:52).

## Transcript Corrections

- 02:17, 03:59, 08:22, 09:37, 12:28, 19:38, 20:07 "GP", "grip", "gpping", "prep read" → "grep", "grepping", "grep, read" (slides 04:54, 09:00; VOCABULARY.md)
- 00:14, 00:24 "Llama Index" → "LlamaIndex" (description)
- 13:27 "Llama parse", "light parse" → "LlamaParse", "LiteParse" (description; VOCABULARY.md)
- 02:17, 02:52, 03:20, 07:12 "cloud code" → "Claude Code" (description; VOCABULARY.md)
- 02:52 "Boris uh cloud code creator" → Boris Cherny, creator of Claude Code (wiki pages; VOCABULARY.md)
- 04:54 "Anthropics CloudMD" → "Anthropic's CLAUDE.md" (slide 04:54)
- 04:54 "MCP skills, claude, claude, uh agent files" → "MCP, skills, CLAUDE.md, agent files" (Inference: context and slide)
- 00:24 "scale up search GP" → "scale up search [and] grep" (Inference: context)
- 19:38 "reax pattern" → "regex pattern" (slide 09:00 "Regex search inside files")
- 15:57 "rebungging that data" → "re-chunking that data" (Inference: slide 15:56 stage 3 "Chunk, embed, delete-then-insert")
- 17:12 "a shielded memory layer" [?]: the slide shows an SSD/RAM cache in front of object storage; the spoken word is unclear ("sharded" or "cached" would fit), so the page describes the slide
- 15:17 "multi-tenency" → "multi-tenancy"; 07:12 "sub aent" → "sub-agent"; 00:24 "aentic orchestration" → "agentic orchestration" (VOCABULARY.md)

## Open Questions

- Grep or embeddings for company documents? He answers by corpus size and lets the agent choose; Bergum ([[Hornet]]) says tuned BM25 plus grep is enough without vectors ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]), and Clavié ([[Mixedbread]]) that semantic search wins on knowledge work ([[2026-09-16 Design Agents as Knowledge Agents]]). His size thresholds (hundreds, thousands, millions of files) are unmeasured, and the demo has no grep-only or retrieval-only baseline. See [[Retrieval Engineering#Open Questions]].
- Freshness: Cherny cites staleness against an index for code ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]); He answers with incremental ingest-parse-export jobs. The talk gives no sync latency or cost numbers, so whether that answer would change the coding-agent trade-off is open.
- Sub-agents "rather token-heavy and latency-heavy" (07:12) against Clavié's searcher sub-agents that return memos ([[2026-09-16 Design Agents as Knowledge Agents]]); neither gives token numbers. See [[Multi-Agent Systems#Open Questions]].
- ParseBench "scores 14 parsers" on this slide, while Jerry Liu's talk says about 50 solutions were benchmarked ([[2026-09-23 Building the Document Context Layer for AI Agents]]); both are LlamaIndex numbers, and the difference (parsers versus configurations, or a later version) is not explained.
- LlamaIndex's own pipeline still chunks and embeds at export, while Jerry Liu's post said "chunking is dead" for agents that expand context around a file ([[2026-09-16 Stop Chunking Like It's 2022]]). Inference: chunks serve as entry points for the agent, not as the final context, which fits both claims.
- The NDCG@3 chart is a 2023 Azure AI Search benchmark of one-shot retrieval; it says nothing about how a hybrid tool performs inside an agent loop next to grep.
