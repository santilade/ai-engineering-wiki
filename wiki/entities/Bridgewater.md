---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-03-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-13-32.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-16-connect-ai-to-billions-of-legal-documents-simon-eskildsen-tu]]"]
related: ["[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[turbopuffer]]", "[[Retrieval Engineering]]", "[[Metadata Filtering]]", "[[Ontology Engineering]]", "[[Agentic Search]]", "[[Eval Datasets]]", "[[Memory Engineering]]", "[[Legora]]", "[[Vector Databases]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Hybrid Search]]", "[[Retrieval-Augmented Generation]]"]
supersedes: []
superseded_by: []
tags: [retrieval, company, enterprise-search, finance]
aliases: [Bridgewater Associates, Bridgewater Vault, AIA Labs, AIA, Artificial Investment Associate]
---

Bridgewater Associates is an investment firm whose research process has for 50 years encoded how markets and economies work into systematic rules and models on structured data. Its Vault, built in house, does the same for unstructured data: over 100 million documents, served to about 300 investors and to agents ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).

## Details

- **The Vault**: a repository of external and internal unstructured data and the platform that "indexes, organizes and secures" it. About 100 million documents with thousands added every day, from 135 external sources (news, research, transcripts, policy documents) plus internal memos, meeting transcripts and debate. Each document is tagged against the firm's ontology with the countries, concepts, markets and time period it discusses. Built in house because no data vendor gave enough control (self-reported) ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). See [[Ontology Engineering]].
- **Search**: designed for two consumers, humans (precision, ~300 words per minute, ~100 queries an hour) and agents (recall, 30,000+ words per minute, 100+ queries a second, thousands for swarms), along five dimensions: recall, precision, filtering, entitlements and scale. A 200-question hand-labelled benchmark moved precision at 10 from about 60% to 90–95%, the last step being agentic search; filtered vector search runs on [[turbopuffer]]'s native filtering (self-reported) ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). See [[Metadata Filtering]], [[Eval Datasets]], [[Agentic Search]].
- **Access**: email-era habits ported (subscribed lists as saved searches, folders as saved collections), then dynamic topic feeds and collections handed to agents; available in chat, a phone app, Slack, the IDE and a CLI for agents ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- **Agents on top** ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]):
  - AIA (artificial investment associate) and AIA Labs: the effort to put a machine at the center of the research loop; its reasoning engine combines the Vault and market history.
  - Pocket Analyst (hours of research in minutes, for a few dollars) and Researcher (long-horizon projects over days or weeks).
  - Forecaster (AI-generated macro-relevant predictions) and investment signals built from Vault data.
  - Investor Workbench: an always-on agent that proposes topics with a summary and evidence; the synthesis from each follow-up is written back to the Vault, which they call compounding. See [[Memory Engineering]].
- **People**: Sam Green, team lead for Applied AI at AIA Labs, and Aaron Linsky, head of product engineering, gave the AI Engineer New York 2026 talk ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).

## Relationships

- Customer of [[turbopuffer]], chosen over pre- and post-filtering approaches for filtered vector search and agent query load ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- A second enterprise turbopuffer customer in the wiki is [[Legora]] (legal documents, one namespace per project and per jurisdiction) ([[2026-09-16 Connect AI to Billions of Legal Documents]]); see [[Vector Databases]].
- See also: [[Hybrid Search]], [[Retrieval-Augmented Generation]].

## Open Questions

- Which retrievers sit under Vault search, what the five precision improvements were, and how entitlements are enforced are not stated ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
