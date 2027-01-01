---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-02-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-05-16.jpg]]", "[[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-05-58.jpg]]", "[[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-06-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-12-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-13-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-14-38.jpg]]"]
related: ["[[Weights & Biases]]", "[[Zubin Aysola]]", "[[Self-Improvement Loop]]", "[[Automatic Prompt Optimization]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[Harness Engineering]]", "[[Agent Sandboxing]]", "[[Agent Benchmarks]]", "[[Data Flywheel]]", "[[Andrej Karpathy]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-09-18 AI Evals FAQ]]", "[[Claude Code]]", "[[Arize AI]]", "[[Uber]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[User Simulation]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[CoreWeave]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, observability, llm-agents, self-improvement, agent-harness]
aliases: [How We Built an Agent That Improves Itself, ARIA Researches ARIA, WBAF and the Flywheel]
---

A 17-minute talk by [[Zubin Aysola]] (senior software engineer on Weave, [[Weights & Biases]]) at AI Engineer World's Fair (Expo Stage, 2 July 2026; posted 26 September 2026), [video](https://www.youtube.com/watch?v=XyV6bSMyq-I). It shows how W&B evaluates ARIA, its in-product research agent: the production agent and the offline research harness (WBAF, the W&B Agent Factory) run byte-identical code, variants are defined in YAML, 886 YAML tasks (some with simulated multi-turn users) are scored pass/fail and relative to another variant, and every production miss or win becomes a new task. A live demo has ARIA turn one of its own production traces into a regression task, run the production and a candidate variant on it, and propose a fix.

It is a vendor talk demoing W&B Weave; the one demo result is a single-task score delta (+0.0027), and the slide says only steps 1–2 of the loop are automated today.

## Key Points

### Why build your own harness, and why measurement is hard

- Slide "What is a Software Harness, Agent, and More?" (01:30): a workspace holding an agent (system prompt, memory system, tools and tool definitions, execution loop, error handling, context management around the LLM) and a separate environment ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-01-30.jpg]]

- Slide "TerminalBench 2.0 Scores by Agent Harness" (01:18): the same base models score differently across Codex CLI, Terminus 2, OpenHands and Mini-SWE-Agent; Aysola says packaging and tool calls make "pretty strong differences" across benchmarks, which inspired W&B to build its own harness ([01:06](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=66s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]). The chart's source is not named on the slide.

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-01-18.jpg]]

- "Benchmarks, Evaluations, and Agents are Covariant" ([01:31](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=91s)): the slide's ring links software harness, dataset, reward and "???" around "A change to one affects all others". So you need measurement in both production and the offline environment; he compares it to the sim-to-real gap in RL ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-02-04.jpg]]

### Weave for production and offline traces

- W&B Weave for Agents (slide "Generally available", 02:42): "Observability and continuous improvement for production agents"; coding agents such as Claude Code "can connect to Weave at runtime and run autonomous iteration cycles" (vendor description) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- Half his team runs simulation environments offline and tracks the runs in Weave; the other half deploys the agent and logs "the same things in the exact same format", so production traces can be ripped into the offline environments to hill-climb on them or fix errors ([02:06](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=126s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- The production conversation view (03:56) shows per-conversation metadata: one ARIA conversation on gpt-5.5 took 9 turns, 99 tool calls, 6.4M input and 44.4K output tokens, $5.94 and 22.5 minutes, with an "Add to dataset" action next to the trace ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-03-56.jpg]]

- Nightly CI (04:50): the "Nightly CI" Weave view lists seven weeks of `Evaluation.evaluate` runs of the production agent (`wba-all__core_wb_agent.production`, branch `main`) and candidate variants; "for a while the CI broke, we had [ARIA] fix itself last night" ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]). He says "we're getting about like 66% performance on some of the tasks"; the visible `true_fraction` column reads 0.0661 for the latest run, with 17 of 25 counted true (see Open Questions).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-04-50.jpg]]

### Benchmark the real agent, byte for byte

- Slide (05:16): "We benchmark the real agent — byte-for-byte — not a proxy. WBAF runs the literal production WBAgent against live W&B & Weave, inside throwaway sandboxes, and scores every turn against ground truth. Then it closes the loop: every production miss becomes a test, then a fix." Counters: 886 benchmark tasks, 29 eval suites, 10 scorer types, 1:1 prod-identical code ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-05-16.jpg]]

