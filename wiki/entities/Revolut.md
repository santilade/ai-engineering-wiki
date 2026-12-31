---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]"]
related: ["[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[David Abitbol]]", "[[Together AI]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Factory Metrics]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[Agent Observability]]", "[[Gemini]]", "[[NVIDIA]]", "[[Long Context]]", "[[Model Routing]]", "[[Theory of Constraints]]", "[[Token Efficiency]]", "[[Z.ai]]", "[[AI Sovereignty]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, enterprise, case-study]
aliases: []
---

European digital bank (80 million customers, live in 45 markets, "Europe's largest private company" as of July 2026, per [[David Abitbol]]) and the wiki's first case of a company moving its engineers' AI coding onto self-hosted open-weight models ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Details

- AI timeline for ~2,000 engineers: Gemini web chatbot (January 2025), Claude Code and Codex with spend limits (January 2026), self-hosted GLM (April 2026, GLM 5.1, later GLM 5.3) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Serves GLM 5.3 on 56 NVIDIA B200 GPUs through [[Together AI]] dedicated inference; targets under 3 s time to first token and over 200 tokens per second; reports $0.30 per million tokens and an invoice 1/10 of its former Anthropic and OpenAI spend (self-reported) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference]].
- Reports 60-70% faster coding and lead time after the GLM move, and tuning that cut TTFT from 14.26 s to 1.68 s on unchanged hardware (self-reported) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Factory Metrics]].
- Policy: "open source as priority", frontier models "as exception" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Open-Weight Models]].
- As an EU-regulated bank it treats coding agents as human-in-the-loop productivity tools, backed by a sandbox with approval rules, zero data retention, processing in US/EU/UK/Israel and OpenTelemetry logs ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Relationships

- [[David Abitbol]] leads AI operations ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- [[Together AI]] runs its dedicated GPU deployment ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- See also: [[Gemini]], [[NVIDIA]], [[Long Context]], [[Model Routing]], [[Theory of Constraints]], [[Token Efficiency]].

## Open Questions

- Off-the-shelf or trained? Revolut's savings come from serving an off-the-shelf GLM with no fine-tuning or RL ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); [[Will Brown]] argues companies should go on to train open models on their own traces, with routing as the step before continual training ([[2026-11-02 Your Company Should Train Its Own AI Models]]). Inference: Revolut sits at Brown's routing stage; no source measures what training would add for it.
