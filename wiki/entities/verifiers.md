---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-16-04.jpg]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]"]
related: ["[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[Will Brown]]", "[[prime-rl]]", "[[Post-Training]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Harness Engineering]]", "[[Agent Sandboxing]]", "[[Model Context Protocol]]", "[[Reward Hacking]]", "[[Responses API]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[User Simulation]]", "[[Harbor]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[Modal]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, tool, prime-intellect, rl-environments, evaluation]
aliases: [Verifiers, Verifiers Library, Verifiers V1, verifiers v1, PrimeIntellect-ai/verifiers, Interception Server, Trace Graph]
---

[[Prime Intellect]]'s open-source Python library for environments, used for evals, RL, SFT data generation and distillation alike; the V1 overhaul (July 2026, on main and as a dev release) composes every rollout from three swappable pieces, a taskset, a harness and a runtime ([[2026-07-13 Modern Post-Training Deep Dive]]). Repo: github.com/PrimeIntellect-ai/verifiers.

## Details

### Taskset × harness × runtime

- "Any taskset runs under any harness in any runtime → one typed Trace" (slide). Tasksets are data plus scoring and agent-agnostic (HF datasets, [[Harbor]], NeMo Gym, OpenEnv); harnesses drive the model (default system prompt + tools loop, recursive language models, Codex, Claude Code, OpenCode, mini-SWE-agent, LangChain, DSPy); runtimes are where the harness runs (subprocess, Docker, Prime sandbox, Modal/Daytona/E2B) ([[2026-07-13 Modern Post-Training Deep Dive]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-16-04.jpg]]

- Why the split: the old single loop owned by the environment (multi-turn and tool environments) kept needing new patterns for CLI agents and MCP; tools, skills and system prompts can belong to the task or the harness ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Harnesses and tasksets declare supported and required properties, checked when composed; harness code runs as scripts, with `uv` scripts containing dependencies ([[2026-07-13 Modern Post-Training Deep Dive]]).
- API: tasks are dataset rows; decorators; the old `Rubric` is removed; Pydantic-typed configs in TOML with CLI overrides, validated up front ([[2026-07-13 Modern Post-Training Deep Dive]]).

### Rewards, metrics, group rewards

- Rewards drive RL; metrics (tool calls, errors) are logged. Group rewards are first-class so a rollout can be scored against its siblings (pairwise judging, ranking, a bonus for the shortest correct answer) ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training#Reward design]].

### Tools, user simulators, interception

- Tools and user simulators are MCP servers; a simulated user is presented to the model as a user, not a tool ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Model Context Protocol]].
- **Interception server**: each rollout gets a fake OpenAI- or Anthropic-compatible base URL; requests are intercepted, log-probs and temperature set, and forwarded to the RL inference server, so an unmodified production harness runs inside training ("the harness doesn't know that it's doing RL"). It also translates dialects (Chat Completions, Responses, Anthropic). Models whose APIs hide log-probs are eval-only ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Harness Engineering]].
- Eval CLI: swap harness and runtime from the command line to compare harnesses per model and test generalization across tasks ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Evaluation Engineering]].
- **Trace graph**: message-level branches for sub-agents and parallel trees, mapped back to exact token sequences, because re-tokenizing text can change tokens and destabilize long runs; the companion **renderers** library handles chat templates ([[2026-07-13 Modern Post-Training Deep Dive]]).

### Pre-V1 API (April 2026)

- As taught by Stefano Fiorucci (deepset) before V1: `load_environment` as entry point; `SingleTurnEnv`, `MultiTurnEnv` (per-rollout `state`, `setup_state`, `env_response`, `@vf.stop` conditions) and `ToolEnv` (Python-function tools), plus MCP, stateful-tool, sandbox and recursive-language-model environments; parsers such as `XMLParser` and a `Rubric` of weighted reward functions; `prime eval run <env> -m <model> -n <examples> -r <rollouts>`; trains with its own trainer, [[prime-rl]], Tinker or SkyRL, and integrates TextArena, Reasoning Gym and OpenEnv. V1 later removed `Rubric` (see above) ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).

## Relationships

- [[prime-rl]] consumes verifiers environments through its orchestrator ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Built by [[Prime Intellect]]; presented by [[Will Brown]].
- Listed in November 2026 as the open-source "environments for evaluation and training" layer under Prime Intellect's hosted platform ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

- Named with NeMo RL and NeMo Gym as tools to build environments from your own traces (July 2026 panel) ([[2026-08-07 Local Models Trust Control Optimization]]).
- See also: [[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]].

## Open Questions

- V1 was not yet a stable PyPI release at the talk; API details may have changed since ([[2026-07-13 Modern Post-Training Deep Dive]]).
