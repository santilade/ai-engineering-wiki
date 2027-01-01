---
type: source
created: 2026-12-06
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/web/orlanski-slopcodebench-paper]]", "[[raw/software-factories/web/slopcodebench-site]]"]
related: ["[[SlopCodeBench]]", "[[AI Slop]]", "[[Agent Benchmarks]]", "[[Deterministic Agent Guardrails]]", "[[Prompt Engineering]]", "[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[OpenCode]]", "[[Dex Horthy]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-09-30 LibraryDesignBench Paper and Launch Post]]"]
supersedes: []
superseded_by: []
tags: [software-factories, paper, benchmarks, ai-slop, code-quality]
aliases: [SlopCodeBench Paper, SCBench Paper, arXiv 2603.24755, Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks]
---

Research paper "SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks" by Gabriel Orlanski and nine co-authors (arXiv 2603.24755, first version 2026-03-25), with the landing page of the benchmark site. [[SlopCodeBench]] has 36 problems and 196 checkpoints in which an agent extends its own earlier code. No agent solves any problem end to end, the best strict score is 14.8%, and code quality gets worse along most runs ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

## Summary

- Source 1: the arXiv HTML of the paper, converted to text. Figures and some math are lost. The HTML is the latest version, not the first version of 2026-03-25 ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Source 2: the landing page of scbench.ai, fetched 2026-12-06. Its header reads "v1.0 · 36 problems · 196 checkpoints · 22 models". The full leaderboard is not in the capture ([[raw/software-factories/web/slopcodebench-site]]).
- Authors and affiliations: Gabriel Orlanski (corresponding author), Alexander Yun, Changho Shin, Albert Ge, Dyah Adila, Nicholas Roberts, Frederic Sala and Aws Albarghouthi, all University of Wisconsin–Madison; Devjeet Roy, Washington State University; Alex Gu, MIT ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Funding: Snorkel AI through the Open Benchmarks Grants program, and in part DARPA and the NSF ([[raw/software-factories/web/orlanski-slopcodebench-paper]]; [[raw/software-factories/web/slopcodebench-site]]).
- The code repository is under the GitHub organization SprocketLab (`SprocketLab/slop-code-bench`) ([[raw/software-factories/web/slopcodebench-site]]).
- The paper calls low-quality, high-volume agent code "slop" ([[raw/software-factories/web/orlanski-slopcodebench-paper]]). See [[AI Slop]].

## Key Points

### Why a new benchmark

- Single-shot benchmarks test an agent once against a complete specification. They measure if the code is correct now, not if it stays extensible when requirements change ([[raw/software-factories/web/orlanski-slopcodebench-paper]]). See [[Agent Benchmarks]].
- Earlier iterative benchmarks do not isolate "true iterative coding": some split one known solution into ordered sub-problems, others replay the commit history of mature repositories, so the agent never pays for its own early design decisions ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The paper names four needs for such a benchmark: the agent builds on its own earlier code; problems specify only external behavior; the test suite is hidden; contracts are black-box and can be implemented in any language ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Design

- 36 problems, 196 checkpoints. Each problem has 3 to 8 checkpoints ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- All problems are written by hand by the authors, as new tasks or inspired by popular repositories. Each problem had a review by an author other than its drafter. Problems that a frontier agent could solve in one shot were removed ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Three design principles ([[raw/software-factories/web/orlanski-slopcodebench-paper]]):
  - No prescribed internal interfaces. Only the CLI or API contract is given, so the agent must make the architectural decisions.
  - No visible test suite. The agent sees the specification text and its examples, never the tests or their results.
  - Black-box and language-agnostic. Only observable behavior is tested. The paper evaluates only Python, because of cost.
- At checkpoint 1 the agent starts from an empty workspace. At each later checkpoint it gets the new specification and its own earlier workspace, without the earlier conversation ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Each checkpoint runs in a fresh Docker container as a non-root user. Only the working directory persists. Installed packages, shell history and agent session data reset ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Each run has a two-hour wall-clock limit and no turn or cost limit ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Agents run in their native harnesses in headless mode ([[Claude Code]], [[Codex]] CLI, [[Cursor]] CLI, Kimi CLI, [[OpenCode]]), not in a general framework such as SWE-agent. Reasoning effort is set to high where the harness has the setting ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The baseline prompt, `just-solve`, only tells the agent to solve the specification and to keep a `requirements.txt` ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Running example, `code_search` (5 checkpoints): checkpoint 1 asks for exact and regex matching on Python files; checkpoint 2 adds JavaScript and C++; checkpoint 3 adds structure-aware patterns with metavariables. A design built around regular expressions must be rewritten when structural matching arrives ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Other problems include `forge`, `meshctl`, `recli`, `mocked_http`, `circuit_eval` and `test_translator` (8 checkpoints each), `file_query_tool`, `pwd_manager`, `etl_pipeline` and `dynamic_buffer` ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Scores

