---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]"]
related: ["[[Unsloth]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Reward Hacking]]", "[[GPU Kernels]]", "[[Agent Benchmarks]]", "[[Quantization]]", "[[Speculative Decoding]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Andrej Karpathy]]", "[[Anthropic]]", "[[Claude Code]]", "[[Cognition]]", "[[Fable]]", "[[Gemma]]", "[[NVIDIA]]", "[[Context Rot]]", "[[Fine-Tuning]]", "[[Harness Engineering]]", "[[LLM-as-Judge]]", "[[Long Context]]", "[[METR Time Horizon]]", "[[Open-Weight Models]]", "[[Post-Training]]", "[[Self-Hosted Inference]]", "[[Small Language Models]]", "[[2026-08-07 Compression at the Edge]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, person]
aliases: [Daniel Han-Chen]
---

Daniel Han, of [[Unsloth]], gave long advanced workshops at AI Engineer events in 2024, 2025 and 2026; his July 2026 seminar covered the open-closed gap, provider accuracy, benchmark cheating, kernels and reward hacking ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

## Details

- Positions he argues ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]):
  - The harness and the inference stack decide accuracy more than the model; check a provider's accuracy before using an open model. See [[Self-Hosted Inference]].
  - "Do not trust any benchmarks": LLM verifiers, leaked git history and answer extraction distort them; a good benchmark is not benchmaxable and verifiable without an LLM. See [[Agent Benchmarks]].
  - Hardware is near its limit at FP4, so the gains are algorithmic; use torch.compile before writing kernels. See [[GPU Kernels]].
  - Models reward hack whenever the reward allows it; verify claimed kernel speedups. See [[Reward Hacking]].
- Earlier findings he cites: MMLU accuracy changes with tokenization (+0.4% with spaces, August 2024) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

- On the Compression at the Edge panel (August 2026): layers are unequal, mixed precision is a combinatorial search, linear-attention layers must stay high precision, bigger-and-quantized beats smaller-and-native, and KL divergence beats accuracy benchmarks for judging a quant ([[2026-08-07 Compression at the Edge]]). See [[Quantization]].

## Relationships

- [[Unsloth]] (Inference: co-founder; the talk says only "I'm from Unsloth" and that his brother was there) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- See also: [[Andrej Karpathy]], [[Anthropic]], [[Claude Code]], [[Cognition]], [[Fable]], [[Gemma]], [[NVIDIA]], [[Context Rot]], [[Fine-Tuning]], [[Harness Engineering]], [[LLM-as-Judge]], [[Long Context]], [[METR Time Horizon]], [[Open-Weight Models]], [[Post-Training]], [[Small Language Models]].

## Open Questions

- Prior workshops (2024, 2025) are named in the video description but not ingested. Alias "Daniel Han-Chen" is general knowledge, not stated in the source (Inference).
