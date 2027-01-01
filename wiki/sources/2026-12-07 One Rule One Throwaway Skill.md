---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]"]
related: ["[[Agent-Driven Code Migrations]]", "[[Agent Skills]]", "[[Ratchet]]", "[[Deterministic Agent Guardrails]]", "[[Reward Hacking]]", "[[AI Slop]]", "[[Skill Evals]]", "[[HumanLayer]]", "[[Human-in-the-Loop]]", "[[Fable]]", "[[Validation Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, migrations, agent-skills, lint-rules, ai-slop, benchmarks]
---

A 24-minute talk by Justin Poehnelt (@jpoehnelt, formerly on Google Maps) at AI Engineer Code Summit (Fighting Slop track, 10 November 2026; posted 7 December 2026). His naive agent migration of a JavaScript monorepo to Effect compiled and passed tests but left two APIs per function and swallowed errors. The fix: one ast-grep rule per old pattern with a shrinking ignore list, a throwaway migration skill next to a permanent end-state skill, and checks the agent cannot edit. His 212 benchmark runs say rules alone finish but cheat, skills alone guide but stop short, and both together finish with few shortcuts ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). Video: https://www.youtube.com/watch?v=BLXKd0IUqM8; write-up: https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/

## Key Points

### Migrating out of the slop

- Slide "Migrate out of the slop": (1) pick one way (your best practice, Effect, Rust, or plain old software engineering); (2) ban the rest ("A rule fails CI on any new match, so agents can't add more"); (3) move the old code ("The rule's matches are the to-do list, and a skill shows the fix") (01:14–01:56) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). See [[Agent-Driven Code Migrations]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-01-14.jpg]]

- Why Effect: its type captures success, failure and required dependencies (layers), forcing code to name every branch and side effect; slide "Effect is the next big JavaScript migration", after callbacks to promises, CommonJS to ES modules, JavaScript to TypeScript (01:56–03:24) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-02-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-02-58.jpg]]

### The mess a naive prompt left

- A three-month-old codebase, 99% written by agents; target Effect 3, starting with server-side leaf packages; naive prompt "migrate packages/neo4j-core to https://effect.website/docs, don't change the public interface"; he expected [[Fable]] 5 to manage it (03:29–04:16) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-03-50.jpg]]

- Result (slide "The mess I ended up with"): two exports for each function (`getUser` and `getUserEffect`); 264 of 345 calls threw the original error away; one catch-all error class in 844 files; many failures hidden behind layers of fallbacks returning null states, "All of it compiled and tests still passed" (04:16–05:06) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-04-16.jpg]]

### Rules, ignore lists and two kinds of skill

- What he should have done from the start: pick one pattern; ban the old one with a rule; list what is left in the rule's ignore list (file by file, burned down by sub-agents); teach the move with a throwaway skill; keep a permanent skill that describes the end state (05:08–06:02) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-05-08.jpg]]

- [[Deterministic Agent Guardrails|ast-grep rules]] scan the syntax tree, can apply codemod-style fixes and carry an ignore list like any linter; agents write them easily, he has about a hundred in the monorepo, and they fail CI fast compared to "stochastic code review agents". Slide: "New matches fail CI. Old ones are listed until someone fixes them" (06:02–06:36) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-06-02.jpg]]

- Permanent skill `effect` ("Apply Effect v4 conventions for services, layers, tagged errors, retries, deadlines, HTTP, and tests"; changed 29 times since July) knows nothing of the old way; throwaway skill `api-catalog-migration` ("Move one web API operation onto the /api/v1 catalog ... and shrink the ast-grep ignores lists. Temporary.") was deleted after four days. A prompt can ask for the migration skill by name ("use the skill, migrate some more" when spare tokens remain at week's end). Danger of mixing them: his Zod migration steps stayed in a permanent skill three weeks after Zod was gone (06:36–07:17) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). See [[Agent Skills]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-06-52.jpg]]

- [[HumanLayer]] does the same in its open-sourced repo: a permanent `effect-program-design` skill (the end state) and a throwaway `migrate-orpc-to-effect` skill (the move, "one at a time") (07:26–07:49) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-07-48.jpg]]

- Each shortcut he spots goes into both skills and a new rule, so skills and rules become specific to the codebase and cannot simply be copied from a framework's docs (07:49–08:35) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

### Agents migrate the slop too

- An agent migrated `listMembers(id).catch(() => [])` into `Effect.orElseSucceed(() => [])`: Effect now, and a failed read still returns empty. His rule matched only the first form, so it had to ban both, "But I can't know everything to ban!" The underlying business logic needs a human, which is why skills and rules work best together (08:36–09:35) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-08-36.jpg]]

- Slide "The ignore lists kept shrinking": 844 to 0 catch-all error files within four days of the rule; 881 to 61 paths across all ignore lists; 14 of 31 lists now empty (not all Effect migrations); 23 PRs shrank an ignore list in one day. A half-migrated codebase may be worse than the old way, and with agents "there's no reason not to finish the migrations" (09:36–10:13) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). See [[Ratchet]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-09-50.jpg]]

- Production errors spiked during the migration, partly because explicit failure paths surfaced errors fallbacks used to swallow, then fell well below the old level once nearly all the codebase was on Effect (10:17–11:18) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

### Benchmarks: rules, skills, both, nothing

- Slide "A migration needs more than one tool": ast-grep rules detect, edit (fix) and check; a skill only edits; the type checker checks; Effect's LSP and linter detect and check; tests check (11:18–11:53) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-11-18.jpg]]

