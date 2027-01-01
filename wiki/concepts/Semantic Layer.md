---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-36-20.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-22-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-23-34.jpg]]", "[[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]", "[[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]", "[[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]"]
related: ["[[Ontology Engineering]]", "[[Context Engineering]]", "[[Validation Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Domain-Driven Design]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Ignacio Martinez]]", "[[Memory Engineering]]", "[[Harness Engineering]]", "[[Oracle]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[Neo4j]]", "[[Graph RAG]]", "[[Retrieval Engineering]]", "[[2026-10-10 Beyond RAG A Relational Context Engine]]", "[[Text-to-Query]]", "[[2026-11-30 Scaling Enterprise AI Platform Challenges Beyond MCP]]", "[[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ontology, data, text-to-sql, retrieval, product]
aliases: [Semantic Model, Metrics Layer, Semantic Layers, Umwelt, The Unsaid]
---

A semantic layer is a modeled layer of datasets, keys, relationships, fields and metrics that an LLM queries instead of writing raw SQL ([[2026-11-30 Ontology Engineering Research]]). It is one of four artifacts that carry an ontology for agents, and 2023-2026 benchmarks show it still beats raw text-to-SQL, though most of that evidence is vendor-run ([[2026-11-30 Ontology Engineering Research]]).

## Explanation

- The LLM picks metrics and dimensions; the semantic engine writes the query. dbt Labs: "With text-to-SQL, failure looks like a plausible but incorrect answer. With the Semantic Layer, failure looks like an error message." ([[2026-11-30 Ontology Engineering Research]]).
- A small hand-written semantic document also works: 4 KB of semantic-layer text in the prompt raised accuracy by 17-23 points on three frontier models ([[2026-11-30 Ontology Engineering Research]]).
- Limit: a semantic layer answers only what has been modeled; out-of-scope questions return errors ([[2026-11-30 Ontology Engineering Research]]).
- Standardization: Snowflake, Salesforce, dbt Labs, RelationalAI and others announced the Open Semantic Interchange on 2025-09-23; dbt Labs open-sourced MetricFlow under Apache 2.0 as a reference implementation; the v0.1 spec went live on 2026-01-27; the project entered the Apache Incubator as "Apache Ossie" on 2026-07-10 ([[2026-11-30 Ontology Engineering Research]]). Tableau says the spec lets engineers "embed synonyms and instructions directly into the code" for AI ([[2026-11-30 Ontology Engineering Research]]).

- As a harness layer ([[Ignacio Martinez]], [[Oracle]], 2026): layer 5 of his seven, "teach the agent what your schema means". Slide definition: "A machine-readable description of what your data means: comments, annotations, trusted joins, business views and real workload, scanned into a searchable catalog so the agent reasons about your schema instead of guessing column names", kept fresh on a schedule to track drift (34:28) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- Umwelt: after the biologist Jakob von Uexküll, every organism perceives reality only through its own lens; "the semantic layer is essentially the agent's Umwelt" (35:22). What it must hold is "the unsaid": tribal and institutional knowledge (how data is modeled, how queries run, what metadata means) that colleagues never spell out. "The hard part is not remembering the conversation. It is everything the conversation assumes." (36:20) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

![[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-36-20.jpg]]
- As a graph (Zach Blumenfeld, [[Neo4j]], July 2026): a metadata graph of database, schema, tables, columns, sample values and join paths, built from the information schema's keys, query logs or manual definitions (Neo4j's Neocarta, served over MCP), lets the agent read the join path before writing SQL. "It can write the join — it just guesses the keys"; the graph "does not make the join possible; it makes it deterministic and auditable" ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
- His distinction (course table): an ontology lets the agent interpret and reason; a semantic layer maps raw sources to agreed terms, metrics and relationships so it can query accurately; a virtual graph lets it query with traversals and algorithms ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]). See [[Ontology Engineering]].

![[raw/assets/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac/00-22-52.jpg]]

## Examples

- data.world benchmark (Sequeda et al., November 2023, vendor-run): GPT-4 zero-shot over an insurance SQL schema answered 16.7% of 43 questions; with a knowledge-graph representation, 54.2% ([[2026-11-30 Ontology Engineering Research]]).
- dbt Labs rerun (April 2026, 11 questions × 20 runs): on the modeled project, text-to-SQL 90.0% (Claude Sonnet 4.6) and 84.1% (GPT-5.3 Codex) vs semantic layer 98.2% and 100.0%. On the original schema, text-to-SQL rose from 32.7% (2023) to 64.5% (2026) and the semantic layer from 60.5% to 72.7%. Questions with too many entity hops scored 0% until three LLM-generated models were added. Vendor-run, small sample ([[2026-11-30 Ontology Engineering Research]]).
- Independent paired benchmark (Rumiantsau and Fokeev, April 2026): 100 Contoso Retail questions on three models; schema only 45.5-50.5%, schema plus a 4 KB semantic document 67.7-68.7%; gain 17-23 points, p < 0.01 ([[2026-11-30 Ontology Engineering Research]]).
- [[WorkOS]] (July 2026): semantic tables in Snowflake describe product utilization and customer conversations, and the MCP gateway's tool descriptions tell the agent which table holds what and to write queries against them; no accuracy numbers are given ([[2026-09-27 No That's Not a Software Factory]]).
- Why a shared vocabulary is needed (Netflix, November 2026): "watched" meant the card average (12.4M) to the analytics connector and the peak at the fight (nearly 17M) to the live connector; "your LLM cannot solve this for you", the business must define the term, and the owning teams' decision on what the word means is one of the talk's three judges ([[2026-11-30 Scaling Enterprise AI Platform Challenges Beyond MCP]]).

