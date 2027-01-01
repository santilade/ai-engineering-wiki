---
type: source
created: 2026-12-06
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]"]
related: ["[[SlopCodeBench]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Factory AI]]", "[[AI Slop]]", "[[Agent Benchmarks]]", "[[Deterministic Agent Guardrails]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-09-30 LibraryDesignBench Paper and Launch Post]]"]
supersedes: []
superseded_by: []
tags: [software-factories, blog-post, ai-slop, benchmarks, code-quality]
aliases: [Slop Moves Up, Orlanski Slop Is Moving Up the Stack]
---

Blog post by Gabriel Orlanski, published 2026-11-12. It reviews about one year of [[SlopCodeBench]] runs and two newer benchmarks, LibraryDesignBench and LibraryUseBench. Its claim: agents solve more checkpoints and write less slop per line, but the slop has moved from lines of code to design decisions, and agents re-write what a library already gives them ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).

## Summary

- Source: a rough HTML conversion of the post. The interactive charts are not captured; only their captions, labels and tables are ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- The post is the second part of a series. Part I, by [[Dex Horthy]] at [[HumanLayer]] ("now Factory", see [[Factory AI]]), covers pass rates, cost and how much slop each model writes; Dex Horthy runs SlopCodeBench with every new frontier model release ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]). See [[2026-10-15 SlopCodeBench Update October 2026]].
- The header graphic gives three stages ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):

| When | Where the slop is | Example | Status | Measured by |
| --- | --- | --- | --- | --- |
| 2025 | The code | Verbose checks, dead code, swallowed errors | Mostly fixed | SlopCodeBench rules |
| Early 2026 | Iterating | Functions grow and structure erodes as specs change | Improving | SlopCodeBench checkpoints |
| Now | Using the code | Rewriting libraries instead of using them | "The core issue" | LibraryDesignBench |

- The post groups its results as "The Good", "The Bad" and "The Ugly" ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- The [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]] talk shows slides from this post. This page is the primary source for those numbers.

## Key Points

### The three benchmarks

- SlopCodeBench (SCB) tests how agents handle changing requirements. Each problem is a sequence of checkpoints: the agent writes a program for the first spec, then extends its own code for each new spec. Grading uses hidden tests and the amount of slop that builds up. There are 36 problems and 196 checkpoints, all in Python ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]). See [[2026-03-25 SlopCodeBench Paper]].
- LibraryDesignBench (LDB) tests how well an agent designs a library. The agent writes the library; the score comes only from how much code is saved when a fixed set of implementer agents use it to solve problems ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]). See [[2026-09-30 LibraryDesignBench Paper and Launch Post]].
- LibraryUseBench (LUB) gives an agent a programming problem and a human-written library, with minimal instruction. The problems are the same as in the implementer phase of LDB, but without the "highly prescriptive prompt" ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).

### The Good: more solved, less slop per line

- Each checkpoint's hidden tests come in three tiers, from hardest to easiest ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - Strict: every test passes, including the regression tests carried over from earlier checkpoints.
  - Isolated: every test written for this checkpoint passes; regressions are ignored. "A mistake at checkpoint 2 no longer zeroes out checkpoint 5".
  - Core: only the tests for functionality that the spec explicitly mentions or shows pass.
- Best strict solve rate: 16.3%, GPT-6 Astra XHigh (32 of 196 checkpoints). Best isolated rate on the chart: GPT-5.6 SOL XHigh, 32.1%. Best core rate on the chart: Opus 5.5 Medium, 74.0% ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- Every frontier model released since July clears 65% on core tests ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- Trend per month, least squares over 34 setups: strict +0.9 points, isolated +1.5 points, core +2.3 points. Each setup is placed at the later of the release date of the model and of the harness version ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- Slop is measured in two ways ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - Line-level slop: hits from 137 AST-grep rules for wasteful patterns, per 1,000 lines.
  - Erosion: the share of the code's complexity that sits in functions with cyclomatic complexity above 10, that is, how much of the program has piled into a few giant functions.
