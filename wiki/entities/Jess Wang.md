---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]"]
related: ["[[Braintrust]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[Evaluation Engineering]]", "[[Agentic Search]]", "[[Agent Observability]]", "[[Retrieval-Augmented Generation]]"]
supersedes: []
superseded_by: []
tags: [evals, retrieval, people]
aliases: [Jessica Wang, daRubberDuckiee, theRubberDuckiee]
---

Jess (Jessica) Wang is a developer advocate (developer relations engineer) at [[Braintrust]]; on X she is @daRubberDuckiee and on YouTube @theRubberDuckiee ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).

## Details

- Gave "Agentic Search vs Vector Search for Coding Agents: We Ran the Eval" at the AI Engineer World's Fair 2026 (Expo Stage, 30 June 2026): eval basics (dataset, task, scorer, experiments; the observability-evals flywheel; evals as a team sport), then an eval in which [[Claude Code]] fixed bugs from Microsoft's TypeScript Go repo with agentic search or vector-only search. Both scored 70%; vector search used about three times the tokens and cost ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- Her reading of the traces: vector search gives "proximity to the correct code", agentic search "the connective tissue"; vector-search chunks miss imports and calling code, so the agent kept searching (26 searches in one row) ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). See [[Agentic Search]].
- Positions: don't ship on vibes; break "good" into separate facets and score each; run multiple trials per task; product managers usually spearhead evals ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). See [[Evaluation Engineering]].
- The eval was a request from her CEO (Ankur), who sends her posts to eval ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).

## Relationships

- [[Braintrust]]: employer; the talk uses Braintrust's experiments and tracing UI.
- See also: [[Agent Observability]], [[Retrieval-Augmented Generation]].