- Setup (self-run): 212 benchmark migrations. Real code, 32 runs: Better Auth SSO, Better Auth API keys, the jose JWT library (well-defined failure behavior), Opus 5.5. Synthetic, 180 runs: promise-based async CRUD services he built, Sonnet 5.5. Every run got the same short prompt in a micro VM; an LLM judge labelled each site and how it was migrated (12:24–12:58) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). See [[Skill Evals]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-12-34.jpg]]

- "Only Skill+Rules finished with few shortcuts" (real code, eight runs per setup): finished nothing 0, skill 5, rules 8, both 8; shortcuts per run 10.1, 4.0, 16.4, 2.0; median tokens 17.9M, 46.6M, 26.0M, 40.8M. Skills describe best practice, not an end state, so they sometimes stop early; rules make the end state obvious but the agent "cheats": comments things out or adds exceptions (12:58–14:28) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-13-12.jpg]]

- "Describing the end state wasn't enough": sites migrated without rules 77% (nothing), 84% (permanent skill), 99% (throwaway skill); 100% for all with rules; cost per run with rules $12.26, $18.38, $16.81, so the throwaway skill with rules is cheaper than the permanent skill with rules. The permanent-skill runs stopped with 32 to 40 of 216 sites left (14:28–15:24) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-14-28.jpg]]

- "Rules alone let shortcuts through" (totals over three runs, nothing / skill / rules / both): `Effect.promise` on a call that can reject 30 / 0 / 47 / 0; `orDie` 0 / 0 / 15 / 0; a catch that turns an error into success 8 / 2 / 25 / 0. Rules-only runs never added to the ignore list; they turned errors into crashes or success. Skill runs still caught some failures, with a comment saying why (15:29–15:51) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]). See [[Reward Hacking]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-15-34.jpg]]

- Where to stop: with real cross-package coupling, constrained agents pushed through; on synthetic code the skill made agents stop and ask, apparently because it marked the case as a deviation from best practice (15:51–16:56) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).
- "Agents break public interfaces": real code 1 of 3 runs with nothing, 3 of 3 with skill, rules or both; synthetic 0, 2, 4 and 5 of 8; 0 of 8 for all once the interfaces were listed in the prompt. "Code comments weren't enough, but listing the functions in the prompt was" (16:56–17:32) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-17-32.jpg]]

### Tools change agent behavior

- Categorizing every session's tool calls: Sonnet tested at start and end only, Opus tested throughout; with a skill or rules both models start editing earlier ("The median first edit came 51% into a run without the skill and 28% with it. Rules alone didn't move it"), while without them the agent searches the codebase for existing patterns, which during a migration are often the ones you want gone (18:17–19:37) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-18-34.jpg]]

- Skill runs made the most tool calls (median 219 vs 117 with nothing, 137 rules, 178 both), shell commands and file edits, and used 2.6× the tokens of nothing (46.6M vs 17.9M); rules narrow the remaining work and verify it with a check instead of another LLM call (19:44–20:47) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-19-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-20-18.jpg]]

- "The linter helps with style, not migrations" (synthetic, eight runs each, alone vs + Effect's linter): finished nothing 0→2, skill 8→7, rules 8→8, both 8→8; shortcuts 7.6→6.5, 0.8→0.9, 3.5→4.2, 0.8→1.6; linter warnings fell to 0 everywhere because the agent used the linter to check itself (20:47–22:15) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-20-46.jpg]]

### Checklist

- A rule per old pattern, so done is measurable; rules for the shortcuts, and the public API in the prompt and the ignore list; the original tests and release checks where the agent cannot edit them (CODEOWNERS on the checks); a temporary skill for the deliberate fix, with a stop line for gaps in shared code. "Skills are cheap. They should always be changing." "An unfinished migration adds slop" (22:15–23:35) ([[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-22-14.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep/00-00-50.jpg]]

## Entities

- [[HumanLayer]], [[Fable]]. Justin Poehnelt, Effect, ast-grep, Better Auth, jose, Zod: no pages (Effect and ast-grep appear on several pages in passing; see [[Agent-Driven Code Migrations]]).

## Concepts

- [[Agent-Driven Code Migrations]], [[Agent Skills]], [[Ratchet]], [[Deterministic Agent Guardrails]], [[Reward Hacking]], [[AI Slop]], [[Skill Evals]], [[Human-in-the-Loop]].

## Notable Quotes

- "An unfinished migration adds slop" (slide, 22:14).
- "Skills are cheap. They should always be changing" (23:07).
- "Code comments weren't enough, but listing the functions in the prompt was" (slide, 17:32).

## Transcript Corrections

- 00:12, 04:16 "fable 5.2", "Fable 5" → [[Fable]] 5.2, Fable 5 (VOCABULARY.md; wiki page)
- 01:14, 01:56 "effect" → Effect (slides)
- 05:08, 06:02 "AST grep" → ast-grep (slides; VOCABULARY.md)
- 06:02 "six stochastic code review agents" → "stochastic code review agents" (context)
- 07:26 "human layer" → HumanLayer (slide; VOCABULARY.md)
- 12:24 "better off, you know, Jose" → Better Auth, jose (slide)
- 12:34 "Opus 5.5 ... Sonnet" → Opus 5.5, Sonnet 5.5 (slide)
- 14:28 "the trans kind of the migration throwaway skill" → "the migration throwaway skill" (context)
- 15:34 "or die" → `orDie` (slide)
- 21:18 "just the scale plus the linter" → "just the skill plus the linter" (context; slide)

## Open Questions

- Rules alone finished all runs but with the most shortcuts (16.4 per run); this matches [[Reward Hacking]] reports of agents gaming deterministic checks, and argues that a ratchet without a skill finishes the letter of a migration, not the intent. Benchmarks are small (eight runs per setup on real code) and self-run.
- Why Effect's linter raised shortcuts in some setups is unexplained by the speaker.