- Line-level slop trend: −3.7 rule hits per 1,000 lines per month; the chart labels Opus 5.5 XHigh at 61 ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- Erosion trend on the chart: +0.014 per month (source code only); the chart labels GPT-6.1 SOL Medium at 0.80 ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- Older Anthropic runs against newer ones (scb-check 0.1.3, final code of each problem, tests excluded; "Change" is the mean of the newer runs against the mean of the older ones) ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):

| Pattern | Opus 4.6 | Sonnet 4.6 | Opus 4.7 | Fable 5.1 | Opus 5.5 Medium | Opus 5.5 XHigh | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All scb-check rules (hits per 1k lines) | 98.0 | 90.1 | 85.4 | 69.5 | 75.1 | 60.7 | down 25% |
| `return None, error` tuples (per 1k) | 2.00 | 2.35 | 2.41 | 0.81 | 1.22 | 0.72 | down 59% |
| `len(x) == 0` instead of `not x` (per 1k) | 1.08 | 0.65 | 0.76 | 0.32 | 0.25 | 0.16 | down 70% |
| Nested `if` that could be one `and` (per 1k) | 1.98 | 1.35 | 1.50 | 0.28 | 0.70 | 0.46 | down 70% |
| `sys.exit` outside `main` (count) | 187 | 275 | 205 | 8 | 6 | 3 | down 97% |
| Functions over 200 lines (count) | 50 | 38 | 46 | 3 | 5 | 1 | down 93% |
| Longest function (lines) | 1,099 | 1,369 | 2,095 | 754 | 427 | 294 | down 68% |

- Both the Claude and GPT families replaced the `(value, error)` tuple with real exceptions. The fix has a price: in the Claude example (Opus 4.7 to Opus 5.5 XHigh, same function), 8 lines became 26, with five `except` clauses and `%` formatting. In the GPT example (GPT-5.2-Codex to GPT-6 SOL XHigh), the new version also checks for HTML, XML and JSON-lines input that the spec never mentions, and silences two parse errors with `pass` ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- Process errors are nearly gone: agents rarely forget references, write empty source modules, or hardcode test values that break later checkpoints ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- Codebases "still erode without proper care" ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).

### The Bad: new regressions

- Comparison of older and newer runs of each model family (Anthropic: Opus 4.6, Opus 4.7 against Opus 5.5, Fable 5.1; OpenAI: GPT-5.4, GPT-5.5 against GPT-6 SOL, GPT-6.1 SOL, GPT-6 Astra, GPT-5.6 SOL; GLM: GLM 5.1 against GLM 5.3) ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - Error handling got worse for all three families.
  - Hand-written library code "exploded" for Anthropic and GLM.
  - Newer Opus, Fable and GLM runs write less eroded programs with fewer giant functions; newer GPT runs got worse on both.
- Patterns that grew in the Anthropic line ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):

| Pattern | Opus 4.6 | Sonnet 4.6 | Opus 4.7 | Fable 5.1 | Opus 5.5 Medium | Opus 5.5 XHigh | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `type(x) == T` instead of `isinstance` (per 1k) | 0.05 | 0.01 | 0.04 | 0.33 | 0.93 | 0.61 | 19 times more |
| `if not isinstance(x, T): raise` (per 1k) | 0.27 | 0.20 | 1.12 | 2.75 | 3.45 | 2.29 | 5 times more |
| `if x is None: raise` (per 1k) | 0.18 | 0.17 | 0.44 | 1.77 | 1.57 | 1.80 | 7 times more |
| `# pragma: no cover` (per 1k) | 0.02 | 0.00 | 0.07 | 0.85 | 0.33 | 0.33 | 16 times more |
| `except` listing 4 or more types including `KeyError` or `TypeError` (count) | 8 | 0 | 0 | 25 | 15 | 29 | 9 times more |
| Problems with `%` formatting as main style (of 36) | 0 | 0 | 3 | 14 | 23 | 20 | 19 times more |
| `class X(object)` (count) | 0 | 0 | 0 | 67 | 1 | 126 | new |
| Problems with a hand-written library fallback (of 36) | 0 | not measured | 1 | 11 | 5 | 9 | 17 times more |
| Problems that leave a test suite behind (of 36) | 7 | 0 | 1 | 25 | 0 | 14 | 5 times more |

