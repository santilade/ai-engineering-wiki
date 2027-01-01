---
type: entity
created: 2026-12-06
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]", "[[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]", "[[raw/software-factories/web/orlanski-library-design-bench-launch]]", "[[raw/software-factories/web/librarydesignbench-site]]", "[[raw/software-factories/web/orlanski-slopcodebench-paper]]", "[[raw/software-factories/web/slopcodebench-site]]", "[[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]"]
related: ["[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[AI Slop]]", "[[Agent Benchmarks]]", "[[Deterministic Agent Guardrails]]", "[[12-Factor Factories]]", "[[Anti-Slop Manifesto]]", "[[Dark Factory]]", "[[Software Factory]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-09-30 LibraryDesignBench Paper and Launch Post]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-05-31 Can LLMs Generate Enterprise Quality Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, benchmarks, ai-slop, code-quality]
aliases: [Slop Code Bench, SCBench, LibraryDesignBench, LibraryUseBench]
---

SlopCodeBench is a benchmark that measures how well a model evolves a codebase over a sequence of checkpoints, and how much slop it writes on the way. It comes from the lab of Gabriel Orlanski at the University of Wisconsin. Related benchmarks from the same work are LibraryUseBench and LibraryDesignBench ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

## Details

### Design

- The model solves each problem in checkpoints: a feature, then another, then another. This tests the ability to change abstractions as requirements arrive, which a single-pass build of a fully known problem does not test ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- About 200 custom rules: about 50 from long-standing practice, the rest from comparing model-written code with pre-AI repositories ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Code quality metrics: maximum, mean and normalized cyclomatic complexity, cloned code percentage, graph dependency entropy, mean function length, lines per symbol, share of high-complexity functions, rule violation percentage, maximum nesting depth ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Sites shown on the slide: scbench.ai and ldbench.com ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Size: 36 problems and 196 checkpoints, 3 to 8 checkpoints per problem, all Python, written by hand by the authors ([[2026-03-25 SlopCodeBench Paper]]; [[2026-11-12 Slop Is Moving Up the Stack]]).
- Authors: Gabriel Orlanski with co-authors at the University of Wisconsin-Madison, Washington State University and MIT; the repository is under SprocketLab; funding from Snorkel AI, DARPA and NSF ([[2026-03-25 SlopCodeBench Paper]]).
- Protocol: the agent gets only the CLI or API contract; tests are hidden; at each checkpoint it gets the new spec and its own earlier workspace, not the earlier conversation; fresh Docker container per checkpoint; 2-hour limit; native harnesses ([[2026-03-25 SlopCodeBench Paper]]).
- Score tiers, with a fixed denominator of 196 checkpoints: strict (every test passes, including regression tests from earlier checkpoints), isolated (every test of this checkpoint, regressions ignored), core (only the tests for functionality that the spec states) ([[2026-03-25 SlopCodeBench Paper]]; [[2026-11-12 Slop Is Moving Up the Stack]]).
- Two slop measures: verbosity or line-level slop (hits from 137 AST-grep rules, plus clones) and erosion (the share of complexity that sits in functions with cyclomatic complexity above 10) ([[2026-03-25 SlopCodeBench Paper]]; [[2026-11-12 Slop Is Moving Up the Stack]]).

### Results shown in the talk

- The benchmark is far from saturated. Best strict score: GPT-6 Astra XHigh 16.33% (core-only 69.39%). Lowest of the ten shown: GLM 5.3 XHigh 12.24%. Best core-only score: Opus 5.5 Medium 73.98% ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Slop-rule hits per 1,000 lines fall by about 3.7 a month through 2026; Opus 5.5 XHigh has 61 ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- LibraryUseBench: 73% to 100% of solutions re-write what the library already provides ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- LibraryDesignBench: implementers work around the library in 27% of solutions on a human-written library and 40% on 8 agent-written ones (from 27% for Kimi K3 to 56% for DeepSeek V4 Pro) ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Improved: Claude and GPT families use exceptions in place of `(value, error)` tuples in Python ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Worse in newer Claude models than in older ones: `type(x) == T` in place of `isinstance`, `# pragma: no cover`, `%` string formatting, `class X(object)`, hand-written fallbacks for libraries, test suites left behind ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Gabriel Orlanski's summary post, "Slop Is Moving Up the Stack" (12 Nov 2026): slop in the code itself is mostly fixed, erosion during iteration is improving, and "the core issue" is now rewriting libraries instead of using them ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Paper (15 models): no agent solves any problem end to end; best strict 14.8% (GPT 5.5; isolated 28.1%, core 66.8%); erosion rises in 77% of trajectories and verbosity in 75.5% ([[2026-03-25 SlopCodeBench Paper]]).
- Against a panel of 473 human Python repositories: verbosity 0.19 and erosion 0.34 for humans, 0.44 and 0.68 for agents ([[2026-03-25 SlopCodeBench Paper]]).
- A prompt against slop cuts verbosity by 27.5% to 35.6% and erosion by 34.3% to 57.6% at the start, but does not change the rate of degradation, and strict pass rate falls 2.4 points on average ([[2026-03-25 SlopCodeBench Paper]]).
- Harness changes the score: GLM 5.1 gets strict 9.7% in Claude Code and 5.6% in OpenCode ([[2026-03-25 SlopCodeBench Paper]]).
- October 2026 full run: strict 24 to 32 of 196 (12.24% to 16.33%), core 129 to 145; cost per campaign $178.51 to $1,550.07; XHigh effort costs 2.11 to 4.22 times Medium and raises strict passes only for GPT-6 Astra (29 to 32) ([[2026-10-15 SlopCodeBench Update October 2026]]).
- Trend per month over 34 setups: strict +0.9 points, isolated +1.5, core +2.3; best isolated 32.1% (GPT-5.6 SOL XHigh) ([[2026-11-12 Slop Is Moving Up the Stack]]).
- "Some slop just moved": `except Exception` became `except OSError: return None`, the same bug, not flagged by the rules ([[2026-11-12 Slop Is Moving Up the Stack]]).

### LibraryDesignBench and LibraryUseBench

- LibraryDesignBench (LDB): an agent designs a library; 3 fixed implementer agents then use it; 15 tasks, 242 problems, 4 languages (Python, TypeScript, Rust, Haskell). Score = pass rate squared times simplicity of the implementers' code against a reference on the production library ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).
- LDB scores: Opus 5.5 48.9, Fable 5.1 47.5, production library 46.6, no library 34.4, DeepSeek V4 Pro 31.2 ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).
- Designers copy the design of the production library on 11 of 15 tasks. In an audit of 810 solutions, 82% of excess code comes from limits of the library ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).
- LibraryUseBench (LUB): the same problems with the production library and a minimal prompt. Rewrite rates of 73% to 100% over 12 models; with GPT-5.6 Luna, 24% of trials never open the library ([[2026-11-12 Slop Is Moving Up the Stack]]; [[2026-09-30 LibraryDesignBench Paper and Launch Post]]).
- Helpers that return a placeholder on error appear in agent-written libraries at 25 times the rate of the human libraries ([[2026-11-12 Slop Is Moving Up the Stack]]).

## Relationships

- [[Dex Horthy]]: did research with the lab and presents the data ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[Agent Benchmarks]]: a public benchmark of code quality over time, not of task completion in one pass.
- [[Deterministic Agent Guardrails]]: the speaker suggests copying its Python code quality rules into a team's own linters ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[Sonar]]'s LLM leaderboard also tracks verbosity and complexity per model, on single Java assignments rather than evolving checkpoints ([[2026-05-31 Can LLMs Generate Enterprise Quality Code]]).

## Open Questions

- Resolved: "strict", "core" and the 196 units are defined in the paper and the post (see Design). The paper and the posts are now in `raw/` ([[2026-03-25 SlopCodeBench Paper]]; [[2026-11-12 Slop Is Moving Up the Stack]]).
- Rule count differs between sources: the talk says about 200 custom rules, the October update says "200+ linters", the paper and the November post say 137 AST-grep rules ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]; [[2026-10-15 SlopCodeBench Update October 2026]]; [[2026-03-25 SlopCodeBench Paper]]; [[2026-11-12 Slop Is Moving Up the Stack]]).
- The 40% figure has two readings in the post: the share of solutions that work around an agent-written library, and a reimplementation rate on agent-written libraries. The sources do not say if these are one measurement ([[2026-11-12 Slop Is Moving Up the Stack]]).
- Slop coverage in the October update (78% to 94%) is far above the site's verbosity values (0.16 to 0.38) for the same models; the sources do not explain the difference ([[2026-10-15 SlopCodeBench Update October 2026]]; [[2026-03-25 SlopCodeBench Paper]]).
