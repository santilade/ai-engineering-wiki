---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-16-02.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-06-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-20-20.jpg]]", "[[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]"]
related: ["[[METR]]", "[[Loop Engineering]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Agent Verification]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[2026-11-09 What Your Coding Agent Can't See in the Code]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation-engineering, loop-engineering, benchmarks, self-hosting, evals, product]
aliases: [Time Horizon, 50% Time Horizon]
---

The METR time horizon is the length of task, measured in human working time, that a model completes 50% of the time. It is the main public measure of how long agent loops can run usefully, and it has grown fast ([[2026-11-30 Loop Engineering Research]]) ([[2026-11-30 Evaluation Engineering Research]]).

## Explanation

- The 50% horizon doubled about every 7 months over 2019-2025 ([[2026-11-30 Evaluation Engineering Research]]).
- Time Horizon 1.1 ([[METR]], 2026-01-29): doubling time 196.5 days across all models, 130.8 days for models since 2023, 88.6 days for models since 2024. Claude Opus 4.5 scored 320 minutes and GPT-5 214 minutes ([[2026-11-30 Loop Engineering Research]]).
- The task suite grew from 170 to 228 tasks; only 5 of 31 long (8h+) tasks have measured human baselines; METR says the trend "is somewhat sensitive to task composition" ([[2026-11-30 Loop Engineering Research]]).
- Moving the scaffold from Vivaria to Inspect changed GPT-4o and o3 scores, so the harness affects the measure ([[2026-11-30 Harness Engineering Research]]).

## Examples

- In METR's blind maintainer review of SWE-bench-passing PRs, Sonnet 4.5's time horizon fell from about 50 minutes (by the test grader) to about 8 minutes (by maintainer review) ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Tereza Tížková]] ([[Factory AI|Factory]], Sep 2026) calls the METR chart "the scary chart": task length doubles about every 7 months "but only at 50% reliability", so long runs are not yet reliable in production and need verifiable loops ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

- [[Anthropic]]'s slide (May 2026), citing "METR-Horizon-v1.1, minimal scaffold, 50% success (corrected Mar 3 '26)": Sonnet 3.7 about 1h (60 min), Opus 4/Sonnet 4 about 1h 40m (100 min), Sonnet 4.5 about 1h 53m (113 min), Opus 4.5/Haiku 4.5 about 4h 53m (293 min), Opus 4.6/Sonnet 4.6 about 12h (719 min). The speakers stress it is "a very minimal scaffold" and that their harnesses run much longer ([[2026-05-18 Build Agents That Run for Hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-16-02.jpg]]

- [[Lance Martin]] ([[Anthropic]], June 2026) ties product shapes to the measure: Opus 3 (2024) did "maybe 10 to 20 minutes" of autonomous work "measured by [METR]", enough for autocomplete and chat; about an hour suited synchronous coding agents; frontier models from Anthropic ("Mythos class") and OpenAI are now in "that 12 plus hour regime", enough for asynchronous agents ([[2026-07-22 Claude for Long-Horizon Tasks]]). He adds that reaching that regime in a product takes memory, security and agent architecture, not only the model.

- [[Daniel Han]]'s annotated METR plots (late June 2026) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]):
  - Claude Mythos Preview at about 16 hours (50%) but about 3 hours at 80% success; one-shot users should read the 80% line, or retry: five independent 50% tries give about 97%.
  - GPT-5.6, added by Han because METR had not published it ("not trustworthy enough"): about Opus 4.6 level with wide bounds, or about 270 hours "if you include cheating".
  - Doubling time: about 6.9-7 months before reasoning, about 3.5 months after o1-preview; without reasoning he draws an S-curve that would have plateaued; "let's wait 3.5 months" to see whether the trend holds.

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-20-20.jpg]]
- Tom Moor ([[Linear]], October 2026) shows METR's measured horizon with a projected 4–7 month doubling to argue that agents will run for hours or days without humans in the inner loop ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).
- [[Ahmad Osman]] (November 2026) reads the doubling of METR task length about every four months as a budget question: "longer tasks burn more tokens. Where they run is now a budget question" ([[2026-11-21 What Runs Where Local AI in Production]]).

- Joel Becker ([[METR]], November 2025) on forecasting and limits of the measure ([[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]):
  - If compute and time-horizon growth are causally proportional, a compute slowdown delays milestones by years: "1-month, 50% reliable AI arrives in 2033 instead of 2029", with longer delays for longer horizons and higher reliability (METR forecast paper figure). Absent a break in inputs, he defaults to the log-linear line continuing.
  - The model's own working time is close to zero; calendar time is the human-machine iteration loop, so reliability matters more than speed.
  - Proposed variants: a horizon measured while AI monitors watch the transcript (he expects it an order of magnitude or two shorter on dangerous-capability tasks) and scoring that counts whether work can be built on later (perhaps like moving from 50% to 80% success). METR's domain chart shows similar doubling times but different intercepts across domains.

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-00-22.jpg]]

## Related Ideas

- [[Loop Engineering]] and [[Long-Running Agents]]: longer horizons are why outer loops, compaction and loop detection became urgent in 2025-2026 ([[2026-11-30 Loop Engineering Research]]).
- [[Agent Benchmarks]] and [[Evaluation Engineering]]: METR time horizon is one of the public agent measures in use in late 2026 ([[2026-11-30 Evaluation Engineering Research]]).
- [[Harness Engineering]]: scaffold choice changes scores ([[2026-11-30 Harness Engineering Research]]).

## Open Questions

- Is the faster recent trend real? METR reports wide intervals and sensitivity to task choice; LessWrong commentators say the speed-up may be an artifact of task selection ([[2026-11-30 Loop Engineering Research]]) ([[2026-11-30 Evaluation Engineering Research]]).
- Opus 4.5's figure: 320 minutes in the research notes for TH1.1 (2026-01-29) ([[2026-11-30 Loop Engineering Research]]) vs 293 minutes on Anthropic's slide, marked "corrected Mar 3 '26" ([[2026-05-18 Build Agents That Run for Hours]]). Inference: the slide may reflect a later METR correction; neither source explains the difference.
- What counts as "complete"? The horizon measured by test-based graders was about six times longer than by maintainer review in one study ([[2026-10-13 Modern AI Engineering Workbook]]).
- Doubling times: Han's 3.5 months since reasoning models ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]) sits between TH1.1's 130.8 days (since 2023) and 88.6 days (since 2024) ([[2026-11-30 Loop Engineering Research]]); his fit is his own drawing on METR data.
- Will the trend slow? Becker's forecast (November 2025) makes time-horizon growth depend on compute growth and projects delays under a spending slowdown ([[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]); later sources report a shorter doubling time (TH1.1; Han's 3.5 months). The forecast is conditional, so this is not a direct conflict.
