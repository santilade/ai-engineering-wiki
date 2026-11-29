---
type: entity
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Factory Project]]", "[[Kitchen Project]]", "[[Software Factory]]", "[[Run Record]]", "[[Factory Benchmarks]]", "[[Agent Gateway]]", "[[ai-code-review]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-28 Past Session Evidence]]", "[[2026-11-25 Software Factory Deck]]", "[[Harness Engineering]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[Qwen]]"]
supersedes: []
superseded_by: ["[[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]", "[[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]"]
tags: [software-factories, tool, llm-proxy]
aliases: []
---
Model proxy that sits in front of the self-hosted models in the vault owner's [[Factory Project]] POC; in the Stage 3 design (2026-11-14) every model call goes through it ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]], [[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).

## Details

- Platform part "Model proxy": LiteLLM in front of self-hosted models; the Stage 3 design and the repo snapshot agree ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]], [[2026-11-22 Factory Project Docs Snapshot#Architecture]]).
- Together with the [[Agent Gateway]], the model proxy sees every model call, so the two give policy and most of the trace for any harness ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]). See [[Run Record]].
> [!warning] Superseded (2026-11-22): see [[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]. In the factory POC build, each piece names its exact model, with no purposes.
- Stage 3 design proposal for the factory POC (2026-11-14): factory engineers add models. Loops name models by purpose (`large`, `fast`); one mapping file, decided by each loop's benchmark, maps purpose to model ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]). See [[Factory Benchmarks]].
> [!warning] Superseded (2026-11-22): see [[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]. The factory POC build gives one shared model key to every worker and sandbox; no per-run keys yet.
- Stage 3 design proposal (2026-11-14): each run gets its own short-lived key that carries the team and ends with the run; fallbacks are recorded and are off for benchmark runs ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).
- The AI review bot runs in GitLab CI and bypasses the factory queue, so its LiteLLM key needs limits ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- It is already part of the team's stack in the earlier kitchen POC plan (2026-10-16) ([[2026-10-16 AI Kitchen Operating Model#Summary]]).
- Factory POC models (as of 2026-11-22): each piece that calls a model (loop agent, judge scorer, chat, retro cause judge) names its exact LiteLLM model in `loop.yaml` or `factory.yaml`, with no purpose names and no default; `FACTORY_MODELS` overrides single pieces from the environment ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]). The Factory definition page is read-only ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- Factory POC key (as of 2026-11-22): one shared model-proxy key (`FACTORY_MODEL_API_KEY`) reaches each worker and sandbox through the environment. This is acceptable only because the agents have gateway read tools only; before a loop gives an agent a shell (`implement`, OpenCode), the key handling and sandbox isolation must change ([[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]; [[2026-11-22 Factory Project Docs Snapshot#Out of scope for the first version]]).
- Factory POC models in use (as of 2026-11-22): only self-hosted models behind LiteLLM, for example [[Qwen]] and DeepSeek Flash deployments in `factory.yaml` ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]). The vault owner's POC lesson (2026-11-14): these models work well when the spec is clear, validations are set and context is managed; the deck says the hosted models work better in a strict pipeline where code does the fixed steps ([[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]]). The ~262k context figure is in a session only.
- POC lesson (2026-10-29, restated 2026-11-25): on the self-hosted server, decode (thinking output) is the load and input is cheap (one window: 96% prefix-cache hits, decode 94% of GPU time) (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Decode Is the Load]]).

## Relationships

- Inference layer (03) of the [[Factory Project]] POC ([[2026-11-22 Factory Project Docs Snapshot#Architecture]]).