- Why data science gains may lag coding (an audience member in Joel Becker's METR session, November 2025): thousands of similarly named tables ("5,000 tables with the name impressions" at LinkedIn), fields whose meaning changed at undocumented cut-off dates, and questions whose data sits in no one system; models write SQL well but fail on complex analyses ([[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]).

## Related Ideas

- [[Ontology Engineering]]: the semantic layer is the data-level carrier of term meaning ([[2026-11-30 Ontology Engineering Research]]).
- [[Validation Engineering]]: the semantic layer turns a silent wrong answer into a visible error ([[2026-11-30 Ontology Engineering Research]]).
- [[Context Engineering]]: a semantic document is high-value context ([[2026-11-30 Ontology Engineering Research]]).
- [[Retrieval-Augmented Generation]]: knowledge graphs and GraphRAG are a different carrier, aimed at retrieval rather than queries ([[2026-11-30 Ontology Engineering Research]]).
- [[Text-to-Query]]: the raw-query alternative and the scaffolding it needs (schema discovery, identity resolution, validation, retries) ([[2026-10-10 Beyond RAG A Relational Context Engine]]).

## Open Questions

- Will better models make the semantic layer unnecessary? Raw text-to-SQL roughly doubled from 2023 to 2026, but the semantic layer still led on accuracy-critical questions ([[2026-11-30 Ontology Engineering Research]]).
- Most evidence is vendor-run (data.world, dbt Labs); only one independent study confirms the gain ([[2026-11-30 Ontology Engineering Research]]).
- Scope: the research notes define the semantic layer as a modeled metrics layer the LLM queries instead of writing SQL ([[2026-11-30 Ontology Engineering Research]]); [[Ignacio Martinez]] uses it for a broader searchable catalog of schema meaning and organisational knowledge that the agent reads, not a query engine ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- How bad is raw text-to-SQL on multi-table joins? A Neo4j course page cites "a 78.57% error rate on queries touching four or more tables" on unnamed independent enterprise benchmarks ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]); dbt Labs' April 2026 rerun has text-to-SQL at 84–90% on a modeled project and 64.5% on the original schema ([[2026-11-30 Ontology Engineering Research]]). Different benchmarks and table counts; both are cited by vendors of the fix.
