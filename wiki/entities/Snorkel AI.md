---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]", "[[raw/software-factories/web/orlanski-slopcodebench-paper]]", "[[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]"]
related: ["[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Factory Benchmarks]]", "[[Agent Benchmarks]]", "[[Harbor]]", "[[Evaluation Engineering]]", "[[Arize AI]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Harness Engineering]]", "[[Human Evaluation]]", "[[LLM-as-Judge]]", "[[Long-Running Agents]]", "[[Reward Hacking]]", "[[Self-Improvement Loop]]", "[[User Simulation]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, companies]
aliases: [Snorkel, Snorkel AI Open Benchmarks Grants]
---

Snorkel AI is a data company ("The Frontier AI Data Lab" on its slides) that sells expert-authored datasets, benchmarks and simulation environments to frontier labs and to companies shipping agents, and funds outside benchmark research through its Open Benchmarks Grants ([[2026-07-25 From Agent Traces to Agent Simulations]]) ([[2026-03-25 SlopCodeBench Paper]]).

## Details

- Business (vendor-reported, July 2026): a "data as a service company" that builds benchmarks at scale, treating benchmark construction as an engineering discipline; it builds expert-authored datasets, simulation environments, evaluation and multi-layer quality pipelines and secure sandbox execution, works with frontier labs, and runs "millions of agent simulations per month", using both agents and subject-matter experts ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- Method it teaches: rebuild production traces as offline simulation tasks (instruction, environment, oracle, hidden verifiers, metadata in a [[Harbor]]-style package), gate each task in CI (oracle must pass, no-op must fail) and connect observability to experiments so every agent-stack change passes a private benchmark before it ships ([[2026-07-25 From Agent Traces to Agent Simulations]]). See [[Factory Benchmarks]].
- Rustem Feyzkhanov leads its AI platform team and gave the World's Fair 2026 Evals-track talk ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- Research: Frederic Sala and Vincent Sunn Chen are listed with Snorkel AI on the LibraryDesignBench paper ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).
- Open Benchmarks Grants: funded [[SlopCodeBench]] ([[2026-03-25 SlopCodeBench Paper]]) and LibraryDesignBench ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).

## Relationships

- Partner tools on its slides: Arize AX as observability and experiment store ([[2026-07-25 From Agent Traces to Agent Simulations]]). See [[Arize AI]].
- [[Agent Benchmarks]]: it argues public benchmarks orient, private ones ship, while funding public benchmarks through its grants ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- See also: [[Agent Observability]], [[Eval Datasets]], [[Harness Engineering]], [[Human Evaluation]], [[LLM-as-Judge]], [[Long-Running Agents]], [[Reward Hacking]], [[Self-Improvement Loop]], [[User Simulation]].

## Open Questions

- Sean Cai warns against buying evals and tasks from the same vendors that sell training data ([[2026-07-26 State of Data]]); Snorkel sells both benchmarks and training environments (its "trifecta": evaluation, release test and training set) ([[2026-07-25 From Agent Traces to Agent Simulations]]). Inference: Cai's warning applies to this business model; no source discusses Snorkel specifically.
