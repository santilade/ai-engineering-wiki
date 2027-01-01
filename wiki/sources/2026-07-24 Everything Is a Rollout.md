---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]"]
related: ["[[Harbor]]", "[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Post-Training]]", "[[Automatic Prompt Optimization]]", "[[Reward Hacking]]", "[[Agent Sandboxing]]", "[[Snorkel AI]]", "[[Cognition]]", "[[Modal]]", "[[Cursor]]", "[[Fable]]", "[[User Simulation]]", "[[LangChain]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, rollouts, rl-environments, self-hosting]
aliases: [Everything Is a Rollout, Harbor Everything Is a Rollout]
---

A 21-minute talk at AI Engineer World's Fair (Evals track, 1 July 2026; posted 24 July 2026) by Alex Shaw, member of technical staff at the Laude Institute and creator of [[Harbor]]; the title also names Ryan Marten (Laude Institute, Harbor, Terminal-Bench, OpenThoughts-Agent), who does not speak in the recording. The argument: agent development is machine learning, so its tools are environments, evals, rewards and text-based optimizers, and the unit of all of them is the rollout (task → sandbox → agent → verifier → reward). Harbor is a format for agentic environments, a framework for running rollouts in parallel, and a registry of about 300–400 eval sets; Shaw shows eval runs, Harbor Exec ("agentic map-reduce") and the benchmarks built on it. Video: https://www.youtube.com/watch?v=jRCpXUjz4CI

## Key Points

### Agents are machine learning

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-03-56.jpg]]

- Software engineering "was when you knew what the code would do before you ran it." A 2018 phone-number extractor with a regex is certain but brittle; the 2026 version calls GPT-5.5 and catches oddly formatted numbers, but run a million times it will not print the same thing every time, and uncertainty grows with task complexity (02:44–04:48) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-07-36.jpg]]

- François Chollet: "Agentic coding is a form of machine learning. Generated code is best treated as a blackbox artifact whose behavior and generalization should be managed via empirical evaluation". Shaw generalizes it: agents are a form of machine learning and agent performance is the black-box artifact (02:54–05:22) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-06-24.jpg]]

- The mapping: training data → environments; test/validation set → evals (also environments); weights → skills, prompts, tools, model; loss function → environment rewards and feedback; backprop/optimizer → GEPA or text-based optimization, or a coding agent in a loop; a gradient step → a pull request; overfitting → reward hacking (or plain overfitting). ML has mature products for the left column; for agents "we're just getting started", though far more people build agents than ever did ML (05:22–07:36) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]). See [[Automatic Prompt Optimization]], [[Reward Hacking]].

### Environments and the rollout

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-14-16.jpg]]

- An environment is an instruction, a sandbox (a virtual computer) and a verifier (programmatic tests, rubrics or an agent) that decides within a time or other stopping condition whether the agent did the task. Harbor specifies it as a directory, a layout that "has become relatively standard" across the environment space, so environments pass between hands (07:51–09:00) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).
- A Harbor rollout: start the sandbox from the task; hand it to the agent (running outside and executing commands in, or inside); the agent runs to a stopping condition and leaves a trajectory; hand the sandbox to the verifier; stop the sandbox; the verifier's reward or rewards, aggregated across rollouts in a dataset, are the eval result. Variants: multi-step, verification in a separate sandbox, artifact collection, a simulated user (09:00–10:36) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]). See [[Agent Sandboxing]], [[User Simulation]].

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-10-36.jpg]]

- Harbor is "a common language for environments": a format for specifying agentic environments; an open-source framework for rollouts in parallel "using any agent with any model in any sandbox on any task"; a registry of popular training and eval environment sets ("three or 400" eval sets; two or three benchmarks launched on it that day) (10:36–11:03) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]). See [[Harbor]].

### Who needs evals, and which

- Every company that uses computers, to automate what it does on them. He quotes Satya Nadella: "start with the eval that matters and your ability to grade the outcome and then say I welcome all models"; with your own eval you need not trust brands or public evals and can pick your point on the cost–performance curve (11:03–12:36) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-13-26.jpg]]

- Four kinds of eval people build on Harbor: (1) how well agents build your product (Ramp's internal-codebase benchmark, used to pick coding agents and models rather than maximize token spend); (2) how well agents use your product (headless modes, as developer-first companies like HubSpot and Stripe have); (3) how well agents power product features; (4) how well agents automate internal processes (12:36–14:17) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]). See [[Evaluation Engineering]].

### Uses of the rollout

- Evals: `harbor run` on Terminal-Bench 2.1 with Codex and GPT-5.5, 64 in parallel, plus an upcoming launch command that runs rollouts on Harbor's servers, "fire and forget" until 10,000 rollouts finish (14:17–15:02) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-18-50.jpg]]

- Selling tasks as data: experts specify tasks and sell them to labs, "a multibillion dollar market" around Harbor-format and other data (15:02–15:33) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]). See [[Post-Training#The RL data market]].
- Prod rollouts, or "agentic map-reduce": run many agents on distributed sandboxes and aggregate the results (scan trajectories for reward hacking, process receipts, search notes, question a batch of PRs), an emergent use that led to Harbor Exec (described as going away soon). Demo: map over his June Codex sessions with [[Cursor]] CLI (cheap and fast) on [[Modal]], writing `analysis.json` wherever he corrected the agent; reduce with [[Fable]] 5 into a feedback file of recurring mistakes, which could seed the next batch of Harbor tasks or a skill (15:33–18:24) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).
- Training: SFT on trajectories, RL on rewards and token trajectories (Tinker has a Harbor integration), and evolutionary text optimizers such as GEPA that hill-climb a harness or skill from trajectories and eval feedback (18:24–19:11) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]). See [[Post-Training]].

