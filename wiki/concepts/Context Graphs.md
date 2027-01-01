---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-09-56.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/retrieval/ai-engineer/2026-07-23-ai-on-your-lakehouse-context-comes-in-shapes-not-queries-zac]]", "[[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]", "[[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]"]
related: ["[[Ontology Engineering]]", "[[Memory Engineering]]", "[[Decision Log]]", "[[poteto]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[Architecture Decision Records]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Token Efficiency]]", "[[2026-05-03 Context Is the New Code]]", "[[Retrieval Engineering]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[Graph RAG]]", "[[Neo4j]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[2026-06-26 A Genius With Amnesia]]", "[[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]", "[[2026-12-03 From Filesystems to Databases]]", "[[2026-10-11 RAG Needs a Map GraphRAG]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ontology, memory, knowledge-graphs, retrieval, self-hosting]
aliases: [Context Graph, Decision Trace, Decision Traces, Systems of Record for Decisions]
---

A context graph is a proposed "system of record for decisions": agents in a workflow record why each choice was made, as decision traces, at the moment they decide ([[2026-11-30 Ontology Engineering Research]]). Sources disagree on whether it is a new platform category or a convergence of older practice ([[2026-11-30 Ontology Engineering Research]]).

## Explanation

- Foundation Capital (Jaya Gupta, Ashu Garg, 2025-12-22) argued the next big platforms will be "systems of record for decisions"; agents record traces "at decision time, as a first-class record". They called it a trillion-dollar opportunity ([[2026-11-30 Ontology Engineering Research]]).
- Forrester (Charles Betz, 2026-04-10) answered that context graphs are "a convergence, not an invention": enterprise architecture, CMDBs and process mining built the parts over decades, and the thesis is weak where decisions happen in meetings and calls ([[2026-11-30 Ontology Engineering Research]]).
- Forrester splits a context graph into two layers: entity grounding (what exists and who owns it) and decision traces (why choices were made). "Each layer is weak without the other" ([[2026-11-30 Ontology Engineering Research]]).
- Failure mode: "Persistence is never the hard part; fidelity is." Without curation the graph becomes a log "where everything is stored and nothing is maintained", and agents learn from outdated precedents ([[2026-11-30 Ontology Engineering Research]]).
- [[poteto]] finds terms like "company brain" or "context graph" overcomplicated ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Examples

- [[Uber]]'s context graph (June 2026) is the entity-grounding kind: one graph of "how Uber runs" with 150+ node and edge types and 40M+ nodes and edges (engineers, teams, services, repositories, code changes, feature flags, API endpoints, design docs, incidents, on-call, experiments, pipelines, datasets), fed from the asset registry, code review, issue tracker, planning, incident management, feature flags and CI/CD. It replaces crawling 20 to 30 systems, each with its own skill or MCP, which "burns tokens", adds latency and makes outcomes unpredictable. Planning, ownership, on-call RCA, data analysis and security use cases plug into it ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Uber's example question "What % of Mobility trips in India use Cash?": both runs answered correctly; with the graph 44 s, $0.38 and 8 tool calls, without it 627 s, $2.75 and 94 tool calls (93 of them bash calls exploring) ([[2026-08-21 Building Blocks for Uber's Software Factory]]). See [[Token Efficiency]].

![[raw/assets/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise/00-09-56.jpg]]

- Agent logs as decision traces ([[Patrick Debois]], May 2026): his slide on the Agent Trace Spec (v0.1.0 RFC, January 2026, backed by Cursor, Cognition, Cloudflare, Vercel, git-ai, opencode, Jules and Amp) quotes Foundation Capital's context-graphs definition, "not just what happened, but why"; Entire indexes agent sessions alongside commits. He uses such logs to find context agents were missing ([[2026-05-03 Context Is the New Code]]).
- Session graph over repo graph (Victor Savkin, Nx, June 2026): a repository dependency graph (owned and open-source repos) under a graph of agent sessions and the decisions in them, "a faithful picture of the work in your organization"; a reviewer resumes the author's session and asks the agent about the decisions instead of asking the person ([[2026-06-26 A Genius With Amnesia]]).
- A consumer context graph (DoorDash, 2026): consumers, brands, taxonomies, merchants and LLM-extracted keywords as typed nodes; Context GNN embeddings beat the production retriever's retrieval AUC by 11-13% across taxonomy levels and 3% at brand level, helping most where interactions are sparse (self-reported) ([[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]).

## Related Ideas

- [[Ontology Engineering]]: entity grounding is the ontology half of a context graph ([[2026-11-30 Ontology Engineering Research]]).
- [[Memory Engineering]]: the research notes treat decision traces as long-term organizational memory ([[2026-11-30 Ontology Engineering Research]]).
- [[Graph RAG]]: retrieval and agent memory over an entity graph; [[Neo4j]]'s GraphAcademy teaches context graphs next to agent memory ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
- [[Decision Log]]: Inference: a project-level decision log is a small, hand-kept form of decision traces.
- [[Patrick Debois]]'s team ledger records each decision as one appended line that every agent reads at start, and he expects "some kind of new hybrid" infrastructure for it, since tickets are not built for search ([[2026-12-14 Multiplayer Software Factories]]). Inference: a team-scoped decision-trace store.
- Graph shapes over a lakehouse: [[Neo4j]]'s Blumenfeld lists context graphs among the company's current work next to ontologies, semantic layers and virtual graph ([[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]).

## Open Questions

- New category (Foundation Capital) or convergence of older tools (Forrester) ([[2026-11-30 Ontology Engineering Research]])?
- How to keep fidelity without manual curation ([[2026-11-30 Ontology Engineering Research]])?
- Two meanings of the term: Foundation Capital's context graph records decision traces ([[2026-11-30 Ontology Engineering Research]]); [[Uber]]'s is an organization-wide entity and relationship graph (who owns what, what depends on what) with no decision traces shown ([[2026-08-21 Building Blocks for Uber's Software Factory]]). Inference: Uber's graph is Forrester's entity-grounding layer on its own, which Forrester says is "weak without" the decision layer.
- [[poteto]] calls "context graph" overcomplicated ([[2026-10-13 Michelin Kitchen Not Software Factory]]); Uber reports it cut one query from 94 tool calls to 8 ([[2026-08-21 Building Blocks for Uber's Software Factory]]). Uber's comparison is one example, and the agent without the graph explored with bash, so it does not test a well-documented codebase against a graph.
- Cold start (Joe Zein, Soal Labs, 2026): decision traces are "the right idea" but capture the why only going forward; most functions have no schema, decision logs or history to start from, so the concept "has remained quite theoretical". His alternative mines past judgment from existing files (IC memos, rejected-deal emails, IC transcripts, model version history, board packs) into a Postgres system of record ([[2026-12-03 From Filesystems to Databases]]).
