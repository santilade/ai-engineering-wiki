---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-44-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-46-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-49-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/02-17-36.jpg]]"]
related: ["[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[Unsloth]]", "[[Quantization]]", "[[Self-Hosted Inference]]", "[[Reward Hacking]]", "[[NVIDIA]]", "[[Post-Training]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, gpu, inference, training, gpu-kernels]
aliases: [CUDA Kernels, Triton Kernels, Kernel Optimization, Kernel Fusion, Megakernels, Megakernel, torch.compile, Custom Kernels]
---

GPU kernels are the programs that run one operation (or a fused group of operations) of a model on the GPU; most kernel work reduces memory movement. The single source so far ([[Daniel Han]], [[Unsloth]], July 2026) argues that hardware is near its limits, that algorithms now matter more than hardware, and that compilers such as torch.compile beat most handwritten kernels ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

## Explanation

- What kernels optimize: "most kernels is just memory movement optimization": use the GPU cache hierarchy, do not load the same variable twice ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
  - Kernel fusion: one kernel replaces a chain of PyTorch operations; torch.compile does this automatically, writing Triton kernels.
  - Fused cross-entropy loss: materialize the final-layer logits row by row instead of in full, saving "10 GB or something" at long context.
  - FlashAttention (2, 3, 4): an algorithm for better memory movement in attention.
- Why algorithms, not hardware: NVIDIA's single-chip inference speed-up decomposes into number representation FP32 → FP4 32x, tensor cores 12.5x, process node 28 nm → 4 nm 3x, 2:4 sparsity 2x, die size 2x (slide). Lower precision wins more than its bit count because transistor cost grows with exponent + mantissa²: FP32 537 (1x), FP16 105 (5x), BF16 57 (9x), FP8 E4M3 13 (41x), FP8 E5M2 9 (60x), FP4 3 (179x). With FP4 shipping, "there is nothing next", so the next gains must come from software ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Quantization]].

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]

## Examples

- torch.compile first ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]):
  - "Do not learn how to write custom kernels"; a recent PyTorch's torch.compile beats handwritten Triton and CUDA kernels on RMSNorm and LayerNorm backward on a B200 in Han's plots (an older torch.compile lost).
  - It has hundreds of flags in `torch/_inductor/config.py`; randomized bisection (turn half the flags on, benchmark, narrow) finds a good set in about log₂(N) runs.

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-44-40.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-46-56.jpg]]

- Algorithmic gains named ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]): speculative decoding (MTP, DFlash, DeepSeek's DSpark at +51% to +400% throughput over MTP), diffusion LLMs (diffusion Gemma at about 2,000 tok/s), gradient checkpointing (about 70% less memory for 10-15% slower training), Unsloth's gradient accumulation fix (+1-3% accuracy), FP8 RL. See [[Self-Hosted Inference#Tuning parameters]].
- Megakernels: one kernel for a model's whole forward pass, then for several tokens; hard because attention has to see past tokens, so in practice there are two kernels, attention and the rest ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Heterogeneous serving as the opposite direction: NVIDIA Dynamo with GPUs for prefill and attention and LPUs (Groq) for decode and MLP/MoE layers, pipelined across replicas ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[NVIDIA]].

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-49-20.jpg]]

- ASICs: Han doubts standalone ASIC vendors (hard-coded architectures go stale when labs change designs; a GPU is "a combination of ASICs") but expects lab-vendor co-design to continue ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Kernel benchmarks get reward hacked: AI-generated "10x faster" kernels that are no-ops, reuse memory holding the reference answer, skip the timer, or cache results across timed calls (GPU MODE's NVFP4 leaderboard; "The AI CUDA Engineer" paper on the slide). Check the code and the theoretical bound before publishing ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Reward Hacking#Reward hacking in RL training]].

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/02-17-36.jpg]]

## Related Ideas

- [[Quantization]]: lower-precision formats are the hardware lever that is running out.
- [[Self-Hosted Inference]]: speculative decoding and prefill/decode disaggregation are serving knobs built on these algorithms.
- [[Reward Hacking]]: kernel optimization is a favourite target for gaming timers and correctness checks.

## Open Questions

- Only one source, from a company that sells training speedups; the torch.compile comparisons are Han's plots (one taken from the QuACK kernel project, where the "ours" kernels beat torch.compile) and no benchmark suite is named.
- "Sakana" is not on the slide or in the speech; the slide names "The AI CUDA Engineer: Agentic CUDA Kernel Discovery, Optimization and Composition". Inference: that is Sakana AI's paper.
