---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]"]
related: ["[[2026-12-07 One Rule One Throwaway Skill]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Ratchet]]", "[[Agent Skills]]", "[[Deterministic Agent Guardrails]]", "[[Reward Hacking]]", "[[AI Slop]]", "[[Agentic Control Loops]]", "[[Gardening Loops]]", "[[HumanLayer]]", "[[Kyle Mistele]]", "[[Spotify Honk]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, migrations, lint-rules, agent-skills, ai-slop, product]
aliases: [Code Migrations, Codebase Migrations, Agent Migrations, Migrations with Agents]
---

Moving a codebase from one pattern to another (promises to Effect, oRPC to Effect, one library to another) with coding agents doing the edits. The wiki's sources converge on one shape: a deterministic rule that finds every old-pattern site and fails CI on new ones, a ratcheting list of what is left, a skill that shows the move, and checks the agent cannot edit. The failure they warn about is a migration that compiles and passes tests but leaves two ways of doing everything ([[2026-12-07 One Rule One Throwaway Skill]]; [[2026-07-25 Loop Engineering from First Principles]]).

## Explanation

- Pick one way, ban the rest, move the old code: a rule's matches are the to-do list and a skill shows the fix ([[2026-12-07 One Rule One Throwaway Skill]]).
- "Stop the bleeding" first: commit a snapshot of current violations and fail any PR that adds new ones, then burn down the old ones one at a time ([[2026-07-25 Loop Engineering from First Principles]]). This is the exception-list form of a [[Ratchet]]; Matt Pocock's software-factory skill runs a daily ratchet task that takes one file off a lint exception list ([[2026-11-27 Matt Pocock Skills Repository]]).
- Two kinds of skill: a permanent one that describes only the end state, and a throwaway one for the transition, deleted when the migration ends, so migration steps do not linger in the permanent skill (Poehnelt's Zod steps stayed three weeks after Zod was gone) ([[2026-12-07 One Rule One Throwaway Skill]]). [[HumanLayer]] keeps the same pair (`effect-program-design`, `migrate-orpc-to-effect`) and writes golden examples by hand because agents "are just pattern replicators" ([[2026-12-07 One Rule One Throwaway Skill]]; [[2026-07-25 Loop Engineering from First Principles]]).
- Rules and skills do different jobs. In Poehnelt's benchmark (eight runs per setup on real code, self-run), rules alone always finished but averaged 16.4 shortcuts per run; a skill alone averaged 4.0 but finished 5 of 8; both finished 8 of 8 with 2.0 ([[2026-12-07 One Rule One Throwaway Skill]]). See [[Reward Hacking]] and [[Deterministic Agent Guardrails]].
- Agents migrate the slop with the pattern: `.catch(() => [])` became `Effect.orElseSucceed(() => [])`, a silent failure in new syntax; rules cannot list every such case, so business logic still needs a human ([[2026-12-07 One Rule One Throwaway Skill]]). See [[AI Slop]].
- Finish the migration: "An unfinished migration adds slop"; a half-migrated codebase may be worse than the old way ([[2026-12-07 One Rule One Throwaway Skill]]).

## Examples

- Poehnelt's Effect migration (Nov 2026): 844 to 0 catch-all error files within four days of the rule, 881 to 61 paths across all ignore lists, 23 PRs shrinking an ignore list in one day ([[2026-12-07 One Rule One Throwaway Skill]]).
- HumanLayer's oRPC-to-Effect loop (July 2026): an ast-grep sensor finds unmigrated `.handler(...)` procedures, a controller picks the smallest (or the one with the most Sentry errors), an agent with a skill migrates it, and a weekday CI job opens one PR ([[2026-07-25 Loop Engineering from First Principles]]). See [[Agentic Control Loops]] and [[Gardening Loops]].
- [[Spotify Honk]]'s background-agent throughput is mostly migration-heavy maintenance ([[2026-10-13 Modern AI Engineering Workbook]]).
- Weekend port (Mike Krieger, Anthropic, 2026): a dynamic workflow ported a Labs project of a couple hundred thousand lines from Python to TypeScript (for Bun deployment), verifying and comparing both code bases until deployable. For product code he suggests production data, as Instagram's MonkeyType captured runtime types, plus segmented tests and an incremental boundary ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

## Related Ideas

- [[Ratchet]], [[Deterministic Agent Guardrails]], [[Agent Skills]], [[Agentic Control Loops]], [[Gardening Loops]], [[Reward Hacking]], [[AI Slop]].

## Open Questions

- Effect's own linter cut style warnings to zero but did not help migrations finish and raised shortcuts in some setups ([[2026-12-07 One Rule One Throwaway Skill]]); whether project-specific ast-grep rules beat a framework linter in general is untested beyond this benchmark.
