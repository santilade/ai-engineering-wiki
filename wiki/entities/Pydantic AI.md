---
type: entity
created: 2026-11-29
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/dashboard-and-chat]]", "[[raw/software-factories/ai-code-review-repo/ARCHITECTURE]]", "[[raw/software-factories/ai-code-review-repo/MAINTAINERS]]"]
related: ["[[ai-code-review]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Harness Engineering]]", "[[OpenCode]]", "[[Hermes]]", "[[Deterministic Agent Guardrails]]", "[[12-Factor Agents]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, agent-framework, python, poc]
aliases: [pydantic-ai, PydanticAI, pydantic-ai-slim]
---
Python agent framework that runs typed agents: read-only tools in, a pydantic-validated result out. It is the base of [[ai-code-review]], the "Typed agent" runtime of the kitchen POC plan, and the only harness adapter built in the [[Factory Project]] POC (as of 2026-11-22). These are POC choices, not final ([[2026-11-20 AI Code Review Repo Docs Snapshot#Purpose]], [[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]], [[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).

## Details

### Kitchen POC: the typed-agent runtime

- The kitchen plan (as of 2026-10-16) ranks four runtimes from most to least deterministic: Script, Typed agent (a pydantic-ai agent with read-only tools, typed output and limits), Headless worker, Persistent session; pick the first that can do the job ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- In a typed agent the calling code does every write and a schema rejects incomplete answers ([[Deterministic Agent Guardrails]]) ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).

### ai-code-review

- The `acr` package is built on pydantic-ai; `acr.model` holds only pydantic contracts and may not import pydantic-ai (as of 2026-11-20) ([[2026-11-20 AI Code Review Repo Docs Snapshot#Purpose]]).
- Each reviewer is a typed agent with read-only tools jailed to the checkout and a typed `AgentReport` output; output checks send failures back to the model, and each run records `ok`, `no-output`, `timeout`, `limit` or `error` ([[2026-11-20 AI Code Review Repo Docs Snapshot#Reviewer Runs]]).
- Tests use pydantic-ai test and function models and a fake GitLab client, so no model endpoint is needed ([[2026-11-20 AI Code Review Repo Docs Snapshot#Code Layout]]).

### Factory POC

- The Stage 3 design (2026-11-14) puts each loop's harness behind a common adapter; the first two are [[OpenCode]] (coding harness) and Pydantic AI (agent framework; its adapter supplies the skills) ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).
- The first build (as of 2026-11-22) has only the Pydantic AI adapter; it gives every agent three read-only workspace tools with hard output caps and a "finishing step" that asks once more with no tools for the structured output ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- The built stack uses `pydantic-ai-slim` ([[2026-11-22 Factory Project Docs Snapshot#Architecture]]).
- The factory chat agent runs in the platform process with Pydantic AI; each turn is a background task and events stream over Server-Sent Events ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]).

## Relationships

- [[ai-code-review]], [[Kitchen Project]], [[Factory Project]]: the POCs that use it.
- [[OpenCode]]: planned peer harness in the factory; [[Hermes]] is the kitchen's headless and session harness.
- [[Harness Engineering]]: where the adapter fits.
- [[12-Factor Agents]]: Inference: the guide warns against frameworks that hide prompts and control flow; the POCs use Pydantic AI as a thin typed layer, with code owning writes, limits and flow.
