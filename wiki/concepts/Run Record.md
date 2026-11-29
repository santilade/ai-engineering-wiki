---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.17.09.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.27.56.png]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-05-unify-execution-state]]"]
related: ["[[Software Factory]]", "[[Agent Evaluation]]", "[[Factory Benchmarks]]", "[[Retrospective Loop]]", "[[Harness Engineering]]", "[[Agent Gateway]]", "[[Loop Contracts]]", "[[Decision Log]]", "[[Factory Project]]", "[[Warp Factories]]", "[[Honcho]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[Agent Loop]]", "[[LiteLLM]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, observability, data]
aliases: [Run Log, Run Trace]
---
A run record is the full data of one agent run in a software factory: its config, input, trace and later outcome. It is the raw material for scoring, benchmarks and the retrospective; the outcome, which arrives last, is the most important part "because it tells us what good was" ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).

## Explanation

The vault owner's factory POC deck (2026-11-25), Stage 3 design (2026-11-14) and factory docs (2026-11-22) give the same four blocks ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]], [[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]], [[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]):

| Block | Content |
| --- | --- |
| Config | Loop, factory version, agents, model and version, harness, skill versions, environment |
| Input | Team, project, repo commit, work item, input contract |
| Trace | Each message, tool call, token and second; streamed from the sandbox during the run |
| Outcome | Review comments, requested changes, merged or not, reverted or not, CI result; arrives later via webhooks |

- The outcome is "the most important block, because it says what good was" ([[2026-11-22 Factory Project Docs Snapshot#Notable Quotes]]).
- In the factory POC, everything that changes agent behaviour lives in git, so a record names one commit and a benchmark can repeat the run ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]], [[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- In the factory POC, the record keeps the full model name, version, quantization and fallbacks, and the real model name the proxy returned, not only the configured one ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]], [[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- In the Stage 3 design (2026-11-14), it notes whether the run used personal memory ([[Honcho]]); unattended loops never read it ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]).

## Examples

- Dashboard prototype (2026-11-28) run detail tabs: Trace, Configuration and input, Output, Outcome (can show "not arrived"), Scores; work done by hand appears as records without tokens ([[2026-11-28 Factory Dashboard Design#Runs and run detail]]).
- [[Warp Factories]] stores every engineer's and automation's runs, artifacts and full agent conversations; "what your coding agents are doing is the raw material" for improving the factory. A run's menu can score it or add it to a benchmark ([[2026-11-28 Warp Cloud Software Factories Talk#Demo of Wilson, Warp's Internal Factory]]).
- Factory POC (as of 2026-11-22): old contract versions stay registered so stored envelopes still validate, although only the newest version keeps a schema file ([[2026-11-22 Factory Project Docs Snapshot#Contracts and the envelope]]). POC lesson (2026-11-21, session only): a removed field in a stored result contract broke the run list on old rows. See [[Loop Contracts]].

## Uses

- [[Agent Evaluation]]: scorers grade each record.
- [[Factory Benchmarks]]: a frozen past record is a benchmark task.
- [[Retrospective Loop]]: failed, low-scored and corrected records become findings.

## Related Ideas

- [[Decision Log]]: pstack's agent-written trail of decisions, a lighter, per-session record of why an agent acted.
- Pocock's factory skill also keeps state out of the runner: runners are disposable and memory lives only in the ticket tracker, git host and orchestrator ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]). Inference: in that model the orchestrator holds what the vault owner's factory POC calls the run record.
- [[12-Factor Agents]]: unify execution state and business state in one event thread; it is then trivial to serialize, debug, resume, fork and render for people ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).