- Each test is in one of four categories ([[raw/software-factories/web/orlanski-slopcodebench-paper]]):
  - Core: functionality that the specification states or shows.
  - Error: failure-mode behavior.
  - Functionality: hidden tests that check correctness in depth.
  - Regression: all tests from earlier checkpoints. Checkpoint 1 has none.
- Four solve rates ([[raw/software-factories/web/orlanski-slopcodebench-paper]]):
  - Strict: the checkpoint passes all tests, regression tests included.
  - Isolated (ISO): the checkpoint passes all tests except regression tests.
  - Core: the checkpoint passes the core tests.
  - Partial: share of problems with at least one strictly solved checkpoint.
- Solve rates use a fixed denominator of 196 checkpoints. If an agent fails or crashes in a problem, the remaining checkpoints count as not solved ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Because regression tests carry earlier requirements forward, a mistake at checkpoint 2 can make all later checkpoints fail the strict score ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Quality metrics

- Structural erosion: the share of the total "complexity mass" that is in functions with cyclomatic complexity above 10. The mass of a function is its cyclomatic complexity times the square root of its source lines. The cutoff of 10 follows the tool Radon ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Verbosity: the share of lines that an AST-Grep rule flags or that are structural clones of other code. A line that several rules flag counts once ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The verbosity rules are 137 AST-Grep rules, from observed cases of verbose code, best practices and anti-patterns often cited on social media ([[raw/software-factories/web/orlanski-slopcodebench-paper]]). See [[Deterministic Agent Guardrails]].
- Both metrics are between 0 and 1, lower is better, and they are computed without regard to correctness ([[raw/software-factories/web/orlanski-slopcodebench-paper]]; [[raw/software-factories/web/slopcodebench-site]]).
- The paper does not use one combined maintainability score, because code can become verbose without concentrated complexity, and the reverse ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Sensitivity check: with cutoffs of 8, 10 and 12 and three size terms, erosion has near-zero correlation with the pass rate of the next checkpoint (-0.018) and a positive correlation with its cost (0.167). Plain lines of code predict cost better (0.502) ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Results on correctness

- 15 models from six providers. No agent fully solves any of the 36 problems ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Best run for each model with the `just-solve` prompt (percent of 196 checkpoints; cost in US dollars for each checkpoint) ([[raw/software-factories/web/orlanski-slopcodebench-paper]]):

| Model | Strict | Isolated | Core | Partial | $/checkpoint | Erosion | Verbosity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT 5.5 | 14.8 | 28.1 | 66.8 | 50.0 | 1.51 | 0.49 | 0.32 |
| GPT 5.3 Codex | 11.2 | 26.0 | 60.7 | 41.7 | 0.66 | 0.64 | 0.46 |
| GPT 5.4 | 10.7 | 23.5 | 62.8 | 36.1 | 0.72 | 0.51 | 0.33 |
| Kimi K2.6 | 10.7 | 18.9 | 51.0 | 33.3 | 0.74 | 0.76 | 0.51 |
| Opus 4.6 | 9.7 | 20.9 | 67.3 | 27.8 | 3.17 | 0.75 | 0.44 |
| GPT 5.2 Codex | 9.7 | 21.9 | 56.1 | 36.1 | 0.85 | 0.73 | 0.50 |
| GLM 5.1 | 9.7 | 13.8 | 40.3 | 30.6 | 1.47 | 0.71 | 0.41 |
| Opus 4.5 | 9.2 | 17.3 | 57.7 | 25.0 | 2.53 | 0.70 | 0.43 |
| Opus 4.7 | 8.2 | 20.9 | 65.8 | 36.1 | 2.17 | 0.76 | 0.48 |
| Sonnet 4.6 | 7.1 | 16.8 | 57.7 | 27.8 | 1.96 | 0.75 | 0.44 |
| Composer 2 | 6.1 | 16.3 | 52.6 | 13.9 | 0.44 | 0.72 | 0.45 |
| GPT 5.4 Mini | 5.1 | 13.8 | 53.1 | 22.2 | 0.45 | 0.66 | 0.42 |
| Kimi K2.5 | 4.6 | 9.7 | 39.8 | 19.4 | 0.33 | 0.72 | 0.44 |
| GPT 5.3 Spark | 3.1 | 8.2 | 29.1 | 11.1 | 0.20 | 0.68 | 0.48 |
| MiniMax M2.7 | 2.0 | 4.1 | 28.1 | 8.3 | 0.34 | 0.73 | 0.47 |

