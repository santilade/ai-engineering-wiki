---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]"]
related: ["[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[KV Cache]]", "[[Inference Engines]]", "[[Self-Hosted Inference]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[Admission Control]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, person]
aliases: [Harshul, hj1393]
---

Senior software engineer at Audible who has built ML and data platforms for about five years and writes an open-source handbook on LLM inference (github.com/harshuljain13/llm-inference-at-scale, with a Substack at harshuljain.substack.com) ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

## Details

- Co-ran a 90-minute LLM inference workshop at the AI Engineer World's Fair (June 2026) with Tanmay Sah, teaching serving from first principles: the KV-cache memory equation, prefill vs decode, the capacity calculator, serving levers in vLLM and an engine comparison ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). See [[KV Cache]], [[Inference Engines]].
- Started learning LLM inference about four months before the workshop and built the repo because resources were scattered ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- Positions: vLLM is "the production default"; try SGLang for agentic workloads; decide the GPU by fixing latency or minimum batch size first, then compare cost per million tokens; the field is moving towards "a separate KV cache engineering domain" ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- Proposed an advanced follow-up (KV cache engineering, disaggregated prefill/decode, multi-node KV routing, multimodal inference) for AI Engineer New York ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- With Parv Khatri (SAP), argued in November 2026 that a self-hosted LLM needs [[Admission Control]] at the ingress: decide admit, defer (503 with Retry-After) or reject (429/529) before a request commits KV memory, because coding agents send 40-plus calls per task and no layer in the stack asks whether there is room ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- Authored AdmitPerf (github.com/harshuljain13/AdmitPerf), an admission library for vLLM and SGLang that doubles as a benchmark harness, after finding that 16 admission papers shared no baseline, engine, workload or SLO; it grew out of his LLM Inference at Scale handbook ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- Maintains AgentShip, an open-source framework for shipping agent harnesses ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).

## Relationships

- Works at Audible; no Audible page in the wiki.
- Co-presenter: Tanmay Sah, independent AI researcher (agent verifiers, world models).
- Co-presenter on admission control: Parv Khatri, senior software developer at SAP ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
