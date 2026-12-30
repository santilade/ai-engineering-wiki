---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]"]
related: ["[[Spec-Driven Development]]", "[[OpenSpec]]", "[[Addy Osmani Agent Skills]]", "[[Architecture Decision Records]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[Spec Frameworks Compared]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Kiro]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development]
aliases: [Spec Deltas, Delta Spec]
---

Specs written as a diff against current behavior (added, modified, removed, renamed requirements) instead of a full rewrite, then merged into the main spec when the change is done ([[2026-11-29 OpenSpec Repo]]). It is [[OpenSpec]]'s mechanism for brownfield work; [[Addy Osmani Agent Skills]] uses a similar idea ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Explanation

- OpenSpec sections: `## ADDED Requirements` (appended on archive), `## MODIFIED Requirements` (replace the old requirement and must include the full new text), `## REMOVED Requirements` (deleted, with a reason), RENAMED (FROM/TO), and `## Purpose` for a brand-new capability ([[2026-11-29 OpenSpec Repo]]).
- Removing a capability's last requirement retires the capability and deletes its spec file only when the change declares `retire_capabilities: true` ([[2026-11-29 OpenSpec Repo]]).
- Claimed benefits: clarity (shows exactly what changes), fewer conflicts (two changes can touch the same spec file if they modify different requirements), faster review, brownfield fit ([[2026-11-29 OpenSpec Repo]]).
- Brownfield adoption: "You do not document your whole codebase to start. You write specs only for what you're about to change"; specs start nearly empty and grow ([[2026-11-29 OpenSpec Repo]]).
- Conflicts appear only in `specs/` when two changes modify the same requirement; the bulk-archive skill detects two or more changes on one capability path and resolves them by searching the codebase for which one is implemented (if both are, it applies the older first) ([[2026-11-29 OpenSpec Repo]]).
- Verify inverts the check for REMOVED requirements: the behavior must be gone, and code that still delivers it is a CRITICAL issue ([[2026-11-29 OpenSpec Repo]]).

## Examples

- OpenSpec: delta specs live under `openspec/changes/<name>/specs/` and merge into `openspec/specs/` on archive ([[2026-11-29 OpenSpec Repo]]).
- agent-skills: `SPEC-<change>.md` with Current Behavior, New Behavior and Success Criteria (including what must not change), merged after release; "The original spec always describes the current system; delta specs describe transitions" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Kiro]] (November 2025) amends the existing spec of a feature when a change touches it, so the reviewer sees "just a diff of requirements"; in the demo it found the chat-ui-telemetry spec and added requirements to it. Kiro keeps no separate delta file; the spec itself changes ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).

## Related Ideas

- [[Spec-Driven Development]]: delta specs keep a living spec current instead of writing a new full spec per change ([[2026-11-29 OpenSpec Repo]]).
- Inference: like [[Architecture Decision Records]], delta specs record a change and its reason, but an ADR stays as a permanent record while a delta spec is folded into the main spec and archived.
