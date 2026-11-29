---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/factory-repo/docs/build-spec]]"]
related: ["[[pstack]]", "[[Agent Loop]]", "[[Code Review Agents]]", "[[Run Record]]", "[[Agent Orchestration Patterns]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[Spec-Driven Development]]", "[[2026-10-16 AI Kitchen Operating Model]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agents, audit]
aliases: [decision trail, audit trail, show-me-your-work]
---
An append-only log of the decisions an agent makes during unattended work, each with the reason and a pointer to evidence, so a person can audit the run afterwards. The only detailed source is pstack's `/show-me-your-work` skill.

## Explanation

- pstack's `/show-me-your-work` keeps a TSV with the columns `ts`, `phase`, `decision`, `why`, `evidence`, `result`. It is local by default and committed when a reviewer needs it ([[2026-11-26 pstack Repo#Overnight runs and loops]]).
- At the end of the run the log is audited against the transcript. Wrong rows are superseded by new rows, never edited ([[2026-11-26 pstack Repo#Overnight runs and loops]]).
- A model from another vendor reviews the trail; "self-review is not a substitute". Every reply ends with an "Attention" section that names the reviewer model ([[2026-11-26 pstack Repo#Overnight runs and loops]]).
- pstack's non-negotiables require that long work keeps a decision log ([[2026-11-26 pstack Repo#poteto-mode router]]). In overnight loops each iteration writes one decision-log row ([[2026-11-26 pstack Repo#Overnight runs and loops]]).

## In the Vault Owner's POCs

- Factory POC (as of 2026-11-22): the factory has documents (PRDs, tech specs, specs) but no knowledge base and no conflict check; conflict checks that could block an approval wait until a knowledge base exists ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]). See [[Spec-Driven Development]].
- Kitchen POC (as of 2026-11-28): architecture decisions are ADRs in the repo, for example ADR 0001 on the planning branch ([[2026-11-28 Kitchen Repo Docs Snapshot#ADRs]]).

## Related Ideas

- [[Agent Loop]]: the decision log is the human-readable trail of an overnight loop.
- [[Run Record]]: Inference: the vault owner's factory POC run record (config, input, trace, outcome) is the machine-side counterpart; the decision log adds the agent's own reasons.
- [[Code Review Agents]]: the cross-vendor review of the trail is one form of multi-model review.
- [[Agent Orchestration Patterns]]: the vault owner's kitchen POC Coordinator (as of 2026-10-16) keeps a coordinator log as its memory ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).
