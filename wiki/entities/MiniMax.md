---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]"]
related: ["[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[Long Context]]", "[[Open-Weight Models]]", "[[Pretraining]]", "[[FriendliAI]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[Self-Hosted Inference]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[GPU Kernels]]", "[[Model Routing]]", "[[Multi-Agent Systems]]", "[[Z.ai]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, company, llm-models, long-context]
aliases: [MiniMax M3, MiniMax Sparse Attention, MSA, MiniMax-M1, MiniMax-01, M3.1]
---

Chinese AI lab that makes open-weight models and consumer AI apps. Its June 2026 model MiniMax M3 is an MoE of about 400B parameters with a 1M-token context built on MiniMax Sparse Attention (MSA), and it was trained multimodal from the first step ([[2026-09-04 Why AI Agents Need Million-Token Context]]). Thomas Wolf counts MiniMax among China's "AI dragons" with DeepSeek, Moonshot and Z.ai ([[2026-09-04 Why AI Agents Need Million-Token Context]]).

## Details

### Models

- **MiniMax-01 and MiniMax-M1**: earlier models that handled tasks over 10 million tokens of context but were not agentic ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- **MiniMax M3** (June 2026): about 400B total and 20B active parameters by Olive Song's count, or 428B and 23B by Thomas Wolf's. It handles coding, agentic tasks, image and video understanding and a 1M-token context. Wolf ranks it number four on the Artificial Analysis leaderboard (GLM is number two, and Fable is excluded) and calls it the only multimodal model in the open top five ([[2026-09-04 Why AI Agents Need Million-Token Context]]). See [[Open-Weight Models]].
- **MiniMax Sparse Attention (MSA)**: an index branch selects the important context blocks and a sparse attention branch computes attention only over them. MiniMax published it. An intern designed the architecture ([[2026-09-04 Why AI Agents Need Million-Token Context]]). See [[Long Context#Architectures for long context]].
- **Native multimodality**: MiniMax trains vision from the first pretraining step, because adapters added after text pretraining hurt text performance and continued pretraining is recipe-sensitive. It avoids the early collapse with ViT work, interleaved data, cleaning and masking, and reward modeling ([[2026-09-04 Why AI Agents Need Million-Token Context]]). See [[Pretraining#Native multimodal pretraining]].
- Next: M3 is helping build M3.1, and models past a trillion parameters are planned ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- Availability: M3 runs on [[FriendliAI]]'s stack alongside GLM-5.2 and Kimi K2.7 as an "open-weight frontier" model ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

### Organization and products

- After each release anyone can propose a project from their own evals. Others join, and the projects run for weeks to months before shipping into the next training run ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- Internal research harnesses automate much of the workflow, including kernel optimization, post-training and data building (captions partly garbled) ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- The apps reach more than 300 million people in about 200 countries and over a million companies (self-reported). MiniMax has open-sourced on Hugging Face since January 2025, and its model research team hopes to keep doing so ([[2026-09-04 Why AI Agents Need Million-Token Context]]).

### People

- Olive Song, RL Lead. She earlier did a PhD at NYU in Yann LeCun's lab ([[2026-09-04 Why AI Agents Need Million-Token Context]]).

## Relationships

- Competes with Z.ai (GLM), Moonshot (Kimi) and DeepSeek among open-weight labs ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- Distributes weights through Hugging Face, and its models are served by inference providers such as [[FriendliAI]] ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- See also: [[GPU Kernels]], [[Model Routing]], [[Multi-Agent Systems]].

## Open Questions

- The parameter counts disagree (400B/20B vs 428B/23B), and no long-context or KV-memory figures are given for MSA ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- MiniMax's 1M-context argument conflicts with Revolut's "long context is a scam" serving advice ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Long Context#Open Questions]].