### Built on Harbor

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-19-24.jpg]]

- Named projects: Frontier Suite (ultra-long-horizon software engineering); BankerToolBench by Handshake (slide: 100 end-to-end investment-banking tasks built with 502 bankers, about 5 hours of human work per task, up to 21, rubrics averaging 150 criteria); [[Cognition]] migrating its evals to Harbor (per swyx) and releasing FrontierCode; RuneBench (RuneScape gameplay); Scale's SWE-Atlas; Poolside's model-training evals; Kevin Gu's AutoAgent (a self-optimizing agent given a Harbor eval); [[LangChain]] Deep Agents and sandboxes; [[Snorkel AI]]'s Senior SWE-Bench (agents under ambiguity with behavioural feedback) (19:11–20:22) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]). See [[Agent Benchmarks]].

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-20-00.jpg]]

- AfterQuery post-trained a model with Harbor ("How We Improved Terminal-Bench 2.0 Scores by Over 5x Using Tinker and Harbor", slide; vendor claim) (19:50–20:00) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-20-10.jpg]]

- Senior SWE-Bench launch slide: Claude Opus 4.8 24.0%, Claude Sonnet 5 19.4%, GPT-5.5 16.0% (Snorkel-reported) (20:10) ([[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]).

## Entities

- [[Harbor]], [[Snorkel AI]], [[Cognition]], [[LangChain]], [[Modal]], [[Cursor]], [[Fable]]. Laude Institute, Alex Shaw, Ryan Marten, François Chollet, Satya Nadella, Ramp, Handshake, Scale, Poolside, AfterQuery, Tinker and Kevin Gu are plain mentions.

## Concepts

- [[Evaluation Engineering]], [[Agent Benchmarks]], [[Post-Training]], [[Automatic Prompt Optimization]], [[Reward Hacking]], [[Agent Sandboxing]], [[User Simulation]].

## Notable Quotes

- "Software engineering was when you knew what the code would do before you ran it." (02:44)
- Harbor is "a common language for environments". (slide 10:36)

## Transcript Corrections

- 00:16 "Lot Institute" → Laude Institute (description)
- 01:30 "Stay Sassy" → staysaasy (slide tweet handle)
- 02:54 "France Chalet" → François Chollet (slide)
- 03:41 "rejax", 03:56 "reax" → regex (slide code)
- 05:22 "a val", "aval", 10:38 "Aval", 13:14 "AVL", 19:50 "Harboral", 19:28 "valves" → eval, Harbor eval, evals (context)
- 06:24 "Jeepa", 18:50 "JEA" → GEPA (slide, VOCABULARY.md)
- 11:51 "Satcha Nadella" → Satya Nadella (context)
- 12:18 "skate the paro" → pick your point on the Pareto curve (context; Inference)
- 12:36 "rampbench ... aubench" → a Ramp internal-codebase benchmark (context; exact name unclear, "rampbench" [?])
- 14:26, 16:56 "codeex", "codec sessions" → Codex, Codex sessions (VOCABULARY.md)
- 17:26 "feedback.mmd" → feedback.md (context)
- 18:24 "train up a scale", 19:00 "a scale" → a skill (context)
- 19:24 "Banker toolbench" → BankerToolBench (slide)
- 19:28 "Swix" → swyx (context)
- 19:34 "Rune bench" → RuneBench (slide)
- 19:40 "Sweet Atlas" → SWE-Atlas (slide)
- 19:44 "pool side" → Poolside (context)
- 19:50 "Kevin Goo" → Kevin Gu (slide); "auto agent" → AutoAgent (slide)
- 19:50 "after query" → AfterQuery (slide)
- 20:10 "Senior Sweet Bench" → Senior SWE-Bench (slide)

## Open Questions

- Ryan Marten is a listed speaker but does not appear in the recording; Terminal-Bench itself gets only a demo mention.
- "Rampbench" [?]: the name of Ramp's internal benchmark is not on a slide.
- This answers [[Harbor#Open Questions]] on maintainers: Shaw, of the Laude Institute, created Harbor, and the Terminal-Bench team (Marten) builds it.
