---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-08-12.jpg]]", "[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]", "[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]", "[[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]", "[[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]"]
related: ["[[2026-10-10 Beyond RAG A Relational Context Engine]]", "[[2026-05-08 Agentic Search for Context Engineering]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Semantic Layer]]", "[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Tool Engineering]]", "[[Validation Engineering]]", "[[Metadata Filtering]]", "[[Agentic Search]]", "[[Elastic]]", "[[Neo4j]]", "[[Bash Is All You Need]]", "[[Context Engineering]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-12-03 From Filesystems to Databases]]", "[[Entity Resolution]]", "[[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]", "[[2026-10-11 RAG Needs a Map GraphRAG]]", "[[2026-10-11 Vector Isn't Enough Hybrid Search]]", "[[2026-10-22 How to Test AI Agents When No Benchmark Exists]]"]
supersedes: []
superseded_by: []
tags: [retrieval, text-to-query, text-to-sql, tools, evals]
aliases: [Text-to-SQL, Text2SQL, NL2SQL, Text to SQL, Structured Query Synthesis, Query Synthesis, Text-to-Cypher, Query Execution Tool]
---

Text-to-query is the structured half of retrieval: the model turns a natural-language question into a database query (SQL, ES|QL, a MongoDB pipeline, Cypher) and the system runs it, instead of ranking passages by similarity. It answers what similarity search cannot: counts, filters, time windows, joins ("which PRs did I merge last week?"). The sources agree that writing the query is the easy part; the hard part is the scaffolding around it: schema, join paths, identity, validation and error feedback ([[2026-10-10 Beyond RAG A Relational Context Engine]]; [[2026-05-08 Agentic Search for Context Engineering]]).

## Explanation

### Why retrieval needs a query half

- "Retrieval has two halves": semantic retrieval handles content questions; structural questions ("who reviewed payments the most", "open PRs", a weekly ratio since January) "are queries. They're not semantic searches", because that information is not encoded in a vector store (Peter Werry, Unblocked, July 2026) ([[2026-10-10 Beyond RAG A Relational Context Engine]]).
- Aggregations belong in the query: asked how many sessions fall on one day, an agent with an ES|QL tool filters and counts in one call (27), where a search tool would return every record for the model to count, filling the window, and "LLMs are notoriously bad at counting things" (Leonie Monigatti, [[Elastic]], April 2026) ([[2026-05-08 Agentic Search for Context Engineering]]).
- Multi-hop joins are where it breaks: a Neo4j course page cites "a 78.57% error rate on queries touching four or more tables" on independent enterprise benchmarks; "it can write the join — it just guesses the keys" (Zach Blumenfeld, [[Neo4j]], July 2026) ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-08-12.jpg]]

### The scaffolding

| Piece | What it does | Source |
|---|---|---|
| Schema | Discover it at runtime by sampling documents (enums inferred procedurally), or read it from a metadata graph of tables, columns and join paths | Werry ([[2026-10-10 Beyond RAG A Relational Context Engine]]); Blumenfeld ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]) |
| Semantic layer | Map raw data to agreed terms and metrics so the model picks metrics, not raw SQL | [[Semantic Layer]] ([[2026-11-30 Ontology Engineering Research]]) |
| Identity | Map "Rashin" to `rasharab` with deterministic string rules and an LLM only as tiebreaker | Werry ([[2026-10-10 Beyond RAG A Relational Context Engine]]) |
| Context | Current date and time and who is asking, so "last week" and "my PRs" resolve | Werry ([[2026-10-10 Beyond RAG A Relational Context Engine]]) |
| Query-language knowledge | A skill with the syntax rules the model gets wrong (ES\|QL wildcards are `*`, not `%`); vendor Cypher skills to avoid outdated syntax | Monigatti ([[2026-05-08 Agentic Search for Context Engineering]]); Blumenfeld ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]) |
| Validation | Treat the query as untrusted: block code-executing and backtracking operators and internal fields, inject tenant and ACL filters server-side | Werry ([[2026-10-10 Beyond RAG A Relational Context Engine]]) |
| Error feedback | Return the error text so the model rewrites the query, with a retry cap; decide whether zero rows is an answer or a failure | Werry ([[2026-10-10 Beyond RAG A Relational Context Engine]]); Monigatti ([[2026-05-08 Agentic Search for Context Engineering]]) |
| Full-text | Add a text index for topic questions; filters cannot match free text | Werry ([[2026-10-10 Beyond RAG A Relational Context Engine]]) |

