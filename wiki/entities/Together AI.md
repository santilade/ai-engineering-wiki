---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]"]
related: ["[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, company]
aliases: [Together, together.ai, Together AI Dedicated Model Inference]
---

Inference provider (together.ai) whose "Dedicated Model Inference" runs [[Revolut]]'s 56 B200 GPUs serving GLM 5.3; its logo is on the talk's slides ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Details

- Revolut's TTFT and RPS chart comes from Together's analytics API ("Together AI GET /v1/analytics/metrics, pulled 28 Aug 2026") ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Prefill/decode (PD) disaggregation is listed as "new" on Together's dedicated inference in August 2026 ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Relationships

- Hosting provider for [[Revolut]]'s [[Self-Hosted Inference]] of [[Open-Weight Models]] ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Open Questions

- The talk does not say which serving engine Together runs or which tuning Together did versus Revolut.
