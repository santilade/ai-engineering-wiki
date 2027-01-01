---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]"]
related: ["[[2026-10-19 Backtest Your Agent Against Yesterday's Web]]", "[[Agentic Search]]", "[[Evaluation Engineering]]", "[[Token Efficiency]]", "[[Cursor]]", "[[OpenProse]]", "[[2026-10-18 Stop Telling Agents How]]", "[[Agent Skills]]", "[[Retrieval Engineering]]"]
supersedes: []
superseded_by: []
tags: [retrieval, web-search, companies, evals]
aliases: [Exa Snapshot, Exa AI]
---

Exa is a web search engine built for AI agents, serving coding agents and apps (such as [[Cursor]] and Gamma) and financial firms through an API; in October 2026 it added Exa Snapshot, version-controlled search over past states of the web ([[2026-10-19 Backtest Your Agent Against Yesterday's Web]]).

## Details

- Products on the slide (October 2026, Exa-reported): ATLAS, a "regenerative" benchmark for deep and wide agentic search kept fresh so it cannot be trained on; Dynamic Highlights, which returns only the needed tokens ("~95% fewer tokens than full pages"); Exa Agent Ultra, deep research at "half the cost of Opus 5.5" on WANDR; Exa Snapshot with "400B+ snapshots of the web searchable by date" ([[2026-10-19 Backtest Your Agent Against Yesterday's Web]]). See [[Token Efficiency]].
- Index: about 100 billion documents tracking trillions of URLs; a version is stored whenever a page changes or is rediscovered. Content versioning returns a URL as of a date; versioned search runs a whole query as of a date, for backtesting without look-ahead bias ([[2026-10-19 Backtest Your Agent Against Yesterday's Web]]). See [[Evaluation Engineering]].
- Latency range: sub-300 ms search up to multi-minute research runs ([[2026-10-19 Backtest Your Agent Against Yesterday's Web]]).

## Relationships

- Search provider for [[Cursor]]'s documentation lookups, per Ryan Ahern ([[2026-10-19 Backtest Your Agent Against Yesterday's Web]]).
- Named as a required search skill and CLI in an [[OpenProse]] program ("faster and cheaper for me") ([[2026-10-18 Stop Telling Agents How]]).
- See also: [[Retrieval Engineering]].

## Open Questions

- All benchmark, token and cost figures are Exa's own; no independent comparison is in the wiki.
