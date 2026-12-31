---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-01-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-29-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-39-24.jpg]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]"]
related: ["[[Daniel Han]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Quantization]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Local Inference]]", "[[GPU Kernels]]", "[[Post-Training]]", "[[Self-Hosted Inference]]", "[[Gemma]]", "[[Reward Hacking]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-08-07 Compression at the Edge]]", "[[Hugging Face]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[Z.ai]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, company, open-weight-models, quantization, fine-tuning]
aliases: [Unsloth AI, Unsloth Studio, Unsloth Dynamic GGUF, Unsloth Dynamic Quants]
---

Unsloth is an open-source company that distributes quantized open models on Hugging Face, fixes bugs in open models and their training stack, and builds fine-tuning and RL tooling (Unsloth Studio); [[Daniel Han]] presented it at AI Engineer World's Fair in July 2026 ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). All figures below are self-reported.

## Details

- Distribution: "one of the largest distributors" of language and diffusion models on Hugging Face, over 300 million total downloads; it publishes dynamic quantizations (GGUF) of large models such as DeepSeek and GLM so they run on local machines ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Quantization]] and [[Local Inference]].
- Dynamic quantization: most layers down to as low as 1 bit, important ones kept at 8 or 16 bit; a 3-bit DeepSeek-V3.1 GGUF scores 75.6% on Aider Polyglot (thinking) and the 1-bit one shrinks it from 671 GB to 192 GB; a 1-bit GLM 5.2 is 86% smaller than the 1.5 TB original ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-29-02.jpg]]

- Model bug fixes, pushed to the official repos: OpenAI gpt-oss, Llama 3 and 4, Gemma 1-3, Gemma 3n and FunctionGemma, DeepSeek R1 and V3, Kimi K2, Phi-4, Qwen3, Mistral, Granite and others (chat templates, tokens, activations, precision, tool calling). Collaborators on the slide: Google, OpenAI, Qwen, Microsoft, Mistral AI, Meta, DeepSeek, AMD, AWS, PyTorch, Baidu, IBM, Moonshot AI, Thinking Machines, Intel, MiniMax, Hugging Face and Z.ai ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-01-00.jpg]]

- Training stack: a gradient accumulation fix (the loss was not computed correctly across accumulation steps) that improved accuracy by 1-3% and went into Hugging Face, the Allen Institute and NVIDIA's stacks; async gradient checkpointing; flex attention support; 500K-context fine-tuning with Snowflake ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Fine-Tuning]] and [[GPU Kernels]].
- Recommended stack for running a new open model: download from Hugging Face and use llama.cpp / llama-server, or Unsloth Studio ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Self-Hosted Inference]].
- Dynamic quantization figures on [[Ahmad Osman]]'s November 2026 slide (vendor): DeepSeek V3.1 keeps 75.6% of a 76.1% Aider Polyglot baseline at "3-bit" and drops to 57.8% at "1-bit"; GLM-5.3 keeps 94.3% top-1 token agreement at "4-bit" ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Quantization#Dynamic quantization]].

- Panel, August 2026 ([[Daniel Han]]): dynamic quant of GLM 5.2 from 1.5 TB to 250 GB; the approach began with a 1.58-bit DeepSeek R1 that "randomly worked"; Unsloth judges quants by KL divergence against BF16 and releases benchmarks for some dynamic quants. Merve Noyan ([[Hugging Face]]) called them "the best quants you will find" ([[2026-08-07 Compression at the Edge]]). See [[Quantization#How to judge a quant]].

## Relationships

- Presented by [[Daniel Han]] ("I'm from Unsloth"; his brother was in the audience); Inference: he is a co-founder, general knowledge not stated in the talk ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Works on [[Open-Weight Models]] and [[Gemma]] among many others.
- See also: [[Reward Hacking]].

## Open Questions

- The quality claims for dynamic quantization come from Unsloth's own benchmarks; no independent comparison with other GGUF or AWQ quantizations is in the wiki yet.
