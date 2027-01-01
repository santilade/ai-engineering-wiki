---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/security/ai-engineer/2026-10-25-can-your-ai-analyst-keep-a-secret-aaron-linsky-bridgewater-n]]"]
related: ["[[Bridgewater]]", "[[turbopuffer]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]", "[[Metadata Filtering]]", "[[Retrieval Engineering]]", "[[Context Rot]]", "[[Eval Datasets]]"]
supersedes: []
superseded_by: []
tags: [retrieval, security, person, finance]
aliases: [Linsky]
---

Aaron Linsky is head of product engineering at [[Bridgewater]] Associates, where he has worked for about 20 years, and the product owner of Vault search. At AI Engineer New York 2026 he gave two talks on the Vault: one on search quality for human and agent readers, one on permission-aware search with [[turbopuffer]] ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]; [[2026-10-25 Can Your AI Analyst Keep a Secret]]).

## Details

- Two consumers: humans need precision and read ~300 words a minute, agents need recall and read 30,000+; agents are "far less sensitive to precision", a claim the wiki's [[Context Rot]] sources dispute ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- "Vault search is bad" was the top complaint; his response was a hand-labelled benchmark, which took precision at 10 from about 60% to 90–95% (self-reported) ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). See [[Eval Datasets]].
- Platform dimensions he names: recall, precision, filtering, entitlements and scale ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).
- Entitlements: he modelled Vault permissions as users and groups on each document, filtered on every query; the first implementation "fell over tremendously" as documents grew, so he tested other providers and chose turbopuffer ([[2026-10-25 Can Your AI Analyst Keep a Secret]]). See [[Metadata Filtering]].
- On adoption: "we can't just drop [tools] on our investors' desks and expect them to be used"; the Vault ported email-era habits first ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]).

## Relationships

- Works at [[Bridgewater]]; co-presented with Sam Green (Bridgewater) and with Nikhil Benesch, CTO of [[turbopuffer]] ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]; [[2026-10-25 Can Your AI Analyst Keep a Secret]]).

## Open Questions

- His numbers (precision gains, agent query rates) are a customer's self-report; the latency and recall figures in the permissions talk are turbopuffer's ([[2026-10-25 Can Your AI Analyst Keep a Secret]]).
