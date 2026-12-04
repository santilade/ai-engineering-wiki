---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/karpathy-context-engineering-post]]"]
related: ["[[Context Engineering]]", "[[LLM Wiki]]", "[[qmd]]", "[[Progressive Disclosure]]", "[[Tool Search]]", "[[Context Rot]]", "[[Context Failure Modes]]", "[[Ontology Engineering]]", "[[Claude Code]]", "[[Andrej Karpathy]]", "[[Anthropic]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[Semantic Layer]]", "[[Tool Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-wiki, ai-engineering, llm-agents]
aliases: [RAG, GraphRAG]
---

Retrieving relevant documents, chunks or tool definitions at query time and inserting them into the model's context before it answers ([[2024-12-19 Building Effective Agents]]; [[2026-11-28 LLM Wiki Pattern]]). It is one of the "select" techniques of [[Context Engineering]] ([[2026-11-30 Context Engineering Research]]). Since 2025, coding agents have moved from embedding-based RAG toward agentic search with grep and file reads ([[2026-11-30 Context Engineering Research]]).

## Explanation

- Anthropic's "augmented LLM", the basic building block of agents, includes retrieval next to tools and memory ([[2024-12-19 Building Effective Agents]]).
- RAG is part of the "science" of context engineering in [[Andrej Karpathy]]'s list ([[2025-06-25 Karpathy Context Engineering Post]]); the AI Engineering Disciplines deck lists retrieval as the first method of context engineering ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Drew Breunig counts RAG as the "select" fix for long-context failures and says RAG is "very much alive" ([[2026-11-30 Context Engineering Research]]).
- Classic RAG retrieves raw chunks and re-derives the answer at every query ([[2026-11-28 LLM Wiki Pattern]]).

## Examples

- Agentic search in coding agents: Boris Cherny reportedly said early [[Claude Code]] used RAG with a vector index, but glob and grep worked better (index staleness, complexity, privacy), calling the evidence "mostly vibes". This is relayed by secondary sources. Claude Code and Codex favor grep and file reads ([[2026-11-30 Context Engineering Research]]).
- Windsurf: embedding search becomes unreliable as codebases grow, so it combines grep and file search, a knowledge graph and re-ranking ([[2025-07-02 LangChain Context Engineering for Agents]]).
- Anthropic: embedding-based retrieval before inference is being joined by just-in-time retrieval through tools ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- Anthropic's multi-agent research system contrasts its adaptive multi-step search with static RAG ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- RAG over tool descriptions: RAG-MCP (Gan and Sun, May 2025) cut prompt tokens by over 50% and raised tool selection accuracy from 13.62% to 43.13% on an MCP stress test. It is the academic version of [[Tool Search]] ([[2026-11-30 Tool Engineering Research]]).
- GraphRAG: vanilla RAG beats GraphRAG on single-hop detail questions, GraphRAG wins on multi-hop questions, and hybrid routing gave consistent gains (Han et al., KDD '26). GraphRAG-Bench (ICLR 2026) found GraphRAG "frequently underperforms vanilla RAG on many real-world tasks" ([[2026-11-30 Ontology Engineering Research]]).

## Related Ideas

- [[LLM Wiki]]: framed as an alternative that compiles knowledge once into linked pages instead of re-deriving it per query. An `index.md` catalog works without embedding RAG up to about 100 sources and hundreds of pages; [[qmd]] adds hybrid search once the index is not enough ([[2026-11-28 LLM Wiki Pattern]]).
- [[Progressive Disclosure]]: just-in-time loading by the agent itself, instead of retrieval before the call ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[Context Rot]]: Chroma's data that longer input degrades quality even when the fact is present supports retrieval over long context ([[2026-11-30 Context Engineering Research]]).

## Open Questions

- Vector RAG vs agentic search: coding agents prefer grep, but RAG supporters say this does not scale to non-code corpora ([[2026-11-30 Context Engineering Research]]).
- Long context vs retrieval: Chroma's evidence favors retrieval, but Chroma sells a retrieval database ([[2026-11-30 Context Engineering Research]]).
