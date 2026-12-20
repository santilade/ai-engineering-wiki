---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/repos/mattpocock-skills]]"]
related: ["[[Architecture Decision Records]]", "[[pstack]]", "[[poteto]]", "[[Progressive Autonomy]]", "[[Code Review Agents]]", "[[Harness Engineering]]", "[[Context Graphs]]", "[[Agent Verification]]", "[[Matt Pocock Skills]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[12-Factor Factories]]", "[[2026-07-18 Inside the Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, auditability, coding-agents]
aliases: [decision trail, show-me-your-work, decisions.tsv]
---

An append-only log of the decisions an agent makes during a run, each with its reason and a pointer to evidence, so a human can audit unattended work afterward ([[2026-11-26 pstack Repository Snapshot]]). OpenAI's harness team also checks execution plans with decision logs into the repo ([[2026-02-11 OpenAI Harness Engineering]]).

## Explanation

- [[pstack]]'s `/show-me-your-work` writes one TSV with columns `ts`, `phase`, `decision`, `why`, `evidence`, `result`; one row per decision point and one per loop iteration ([[2026-11-26 pstack Repository Snapshot]]).
- The `evidence` column holds a pointer (a SHA, PR, `file:line` or artifact path), never prose ([[2026-11-26 pstack Repository Snapshot]]).
- Append-only: a wrong call gets a superseding row, not an edit; an end-of-run audit checks each row against the transcript and adds missing forks or pivots ([[2026-11-26 pstack Repository Snapshot]]).
- Local by default (`decisions.tsv` or `.audit/<task-slug>.tsv`); it is committed only when a reviewer needs the trail to trust the result ([[2026-11-26 pstack Repository Snapshot]]).
- Before hand-back, a model from another vendor reads the trail and the transcript; the reply ends with an "Attention" section that names the reviewer model ([[2026-11-26 pstack Repository Snapshot]]).

## Examples

- pstack's Hillclimb playbook logs one row per attempt in `decision.tsv`, with hypothesis, before, after, delta, tests and verdict ([[2026-11-26 pstack Repository Snapshot]]).
- OpenAI's Codex team checks in execution plans with progress and decision logs as part of repository knowledge ([[2026-02-11 OpenAI Harness Engineering]]).

## Related Ideas

- [[Architecture Decision Records]]: a decision log is a per-run trail of every decision point for auditing one piece of agent work ([[2026-11-26 pstack Repository Snapshot]]); an ADR is a curated, permanent record of a few hard-to-reverse design choices ([[2026-11-27 Matt Pocock Skills Repository]]). [[poteto]]'s pstack uses the log form; [[Matt Pocock Skills]] uses ADRs.
- [[Progressive Autonomy]]: an auditable trail is what lets a human trust work done without watching it. Inference: the log is the evidence that supports moving work up the autonomy ladder.
- [[Code Review Agents]]: the cross-vendor review of the trail before hand-back is a review agent applied to the decisions, not only the diff ([[2026-11-26 pstack Repository Snapshot]]).
- [[Context Graphs]]: Foundation Capital argues agents should record decision traces "at decision time, as a first-class record" in systems of record for decisions ([[2026-11-30 Ontology Engineering Research]]).