- Prompting, not RL: "I mostly prompt engineer these days because the sophisticated models are relatively good at performing tasks at Weights & Biases", so the team builds skills for the agent rather than doing reinforcement learning, but keeps RL's discipline of robust simulated environments ([05:16](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=316s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- Slide "The core trick: Research and production are the same code" (05:58): `wandb/core` (`src/agent_repository/`) and `WandBAgentFactory` (`wb-agents/src/`) hold the same files (`agent_driver.py`, `agents/bases/looping_agent.py`, `agents/wba_responses · wba_claude · wba_wbi`, `agent_interface_contract/protocols.py`). "Never drifts": a cron re-clones `wb-agents/src/` from core every 4 hours and clobbers it. "Shipping = a copy": `cp -r wb-agents/src/agent_repository → core`, "Zero import changes. The thing in the harness is the thing in prod." ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-05-58.jpg]]

- Slide "One task, end to end: From run_eval to a scored trajectory" (06:24) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]):

| Step | Call | What it does (slide) |
|---|---|---|
| 1 | `factory.run_eval` | eval spec + `--agent`, `weave.init()` once |
| 2 | `MultiTurnAgentRunner.predict()` | `@weave.op`, a Weave Model; loads Task, builds TaskEnvSpec (image, env, bootstrap), assembles system prompt + file bundle, configures agent class |
| 3 | `AgentEnvTurnDriver` | setup → load(creds) → run → close |
| 4 | `LoopingAgent.do_turn_stream()` | PREPARE → INVOKE → PARSE → EXECUTE → BUILD |
| 5 | `ModalEnvironment.step()` | shell, apply_patch → live prod W&B |
| 6 | `TurnResult` | messages, tool_calls, final_output, fs snapshot, succeeded |
| 7 | `ScorerRunner.score()` | rubric, reference … → pass → logged to Weave |

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-06-24.jpg]]

### Generate many traces and many variants

