---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Factory Project]]", "[[Kitchen Project]]", "[[Software Factory]]", "[[Run Record]]", "[[Factory Benchmarks]]", "[[Agent Gateway]]", "[[ai-code-review]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-10-16 AI Kitchen Operating Model]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, llm-proxy]
aliases: []
---
Model proxy that sits in front of the self-hosted models in the vault owner's [[Factory Project]] POC; in the Stage 3 design (2026-11-14) every model call goes through it ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]], [[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).

## Details

- Platform part "Model proxy": LiteLLM in front of self-hosted models; the Stage 3 design and the repo snapshot agree ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]], [[2026-11-22 Factory Project Docs Snapshot#Architecture]]).
- Together with the [[Agent Gateway]], the model proxy sees every model call, so the two give policy and most of the trace for any harness ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]). See [[Run Record]].
- Stage 3 design proposal for the factory POC (2026-11-14): factory engineers add models. Loops name models by purpose (`large`, `fast`); one mapping file, decided by each loop's benchmark, maps purpose to model ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]). See [[Factory Benchmarks]].
- Stage 3 design proposal (2026-11-14): each run gets its own short-lived key that carries the team and ends with the run; fallbacks are recorded and are off for benchmark runs ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).
- The AI review bot runs in GitLab CI and bypasses the factory queue, so its LiteLLM key needs limits ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- It is already part of the team's stack in the earlier kitchen POC plan (2026-10-16) ([[2026-10-16 AI Kitchen Operating Model#Summary]]).

## Relationships

- Inference layer (03) of the [[Factory Project]] POC ([[2026-11-22 Factory Project Docs Snapshot#Architecture]]).
