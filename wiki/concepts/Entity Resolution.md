---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-18-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-20-42.jpg]]", "[[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]", "[[raw/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da]]", "[[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]", "[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]"]
related: ["[[2026-12-03 From Filesystems to Databases]]", "[[2026-10-10 Beyond RAG A Relational Context Engine]]", "[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[Document Parsing]]", "[[Graph RAG]]", "[[Text-to-Query]]", "[[Ontology Engineering]]", "[[Retrieval Engineering]]", "[[Human-in-the-Loop]]", "[[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]", "[[2026-10-11 RAG Needs a Map GraphRAG]]"]
supersedes: []
superseded_by: []
tags: [retrieval, entity-resolution, knowledge-graphs]
aliases: [Identity Resolution, Record Linkage, Entity Matching, Deduplication of Entities]
---

Entity resolution decides which mentions across documents and systems refer to the same company, person or fund, and merges them into one record. Sources in the wiki treat it as the step where most of the work in building a structured context layer lies, and all of them do it mostly without an LLM ([[2026-12-03 From Filesystems to Databases]]; [[2026-10-10 Beyond RAG A Relational Context Engine]]).

## Explanation

### Why it is hard

- Joe Zein (Soal Labs) calls it "where most of the work is" when turning 20 years of private-equity folders into a database: GS vs The Goldman Sachs Group, two unrelated companies called Vertex, a fund vs its co-invest vehicle, a company renamed after an acquisition, parent vs child ([[2026-12-03 From Filesystems to Databases]]).

![[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-18-14.jpg]]
- Medical claims (Denys Linkov, Wisedocs, October 2026): duplicates can exceed 50% of records in some jurisdictions, partly from claimants resending to chase slow claims; records get commingled with other patients ("Bob Joe and Bob Joe Jr."), a HIPAA violation that can change a decision; and a long-tenured worker's history must be rebuilt across name changes, moves and providers ([[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]).

### A classical pipeline

Zein's six steps, each with open-source tools ([[2026-12-03 From Filesystems to Databases]]):

1. **Coreference** inside each document ("he", "the company" back to the name): coreferee or fastcoref.
2. **Normalize**: cleanco strips legal suffixes, nameparser splits person names, libpostal standardizes addresses.
3. **Block**: comparing every record with every other means billions of pairs, so compare only plausible ones: exact keys first (web domain, CRM ID, aliases, LEI), then trigram (pg_trgm) and vector (pgvector) similarity inside Postgres.
4. **Score**: Splink's probabilistic record linkage learns, per field, how often it agrees for true matches and by chance, using expectation maximization with no labeled set; names compared with Jaro-Winkler and RapidFuzz. A co-occurrence graph adds a neighborhood score (Jaccard or Adamic-Adar), since names cannot tell two people apart but their neighbors can.
5. **Cluster**: connected components, then Leiden to split oversized clusters chained by one weak link.
6. **Review and survive**: above 0.95 merge automatically with spot checks, 0.5–0.95 to a person, below 0.5 apart; survivorship picks the golden record by source precedence (CRM, then internal documents, then received documents; newest wins ties); every merge is logged and reversible.

![[raw/assets/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs/00-20-42.jpg]]

### Deterministic first, LLM as tiebreaker

- Peter Werry (Unblocked) resolves "open PRs by Rashin" against a GitHub login with deterministic string rules (exact login, name contains, word prefix, fuzzy login) built into a directory at ingestion, returning the alias set; an LLM tiebreaker is a "sledgehammer" used only when needed ([[2026-10-10 Beyond RAG A Relational Context Engine]]). See [[Text-to-Query]].
- Zein's pipeline likewise uses no LLM in resolution; graphs serve only as a compute step for the co-occurrence score ([[2026-12-03 From Filesystems to Databases]]).

### Merges and provenance

- Daniel Chalef ([[Zep]]): when "J. Smith" and "John Smith" merge, "merging entities must union their lineage", or a source is silently lost ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]).
- Zein keeps lineage in relational form: every extracted row has a NOT NULL source document with a foreign key, and every merge is logged and reversible ([[2026-12-03 From Filesystems to Databases]]). Inference: both make merges undoable without losing sources, one in graph edges, one in tables and a merge log.

## Related Ideas

- [[Document Parsing]]: extraction produces the mentions that resolution merges.
- [[Graph RAG]]: LLM-built graphs need resolution before traversal is meaningful.
- [[Ontology Engineering]]: the entity types (people, accounts, deals) resolution targets.
- [[Human-in-the-Loop]]: the ambiguous band goes to a person.
- [[Retrieval Engineering]]: hub for the retrieval line.

## Open Questions

- No source in the wiki reports resolution accuracy (precision and recall of merges) or how much the review band costs in human time.
- LLM-based or classical? The wiki's sources use classical record linkage and string rules; Graphiti-style LLM-built graphs merge entities with LLM extraction ([[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]). No comparison exists.