- From the first to the last progress phase, the core pass rate falls from 64.6% to 35.5%, and the gap between core and isolated pass rates grows from 2.5 times to 5.4 times ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Mean cost for each checkpoint grows 2.2 times from start to end, while the share of lines changed falls from 97.4% early to 29.5% late ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The harness matters: GLM 5.1 has a strict score of 9.7% in Claude Code and 5.6% in OpenCode ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Results on quality

- Structural erosion rises in 77% of trajectories and verbosity in 75.5% ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The mean number of functions with cyclomatic complexity of at least 10 rises from 3.6 to 23.7, and the mean maximum cyclomatic complexity from 27.5 to 69.0 ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Structural duplication grows 96%, while the density of AST-grep violations grows only 0.3%. The paper reads this as rewriting of existing code, not new rule violations ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Example: on `forge`, the `main()` of Opus 4.7 goes from cyclomatic complexity 13 to 92 and from 38 to 240 lines across 8 checkpoints. The `argparse` call of checkpoint 1 becomes a manual loop with the same pair of branches repeated for seven flags, and no helper ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Example: in `code_search` at checkpoint 5, one function, `find_matches_in_file()`, has 117 lines and holds almost all decision points ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Comparison with human repositories

- Panel: 473 Python repositories in four GitHub-star tiers (114 below 100 stars, 124 from 100 to 1k, 120 from 1k to 10k, 115 at 10k or more), with up to 30 sampled commits each, 13,667 commits from 1990 to 2026 ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Human panel means: verbosity 0.19, erosion 0.34. Agent checkpoints (2,869): verbosity 0.44, erosion 0.68. That is 2.3 times more verbose and 2.0 times more eroded ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Only 18 of the 473 repositories are above the agent verbosity mean. Outliers above it include `huggingface/transformers` (verbosity 0.451) ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Growth for each checkpoint: agents 0.0144 verbosity and 0.0264 erosion; humans 0.0022 and 0.0053 (about 6.6 times and 5.0 times faster) ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Erosion rises in 77% of agent trajectories and in 53% of human repositories ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- In 321 repositories with commits on both sides of January 2024, the median shift in the same repository is +0.002 verbosity and +0.014 erosion; 59% are more eroded after 2024. The paper reads this as a small increase in human-authored slop, much smaller than what an agent adds in one checkpoint ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Prompts

- Two prompts are compared with `just-solve` on GPT 5.3 Codex, GPT 5.4 and GPT 5.5: `anti-slop` (a list of verbosity and over-engineering patterns to avoid) and `plan-first` (plan, write the simple solution, check, refactor) ([[raw/software-factories/web/orlanski-slopcodebench-paper]]). See [[Prompt Engineering]].
- With `anti-slop`, verbosity is lower by 27.5% (GPT 5.4), 35.6% (GPT 5.5) and 32.8% (GPT 5.3 Codex); erosion is lower by 45.1%, 57.6% and 34.3% ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The prompts lower the starting level, not the rate of degradation. Only GPT 5.4 with `anti-slop` ends with better quality than it starts ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Cost: the strict score falls on average by 2.4 points with `anti-slop` and 3.6 points with `plan-first`, and cost for each checkpoint rises 12.1% on average. GPT 5.5 falls from 14.8% strict to 9.2% (`anti-slop`) and 8.2% (`plan-first`) ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).

### Site leaderboard (fetched 2026-12-06)

- The site calls SlopCodeBench "a community benchmark measuring code erosion as agents iteratively extend their own solutions across checkpoints" ([[raw/software-factories/web/slopcodebench-site]]).
- Top 10 by isolated solve rate, with erosion and verbosity (0 to 1, lower is better) ([[raw/software-factories/web/slopcodebench-site]]):

| Rank | Model (effort / harness) | Isolated solve | Erosion | Verbosity |
| --- | --- | ---: | ---: | ---: |
| 1 | GPT 5.6 SOL (XH / Codex) | 32.1% | 0.658 | 0.376 |
| 2 | GPT 6 Astra (XH / Codex) | 31.6% | 0.559 | 0.158 |
| 3 | Opus 5.5 (M / Claude Code) | 29.6% | 0.700 | 0.347 |
| 4 | GPT 6.1 SOL (M / Codex) | 29.1% | 0.704 | 0.218 |
| 5 | GPT 5.5 (H / Codex) | 28.1% | 0.494 | 0.319 |
| 6 | GPT 6 SOL (XH / Codex) | 28.1% | 0.754 | 0.363 |
| 7 | Fable 5.1 (XH / Claude Code) | 27.6% | 0.467 | 0.240 |
| 8 | GPT 5.3-Codex (H / Codex) | 26.0% | 0.644 | 0.461 |
| 9 | GPT 5.4 (H / Codex) | 25.5% | 0.280 | 0.237 |
| 10 | GLM 5.3 (XH / OpenCode) | 24.0% | 0.561 | 0.316 |

