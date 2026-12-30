---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Deterministic Agent Guardrails]]", "[[Definition of Done]]", "[[Spec-Driven Development]]", "[[Test-Driven Development]]", "[[Agent Verification]]", "[[Grilling]]", "[[Reward Hacking]]", "[[Encode Lessons in Structure]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Ratchet]]", "[[2026-10-21 Does Code Quality Still Matter]]", "[[Disposable vs Durable Software]]", "[[Max Kanat-Alexander]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, agent-verification]
aliases: [CONSTRAINTS.md, CDD]
---

Constraint-driven development writes a project's quality bar as a numeric, tool-checked contract (`CONSTRAINTS.md`) and stops agents from lowering that bar to get a green result. It is a skill in [[Addy Osmani Agent Skills]], run with the `/constraints` command ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Explanation

- Rationale: "An agent writes more in an afternoon than you will read that week, so the judgement moves out of your head and into checks that run around the loop." A spec says what to build, TDD proves it works, constraint-driven development defines "good enough to ship" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Intake: detect before asking ("Never ask what you can read"); at most four questions, each with a guess and a default: which dimensions, block or warn, target numbers or today's values, slowest tolerable check ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- `CONSTRAINTS.md` sections: Floor; Enforced with numbers (dimension, rule, checked by, runs at); Measured, not yet enforced; Exceptions (id, rule, path, reason, owner, expiry) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Floor: no new suppression comments, no stubs or empty catch blocks, no skipped or deleted tests without a reason, no secrets, and "This file does not get weakened to make a change pass" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- "A dimension with a number and no command in this column is an aspiration, not a constraint." ([[2026-11-23 Addy Osmani Agent Skills Repo]])
- Place checks by cost: `check:fast` (under 5 s, every edit), `check:task` (under 90 s, end of task), `check:full` (CI); scope checks to the diff ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Watch the diff for five weakening moves: threshold moved, test made easier, checker silenced, work unfinished, exception added. "Tightening the bar should be silent; loosening it should be loud." ([[2026-11-23 Addy Osmani Agent Skills Repo]])
- Circularity ranking: external checks (axe, osv-scanner, Lighthouse) above project rules above the project's own test suite ("Tests you wrote prove you agree with yourself"); require at least one external constraint ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Ratchet]] when there is no target: record today's value and refuse to get worse (tolerance 0.5%); a ratchet is "the missing penalty" for architectural rot that never reaches model training ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Escalation path: written only, then scripted, then tool-backed; most projects stop at scripted ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Examples

- Default thresholds: changed-line coverage at least 80%, mutation score at least 60%, no dependency vulnerability of high or above, LCP at most 2500 ms, CLS at most 0.1, zero critical or serious axe findings, exceptions expire after 90 days. "A threshold without a rationale gets deleted by the next person who hits it." ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]])
- Common tools: tsc, mypy, Semgrep, gitleaks (always `--redact`), osv-scanner, Lighthouse, size-limit, axe-core, dependency-cruiser, Stryker ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Prove each gate on a known violation and a clean control; scanner errors must fail, because some tools exit 0 with findings. The floor-guard script exits 0 when clean, 1 on a violation, 2 when it could not run: "Never let a 2 read as a 0" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Red flag: `CONSTRAINTS.md` changed in the same commit as the failing feature ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The intake reuses the one-question-at-a-time discipline of [[Grilling]], but every question has a default ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Related Ideas

- [[Deterministic Agent Guardrails]]: the checks are package scripts wired to post-edit hooks and CI, so they run without an agent ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Definition of Done]]: the broader fixed checklist; constraints are its numeric, tool-checked part ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Spec-Driven Development]] and [[Test-Driven Development]]: what to build and proof that it works; constraint-driven development adds "good enough to ship" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Inference: the five weakening moves are the code-level form of [[Reward Hacking]], where an agent changes the test instead of the code.
- Ratchet in adoption: each phase adds a gate that does not come off; "Ratcheting nothing" is an anti-pattern ([[2026-11-18 Agent Skills Philosophies and Tips]], [[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Disposable vs Durable Software]]: [[Max Kanat-Alexander]]'s standardization ("it removes possibilities") and maximum strictness lower the cost of rigor; a numeric, tool-checked bar is one form of this ([[2026-10-21 Does Code Quality Still Matter]]).
