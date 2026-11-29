---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/stage-3-factory-design]]"]
related: ["[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Spec-Driven Development]]", "[[Agent Loop]]", "[[Code Review Agents]]", "[[Software Factory]]", "[[Addy Osmani Agent Skills]]", "[[Addy Osmani]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-14 Stage 3 Factory Design]]"]
supersedes: []
superseded_by: []
tags: [software-factories, guardrails, quality, agent-skills]
aliases: [CONSTRAINTS.md, quality bar contract]
---
A skill in Addy Osmani's pack that writes a project's quality bar as a mechanically checkable `CONSTRAINTS.md` and guards it so agents cannot quietly weaken it to get a green build. Its rationale: agents write more code than humans read, so judgement must move into checks around the loop.

## Explanation

- Rationale: agents write more than humans read, so judgement moves into checks ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]). "Tightening the bar should be silent; loosening it should be loud" ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).
- `/constraints` detects what it can before it asks, then asks at most four interview questions, each with a default; in non-interactive contexts it writes only the floor ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]).

### The file

- `CONSTRAINTS.md` sections: Floor (no new suppressions, no stubs, no skipped tests, no secrets, file not weakened), Enforced (numbers with reasons), Measured (not enforced), Exceptions (with owner and expiry) ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (Define and Plan)]]).
- Defaults: 80% changed-line coverage, 60% mutation score ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (Define and Plan)]]).
- Ratchets hold today's measured value instead of an invented target; the skill frames this as a penalty for architectural rot that model training does not punish ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).

### Enforcement

- Placement by cost: `check:fast` under 5 s in the edit loop, `check:task` under 90 s at task end, `check:full` in CI; scope checks to the diff ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- De facto tools per dimension: Semgrep, gitleaks `--redact`, osv-scanner, axe-core, Lighthouse, size-limit, dependency-cruiser, Stryker ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- Five weakening moves are guarded: threshold moved, test made easier, checker silenced, unfinished work, new exception ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- Circularity ranking: external checks over project checks over the agent's own suite; at least one external check is required ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).

## Related Ideas

- [[Deterministic Agent Guardrails]]: the same move (judgement into checks, ratchets) as poteto's ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (Define and Plan)]]).
- [[Agent Verification]]: the verifier in the vault owner's Stage 3 design (2026-11-14) flags the same weakening moves (deleted tests, loosened assertions, CI changes, suppressions) ([[2026-11-14 Stage 3 Factory Design#Verification]]).
- [[Software Factory]]: Inference: a written, tool-enforced bar fits unattended factory loops, where no person watches each run.
