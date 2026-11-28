---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Kitchen Project]]", "[[Code Review Agents]]", "[[Sampled Review]]", "[[Factory Project]]", "[[Deterministic Agent Guardrails]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[Agent Evaluation]]", "[[LiteLLM]]"]
supersedes: []
superseded_by: []
tags: [software-factories, poc, tool, code-review]
aliases: [acr, automatic code review]
---
The vault owner's team code-review tool, a proof of concept (POC): a typed pydantic-ai agent pipeline whose choices are not final. In the kitchen POC plan (2026-10-16) it serves as the Code reviewer in the [[Kitchen Project]] and is the first project the kitchen runs on ([[2026-10-16 AI Kitchen Operating Model#Summary]], [[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).

## Details

- Typed agent pipeline with Budget and UsageLimits; the kitchen POC plan (2026-10-16) uses this pattern for all typed agents ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- In the kitchen POC's planned implementation loop (as of 2026-10-16), `acr local` reviews the branch and writes `results/findings.json`; the Loop runner, not the reviewer, applies the pass threshold ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).
- POC choice (as of 2026-10-16): runs on a different model family from the implementer (Qwen 3.6 for review); the implementer cannot change its own checks ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]], [[2026-10-16 AI Kitchen Operating Model#Decisions]]). See [[Code Review Agents]].
- Keeps a ledger of findings. The kitchen POC plan (2026-10-16) has a weekly review-quality loop that classifies each finding as fixed, dismissed or contradicted and reports precision, miss rate, revert rate and spend per merged MR; this is the starting test for low-tier [[Sampled Review]] ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).
- Lives in its own repo and is first in the kitchen POC build order (as of 2026-10-16) (`verify-acr`, worker interface, Loop runner) ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- Kitchen POC CI standard (as of 2026-11-10): team repos share one pipeline skeleton (quality, test, review, release); the ai-code-review component runs last and reads the test artifacts, and kitchen's skills and project templates ship the standard ([[2026-11-28 Confirmed Past Session Conclusions#Review Stage Runs Last in the CI Standard]]).
- Survey evidence (2026-10-29 to 2026-10-31): the first kitchen POC architecture survey ran on this repository and gave 19 findings; the vault owner approved 8 (coupling, an import cycle, several ways to do one thing, contracts). This is one survey run on one repository ([[2026-11-28 Confirmed Past Session Conclusions#Survey Lessons on ai-code-review]]).


## Relationships

- Code reviewer role of the [[Kitchen Project]] POC.
- Inference: the "AI review bot" that the [[Factory Project]] keeps in GitLab CI, treated as a factory loop whose findings are a contract and whose human replies are outcome data, is probably this tool; the factory documents do not name it ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