- "Generate a ton of traces and then decide what you're going to do with said ton of traces": you are "measuring emergent properties and then trying to align the agent in particular directions". Two ways in: he reads tasks by hand, or asks ARIA to review a rollout it generated and decide what went wrong or well, then reinforces that behaviour "through prompting or anything else" ([06:40](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=400s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- Model-agnostic harness: the team tests models served on CoreWeave inference and from the frontier labs, so compaction, context preparation and UI payload assembly are model-agnostic; variants of the agent are defined in YAML to run many in parallel, because "it's just better to run more experiments than fewer" ([07:15](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=435s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- Unconstrained sandbox: to build the best product, the sandbox should let the agent "do anything [it] wanted"; while preparing the talk he asked ARIA to create a sandbox for running many parallel executions of its own research loop, and "having that unconstrained environment is really useful for getting the agent to do emergent things" ([08:04](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=484s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

### The eval pipeline and scoring

- A DAG "you might think about in a traditional machine learning context" ([08:54](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=534s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]):
  - configuration (the YAML files);
  - hydrate (load live data);
  - set up the environment: expensive at W&B because environments hold production data, full ML training logs, and may simulate GPU executions for autoresearch, so it is parallelized;
  - rehydrate: hot-patch runtime configuration that cannot be encoded in the YAML back into the config;
  - run the agent ("trivial"), in the byte-identical production version;
  - score;
  - tear down, so parallel runs do not "clobber your teammates' work".
- Scoring is where he spends most of his time. A teammate spent a day on "the health of our evaluations and the drift between our evaluations and production", which Aysola calls the useful mental model: why things work, why not, and what gaps lie between the two ([09:19](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=559s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- Two scoring patterns ([10:14](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=614s)): normative (did the task pass) and relativistic (compare variants, for example one that asks the user questions and one that does not, to see which behaves better), "a pretty traditional formulation from a reinforcement learning standpoint" ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

### Tasks as YAML, with simulated users

- A task is a YAML specification of a starting condition (environment plus user configuration) and the ending condition to reach. Tasks are user flows, simulated "in three ways"; he names two: simple text (one instruction to ARIA, which is what a trace logged from production becomes) and a language model given a user persona that asks questions in a set order, to simulate multi-turn interactions ([10:54](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=654s), [11:32](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=692s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- 886 tasks, categorized by levels, exposed to the product team "so that they can decide whether or not the tasks are good enough or they reflect things that we care about"; then run many times ([11:32](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=692s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- "The trajectory is like the meat and the data that I live behind": the team built its own trace tooling (a "behavior trace" project, BehaviorTrace on the slide) run on both production and offline traces ([12:03](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=723s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- Categories on the live Weave scores: the agent is "really good at conceptually guiding you"; the team wants it better at error analysis of projects; tasks are made "as difficult as possible" (12:33) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

### The flywheel

- Slide "The flywheel: Every production miss becomes a test — then a fix." (12:18): 01 Production miss (a real failure, seen in Weave) → 02 Diagnose & propose (BehaviorTrace clusters + drafts a task) → 03 Iterate the candidate (skill · prompt · config) → 04 Benchmark vs baseline (regression gate, in the sandboxes) → 05 PR into `wandb/core` (ships to production), around "WBAgent closes its own loop". Footer: "steps 1–2 automated (BehaviorTrace + LLM) · steps 3–5 human-in-the-loop today · fully autonomous = RAVO (research north star)" ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-12-18.jpg]]

- Wins count too: "every production miss or every production goodness as well, because I think it's useful to hill climb in a positive direction, becomes a task for our agent framework" ([12:19](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=739s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

### Demo: ARIA researches ARIA

- Setup ([03:00](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=180s)): in a demo project "aria-researches-aria", ARIA is asked to do autoresearch on itself: take the offline eval codebase logged as a W&B artifact, launch jobs against it, review production traces, add tasks to hill-climb on and write a new variant of itself. A second chat asks: "take this trace, log it into our offline evals and then run the candidate and production agent on it" ([04:10](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=250s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-11-10.jpg]]

- Result, in a W&B report ARIA wrote, "ARIA researches ARIA: trace → eval → hillclimb" (13:26): "We mine a real production WB Agent trace, turn it into a WBAF regression task, run production vs candidate, and use the resulting Weave Evaluation to choose the next agent hillclimb." The source trace: a user asked to diagnose a failed `wandb/nanochat` run from Logs-tab data; root cause `AttributeError: module 'weave' has no attribute 'log'` at `core_eval.py:200` in `evaluate_example`, after training reached about step 2000 and crashed in the `hellaswag_zeroshot` eval. Task and rubric are persisted in a `wbaf-rapid-refresher` artifact ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-13-26.jpg]]

| Verdict | Production | Candidate | Delta |
|---|---|---|---|
| Score | 0.9933 | 0.9960 | +0.0027 |
| Passed | True | True | — |
| Must-pass OK | True | True | — |
| Latency (ARIA's chat, 14:38) | ~117 s | ~112 s | — |

- ARIA's reading (14:38): "a narrow but clean candidate win"; both variants found the error and explained that the run crashed during eval rather than from training divergence; "the remaining hillclimb is small and specific": recommend supported Weave replacements for invalid `weave.log(...)` (`weave.attributes(...)`, `weave.get_current_call()`, `weave.log_call(...)`). The candidate variant was "a tight little prompt that we injected into the system prompt or in one of the skills" for that SDK error ([16:06](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=966s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-14-38.jpg]]

- The report also lists a three-lane plan for the live demo (rip a production trace into a WBAF task; research the project and show the loop; do bounded autoresearch on ARIA itself) and helper docs (`three_parallel_demo_plan.md`, `stage_prompt*.md`) (14:00) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]). Inference: the demo, its prompts and the report were largely prepared by ARIA before the talk.

### Staying in the loop

- "It's really easy to go like auto mode ... I haven't written a line of code in maybe eight months because I just tell Claude to write all my code for me ... but it doesn't absolve yourself of the thought behind how we want to make improvements"; self-improving tools let you "spend more of your time in the gray of actually trying to think how we make this system better" ([14:43](https://www.youtube.com/watch?v=XyV6bSMyq-I&t=883s)) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- He now lives in one platform, hopping between the production tracing project and the offline evaluation project, instead of writing offline benchmarks by hand in Claude Code (14:00); his job becomes "the tight little guard rails that I can put around it" (15:48) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- Slide "Built with W&B Weave: Introducing CoreWeave ARIA, AI Research & Iteration Agent" (public preview, 16:44, vendor description): "Turn on self-improvement loops" (an always-on research partner running experiments and improving models and agents), automate workspace actions (custom visualizations), and experiment insights. Other demos had ARIA train models on H200s on CoreWeave infrastructure and run autoresearch for Karpathy's nanochat (15:12) ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-16-44.jpg]]

## Entities

- [[Zubin Aysola]] (speaker), [[Weights & Biases]] (Weave, ARIA, WBAF; CoreWeave branding), [[Andrej Karpathy]] (nanochat, autoresearch), [[Claude Code]] (the speaker's coding agent; can connect to Weave).
- Mentioned without pages: CoreWeave (inference and H200 infrastructure; the slides carry its logo), Modal (`ModalEnvironment` in the run path), Codex CLI, Terminus 2, OpenHands, Mini-SWE-Agent (harnesses on the TerminalBench chart).

## Concepts

- [[Self-Improvement Loop]]: the five-step flywheel; steps 1–2 automated, 3–5 human-in-the-loop today, full autonomy a "research north star".
- [[Automatic Prompt Optimization]]: candidate variants are prompt and skill edits hill-climbed against a regression task.
- [[Agent Observability]]: production and offline traces in the same format in Weave.
- [[Eval Datasets]]: 886 YAML tasks, misses and wins both added, product team review, simulated users.
- [[Evaluation Engineering]]: covariance of benchmark, eval and agent; eval DAG; normative and relative scoring; nightly CI; eval-production drift.
- [[Harness Engineering]]: byte-identical research and production harness; YAML-defined variants; harness choice moves benchmark scores.
- [[Agent Sandboxing]]: throwaway, unconstrained sandboxes for parallel runs, torn down after scoring.
- [[Agent Benchmarks]]: TerminalBench 2.0 scores by harness.
- [[Data Flywheel]]: W&B's "eval flywheel" is the evaluation sense, not the harness-to-model sense.

## Notable Quotes

- "Benchmarks, evaluations, the agents, and how you configure them are all covariant." (01:31)
- "Generate a ton of traces and then decide what you're going to do with said ton of traces." (06:40)
- "It's just better to run more experiments than fewer." (07:41)
- "The thing in the harness is the thing in prod." (slide, 05:58)
- "Every production miss becomes a test — then a fix." (slide, 12:18)
- "It doesn't absolve yourself of the thought behind how we want to make improvements." (14:43)

## Transcript Corrections

- 00:30 and throughout "Arya", 14:22 "AR is", 15:48 "AR did" → "ARIA" (slides "CoreWeave ARIA", ARIA chat panel)
- 02:42 "weights and devices" → "Weights & Biases" (title, description)
- 00:51 "Nurups" → "NeurIPS" (VOCABULARY.md)
- 00:51, 14:00 "cloud code" → "Claude Code" (VOCABULARY.md; slide 02:42)
- 01:31 "sim tore gap" → "sim-to-real gap" (context)
- 01:31 "if you're RLP build from a long time ago" → "if you're RL-pilled from a long time ago" (context). Inference.
- 03:00 "auto research" → "autoresearch" (wiki usage)
- 07:15 "corewave inference" → "CoreWeave inference" (slide "CoreWeave ARIA")
- 13:26 "a real womb agent trace" → "a real WB Agent trace" (report slide)
- 13:26 "WBF regression task" → "WBAF regression task" (report slide)
- 09:44 "the robustness of our emails" → "the robustness of our evals" (context). Inference.
- 12:03 "behavior trace project" → "BehaviorTrace" (flywheel slide)
- 13:40 "weave.log" kept as `weave.log(...)` (report slide)
- 15:12 "running on core infrastructure" → "CoreWeave infrastructure" (context, slide 16:44). Inference.
- 15:22 "Karpathy's nano chat" → "nanochat" (report slide `wandb/nanochat`)

## Open Questions

- "About 66% performance": the Nightly CI table visible at 04:50 shows `true_fraction` 0.0661 and a true count of 17 out of a max of 25 for the latest run ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]). Whether the spoken 66% is a misreading of 0.0661, or 17/25 (68%), is unclear.
- Self-improving or human-gated? The title and ARIA's slide say the agent improves itself, but the flywheel slide says steps 3–5 (iterate, benchmark, PR) are human-in-the-loop today ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]). This places W&B between [[Uber]]'s tuner that ships without a human ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]) and Warp's human approval of every proposal ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Self-Improvement Loop#Open Questions]].
- One task, no error bars: the demo's +0.0027 delta is on a single trace-derived task where both variants pass ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]); whether the change helps across the 886 tasks is not shown. See [[Evaluation Engineering#Open Questions]].
- Wins as tasks: W&B adds production successes as well as misses to its task set ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]); other sources grow sets from failures ("each addition was bought with a real failure") ([[2026-06-18 The Production AI Playbook]]) ([[2026-09-18 AI Evals FAQ]]). See [[Eval Datasets#Open Questions]].
- The third way of simulating a task is announced ("we simulate them in three ways") but only two are described ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
- "I'm not really sure what the six phrases per record means" (08:36) [?]: a phrase on a slide not captured in the frames; unidentified.
- RAVO, the "research north star" for full autonomy on the flywheel slide, is not explained in the talk.
- The TerminalBench 2.0 chart's source and date are not given on the slide ([[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]).