- Procedural first: both schema inference and identity resolution "can be solved just using simple procedural tricks"; an LLM there is a "Thor hammer" or "sledgehammer" (Werry) ([[2026-10-10 Beyond RAG A Relational Context Engine]]).
- Force structure: Unblocked gives `claude-haiku-4-5` one tool with `tool_choice` set, so it must emit a `QueryPlan` (collection plus pipeline) ([[2026-10-10 Beyond RAG A Relational Context Engine]]). See [[Tool Engineering]].
- Parameter complexity: a whole query string is the hardest parameter an agent can be asked for; Monigatti moved from GPT-5.4 nano to mini for it, and Elastic found stronger models cut parameter errors a lot but not to zero ([[2026-05-08 Agentic Search for Context Engineering]]).
- Tool or shell? [[Thariq Shihipar]] gives a sensitive, fixed-schema database a structured tool and full SQL to bash or code, "because the model fixes queries by running them and reading errors" ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Bash Is All You Need]].

## Examples

- Unblocked's open-source document query engine over GitHub PRs: schema discovery, identity resolution, Haiku synthesis, operator allow-list, retry loop, `$text` index; "PRs with authentication in the title" went from a blocked regex to NoResults to 8 rows (vendor demo) ([[2026-10-10 Beyond RAG A Relational Context Engine]]).
- `execute_esql_query` over a conference schedule in Elasticsearch, fixed with a short ES|QL skill, then answering filter-plus-count questions ([[2026-05-08 Agentic Search for Context Engineering]]).
- A metadata graph (Neo4j's Neocarta) of six BigQuery tables and five join paths read by Claude Code before writing SQL for "which vehicles received part IC-2042?" ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).
- Benchmarks on the semantic-layer side: dbt Labs' April 2026 rerun, text-to-SQL 84–90% on a modeled project and 64.5% on the original schema, semantic layer 98–100% and 72.7% (vendor-run) ([[2026-11-30 Ontology Engineering Research]]). See [[Semantic Layer#Examples]].
- Schema hallucination as an agent failure (Snorkel AI, June 2026): on FinQA, Qwen3-235B guessed table and column names instead of calling `get_table_names` and `get_table_info`, and other models flooded their context with `SELECT *`; RL on a 4B model fixed the tool discipline ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).
- The query needs the data first (Denys Linkov, Wisedocs, 2026): "find a nearby, affordable doctor with top-50% outcomes for this ankle injury" is one SQL query only after claims are extracted into structured tables (injury date, ICD-10 and CPT codes, billed and paid) written back to the data lake ([[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]).
- Text-to-Cypher as one agent tool among two (Neo4j Aura Agent, 2026): vector similarity for content questions, natural-language-to-Cypher for counts and traversals; the count it returned was wrong because the graph held duplicates, caught by querying the database directly ([[2026-10-11 RAG Needs a Map GraphRAG]]).
- Answer-first text-to-SQL tests (Nathanael Weill, Air Canada, October 2026): pull a slice of data with a query you wrote, generate the plain-text question that leads to it, run the agent's query and compare rows in code ([[2026-10-22 How to Test AI Agents When No Benchmark Exists]]).

## Related Ideas

- [[Semantic Layer]]: queries through modeled metrics instead of raw SQL.
- [[Metadata Filtering]]: the filter half of a query, including permissions as server-side filters.
- [[Validation Engineering]]: a generated query is untrusted output that needs checking before it runs.
- [[Retrieval-Augmented Generation]] and [[Hybrid Search]]: the semantic and lexical halves next to it.
- [[Agentic Search]]: a query tool is one of the general-purpose, "high ceiling" tools an agent searches with.
- See also: [[Context Engineering]].
- Typed tools instead of free queries: Soal Labs exposes each question as one SQL query behind a type signature (company ID, two-hop limit) on MCP, so the same question gives the same rows every run ([[2026-12-03 From Filesystems to Databases]]).
- [[Entity Resolution]]: identity resolution as a step before querying.

## Open Questions

- How reliable is raw text-to-SQL on multi-table joins? 78.57% error on four or more tables (unnamed benchmark, cited by Neo4j) ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]) against 84–90% accuracy on dbt Labs' modeled project ([[2026-11-30 Ontology Engineering Research]]). Different tasks, both cited by sellers of the fix.
- Skill, prompt rule or validator? Monigatti teaches syntax with a skill and calls one-line prompt fixes band-aids ([[2026-05-08 Agentic Search for Context Engineering]]); Werry combines a prompt rule ("never `$regex` on text") with a validator that blocks the operator ([[2026-10-10 Beyond RAG A Relational Context Engine]]). Inference: the validator is the only one of the three that holds when the model ignores instructions.
- No source here measures how often generated queries are wrong after the scaffolding is in place.
  - Partly answered (2027-01-01): dbt Labs' April 2026 rerun measures accuracy with a semantic layer in place: 98.2% and 100.0% on the modeled project and 72.7% (up from 60.5%) on the original schema, over 11 questions × 20 runs. It is vendor-run on a small sample; no independent measurement exists ([[2026-11-30 Ontology Engineering Research]]).
