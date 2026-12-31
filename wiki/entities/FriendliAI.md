---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]"]
related: ["[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[Byung-Gon Chun]]", "[[Self-Hosted Inference]]", "[[Prompt Caching]]", "[[Open-Weight Models]]", "[[Kilo Code]]", "[[Baseten]]", "[[Together AI]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[MiniMax]]", "[[Long Context]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[Admission Control]]", "[[CoreWeave]]", "[[Inference Control Plane]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, company, kv-cache]
aliases: [Friendli AI, Friendli, friendli.ai, FriendliAI Corp]
---

Inference provider (friendli.ai) that bills itself as "the frontier AI inference cloud for agents". It serves open-weight models such as GLM-5.2 through a serverless API, dedicated endpoints or its stack on the customer's own GPUs. Founder and CEO [[Byung-Gon Chun]] says its research team invented continuous batching ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

## Details

- **Origins**: born from a Seoul National University research team (university name inferred from the captions). "We are the team that invented continuous batching", now standard across the industry, and its Orca work "inspired [vLLM]". Headquarters in San Francisco, team in Seoul ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- **Thesis**: agentic inference differs from chat. Context accumulates, tool work is interleaved between model calls, the number of calls depends on the input, and the metric is end-to-end task latency. FriendliAI says it "rebuilt the frontier inference cloud" around that one goal ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). See [[Self-Hosted Inference#Agentic workloads]].
- **Stack** (four pillars, July 2026) ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). See [[Prompt Caching#Serving-side KV cache for agents]].
  - Prefix caching: compute the shared prefix's KV once and reuse it, paying only for the new suffix.
  - KV cache management: denser per-GPU memory packing, footprint reduction, hierarchical caching across GPU memory, host memory and disk, and distributed caching across replicas.
  - Cache-aware routing: send each request to the pod that holds its prefix while balancing load.
  - Agent-aware optimization: scheduling, preemption, speculative prefill and cache eviction informed by the agent program ("the next frontier").
  - Underneath: model-level optimization, error reduction, fast kernels and resilient serving.
- **Deployment options**: Model API (serverless), Dedicated Endpoints (isolated, guaranteed SLAs) and BYOG, "bring your own GPU" ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- **Vendor-reported results**: GLM-5.2 on FriendliAI cost $0.269 against $1.523 for Opus 4.8 on one coding-agent task (5.6x). A Kilo Code mobile-game task finished in 1m 47s on FriendliAI while an unnamed provider was still running. Kilo's split test found FriendliAI "consistently seven times faster with a significantly lower error rate" than other providers and direct Z.ai usage for GLM-5 ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- Models on its stack slide: GLM-5.2, MiniMax M3, Kimi K2.7 ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). See [[Open-Weight Models]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-07-26.jpg]]
- Contrast: Jain and Khatri (Audible, SAP) keep [[Admission Control]] at the ingress so it works on a stock engine, while FriendliAI's agent-aware scheduling, preemption and eviction live inside its own engine ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). Inference: the two are complementary placements, not competing claims.

## Relationships

- Founded and led by [[Byung-Gon Chun]] ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- Customers named: [[Kilo Code]] and LG ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- Competes with [[Baseten]] and [[Together AI]] in open-model inference. Inference: Baseten describes the same cache ideas (KV-aware routing, offloading, sharing) in its own July 2026 talk ([[2026-09-19 What's New in Inference Engineering]]).
- Not related to the [[Orca]] agent IDE, despite the shared name with FriendliAI's Orca serving paper.
- See also: [[Long Context]].

## Open Questions

- Every number comes from the vendor's own talk. The 5.6x is one run, the competing provider is unnamed, and the metric behind "seven times faster" is not given ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- How its cache-aware routing differs from Baseten's KV-aware routing is not described in either talk.
- The unclear KV-management terms ("frugal [?] memory management", "KV contigation [?]") are listed on the source page.
