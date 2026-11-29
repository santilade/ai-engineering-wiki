---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]"]
related: ["[[One-Way and Two-Way Doors]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Progressive Autonomy]]", "[[Project Readiness]]", "[[Gardening Loops]]", "[[Deterministic Agent Guardrails]]", "[[Dark Factory]]", "[[Kitchen Project]]", "[[poteto]]", "[[pstack]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[Agent Evaluation]]", "[[Factory Project]]", "[[Matt Pocock]]", "[[Michelin Kitchen]]", "[[Software Factory]]", "[[ai-code-review]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, risk, autonomy]
aliases: [Risk Score, Risk Tier, review by sampling, post-merge sampling, self-merge]
---
Agents merge behind independent verification, and a person reviews only a sample of the merged work, chosen by risk, instead of every merge request. In the vault owner's POC designs (kitchen 2026-10-16, factory 2026-11-14) it is the last stage of the path to autonomy and is set per risk tier, never globally.

## Explanation

### Origin and practice

- poteto samples the commit history each morning; her corrections are reverts, edits and missing lint rules ([[2026-10-13 Michelin Kitchen Not Software Factory#Review by sampling, doors, verifiability]]).
- The industry splits: Stripe, Spotify, Shopify, Microsoft and Faire review before merge; OpenAI, StrongDM, Tan and Yegge self-merge ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]). No self-merging team publishes a revert rate ([[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]).
- pstack's autopilot-full playbook lets no owner merge on its own verdict and requires a clean verdict on the merging patch, matched by git patch-id ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]).

### Risk decides the sample

Both of the vault owner's POC designs propose to tie the sample to risk:

- **Kitchen POC (risk score, 2026-10-16).** Every plan and MR gets three axes, each 1-3: reversibility, entanglement, impact. The tier is the highest axis, not the sum. Any 3 means full review; all 1s make the first sampled-review candidates ([[2026-10-16 AI Kitchen Operating Model#Risk score]]). Entanglement comes from GitNexus impact analysis, reversibility from path rules and a feature-flag check, impact from one typed call the person confirms ([[2026-10-16 AI Kitchen Operating Model#Risk score]]). A flag lowers reversibility only if turning it off removes the change ([[2026-10-16 AI Kitchen Operating Model#Risk score]]).
- **Factory POC (Stage 3 design, 2026-11-14).** The risk tier comes from the real diff; the sample rate comes from revertability and verification evidence; hard-to-revert changes with weak evidence are always reviewed by a person ([[2026-11-14 Stage 3 Factory Design#Policy]]).

The risk-score axes follow the determinism gradient: entanglement is mechanical, reversibility mostly mechanical, impact a judgement ([[2026-10-16 AI Kitchen Operating Model#Risk score]]). The seeds are Pocock's `pr` Door and Blast Radius lines and pstack's `blast-radius` skill ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).

### When to start

- Kitchen POC (2026-10-16): sampled review is stage 3, decided per gate and per risk tier. Proposed starting test: the last 20 low-tier MRs had no major miss, under 10% overridden, and no revert ([[2026-10-16 AI Kitchen Operating Model#Stages and gates]], [[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).
- Factory POC (Stage 3 design, 2026-11-14): the stage 3 target and the last item in the order of work; gardening loops are the first candidates ([[2026-11-14 Stage 3 Factory Design#Goal and stages]], [[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).

## Related Ideas

- [[One-Way and Two-Way Doors]]: reversibility is the axis that makes sampling safe.
- [[Agent Verification]]: sampling is safe only behind independent verification.
- [[Progressive Autonomy]]: sampled review is the top stage of the three stages in the vault owner's kitchen POC (AI-assisted, review every MR, sampled review) ([[2026-10-16 AI Kitchen Operating Model#Stages and gates]]).
- [[Code Review Agents]], [[Gardening Loops]].

## Open Questions

- Tiers and sample rates are not defined in the Stage 3 design; they wait for production data ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]).
- With no published revert rates from self-merging teams, the safety of sampling rests on self-reports such as poteto's.
