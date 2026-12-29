---
type: concept
created: 2026-11-30
updated: 2026-12-29
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]"]
related: ["[[Ontology Engineering]]", "[[Memory Engineering]]", "[[Decision Log]]", "[[poteto]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[Architecture Decision Records]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ontology, memory, knowledge-graphs]
aliases: [Context Graph, Decision Traces, Systems of Record for Decisions]
---

A context graph is a proposed "system of record for decisions": agents in a workflow record why each choice was made, as decision traces, at the moment they decide ([[2026-11-30 Ontology Engineering Research]]). Sources disagree on whether it is a new platform category or a convergence of older practice ([[2026-11-30 Ontology Engineering Research]]).

## Explanation

- Foundation Capital (Jaya Gupta, Ashu Garg, 2025-12-22) argued the next big platforms will be "systems of record for decisions"; agents record traces "at decision time, as a first-class record". They called it a trillion-dollar opportunity ([[2026-11-30 Ontology Engineering Research]]).
- Forrester (Charles Betz, 2026-04-10) answered that context graphs are "a convergence, not an invention": enterprise architecture, CMDBs and process mining built the parts over decades, and the thesis is weak where decisions happen in meetings and calls ([[2026-11-30 Ontology Engineering Research]]).
- Forrester splits a context graph into two layers: entity grounding (what exists and who owns it) and decision traces (why choices were made). "Each layer is weak without the other" ([[2026-11-30 Ontology Engineering Research]]).
- Failure mode: "Persistence is never the hard part; fidelity is." Without curation the graph becomes a log "where everything is stored and nothing is maintained", and agents learn from outdated precedents ([[2026-11-30 Ontology Engineering Research]]).
- [[poteto]] finds terms like "company brain" or "context graph" overcomplicated ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Related Ideas

- [[Ontology Engineering]]: entity grounding is the ontology half of a context graph ([[2026-11-30 Ontology Engineering Research]]).
- [[Memory Engineering]]: the research notes treat decision traces as long-term organizational memory ([[2026-11-30 Ontology Engineering Research]]).
- [[Decision Log]]: Inference: a project-level decision log is a small, hand-kept form of decision traces.
- [[Patrick Debois]]'s team ledger records each decision as one appended line that every agent reads at start, and he expects "some kind of new hybrid" infrastructure for it, since tickets are not built for search ([[2026-12-14 Multiplayer Software Factories]]). Inference: a team-scoped decision-trace store.

## Open Questions

- New category (Foundation Capital) or convergence of older tools (Forrester) ([[2026-11-30 Ontology Engineering Research]])?
- How to keep fidelity without manual curation ([[2026-11-30 Ontology Engineering Research]])?
