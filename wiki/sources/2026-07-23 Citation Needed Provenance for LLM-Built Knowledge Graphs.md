---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-01-54.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-02-56.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-04-12.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-05-00.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-07-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-10-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-12-00.jpg]]"]
related: ["[[Zep]]", "[[Graph RAG]]", "[[Memory Engineering]]", "[[Metadata Filtering]]", "[[Retrieval Engineering]]", "[[Neo4j]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[2026-11-30 Memory Engineering Research]]", "[[LLM Wiki]]", "[[Hybrid Search]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[Entity Resolution]]"]
supersedes: []
superseded_by: []
tags: [retrieval, graph-rag, knowledge-graphs, memory, provenance]
---

A 21-minute talk by Daniel Chalef, founder of [[Zep]], in the Graphs track of the AI Engineer World's Fair (Track 5, 2 July 2026; posted 23 July 2026). His claim: when an LLM synthesizes facts from several sources, a source ID on each fact does not survive entity merges and invalidation, so provenance for an LLM-built knowledge graph has to be a graph itself. In Graphiti, Zep's open-source temporal graph framework, sources are stored verbatim as episodes and every derived node and edge links back to them, so tracing, trust filtering and deletion are graph walks ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]). Video: https://www.youtube.com/watch?v=H7puB0RwJMM

This is a vendor talk: all patterns are shown on Zep's own healthcare example, with no measurements.

## Key Points

### Synthesis destroys the paper trail

- LLMs pull data from many sources non-deterministically and produce summaries, extracted facts and structured records that "may not appear verbatim in the source inputs" (00:20). Provenance is "tracing how an artifact was built and why"; compliance demands it, and it also serves debugging, deciding which sources to trust and which artifacts to delete (00:51) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).
- Graphiti (slide, 01:54): "Temporal knowledge graphs, built from your data by LLM extraction. The engine behind Zep's agent memory", github getzep/graphiti, 28.2k stars, runs on [[Neo4j]], FalkorDB, Amazon Neptune and Kőnig ("Zep's graph DB"). "The lineage structure in this talk ships in Graphiti today"; "the scoping patterns are what Zep has built on Graphiti" ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).
- Zep customers derive agent memory from chat, voice transcripts, email and business data, and "have struggled with provenance. Where did this fact come from? What is the veracity of this fact?" (01:12) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-01-54.jpg]]

### The failure mode: a fact with three parents

- Slide "The retrieval you can't trust" (02:56): an agent's tool result says "Patient has a penicillin allergy"; memory holds synthesized facts (primary physician, allergy, lisinopril dose, chest pain, "prefers contact by chat") drawn from an EHR record (`ehr_export.json`), a lab report (`lab_results.pdf`) and an intake chat (self-report). "Which sources produced this fact? By retrieval time, that's gone." If the agent presents the fact to a doctor without saying the patient reported it, it may mislead the doctor (02:30) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-02-56.jpg]]

### Why a source ID does not survive an LLM pipeline

- A source ID works in data warehouses and lakes, where a pipeline copies or mutates one value deterministically and sources are known (02:58). LLM context pipelines break it: one prompt carries several sources, each fact may come from several; "J. Smith" and "John Smith" merge into one entity whose facts come from many places; new data invalidates old facts. "The store keeps changing underneath your pointer", and an append-only log gets hard to manage at that rate of change (03:26). "Lineage needs to be an evolving set and survive mutation" (04:05) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).

### Provenance as a graph

- Slide "Provenance is a graph problem" (04:12): source data become episodes (ground truth, stored verbatim); entities (Patient, Penicillin) and the `HAS_ALLERGY` edge are extracted from them, and the triple is "hydrated" as the fact. "Tracing a fact to its source is just a graph walk" (04:50) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).
- Slide "Keeping lineage correct as the graph mutates" (05:00), three cases ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]):
  - **Multi-source facts**: "A fact keeps every episode that produced it."
  - **Entity resolution**: "Merging entities must union their lineage"; a dropped link leaves an orphaned episode and silently loses a source.
  - **Temporal invalidation**: Graphiti adds an invalid date to the mutated edge and records the episode that superseded it: "which episode superseded this fact, and when — `valid_at` / `invalid_at`" (05:41).

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-05-00.jpg]]

### Metadata projection: tag once, inherit everywhere

- Slide (07:20): "Tag the episode once, at ingestion. Everything derived from it inherits the tag." The EHR episode is tagged `source=EHR · verified=true`; the Patient and Penicillin nodes and the allergy fact carry `source=EHR · inherited`. An agent that wants only facts from verified clinical sources filters on the tag while walking the graph: "one tagging action at ingestion supports evaluating the veracity of a fact" (06:43) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]). See [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-07-20.jpg]]

- Mixed-trust parents (07:25): when one of three parents is unverified, policy depends on the cost of each error. For an allergy flag, any one source should block the prescription (missing it could be deadly); for "consent on file for procedure", every parent must be verified (acting on unverified consent is the mistake). Same shape, opposite policies. Graphiti exposes which episodes carry the tag, and the agent applies the business rule; "that's not necessarily something that we bake into the graph. It's situational" (08:26) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).

### Deletion is the inverse walk

