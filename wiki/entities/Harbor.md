---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]", "[[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]", "[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]", "[[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]"]
related: ["[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Agent Sandboxing]]", "[[Arize Phoenix]]", "[[verifiers]]", "[[Post-Training]]", "[[Reward Hacking]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-09-30 LibraryDesignBench Paper and Launch Post]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Snorkel AI]]", "[[Arize AI]]", "[[Modal]]", "[[2026-06-02 Task Fidelity Scaling Laws]]", "[[2026-07-24 Everything Is a Rollout]]", "[[2026-06-06 Evals Are Broken Use Them Anyway]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, benchmarks, sandboxes, tools, self-hosting]
aliases: [Harbor framework, ATIF, Agent Trajectory Interchange Format, harbor.trial]
---

Harbor is an open-source framework for evaluating agents on realistic tasks: each task is a natural-language instruction plus a Docker environment with real data, the agent runs in a fresh sandbox, and task-specific verifiers check what it left behind and write a reward ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). It shipped with Terminal-Bench 2.0 in November 2025 and is used both for agent evals and for RL rollouts ([[2026-11-30 Evaluation Engineering Research]]).

## Details

### Task format and pipeline

- A task is a directory: `task.toml`, `instruction.md` (the prompt), `environment/` (typically a Dockerfile seeded with data, such as a SQLite file or a git repository at a commit), `solution/` (an optional oracle) and `tests/` (verifier scripts, `tests/test.sh`). Verifiers write the reward to `reward.txt`, typically 0/1 pass/fail, under a name the task author picks ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- Tasks form a dataset; each task runs a configurable number of independent **trials**, each in a brand-new container; the whole run (all tasks × trials, verifiers, rewards, trajectories) is a **job**. Per-task and per-dataset metrics such as pass@k come from the trials ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- **Oracles**: a solution script dropped in place of the agent, used to check data, environment and verifiers before spending tokens on an agent ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- **ATIF** (Agent Trajectory Interchange Format): Harbor's optional JSON trajectory spec (agent and model name, steps, token and cost metrics, tool calls and observations), for debugging and logs ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- Anti-cheating: in local Docker, verifiers (and solutions) are mounted only after the agent finishes ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). See [[Reward Hacking]].

### Running it

- Harbor is a CLI on a host (laptop or CI runner such as GitHub Actions) that orchestrates environments: local Docker by default, or a sandbox provider such as Daytona, Modal or E2B for horizontal scale. Arize's Phoenix team runs it on Daytona with about 200 concurrent workers (user report) ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). See [[Agent Sandboxing]].
- The contract is file layout: scripts to start the task, run the verifiers and run the oracle must sit in the right places in the image. There are no linters for it; Harbor's skills help a coding agent set a project up ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- Environments can span multiple Docker images; Harbor has its own local open-source UI and a hosted web service ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- An earlier source describes it as running agents in containers "locally or in the cloud" and also producing RL rollouts ([[2026-11-30 Evaluation Engineering Research]]); LibraryDesignBench runs one Docker image per task with it ([[2026-09-30 LibraryDesignBench Paper and Launch Post]]).

### Design stance

- Canonical verifiers are black-box: they grade side effects in the environment, not the agent's path, like integration tests that are agnostic of the implementation, so the agent can be "refactored under green". Trajectory-peeking verifiers are possible and useful for optimizing a metric (tool calls, skill firing), at the cost of coupling ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). See [[Evaluation Engineering]].
- Canonical use is evaluating coding agents; Arize uses it for a hybrid unit, a coding agent plus its own MCP server, skills, CLI and APIs ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- Hard case: systems that do not fit one container (distributed services, S3) push you back toward mocks; the only speaker on this has no tested answer ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
### From its creator (July 2026)

- [[2026-07-24 Everything Is a Rollout|Alex Shaw]] of the Laude Institute, who created Harbor, describes it as three things: a format for specifying agentic environments (instruction, sandbox, verifier as a directory layout that "has become relatively standard"), an open-source framework for rollouts in parallel "using any agent with any model in any sandbox on any task", and a registry of popular training and eval environment sets (about 300–400 eval sets by July 2026); "a common language for environments" ([[2026-07-24 Everything Is a Rollout]]).
- The rollout: start the sandbox, hand it to the agent (outside, executing commands in, or inside), collect the trajectory, hand the sandbox to the verifier, stop it, aggregate rewards across the dataset. Variants: multi-step, verifier in a separate sandbox, artifact collection, a simulated user ([[2026-07-24 Everything Is a Rollout]]).
- Uses: evals (`harbor run` on Terminal-Bench 2.1 with Codex and GPT-5.5 at 64 in parallel; a launch command to run 10,000 rollouts on Harbor's servers, upcoming); tasks sold to labs as data; "prod rollouts" or agentic map-reduce (Harbor Exec, described as going away soon); SFT on trajectories, RL on rewards (Tinker integration), and GEPA-style text optimization ([[2026-07-24 Everything Is a Rollout]]).
- Built on it, per Shaw: Frontier Suite, Handshake's BankerToolBench, Cognition's evals and FrontierCode, RuneBench, Scale's SWE-Atlas, Poolside's training evals, Kevin Gu's AutoAgent, LangChain Deep Agents sandboxes, Snorkel's Senior SWE-Bench; AfterQuery reports raising Terminal-Bench 2.0 scores over 5x with Tinker and Harbor (vendor claim) ([[2026-07-24 Everything Is a Rollout]]).

![[raw/assets/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench/00-14-16.jpg]]
- Cline's use (Ara Khan, 2026): Harbor splits Terminal-Bench's 89 tasks into 89 containers with standardized machine, RAM and CPU configuration and runs them in parallel on Modal, so the slowest task sets the run time ([[2026-06-06 Evals Are Broken Use Them Anyway]]).

## Relationships

- Benchmarks: Terminal-Bench 2.0 shipped with Harbor ([[2026-11-30 Evaluation Engineering Research]]); [[verifiers]] loads Harbor-based terminal benchmarks as tasksets for RL ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Agent Benchmarks]] and [[Post-Training#Agentic RL and environments]].
- Eval frameworks: Anthropic's agent-eval guide lists Harbor with [[Braintrust]], [[LangSmith]], [[Langfuse]] and [[Arize Phoenix]]/AX ([[2026-01-09 Demystifying Evals for AI Agents]]).
- [[Arize Phoenix]] imports Harbor jobs as experiments, rewards as evaluations and ATIF trajectories as OpenInference traces (vendor description) ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). Fuad Ali mentions this integration in his workshop the same day ([[2026-10-26 Agents That Self-Improve While You Sleep]]).

- [[Snorkel AI]] (July 2026) recommends the Harbor format as one of the most popular and says it "was done by the same team who maintains Terminal Bench"; its "Harbor-style task abstraction" slide packages a task as spec + environment + oracle + verifiers + metadata, "portable · runnable · repeatable · comparable" ([[2026-07-25 From Agent Traces to Agent Simulations]]).
- See also: [[Arize AI]].
- [[Snorkel AI]] names Harbor and OpenEnv as the containerized task formats its four task-quality criteria apply to ([[2026-06-02 Task Fidelity Scaling Laws]]).

## Open Questions

- Maintainers: the wiki's only detailed source is a power user, not a maintainer; who builds Harbor (Inference: the Terminal-Bench team, given the joint release) is not stated in any source.
- How Harbor's hosted web service, multi-image environments and RL-rollout use work is not described in detail by any source.
- Maintainers, a later voice: Rustem Feyzkhanov ([[Snorkel AI]]) states that the Terminal-Bench team made the Harbor format ([[2026-07-25 From Agent Traces to Agent Simulations]]), which supports the inference above; he is not a maintainer either.
- File names: Snorkel's "Harbor-style" slide shows `oracle/solve.sh`, `verifiers/test_outputs.py` and `trace_checks.py`, `metadata.toml` and `baselines/model_results.json` ([[2026-07-25 From Agent Traces to Agent Simulations]]), where Song describes `solution/`, `tests/test.sh`, `task.toml` and `reward.txt` ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). Inference: Snorkel shows its own variant of the abstraction, not Harbor's literal layout.
- Maintainers, answered (July 2026): Alex Shaw (Laude Institute) presents himself as Harbor's creator, and Ryan Marten (Laude Institute) builds Harbor and works on Terminal-Bench and OpenThoughts-Agent ([[2026-07-24 Everything Is a Rollout]]).
