---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.26.58.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.28.39.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.02.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.36.png]]", "[[raw/software-factories/jev/transcript.txt]]"]
related: ["[[Run Record]]", "[[Agent Evaluation]]", "[[Retrospective Loop]]", "[[Agent Verification]]", "[[Agent Gateway]]", "[[Harness Engineering]]", "[[Skill Evals]]", "[[Software Factory]]", "[[Warp Factories]]", "[[Factory Project]]", "[[LiteLLM]]", "[[TypeSafe AI]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[Factory Engineering]]", "[[Warp]]", "[[2026-11-28 Past Session Evidence]]", "[[ai-code-review]]"]
supersedes: []
superseded_by: ["[[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]"]
tags: [software-factories, benchmarks, evaluation, model-routing]
aliases: [Agent Benchmarks, Private Benchmarks, Benchmark System, Frozen Run Benchmarks, WarpBench]
---
Factory benchmarks are private benchmarks built from your own past agent runs: a frozen past run is replayed with one configuration change, and quality is compared against tokens, time or money. Warp uses them, and the vault owner's factory POC plans to use them (deck, 2026-11-25), to choose models per loop and to prove a factory change before it merges, instead of trusting public benchmarks ([[2026-11-28 Warp Cloud Software Factories Talk#Private Benchmarks and Model Routing]], [[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).

## Explanation

### Why private

- Public benchmarks such as SWE-bench or Terminal-Bench do not show how a model or harness does on your workflows; a factory should be "measurement first on your own data" ([[2026-11-28 Warp Cloud Software Factories Talk#Factory as Infrastructure]]).
- The TypeSafe AI speaker also distrusts benchmarks: the reliability that automation needs does not show up on them ([[2026-11-28 TypeSafe AI Jev Talk#Reliable Intelligence]]).

### How the vault owner's design works

The factory POC uses this design (as of 2026-11-22). It is a POC choice, not a final design.

- A task is a frozen past run: the repo at the commit before the work, the input envelope, the recorded gateway calls and the known result ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- It runs in replay mode in a sandbox that cannot push: the [[Agent Gateway]] returns recorded answers and writes nothing, and model fallback is off ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]], [[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- An experiment is a config overlay that changes exactly one thing: the harness, or one agent's model, instructions, skills or context budget ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- In the Stage 3 design (2026-11-14), one scorer serves both production scoring and benchmark grading; there is no separate grader ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]). See [[Agent Evaluation]].
- Comparison: a difference within the combined spread of the repetition means is called chance ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- Risks and answers: chance (repeat tasks), GPU load (small sets, low priority), leak (the agent cannot see later commits), overfit (a hold-out set the retrospective never sees), privacy, age ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).

### What benchmarks decide

> [!warning] Superseded (2026-11-22): see [[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]. In the factory POC build, each piece names its exact model, with no purposes and no default.
- Which model each loop uses: in the deck (2026-11-25) and the Stage 3 design (2026-11-14), loops name models by purpose (large, fast), and a mapping file decided by benchmarks maps purpose to model ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]], [[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).
- Whether a factory change merges: in the factory POC (as of 2026-11-22), a factory proposal from the [[Retrospective Loop]] needs a finished benchmark before approval ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- In the Stage 3 design, the verifier's own benchmark is a set of past MRs that had a bug ([[2026-11-14 Stage 3 Factory Design#Verification]]).

## Examples

- Warp: add any past run to a suite, replay it across model configurations, get a cost-versus-quality graph, and build a model routing strategy for your code. Suites can be picked by hand (small, medium, hard) or by the factory from past sessions ([[2026-11-28 Warp Cloud Software Factories Talk#Private Benchmarks and Model Routing]]).
- WarpBench 0.1: 29 implementation tasks from real runs (10 easy, 9 medium, 5 hard, 5 extra-hard). Shown result: gpt-5.6-sol (high) 0.95, glm 5.3 flash 0.93 at $1.99 per trial, grok 4.6 0.92, claude opus 5 0.91, gemini 3.7 flash 0.89 ([[2026-11-28 Warp Cloud Software Factories Talk#Private Benchmarks and Model Routing]]).
- Warp has per-agent "Default Model Selection" suites for Foreman, Spec, Triage and Review, and any scorer can be a benchmark criterion ([[2026-11-28 Warp Cloud Software Factories Talk#Private Benchmarks and Model Routing]], [[2026-11-28 Warp Cloud Software Factories Talk#Scores (Online Evals)]]).
- Dashboard prototype (2026-11-28): experiments name a task set and "the one thing changed" (model, harness, prompt or skill version); benchmark runs "have no later outcome"; a project can override its model after a benchmark ([[2026-11-28 Factory Dashboard Design#Benchmarks]]).
- Factory POC models (as of 2026-11-22): each piece that calls a model (loop agent, judge scorer, chat, retro cause judge) names its exact LiteLLM model in `loop.yaml` or `factory.yaml`, with no purpose names and no default; `FACTORY_MODELS` can override single pieces from the environment, and the Factory definition page is read-only ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]). See [[LiteLLM]].
- Factory POC design (as of 2026-11-22): people watch open agent MRs by hand for now; a benchmark run keeps its work on a local sandbox branch that cannot push and is deleted with the sandbox; usage is counted in tokens and model latency, with GPU capacity, not money, as the limit; whether the GitLab edition can start a loop from an MR comment is still to check ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- Stage 3 design (2026-11-14): the work order is the cloud runner with run record and a person's review of each MR, then scorers, benchmarks and the retrospective loop, then sampled review; benchmark tasks come from cloud (prod) runs, and loops run only in the cloud ([[2026-11-14 Stage 3 Factory Design#Goal and stages]]; [[2026-11-14 Stage 3 Factory Design#Compute (layer 02)]]; [[2026-11-14 Stage 3 Factory Design#Architecture and layers]]).
- Stage 3 design (2026-11-14): no factory-wide assumption about small models; each loop decides how its agents work together, and an experiment can change one agent's skills, so a benchmark can answer skill questions ([[2026-11-14 Stage 3 Factory Design#Vocabulary]]; [[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- ai-code-review recall benchmark (2026-11-20 to 2026-11-25): planted-bug MRs with the answer key outside the repo and 3 repeats (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Recall Measured With Planted Bugs]]).

## Related Ideas

- [[Run Record]]: a benchmark task is a frozen record.
- [[Skill Evals]]: the same replay-and-grade idea applied to one skill, not a whole loop.

## Open Questions

- Warp's model names and scores are vendor-reported, from its own staging environment ([[2026-11-28 Warp Cloud Software Factories Talk#Open Questions]]).
