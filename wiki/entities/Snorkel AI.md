---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]", "[[raw/software-factories/web/orlanski-slopcodebench-paper]]", "[[raw/software-factories/web/orlanski-can-agents-design-libraries-for-agents]]", "[[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]", "[[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]", "[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]", "[[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]"]
related: ["[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Factory Benchmarks]]", "[[Agent Benchmarks]]", "[[Harbor]]", "[[Evaluation Engineering]]", "[[Arize AI]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Harness Engineering]]", "[[Human Evaluation]]", "[[LLM-as-Judge]]", "[[Long-Running Agents]]", "[[Reward Hacking]]", "[[Self-Improvement Loop]]", "[[User Simulation]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-06-02 Task Fidelity Scaling Laws]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[2026-07-24 Everything Is a Rollout]]", "[[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]", "[[Continual Learning Bench]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, companies, self-hosting]
aliases: [Snorkel, Snorkel AI Open Benchmarks Grants]
---

Snorkel AI is a data company ("The Frontier AI Data Lab" on its slides) that sells expert-authored datasets, benchmarks and simulation environments to frontier labs and to companies shipping agents, and funds outside benchmark research through its Open Benchmarks Grants ([[2026-07-25 From Agent Traces to Agent Simulations]]) ([[2026-03-25 SlopCodeBench Paper]]).

## Details

- Business (vendor-reported, July 2026): a "data as a service company" that builds benchmarks at scale, treating benchmark construction as an engineering discipline; it builds expert-authored datasets, simulation environments, evaluation and multi-layer quality pipelines and secure sandbox execution, works with frontier labs, and runs "millions of agent simulations per month", using both agents and subject-matter experts ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- Method it teaches: rebuild production traces as offline simulation tasks (instruction, environment, oracle, hidden verifiers, metadata in a [[Harbor]]-style package), gate each task in CI (oracle must pass, no-op must fail) and connect observability to experiments so every agent-stack change passes a private benchmark before it ships ([[2026-07-25 From Agent Traces to Agent Simulations]]). See [[Factory Benchmarks]].
- Rustem Feyzkhanov leads its AI platform team and gave the World's Fair 2026 Evals-track talk ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- Research: Frederic Sala and Vincent Sunn Chen are listed with Snorkel AI on the LibraryDesignBench paper ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).
- Open Benchmarks Grants: funded [[SlopCodeBench]] ([[2026-03-25 SlopCodeBench Paper]]) and LibraryDesignBench ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).
- Research (June 2026): with UC Berkeley's Sky Computing Lab it built FinQA from 10-K filings and trained rLLM-FinQA-4B, a Qwen3-4B RL run under $500 that beat Qwen3-235B-A22B on its benchmark; Charles Dickens presented it at the World's Fair, and data, scripts and model are released on GitHub and Hugging Face. Snorkel describes its work as open research and benchmarks, frontier lab data and environments, and enterprise deployments ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).
- Task quality research (AI Engineer Europe 2026, Kobie Crawford, developer advocate): four acceptance criteria for Terminal-Bench-style tasks, a failure taxonomy showing accepted tasks fail more cleanly, and a 1% vs 6% RL uplift from rejected vs accepted tasks on Qwen3-8B; it also runs an agentic coding leaderboard at snorkel.ai/leaderboard. Snorkel started in 2019 from a Stanford AI lab and an open-source library from the CEO's PhD work ([[2026-06-02 Task Fidelity Scaling Laws]]).
- Senior SWE-Bench (July 2026), a Harbor-native benchmark for agents working under ambiguity with behavioural feedback; launch slide: Claude Opus 4.8 24.0%, Claude Sonnet 5 19.4%, GPT-5.5 16.0% (Snorkel-reported) ([[2026-07-24 Everything Is a Rollout]]).
- Collaborator on [[Continual Learning Bench]] with UC Berkeley and UW, and funder through its open benchmarks grant program (Parth Asawa, July 2026) ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).

## Relationships

- Partner tools on its slides: Arize AX as observability and experiment store ([[2026-07-25 From Agent Traces to Agent Simulations]]). See [[Arize AI]].
- [[Agent Benchmarks]]: it argues public benchmarks orient, private ones ship, while funding public benchmarks through its grants ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- See also: [[Agent Observability]], [[Eval Datasets]], [[Harness Engineering]], [[Human Evaluation]], [[LLM-as-Judge]], [[Long-Running Agents]], [[Reward Hacking]], [[Self-Improvement Loop]], [[User Simulation]].

## Open Questions

- Sean Cai warns against buying evals and tasks from the same vendors that sell training data ([[2026-07-26 State of Data]]); Snorkel sells both benchmarks and training environments (its "trifecta": evaluation, release test and training set) ([[2026-07-25 From Agent Traces to Agent Simulations]]). Inference: Cai's warning applies to this business model; no source discusses Snorkel specifically.
