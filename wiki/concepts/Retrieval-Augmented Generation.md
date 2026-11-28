---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/AI Engineering Disciplines.pptx]]"]
related: ["[[LLM Wiki]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[qmd]]", "[[Context Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Evaluation]]", "[[Agent Orchestration Patterns]]", "[[2026-10-08 AI Engineering Disciplines]]"]
supersedes: []
superseded_by: []
tags: [llm, retrieval, software-factories]
aliases: [RAG]
---
A method where an LLM retrieves raw document chunks at query time and answers from them; the [[LLM Wiki]] pattern is framed as an alternative ([[2026-11-28 LLM Wiki Pattern]]). In the software-factories line, retrieval is one of the techniques of [[Context Engineering]], and the AI Engineering Disciplines deck uses a RAG agent as a worked example ([[2026-10-08 AI Engineering Disciplines]]).

## Explanation

- RAG retrieves raw chunks on each query and re-derives the answer every time, so nothing accumulates between questions ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- The LLM Wiki avoids embedding-based RAG infrastructure at moderate scale by using an index file ([[2026-11-28 LLM Wiki Pattern#Key Points]]).
- Context engineering lists retrieval beside memory, summarization and ordering as ways to fill the context window ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).

## Examples

- Contract-management example: a deep-research RAG agent over contracts, mapped onto all eleven layers of the deck. Context comes from hybrid retrieval of contract chunks (Milvus) and policy relations (Neo4j), reranked, plus the last 5 chat messages ([[2026-10-08 AI Engineering Disciplines#Example 1: contract management (slide 14)]]).
- The deep-research agent delegates to a separate retriever agent that picks the store; a reflect node judges the evidence and retrieves again until it is sufficient, at most 3 rounds ([[2026-10-08 AI Engineering Disciplines#Example 1: contract management (slide 14)]]).
- Evaluation: an offline RAGAS set (faithfulness, context precision and recall, factual correctness), with the reranker compared separately ([[2026-10-08 AI Engineering Disciplines#Example 1: contract management (slide 14)]]).

## Open Questions

- The LLM Wiki source describes RAG briefly and from the point of view of its alternative; the deck shows one implementation but no comparison of RAG against other approaches. A dedicated source on RAG would raise confidence.
