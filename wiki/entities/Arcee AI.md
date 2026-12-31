---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]"]
related: ["[[2026-08-07 Local Models Trust Control Optimization]]", "[[Open-Weight Models]]", "[[Pretraining]]", "[[Prime Intellect]]", "[[NVIDIA]]", "[[Post-Training]]", "[[Fable]]", "[[Self-Hosted Inference]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, company, open-weight-models, pretraining]
aliases: [Arcee, arcee.ai, Trinity, Arcee Trinity]
---

US open-model lab (arcee.ai) whose CTO Lucas Atkins describes it as building "western open models that are permissive", which customers can own, customize and run anywhere; its model family is Trinity ([[2026-08-07 Local Models Trust Control Optimization]]). All details are self-reported on a panel with its partners.

## Details

- Founded early 2023 on the bet that "domain-specific owned models" would be needed, at a time when narrow tasks ran on closed APIs costing about "$100 per million tokens out"; it first built on others' open models and released its tooling openly ([[2026-08-07 Local Models Trust Control Optimization]]).
- Turned to pretraining because the West "was starting to lose leadership in the open model space" and enterprise buyers worried about the geopolitics of Chinese models; with partners [[NVIDIA]] and [[Prime Intellect]] it "reoriented the entire company" to pretrain a 400-billion-parameter model in six months ("a lot of people said it was impossible") ([[2026-08-07 Local Models Trust Control Optimization]]). Inference: that model is Trinity; the panel does not say so explicitly. See [[Pretraining]].
- Trinity is offered as a base for customers to post-train with Prime Intellect's tooling, and is built to work across many harnesses ([[2026-08-07 Local Models Trust Control Optimization]]). See [[Post-Training]].
- Trinity, like Nemotron, adopted the OpenMDW (model, data, weights) license, which explicitly permits training on outputs ([[2026-08-07 Local Models Trust Control Optimization]]). See [[Open-Weight Models#Provenance, licensing and compliance]].
- Atkins's positions: trust in AI means verifiable, guaranteed access, not safety; owning the model also means owning the traces and controlling cost; he hopes 10-15% of AI users will have run a model locally within a year ([[2026-08-07 Local Models Trust Control Optimization]]).

## Relationships

- [[Prime Intellect]]: helps Arcee train frontier open models ([[2026-08-07 Local Models Trust Control Optimization]]).
- [[NVIDIA]]: pretraining partner; Nemotron is a fellow OpenMDW-licensed family ([[2026-08-07 Local Models Trust Control Optimization]]).
- See also: [[Fable]], [[Self-Hosted Inference]].

## Open Questions

- Trinity's size, benchmarks and release date are not in any ingested source; Vincent Weisser's claim that Nemotron and Trinity "might be the best two open models right now outside of China" comes with "we need to fact-check that" ([[2026-08-07 Local Models Trust Control Optimization]]).
