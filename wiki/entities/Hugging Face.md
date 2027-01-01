---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]", "[[raw/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai]]", "[[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]", "[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]"]
related: ["[[2026-08-07 Compression at the Edge]]", "[[Unsloth]]", "[[Ollama]]", "[[Quantization]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Local Inference]]", "[[Small Language Models]]", "[[Gemma]]", "[[NVIDIA]]", "[[2026-06-02 What Lies Beneath the API]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[Z.ai]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]", "[[GPU Kernels]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[2026-06-28 Structuring the Unstructured]]", "[[Docling]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, company, open-weight-models, fine-tuning]
aliases: [HuggingFace, Hugging Face Hub, HF, TRL, bitsandbytes, Clément Delangue, Trackio, upskill, Hugging Face Jobs, kernels library]
---

Hugging Face runs the Hub where open model weights and quantized checkpoints are published, and maintains open training and inference libraries (TRL, bitsandbytes, transformers). In the wiki it appears mostly as the distribution point for [[Open-Weight Models]] and their quants.

## Details

- Libraries for low-VRAM training: TRL and bitsandbytes underpin QLoRA, which let people fine-tune on a free Colab T4, and even run GRPO with very little VRAM (Merve Noyan, August 2026) ([[2026-08-07 Compression at the Edge]]). See [[Fine-Tuning]].
- Hugging Face hired the llama.cpp team (Inference: the captions are garbled), and Noyan moved to llama.cpp work aimed at running models "everywhere", including phones ([[2026-08-07 Compression at the Edge]]). See [[Local Inference]].
- It trained small vision-language models when none existed: a 256M model was not good, 500M "somewhat good" and ran on an iPhone ([[2026-08-07 Compression at the Edge]]). See [[Small Language Models]].
- The Hub is where [[NVIDIA]] Model Optimizer publishes NVFP4 checkpoints ([[2026-08-07 Compression at the Edge]]) and where [[Unsloth]] distributes its dynamic GGUF quants ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]); Gemma 4 checkpoints ship there too ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Quantization]].

- CEO Clément Delangue (tweet on a Modal slide, 2026): after Pinterest, Airbnb, Notion and Cursor, Intercom shared that training and using open models itself is "better, cheaper, faster" for many tasks, and "the majority of AI workflows will be in-house based on open-source (vs API)" ([[2026-06-02 What Lies Beneath the API]]).

- Distribution for near-frontier open weights: Z.ai uploads GLM-5.2 to Hugging Face for on-premise use ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]).

- Agent-facing primitives (Ben Burtenshaw, AI Engineer Europe 2026): the `kernels` library (kernels as versioned Hub repos), project-shipped skills, upskill (skill generation and evals), Hugging Face Jobs (GPU jobs started from the CLI), buckets for shared storage, HF Papers with a CLI, and Trackio (open metrics dashboard on parquet). His thesis: "agents work best with primitives", and the Hub "is ready" for agent workloads ([[2026-05-21 Your Coding Agent Should Do AI System Engineering]]). See [[GPU Kernels]], [[Agent Skills]], [[Skill Evals]].

## Relationships

- [[Unsloth]] (distributes on the Hub; Noyan calls its quants "the best quants you will find"), [[Ollama]], [[NVIDIA]], [[Gemma]].

## Open Questions

- No source yet covers the Hub's own evaluation of community quants; the panel said nobody compares them comprehensively ([[2026-08-07 Compression at the Edge]]).
