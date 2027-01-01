---
type: source
created: 2026-12-06
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]"]
related: ["[[SlopCodeBench]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[AI Slop]]", "[[Agent Benchmarks]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Factory Metrics]]"]
supersedes: []
superseded_by: []
tags: [software-factories, blog-post, benchmarks, ai-slop, code-quality, reasoning-effort]
aliases: [SlopCodeBench Update 10-2026, Q4 State of the Slop Part I, xhigh Considered Harmful]
---

Post by [[Dex Horthy]] with contributions from Gabe Orlanski, dated 2026-10-15, in the [[HumanLayer]] repository `advanced-context-engineering-for-coding-agents`. It reports the first full run (36 problems, 196 checkpoints) of the frontier models of that time on [[SlopCodeBench]]: strict pass rates are from 12.2% to 16.3%, and extra-high reasoning effort costs 2.11 to 4.22 times more than medium without a reliable gain ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).

## Summary

- Full title: "SlopCodeBench update 10/2026 - Opus 5.5 update, Astra improves by 1.5% over gpt-5.5, xhigh considered harmful" ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- The post is Part I of "the Q4 state of the slop". Part II, by Gabe Orlanski and the SlopCodeBench team, is announced as a more qualitative analysis of slop patterns ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]). Inference: Part II is the post in [[2026-11-12 Slop Is Moving Up the Stack]].
- The raw file is the markdown from the repository. The images are not copied; their alt texts and captions are in the text ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Two earlier posts by the same author ran subsets: three problems, then six. Those results cannot be compared with this one. For example, a 30% score for Fable 5 in the second post covers only 6 of 36 problems ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).

## Key Points

### Setup

- Models: Opus 5.5, Fable 5.1, GPT-6 SOL and GPT-6.1 SOL, GPT-6 Astra, GLM 5.3; the tables also have GPT-5.6 SOL ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Configuration: the pinned v1.0 catalog, the stock `just-solve` prompt, seed 42, the `any-case` runner pass policy, Docker with Python 3.12 and uv ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Each model and effort setting ran once. Each checkpoint has equal weight in the pass rate, so problems with more checkpoints have more weight ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Background as the post gives it: the agent writes a program, gets new requirements and changes the existing code; later checkpoints test new and old behavior. The author's view is that this is closer to how software is built, with unclear and changing requirements ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]). See [[2026-03-25 SlopCodeBench Paper]].

### Strict and core pass rates

- Strict: every test category passes, Regression included. This is the rate the post uses as its main number ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Core: all tests in a non-empty Core category pass. A model that fails checkpoint 2 can still get a core pass at a later checkpoint, even if the checkpoint 2 tests still fail ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- The unit is the checkpoint: rates are of 196 checkpoints ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Results of the ten complete campaigns ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]):

| Campaign | Strict passes | Strict rate | Core rate | Estimated cost |
| --- | ---: | ---: | ---: | ---: |
| GPT-6 Astra XHigh | 32/196 | 16.33% | 69.39% | $758.62 |
| GPT-6 SOL Medium | 30/196 | 15.31% | 67.86% | $245.69 |
| GPT-6 Astra Medium | 29/196 | 14.80% | 66.33% | $261.05 |
| GPT-6.1 SOL Medium | 29/196 | 14.80% | 65.82% | $178.51 |
| Opus 5.5 Medium | 28/196 | 14.29% | 73.98% | $193.47 |
| GPT-5.6 SOL XHigh | 28/196 | 14.29% | 70.92% | $753.30 |
| Fable 5.1 XHigh | 26/196 | 13.27% | 72.45% | $1,550.07 |
| GPT-6 SOL XHigh | 26/196 | 13.27% | 68.37% | $517.32 |
| Opus 5.5 XHigh | 25/196 | 12.76% | 71.94% | $817.04 |
| GLM 5.3 XHigh | 24/196 | 12.24% | 66.33% | $365.13 |

- Strict passes are from 24 to 32 of 196; core passes (strict included) are from 129 to 145 ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Opus 5.5 Medium has the most core passes (145 of 196) but only 28 strict passes ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Progress: GPT-5.5 had a 14.8% strict rate in May 2026; the best model in this run, GPT-6 Astra, has 16.3%. The author's reading: models get better at maintaining a codebase over time, "but not as fast as anyone would have you believe" ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).

### Reasoning effort

- Medium against XHigh, for the three models with both runs ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]):

| Model | Strict passes, Medium to XHigh | Core passes, Medium to XHigh | Cost multiplier |
| --- | ---: | ---: | ---: |
| Opus 5.5 | 28 to 25 | 145 to 141 | 4.22x |
| GPT-6 SOL | 30 to 26 | 133 to 134 | 2.11x |
| GPT-6 Astra | 29 to 32 | 130 to 136 | 2.91x |

- XHigh costs more in all three pairs; strict passes rise only for Astra. Opus 5.5 did better on medium than on extra-high ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- The author's limit on this claim: it does not prove that more reasoning hurts coding. Higher effort "was not a reliable way to buy more strict passes in these runs", and one campaign for each setting cannot show run-to-run variation ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Cost range: $178.51 (GPT-6.1 SOL Medium, 29 strict passes) to $1,550.07 (Fable 5.1 XHigh, 26 strict passes), about 8.68 times more for three fewer strict passes ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).