- Retention policies and right-to-be-forgotten requests require deleting source data (08:57). Slide "Deletion is the inverse problem" (10:18): `remove_episode("ep-9a03")` deletes the intake-chat episode; the allergy fact keeps two parents and survives, while "Patient prefers contact by chat", derived only from that episode, is removed. Rule: "A fact is only deleted if no remaining episodes support it" ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-10-18.jpg]]

### Key insights and cost

- Closing slide (12:00): "LLM graph construction is lossy and generative — lineage must be engineered in, not logged after"; store sources verbatim and link every derived node and edge back to them; the same edges give compliance, verification, debugging, filtering and deletion ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).
- "Lineage and provenance is expensive. Graph construction is really expensive" the way Graphiti does it, and Zep has worked on cutting the cost and latency of generating graph artifacts (11:31). No numbers given ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-12-00.jpg]]

### Q&A: the ingestion pipeline, search and markdown

- Not all provenance lives in the graph: weighting edges by relevance and provenance across many edges use tracing in a separate data structure in Zep, not in Graphiti (12:25) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).
- Search: Graphiti offers vector similarity search over textual artifacts, full-text search and graph operations such as BFS (depending on the graph database), so the agent can search semantically or walk, and reach provenance from any hit (13:36) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]). See [[Hybrid Search]].
- `add_episode` pipeline (15:13): episodes are nodes, and other derived artifacts are nodes too so they get lineage. A single-shot LLM extraction yields entities, relationships and candidate facts as subject-verb-object triples; then deduplication of entities and deconfliction of facts. Example: "Daniel loves Adidas shoes", then three months later he returns them with an angry note, so the old fact is invalidated. Where possible Zep avoids LLMs in this step and uses classic IR and NLP techniques (entropy, SimHash) that are "far cheaper, far faster", more deterministic (17:14). A reflection step checks accuracy and records why something changed, not only that it is related (20:04) ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]).
- File-based memory and wikis (18:07): "markdown suffers from provenance"; when lines in a file mutate it is hard to know why, and multi-agent, multi-user, multi-source markdown at scale is hard to manage. Files "work really well" for desktop, single-user, single-agent use and sometimes on servers, but break down for Zep's enterprise problems ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]). See [[Memory Engineering]].

## Entities

- [[Zep]]: Daniel Chalef's company; enterprise agent-memory infrastructure built on Graphiti, its open-source temporal graph framework. Chalef has no page of his own.
- [[Neo4j]]: one of four graph backends Graphiti runs on, next to FalkorDB, Amazon Neptune and Zep's own Kőnig (plain mentions).
- Plain mentions: Microsoft (track sponsor on the title slide).

## Concepts

- [[Graph RAG]] (provenance as lineage edges, temporal invalidation), [[Memory Engineering]] (files vs graph for memory), [[Metadata Filtering]] (metadata projection, trust filters), [[Retrieval Engineering]] (hub), [[Hybrid Search]] (vector, full-text and BFS in one store), [[LLM Wiki]] (a markdown knowledge base, the target of the "markdown suffers from provenance" answer; related only).

## Notable Quotes

- "Synthesis often destroys the paper trail of how these outputs were originated" (00:20).
- "The store keeps changing underneath your pointer" (03:26).
- "Tracing a fact to its source is just a graph walk" (04:50).
- "A fact is only deleted if no remaining episodes support it" (09:56).
- "Markdown suffers from provenance" (18:07).

## Transcript Corrections

- 00:20, 00:51, 13:02 and throughout "provenence" → "provenance" (title, slides)
- 01:12 and throughout "Graffiti", "gravity database" → "Graphiti" (description, slide)
- 12:25, 20:30 "Zap" → "Zep" (description, slide); "zap the QR codes" → "scan the QR codes" (Inference: context)
- 01:55 "penicellin" → "penicillin" (slide)
- 06:06 "So gaining graffiti" → "So again, in Graphiti" (Inference: context)
- 09:25 "intake chart data" → "intake chat data" (slide "intake_chat")
- 14:19 "ad ed episode", "ad episode" → `add_episode` (Inference: context, Graphiti method)
- 16:21 "deconliction", "dduplication" → "deconfliction", "deduplication" (context)
- 17:14 "sim hash", "ddupe" → "SimHash", "dedupe" (context)
- 19:10 "question on the right bag" [?]: likely "on the write path" (Inference: context; the question is how facts get created)

## Open Questions

- Graph or files for memory? Chalef says markdown memory "suffers from provenance" and breaks down for multi-agent, multi-user, multi-source enterprise cases ([[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]); [[Letta]]'s filesystem result and Lance Martin's "let the model structure and maintain its own memory" favour files ([[Memory Engineering#Open Questions]]). Inference: git history plus per-claim citations, as in an [[LLM Wiki]], is one file-based answer to provenance he does not address; it records which source supports a sentence but not the entity-merge lineage he describes.
- Cost: he calls graph construction with lineage "really expensive" and gives no cost, latency or token numbers, the same gap noted on [[Graph RAG#Open Questions]].
- The mixed-trust policies (any parent vs every parent) live in the agent, not the graph; how an agent is told which rule applies to which fact type is not shown.
- 19:10 "on the right bag" [?] is not recoverable from the capture.
