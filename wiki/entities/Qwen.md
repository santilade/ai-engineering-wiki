---
type: entity
created: 2026-11-29
updated: 2026-11-29
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/dashboard_design.html]]"]
related: ["[[ai-code-review]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[LiteLLM]]", "[[Code Review Agents]]", "[[Agent Evaluation]]", "[[Harness Engineering]]", "[[TypeSafe AI]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Past Session Evidence]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, llm, self-hosted-models, poc]
aliases: [Qwen 3.6, Qwen3.6, Qwen 3.8, Qwen3.8-Flash, Qwen 3.8 Flash Next, Qwen2.5-Coder-32B]
---
Open-weight model family that the vault owner's POCs run self-hosted behind [[LiteLLM]], next to DeepSeek. Across the POCs Qwen 3.6 is the review and verifier model of [[ai-code-review]], and a Qwen 3.8 Flash deployment is an implementer or agent model in the kitchen and factory plans. These are POC choices, not final ([[2026-10-16 AI Kitchen Operating Model#Decisions]], [[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).

## Details

### Where each POC uses it

- Kitchen POC plan (as of 2026-10-16): the Code reviewer runs on Qwen 3.6; the Implementer uses a mix of Qwen 3.8 Flash Next and DeepSeek per slice, so review runs on a different model family from implementation ([[2026-10-16 AI Kitchen Operating Model#Decisions]], [[2026-10-16 AI Kitchen Operating Model#Roles]]).
- Factory POC (as of 2026-11-22): `factory.yaml` names a Qwen3.8-Flash thinking deployment next to a DeepSeek-V4-Flash agentic deployment; all calls go through LiteLLM to self-hosted models ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- Factory POC plan, not built (as of 2026-11-22): a Qwen 3.6 no-thinking baseline through the model proxy is backend 1 for `decide`, compared with the current agent or judge and a CPU encoder against a person's labels ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]). See [[TypeSafe AI]] for the related idea of small typed decisions.
- Factory dashboard prototype (2026-11-28): Qwen2.5-Coder-32B appears only as sample data, in the usage panel and in a sample experiment against DeepSeek-V3 on Implement ([[2026-11-28 Factory Dashboard Design#Overview]], [[2026-11-28 Factory Dashboard Design#Benchmarks]]).

### ai-code-review lessons

All from past sessions, not reviewed one by one; each is evidence from one POC.

- POC choice (2026-11-20, unchanged through 2026-11-26): the verifier stays on the Qwen 3.6 deployment, which no other project uses, with a 3-step prompt instead of a cross-family model. On 30 agent-made labels with no hold-out set the score rose from 10.5-12 to 19.5-21.5; the judge and audits run on DeepSeek ([[2026-11-28 Past Session Evidence#Verifier Stays on Qwen 3.6]]).
- POC lesson (2026-11-23 and 2026-11-24, one MR): cut runs were loops caused by temperature 0.1. Qwen model-card sampling (temperature 0.6, top_p 0.95, presence penalty 1.0) removed the token-limit cuts on the next small-diff runs ([[2026-11-28 Past Session Evidence#Output Cap and Sampling Fix for Cut Runs]]).
- POC preference (2026-11-20, restated 2026-11-24): review quality is the main KPI and load on the self-hosted Qwen server is the constraint; review time (about 30 min target) is the slack ([[2026-11-28 Past Session Evidence#Review Quality Is the Main KPI]]).

## Relationships

- [[LiteLLM]]: the proxy in front of every Qwen deployment in the factory POC.
- [[ai-code-review]]: main user (reviewers and verifier).
- [[Factory Project]], [[Kitchen Project]]: POCs that plan or use Qwen models.
- [[Code Review Agents]], [[Agent Evaluation]]: the cross-family review and judge choices.
- [[Harness Engineering]]: the output-cap and sampling lesson.

## Open Questions

- The [[2026-11-20 AI Code Review Repo Docs Snapshot]] does not name default models, so Qwen 3.6 for review rests on the kitchen plan and past sessions only ([[2026-11-20 AI Code Review Repo Docs Snapshot#Open Questions]]).
- Version names differ by document: "Qwen 3.8 Flash Next" (kitchen plan) and "Qwen3.8-Flash thinking" (factory config). Inference: these may be the same model under two deployment names; no source says.
