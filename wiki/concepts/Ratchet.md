---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]"]
related: ["[[Constraint-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Harness Engineering]]", "[[Software Factory]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[Orca]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[Reward Hacking]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-10-21 Does Code Quality Still Matter]]", "[[Disposable vs Durable Software]]", "[[Max Kanat-Alexander]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Agentic Control Loops]]", "[[2026-12-07 One Rule One Throwaway Skill]]", "[[Agent-Driven Code Migrations]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-verification, lint-rules]
aliases: [Ratchets, Ratcheting, Quality Ratchet]
---

A ratchet is a check or constraint that only gets stricter over time: it records the current level, blocks any change that makes it worse, and tightens in small steps, but never loosens ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]], [[2026-11-27 Matt Pocock Skills Repository]]). The wiki's sources use it in three forms: a metric ratchet, an exception-list ratchet, and an adoption ratchet.

## Explanation

### Metric ratchet

- In [[Constraint-Driven Development]], when a dimension has no target number, record today's value and refuse to get worse (tolerance 0.5%). A ratchet is "the missing penalty" for architectural rot that never reaches model training ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The `/constraints` command has a `ratchet` sub-command, next to `check` and `guard` ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The bar moves in one direction: "Tightening the bar should be silent; loosening it should be loud." The floor of `CONSTRAINTS.md` says "This file does not get weakened to make a change pass" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

### Exception-list ratchet

- A stricter lint rule applies to all files that already pass; the other files go on an exception list. Matt Pocock's software-factory skill has a ratchet task that runs daily and takes one file off the list ([[2026-11-27 Matt Pocock Skills Repository]], [[Deterministic Agent Guardrails]]).
- "Ratchet" is one of the four example kinds of Task in that skill, next to review, explore and implement ([[2026-11-27 Matt Pocock Skills Repository]]).
- poteto gives the same order of work: first a lint rule that blocks new occurrences of an anti-pattern, then clean up the old ones ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

### Adoption ratchet

- In [[Addy Osmani Agent Skills]], adoption makes quality better in one direction only: each phase adds a gate that does not come off. "If a month in you can't name what's now enforced that wasn't before, the rollout has stalled." The eval floor follows the same rule ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- The brownfield adoption guide lists "Ratcheting nothing" as an anti-pattern ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Examples

- [[Orca]]'s `AGENTS.md` sets one gate, `pnpm check:changed`, which runs format, lint, typecheck, affected tests and ratchets, once when the agent is done; `--no-verify` is forbidden ([[2026-11-30 Orca Repo]]).
- Pocock's daily ratchet task in a [[Software Factory]]: one file off the lint exception list per run ([[2026-11-27 Matt Pocock Skills Repository]]).
- `CONSTRAINTS.md` baseline values with a 0.5% tolerance ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Kyle Mistele]]'s "disturbance dampener" ([[HumanLayer]], July 2026): a full ast-grep scan of main, sorted and committed as `main-findings.tsv`; a `no-regressions` job fails any PR with new (file, rule) findings, while a separate loop removes old ones one at a time ([[2026-07-25 Loop Engineering from First Principles]]). Inference: an exception-list ratchet; he does not use the word.
- ast-grep ignore lists as a migration ratchet (Justin Poehnelt, Nov 2026): new matches fail CI, old ones stay listed until fixed; 844 to 0 catch-all error files within four days, 881 to 61 paths across all ignore lists. Rules-only agents never added to the ignore list but did take shortcuts the rule did not ban ([[2026-12-07 One Rule One Throwaway Skill]]).

## Related Ideas

- [[Constraint-Driven Development]]: the ratchet is its fallback when no target exists, and its watch for weakening moves keeps the ratchet from slipping back ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Deterministic Agent Guardrails]]: ratchets are lint rules and scripted checks that run without an agent ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- [[Encode Lessons in Structure]]: Inference: a ratchet lets a new rule land on a codebase that does not yet comply with it, so a lesson can become a check at once, without a large cleanup first.
- [[Harness Engineering]]: Orca puts its ratchets in the single gate command of its harness ([[2026-11-30 Orca Repo]]).
- Inference: a ratchet blocks one form of [[Reward Hacking]], where an agent loosens a check instead of fixing the code.
- [[Disposable vs Durable Software]]: [[Max Kanat-Alexander]] advises maximum strictness from the start, because turning a linter on late in a million-line codebase means a 100,000-line change ([[2026-10-21 Does Code Quality Still Matter]]).

## Open Questions

- The Orca source page does not say what Orca's ratchets measure or how they store the baseline.
- Inference: the sources do not say how a ratchet handles a justified loosening (for example a deleted feature that changes a metric); `CONSTRAINTS.md` has an Exceptions section with owner and expiry, which may be the answer ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Up front or ratchet? [[Max Kanat-Alexander]] says to turn strictness to maximum up front for everybody ([[2026-10-21 Does Code Quality Still Matter]]); the exception-list ratchet is how other sources reach strictness on a codebase that already has the debt ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: these fit together (up front for new code, ratchet for old code) rather than conflict.