- "Some slop just moved": agents now get past some rules with small patches ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - Silent `except Exception:` handlers became `except OSError: return None`. Example: GLM 5.1 to GLM 5.3 on the same function. The new code is not flagged, but the bug is the same: if the rules file cannot be read, the protected operation runs with no role check.
  - The type-check helpers that the rules flag became inline `if not isinstance(...): raise` ladders. Example: a 4-line `load_rules` in Opus 4.6 became 74 lines in Opus 5.5 Medium that check every field by hand.
- "The majority of slop we now observe" is in design decisions: how functions and programs are laid out. Examples ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - Broad `except` clauses that put `KeyError`, `TypeError` and `IndexError` next to `sqlite3.Error`, so a programming bug reaches the user as "rollback failed". Newer GPT runs have 49 to 74 such clauses; GPT-5.4 had 2 and GPT-5.5 had 10.
  - Functions that only return an error object (HTTP error factories): Opus 5.5 XHigh 47 (in 16 problems), Fable 53, GLM 5.3 27, Opus 4.6 and 4.7 none.
  - Leftover checkpoint references: a parameter named `checkpoint2`, and a "Part 1" compatibility helper that nothing calls (GPT-6 Astra Medium).
  - A fallback parser: 2 lines became 49 (GPT-5.4 to GPT-6 SOL Medium). When the program's own parser rejects the input, the error is swallowed and a second validator decides.
  - Duplicated output code: the new copy drops one condition, and a hidden test that passed at checkpoint 1 fails at checkpoints 2 and 3 (GPT-6 Astra Medium). Fable 5.1 keeps one helper and passes.
- "Python 2 is back": Claude models and GLM write Python 2 idioms in a Python 3.12 codebase ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - `%` formatting is the main style in 14 to 23 of 36 problems for Opus 5.5, Fable and GLM 5.3, against at most 3 for any older run.
  - Opus 5.5 XHigh: 126 `(object)` bases. GLM 5.3: 85 `(object)` bases in 10 problems.
  - Fable 5.1 XHigh uses `Dict`, `List` and `Optional` from `typing` although the file already has the import that allows `dict[...]` and `list[...]`: 30 per 1,000 lines across 19 problems.
- The same habits appear in the libraries that agents write for other agents on LDB ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - Helpers that return a placeholder on error appear at 25 times the rate of the human libraries.
  - `# pragma: no cover` on error handlers appears at nearly 4 times the agents' own SCB rate.
  - Example: a `path_exists` helper that returns `False` on any exception, so permission, network and credential errors all read as "the file does not exist".

### The Ugly: agents do not reuse code

- The behaviour: an agent searches a library, finds the function it needs, and then writes its own version, usually with bugs. The author says this matters more each month because agents build more and more on code that other agents wrote ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- LUB method: each model gets a problem, a human-written library, and a minimal prompt that only says the library is available. A solution counts as a rewrite when it hand-writes something the library already provides. One problem per LDB task (15 tasks), first attempt. Subagents read each solution and the library; a rewrite must name the library function that already does the job. Rates are averaged over tasks ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- LUB rewrite rate by model: GPT-6 Luna 100%; GPT-5.6 Luna 93%; GLM 5.3 Flash 93%; Sonnet 5 87%; GPT-5.6 Terra 87%; Muse Spark 1.3 86%; DeepSeek V4 Flash 85%; Sonnet 5.5 80%; Opus 5 73%; Opus 5.5 73%; DeepSeek V4.1 Flash 73%; GPT-6 SOL 73% ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- With the prescriptive LDB prompt, redundant functionality occurs in "only 40%" of solutions on agent-written libraries. The author says the cause is the prompt, not better design. The same prompt with human-designed libraries gives a reimplementation rate of about 17% ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- LDB also compares library authors. The measure is how often the same three implementers, with the same prompt, must work around the library: patch a bug in it, or rebuild a piece that does not fit the task. A workaround must cite the library defect in its source. One problem per LDB task (15 tasks), implementer attempt 1 ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
  - Human library: 27%. Eight agent-written libraries: 40%.
  - By library author: DeepSeek V4 Pro 56%, GLM 5.3 53%, Grok 4.6 47%, GPT-6 Astra 40%, Opus 5.5 33%, Fable 5.1 33%, GPT-6 SOL 29%, Kimi K3 27%.