- Inference: the site ranks by isolated solve rate, while the [[2026-10-15 SlopCodeBench Update October 2026]] and the talk [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]] rank by strict rate. This explains why GPT 5.6 SOL XHigh is first on the site and sixth in those tables.
- Inference: the GPT 5.4 row on the site (25.5%, erosion 0.280, verbosity 0.237) matches the `anti-slop` run of GPT 5.4 in the paper (25.5, 0.28, 0.24), not its `just-solve` run (23.5, 0.51, 0.33).

## Entities

- [[SlopCodeBench]]: the benchmark that the paper introduces.
- [[Claude Code]], [[Codex]], [[Cursor]], [[OpenCode]]: harnesses used for the runs.
- Later use of the benchmark: [[Dex Horthy]] ran newer models on it ([[2026-10-15 SlopCodeBench Update October 2026]]), and Gabriel Orlanski published a follow-up ([[2026-11-12 Slop Is Moving Up the Stack]]).
- Passing mentions: Gabriel Orlanski and the nine co-authors, University of Wisconsin–Madison, Washington State University, MIT, SprocketLab, Snorkel AI, DARPA, NSF, Terminal Bench team, SWE-bench, SWE-agent, EvoClaw, SWE-CI, CodeFlowBench, Radon, AST-Grep, Kimi CLI, and the models Opus 4.5 to 4.7, Sonnet 4.6, GPT 5.2 Codex to GPT 5.5, Composer 2, GLM 5.1, Kimi K2.5 and K2.6, MiniMax M2.7.

## Concepts

- [[AI Slop]]: measured as two things, verbosity and structural erosion.
- [[Agent Benchmarks]]: iterative evaluation on the agent's own code, as opposed to single-shot evaluation.
- [[Deterministic Agent Guardrails]]: the 137 AST-Grep rules are static checks for verbose code.
- [[Prompt Engineering]]: quality prompts improve the starting quality, cost correctness and do not stop degradation.

## Notable Quotes

- "Every design decision in software engineering is a compromise with unknown future requirements." ([[raw/software-factories/web/orlanski-slopcodebench-paper]])
- "No agent fully solves any of the 36 problems." ([[raw/software-factories/web/orlanski-slopcodebench-paper]])
- "Prompting strategies trade capabilities for better initial quality, with little impact on the iterative degradation." ([[raw/software-factories/web/orlanski-slopcodebench-paper]])
- Agents "stay clean under sustained change instead of patching their way into slop" is what the benchmark tries to find ([[raw/software-factories/web/slopcodebench-site]]).

## Open Questions

- The text says "Opus 4.5 achieves the highest core solve rate at 67.3%", but both tables give 67.3 to Opus 4.6 (Opus 4.5 has 57.7), and GPT 5.5 with `plan-first` also has 67.3 ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The research questions section says prompts reduce initial erosion "by up to 62.3%" and verbosity "by up to 34.8%"; the results section gives maximums of 57.6% and 35.6%; the abstract says "up to a third" ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Verbosity growth compared with humans is given as 6.6 times in the contributions and "roughly 7×" in the results ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- The paper counts 15 models; its harness table lists 13 (Opus 4.7 and GPT 5.5 are missing there); the site counts 22 models. The captured HTML is a later version than the March 2026 one, so the first version probably had fewer models and a lower best score ([[raw/software-factories/web/orlanski-slopcodebench-paper]]; [[raw/software-factories/web/slopcodebench-site]]).
- The paper gives 137 AST-Grep rules. The talk [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]] says about 200 custom rules and the [[2026-10-15 SlopCodeBench Update October 2026]] says "200+ linters". The raw files do not say which benchmark version has which number of rules.
- All results are for Python and one run for each configuration. The paper gives no run-to-run variance for solve rates ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
- Erosion does not predict the pass rate of the next checkpoint (correlation -0.018). The paper does not show that eroded code causes later failures; it shows a weak link with later cost ([[raw/software-factories/web/orlanski-slopcodebench-paper]]).
