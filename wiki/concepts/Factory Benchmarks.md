---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-03-52.jpg]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]"]
related: ["[[Warp]]", "[[Factory Metrics]]", "[[Agent Benchmarks]]", "[[Diogo Almeida]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Skill Evals]]", "[[Self-Improvement Loop]]", "[[Factory as Code]]", "[[Software Factory]]", "[[Warp Factories]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-11-15 Where Is All the Automation]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Zach Lloyd]]", "[[Helios vs Warp Factories]]", "[[Model Routing]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[Open-Weight Models]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Snorkel AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evals, benchmarks]
aliases: [Private Benchmarks, Custom Benchmarks]
---

Benchmarks built from a team's own past agent runs or tasks, replayed while one thing changes (model, harness, prompt or skill), to compare cost and quality on the team's own code. They stand against trust in public benchmarks.

## Explanation

- [[Warp]]: public benchmarks (SWE-bench, Terminal-Bench) cannot tell how a model or harness does on your workflows; be "measurement first on your own data" ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Any past run can be added to a benchmark suite ("Add to benchmark" in the run menu), for example to build a suite of front-end tasks ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Curation: start by hand with a representative set of small, medium and hard tasks, or ask the factory to pick interesting past sessions, since it knows all of them ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- A benchmark replays real past tasks against model configurations and plots cost against quality ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Correctness is graded by LLM-as-judge; any scorer can serve as a benchmark criterion; human grading is a sensible addition Warp has not built ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Results feed a model routing strategy per task type and stack ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- [[Diogo Almeida]] of TypeSafe AI also distrusts benchmarks, because reliability does not show up on them ([[2026-11-15 Where Is All the Automation]]).

- Outside coding factories ([[Snorkel AI]], July 2026): "every company needs a benchmark", built from its own production traces. "Public benchmark is useful to orient and build your prior, but your private benchmark is useful to ship." Public benchmarks report pass rate; a private one also compares cost per solved task, latency, retries and policy compliance, with the full stack (model, thinking level, prompt, harness, skills, tools) as the variable and environment and evaluators held fixed ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- Tasks are packaged simulations in a [[Harbor]]-style layout: `instruction.md`, `environment/` (Dockerfile, services, fixtures), `oracle/solve.sh`, `verifiers/` (output and trace checks), `metadata.toml`, `baselines/` ([[2026-07-25 From Agent Traces to Agent Simulations]]). Each task passes CI gates before it joins the benchmark (oracle passes, no-op fails); see [[Eval Datasets]].

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-03-52.jpg]]

## Examples

- Warp's factory "wilson" has per-agent "Default Model Selection" suites (review, spec, triage, foreman) and warp-bench suites ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- WarpBench 0.1: 29 synthesized, self-contained implementation tasks distilled from real wilson runs (10 easy, 9 medium, 5 hard, 5 extra-hard) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- One run (dated 2 Sep 2026; 286 of 290 completed, $2,136.39, 3h 46m) scored correctness: gpt-5.6-sol (high) 0.95; glm 5.3 flash 0.93 at $1.99 per trial (cheapest, most efficient); grok 4.6 (high, the default) 0.92 (0.93 in another view of the same run, with 28 of 29 tasks scored); claude opus 5 (high) 0.91; gemini 3.7 flash 0.89. In the talk: the cheap model was 93% correct at about $2, the top model 95% at about three times the cost ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- `benchmarkRepoSubstitutions` in `factory.yaml` maps a source repo to a benchmark copy, so replays do not touch the real repo ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

- Eval sidecar ([[Warp]], [[Suraj Gupta]], July 2026): Warp samples requests, runs them best-of-k across models in Oz and scores outcomes to update its routing policy; next it plans customer-facing evals that compare, say, Haiku, GLM and Opus on "a specific class of issues" in your own workflows rather than "some ... generic benchmark that someone posted online" ([[2026-09-27 Building Self-Improving Agent Software Factories]]). See [[Model Routing]].

- Warp's recipe ([[Zach Lloyd]], Code Summit, Nov 2026, slide "How we improved our own factory"): (1) performance baseline, (2) focused scorers for areas suspected to be suboptimal, (3) benchmark orchestration patterns (subagents vs worker/foreman vs solo agent), (4) benchmark models, (5) custom model routers from the findings, (6) feed results into the factory code, (7) "Profited" ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).
- Benchmarks test more than models: "if I got rid of these skills, does my factory perform better or worse?". A/B testing the factory is part of the "factory engineer toolbelt" ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Skill Evals]].

- Snorkel's two loops: failures found in observability become benchmark cases (benchmark expansion loop); agent config variants run on the benchmark, are recorded as experiments and compared for a ship, hold or iterate decision (agent config loop) ([[2026-07-25 From Agent Traces to Agent Simulations]]). See [[Self-Improvement Loop]].

## Related Ideas

- [[Agent Benchmarks]] are public benchmarks such as SWE-bench; factory benchmarks replace them with the team's own tasks.
- [[Factory Metrics]] are the live production numbers (throughput, cost per PR, review policy); factory benchmarks are controlled replays that hold the task fixed and change one variable.
- [[Skill Evals]] apply the same idea to one skill; [[Evaluation Engineering]] is the general discipline.
- [[Self-Improvement Loop]] proposes changes; a benchmark checks them before they ship.

## Open Questions

- Grading relies on LLM-as-judge without human calibration in Warp's setup ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- wilson's foreman runs "gpt-6.1-sol (high)" while the benchmark default is grok 4.6; the talk does not explain how benchmark results map to the configured models ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