### The final code still fails tests

- A passed checkpoint is not the same as a working program at the end. Of the 36 final checkpoints, each campaign passes 0 to 3 strictly: GPT-6 Astra XHigh 3, GPT-6.1 SOL Medium 3, GPT-5.6 SOL XHigh 2, Opus 5.5 Medium 0, the other six 1 each ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Failed test cases at the final checkpoints are from 1,435 (GPT-6 Astra XHigh; 1,178 of them Regression) to 2,831 (GPT-6 SOL Medium; 2,479 Regression). Failed test cases are not distinct bugs ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Inference: in every campaign, more than 80% of the failed final test cases are regression tests (for example 1,178 of 1,435 is 82%, and 2,479 of 2,831 is 88%).

### Code quality

- The author calls the quality findings "blurry" ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Models left much junk and scratch code. The author first wanted to remove temporary files from the quality scores. Gabe Orlanski's argument, which the post accepts: the benchmark should measure how much garbage models leave in the codebase, because "if we're not reading the code, we need to measure it" ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]). See [[AI Slop]].
- The main results count all leftover code, except installed packages, virtual environments and caches. A second, filtered score also leaves out folders named `_work`, `tmp`, `temp`, `scratch`, `generated`, `build` or `dist`, and `*_pb2.py` and `*_pb2_grpc.py` files ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- The quality figures cover 28 problems, the same for all ten runs, not 36. The scanner could not fully measure some files in eight problems ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- "Slop coverage" is the share of source lines that at least one slop rule or the clone check flags. Each line counts once. A check can flag a whole function when not every line is a problem. The post sums flagged lines and source lines over the 28 problems and then divides, so larger programs have more weight; the earlier posts took the mean of each problem's percentage ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Opus 5.5 XHigh has the lowest coverage, 77.75%. Opus 5.5 Medium has the highest, 94.25% (92.90% with the filter). So the Opus run with fewer strict passes (25 against 28) wrote the cleaner code by this measure ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Opus 5.5 Medium leaves the most code: 216,881 source lines. The filter removed 45 files and 41,265 lines, all `_work` files from its final `dynamic_buffer` code, which leaves 175,616. The filter changes nothing for the other models ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Mean complexity for each function or method: lowest Fable 5.1 with 3.57 (8,967 callables), highest GPT-6 SOL Medium with 11.70 (1,083 callables). The author warns that more helper functions lower mean complexity without making the code easier to change ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Possible cause of the blurry result, as the post gives it: newer models may have new slop patterns, while the paper's "200+ linters" come from hand-curated patterns in agent-written pull requests from the months before the original publication in March 2026 and the v1.1 of May 2026 ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).

### Takeaway

- Agents get the main behavior right much more often than they keep all tested behavior working as requirements change ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- "I think we'll be keeping the lights on for a while to come" ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).

## Entities

- [[Dex Horthy]]: author; ran the campaigns.
- [[HumanLayer]]: owner of the repository that holds the post.
- [[SlopCodeBench]]: the benchmark.
- Passing mentions: Gabe Orlanski and the SlopCodeBench team, Docker, uv, and the models GPT-5.5, GPT-5.6 SOL, GPT-6 SOL, GPT-6.1 SOL, GPT-6 Astra, Opus 5.5, Fable 5 and 5.1, GLM 5.3.

## Concepts

- [[Agent Benchmarks]]: strict against core pass rates; the benchmark is far from saturated; one run for each setting limits the conclusions.
- [[AI Slop]]: leftover scratch code counts as slop; rule coverage as a measure, and its limits.

## Notable Quotes

- "Higher effort was not a reliable way to buy more strict passes in these runs." ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]])
- "If we're not reading the code, we need to measure it." ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]])
- "Checkpoint success also isn't the same as ending with a working program." ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]])

## Open Questions

- The post says the lead of Astra XHigh "over SOL 6.1 Medium is only two checkpoints". The table gives 32 against 29 for GPT-6.1 SOL Medium (three) and 32 against 30 for GPT-6 SOL Medium (two) ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- The post says Opus 5.5 XHigh wrote code "close to ~5x cleaner" than Opus 5.5 Medium, but does not show the calculation. Inference: the share of lines with no flag is 22.25% against 5.75%, which is about 3.9 times.
- The post says the paper has "200+ linters"; the paper text in the wiki gives 137 AST-Grep rules ([[2026-03-25 SlopCodeBench Paper]]). The post also names a v1.1 of May 2026, while the run uses "the pinned v1.0 catalog" ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Dates: the title and date say October 2026, and the takeaway says "may->september" ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- Slop coverage of 78% to 94% is much higher than the verbosity values of 0.16 to 0.38 on the benchmark site for the same models ([[2026-03-25 SlopCodeBench Paper]]). Inference: the two numbers use different rule sets, problem sets or weights; the post does not explain the difference.
- One run for each setting: the differences of a few checkpoints between models can be noise ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
- The post lists coverage only for the two Opus runs; the values for the other eight campaigns are in an image that is not in the raw file ([[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]).
