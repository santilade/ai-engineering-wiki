---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]", "[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]"]
related: ["[[2026-08-07 Compression at the Edge]]", "[[Local Inference]]", "[[Quantization]]", "[[Hugging Face]]", "[[Gemma]]", "[[Responses API]]", "[[Inference Engines]]", "[[IBM]]", "[[Tejas Kumar]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[Z.ai]]", "[[2026-10-19 The Model Swap Workshop]]", "[[2026-06-28 Structuring the Unstructured]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-08-10 How Codex Works]]", "[[Self-Hosted Inference]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, product, local-inference]
aliases: []
---

Ollama is a desktop runtime for local models, which rose to popularity, in Parth Sareen's words, by letting people run "a larger model on a relatively small machine through quantization" ([[2026-08-07 Compression at the Edge]]).

## Details

- Model support: Ollama works with labs before release to implement new models, sometimes several variants of one model at once ([[2026-08-07 Compression at the Edge]]).
- Default quantization: it ships a default quant per model after testing it in different harnesses, and leaves very small models at higher precision by default because they quantize poorly ([[2026-08-07 Compression at the Edge]]). See [[Quantization]].
- Day-zero support for Gemma 4, for local inference and high-concurrency serving ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma]].
- A partner on OpenAI's Open Responses schema, so Responses-compatible harnesses such as Codex have Ollama presets ([[2026-08-10 How Codex Works]]). See [[Responses API]].
- Offline harnesses: [[Tejas Kumar]] runs his workshop coding-agent harness on [[IBM]] Granite 4 Tiny through Ollama by changing one environment variable ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

- Among Hugging Face's top contributors with Z.ai, NVIDIA and Unsloth, per swyx at the 2026 World's Fair ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]).

- Pamela Fox's model-swap workshop repo runs against a local Ollama server by changing the endpoint and model names (June 2026) ([[2026-10-19 The Model Swap Workshop]]).

## Relationships

- Sareen spoke on the [[2026-08-07 Compression at the Edge]] panel with [[Unsloth]], [[NVIDIA]] and [[Hugging Face]].
- Compare the other local runtimes on [[Local Inference#Runtimes]] and [[Inference Engines]].
- See also: [[Self-Hosted Inference]].