- Examples of rewrites ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]):
  - GPT-6 Luna imports SimPy, uses it only to wait, and pushes events onto its own heap. SimPy's `schedule` does the same thing. 8 of 12 models wrote their own queue on this problem.
  - DeepSeek V4 Flash read the BeautifulSoup source and then wrote its own `find_declared_encoding`. All three LDB implementers called the library function; all 12 LUB models wrote their own.
  - On an agent-written array library (GLM 5.3), `+=` on a view rejects any axis of length one, which the spec allows. The implementer wrote its own element-by-element add three times.
- The models that re-implement the most in SCB copy the most from human libraries in LDB. The libraries of Opus 5.5 and Fable reuse about 30% of the public names of the production library, against 13% for GPT-6 SOL: "They copy the interface and write their own implementation behind it" ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- One LDB designer, asked to write an HTML parsing library named UglyPie, aliased its main class to `BeautifulSoup`. The author reads this as a bet that implementers reach for the name they know from training ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).

### What the author asks for

- Every new model should report SCB, LDB and LUB on its model card ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- New benchmarks are needed: longer horizons, agents that interact with each other, and agents that must consider how their decisions affect later agents ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).

## Entities

- [[SlopCodeBench]]: the main benchmark, with LibraryDesignBench (ldbench.com) and LibraryUseBench (ldbench.com/usage).
- [[Dex Horthy]]: runs SCB on each new frontier model; author of Part I.
- [[HumanLayer]] and [[Factory AI]]: the post names Dex Horthy as "at HumanLayer (now Factory)".
- Passing mentions: Gabriel Orlanski (author; says he will "defend in the spring"), Prime Intellect (Prime RL Residency), Snorkel AI (Open Benchmarks Grant), Sebastian Müller (feedback), AST-grep, scb-check 0.1.3, SimPy, BeautifulSoup, the SprocketLab GitHub organization, and the models GPT-5.2-Codex, GPT-5.4, GPT-5.5, GPT-5.6 SOL, Luna and Terra, GPT-6 SOL, Astra and Luna, GPT-6.1 SOL, Opus 4.6, 4.7, 5 and 5.5, Sonnet 4.6, 5 and 5.5, Fable 5.1, GLM 5.1, 5.3 and 5.3 Flash, Kimi K3, Grok 4.6, DeepSeek V4 Pro, V4 Flash and V4.1 Flash, Muse Spark 1.3, MiniMax and Composer (chart legend only).

## Concepts

- [[AI Slop]]: slop at three levels (line, iteration, design and reuse), and slop that moves when a rule catches it.
- [[Agent Benchmarks]]: three benchmarks that measure code quality over time, library design and library use, not only task completion.
- [[Deterministic Agent Guardrails]]: 137 AST-grep rules measure line-level slop. Inference: the "Some slop just moved" examples show a limit of rule-based checks, because a model can satisfy the rule and keep the defect.

## Notable Quotes

- "The slop, however, has not been eliminated. Rather, it has moved up the stack to now infest design decisions." ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]])
- "At the lowest level, agents have truly improved the quality of each line of code they write." ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]])
- "Same bug, narrower exception." ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]])
- "They copy the interface and write their own implementation behind it." ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]])

## Open Questions

- The post uses "40%" for two measures on agent-written libraries: the share of solutions with redundant functionality (text), and the share of solutions that work around a broken or ill-fitting library (chart). For human libraries the text gives about 17% reimplementation and the chart gives 27% worked around. It is not clear if the two 40% figures are the same measurement ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- The text says erosion "has trended the same" as line-level slop, "with some slight regressions", but the chart trend is +0.014 per month. Inference: by the definition given, a higher erosion value is worse, so the chart shows a small rise, not a fall ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- The post counts 137 AST-grep rules. The [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]] talk says about 200 custom rules. The post does not explain the difference ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- The takeaway says "over 73%" of every agent's programs contain a reimplementation; the chart gives exactly 73% for the four best models ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- LUB and the workaround rates use one problem per task (15 problems) and judgments by subagents. The post gives no error bars and no human check of these judgments ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
- The charts are interactive and not captured, so per-setup values other than the labelled ones are missing from the raw file ([[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]).
