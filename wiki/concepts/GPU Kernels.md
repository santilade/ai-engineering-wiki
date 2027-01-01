---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-44-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-46-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-49-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/02-17-36.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]", "[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-15-12.jpg]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]", "[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]"]
related: ["[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[Unsloth]]", "[[Quantization]]", "[[Self-Hosted Inference]]", "[[Reward Hacking]]", "[[NVIDIA]]", "[[Post-Training]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Speculative Decoding]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[MiniMax]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Filip Makraduli]]", "[[Superlinked]]", "[[Gemma]]", "[[Fine-Tuning]]", "[[Long Context]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[KV Cache]]", "[[Prefill-Decode Disaggregation]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[AI21 Labs]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[Modal]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]", "[[Hugging Face]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[Inference Engines]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, gpu, inference, training, gpu-kernels, debugging]
aliases: [CUDA Kernels, Triton Kernels, Kernel Optimization, Kernel Fusion, Megakernels, Megakernel, torch.compile, Custom Kernels, FlashNorm, Weight Folding, Deferred Normalization, CUDA Streams, RMSNorm, Hugging Face kernels, Kernel Hub]
---

GPU kernels are the programs that run one operation (or a fused group of operations) of a model on the GPU; most kernel work reduces memory movement. The first source ([[Daniel Han]], [[Unsloth]], July 2026) argues that hardware is near its limits, that algorithms now matter more than hardware, and that compilers such as torch.compile beat most handwritten kernels ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). A second source works the other way, from algebra down to hand-written CUDA: FlashNorm's rewrites of RMSNorm, and a stream-synchronization bug that made a model speak one token late ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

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

- Fast kernels sit with model-level optimization, error reduction and resilient serving under the "everything else" layer of [[FriendliAI]]'s agent inference stack, below its four cache and scheduling pillars ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

- Kernels vs new attention (Thomas Wolf, June 2026): linear-attention research faded when FlashAttention showed that what was needed was more efficient kernels; sparse attention such as [[MiniMax]]'s brings attention design back ([[2026-09-04 Why AI Agents Need Million-Token Context]]). See [[Long Context]].
- Models optimizing kernels: [[MiniMax]]'s internal research harnesses use frontier models (including M3) for kernel optimization, post-training other models and data building; captions partly garbled ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- **FlashAttention explained** (June 2026 workshop): it tiles Q, K and V into blocks held in on-chip shared memory and keeps running statistics for an online softmax, instead of writing full attention matrices back to HBM; no accuracy trade-off, about 6x fewer HBM reads for the attention kernel, and orthogonal to GQA because KV size is unchanged. The bandwidth wall behind it: HBM 80 GB at 2 TB/s vs about 20 MB of shared memory at 19 TB/s, so decode is bound by moving weights, not by compute ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

- **A silent index overflow** ([[AI21 Labs]], July 2026): vLLM's Mamba kernels declared `index_t = uint32_t` in `SSMParamsBase`, so state-cache offsets past about 4.29 billion wrapped instead of erroring; it showed up in RL as rollout-vs-trainer logprob spikes every ~12 steps, stayed hidden whenever the engine allocated a smaller state buffer, and was fixed by one type change to `size_t` ([[2026-09-19 Two Bugs That Hid in Plain Sight]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-15-12.jpg]]

- **Engines consume kernels** (Charles Frye, [[Modal]], October 2026): engines defer most kernels to backend libraries (attention: FlashAttention, FlashInfer, CUTLASS, Triton, TRT-LLM kernels; dense MLP: DeepSeek's DeepGEMM, vLLM's Marlin and bitsandbytes; MoE routing: DeepEP), with a few engine-specific kernels such as SGLang's tree attention for speculators; popular ones migrate into libraries. That is why engines differ little on raw GPU speed ([[2026-10-06 What Is an Inference Engine Anyway]]).
- **CUDA graphs against host overhead**: capturing the forward pass's kernels as one DAG lets the CPU launch one graph instead of each kernel, so host-side work no longer stalls the GPU ([[2026-10-06 What Is an Inference Engine Anyway]]).
- Next, per Frye's slide: megakernels first for draft models and specific layers (DeepSeek V4 MegaMoE), and "weirder hardware" (NVIDIA VR LPX, ASICs, analog, optical or memristive computing) ([[2026-10-06 What Is an Inference Engine Anyway]]). Compare Han's doubts about standalone ASICs above.
- **Fusing launches on Apple silicon** ([[EXO Labs]], April 2026): Qwen 3.5 ran about 50% under its theoretical speed (about 150 tok/s, under 10 ms per token) because many small kernels launched separately, each adding overhead; "pretty basic work to fuse that all together" gave +30% (self-reported) ([[2026-05-26 Run Frontier AI at Home]]). Compare Frye's CUDA graphs against host overhead above.

- **Agents writing kernels, and shipping them** (Ben Burtenshaw, [[Hugging Face]], AI Engineer Europe 2026): with a benchmarking-centred skill, coding agents wrote a Qwen3-8B RMSNorm kernel with a 1.94x average speedup on H100 (vendor; similar with Claude Code, Codex and OpenCode on GLM-5). Hugging Face's `kernels` library publishes kernels as versioned Hub repos whose TOML states supported hardware and CUDA versions, so kernels can be pulled like models ([[2026-05-21 Your Coding Agent Should Do AI System Engineering]]).
- On end-to-end LTX-Video generation (H100) the same slide shows custom kernels alone 2.70 s versus 2.87 s baseline, torch.compile 2.14 s, and both 2.01 s; Burtenshaw calls the gains low-hanging fruit for hardware a model was not tuned for ([[2026-05-21 Your Coding Agent Should Do AI System Engineering]]). Inference: consistent with Han's "torch.compile first" above.

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-07-52.jpg]]
- Undocumented hardware (AMD XDNA2 NPU, 2026): a kernel-writing agent at 4.25% on NPUEval rose to 30.52% after GEPA rewrote only its prompt, which learned, among other things, to avoid AMD's own `adf.h` on that generation (self-reported) ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).

## FlashNorm and RMSNorm

[[Filip Makraduli]] ([[Superlinked]], July 2026) on FlashNorm (arXiv:2407.09577, with Nils Graef) ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]):

- **Why a norm matters**: RMSNorm is about 2.5% of the FLOPs but 24.6% of decode time on Llama-3.2-1B (bf16, A100); a decode step launches it 33 times, each launch (about 10 µs) costs more than its math (about 1 µs), and the next matmul waits for it. "The GPU is not slow at math, it is slow at everything else": starting work, moving data, waiting ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- **Three exact rewrites** ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]):
  - Weight folding (weightless normalization): fold the gain into the next projection offline, W* = diag(g) W, so the checkpoint loses the norm weights. No kernel needed; the Transformer Tricks repo does it to any model, and the folded checkpoint works with torch.compile and quantized models.
  - Deferred normalization: z = (a W*) · 1/RMS(a), so the matmul (tensor cores) and the RMS reduction (CUDA cores, otherwise idle during the matmul) can run at once; 24 vs 17 cycles in the paper's example (29% fewer).
  - Cancellation of pre-normalization: in RMSNorm → linear → RMSNorm the first norm is redundant because RMS is scale-invariant; applies to Gemma 4's QKV-normalization and DeepSeek-V2's MLA latent norm. See [[Gemma]].
- **Measured** (slide): weight folding +12.77% end to end (Llama-3.2-1B, A100), the only row that speeds up the whole model; deferred normalization +33 to 35% on the norm-plus-matmul operation (T4, big batches); a fused kernel +28 to 82% on that operation vs stock Hugging Face (H100), though "a hand-tuned baseline still wins 8 of 18 shapes" ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- **Two streams lose at decode**: launching two CUDA streams and joining them "costs more time than the overlap saves. The idea is right; the packaging is wrong. It only pays once everything lives inside one kernel" (slide) ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-04-22.jpg]]

### Debugging: the one-step-late model

- A CUDA stream is an ordered queue; "NOTHING orders work across streams unless you say so". Makraduli's prototype ran the matmul on stream A, 1/RMS on stream B and the post-scale on a third stream with an implicit join. The post-scale read the matmul's output buffer before stream A had written it and got the previous step's values, so every token came out one decode step late, an echo that drifted further over long generations ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- Unit tests and perplexity checks passed; only long greedy decoding showed it ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). Inference: for custom inference kernels, compare long generations token by token against a reference implementation; aggregate metrics such as perplexity can miss a lag that keeps outputs plausible.
- Fix: mark the end of each stream explicitly and make the post-scale wait on both, "two lines of CUDA" ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-09-14.jpg]]

## Related Ideas

- [[Quantization]]: lower-precision formats are the hardware lever that is running out.
- [[Self-Hosted Inference]]: speculative decoding and prefill/decode disaggregation are serving knobs built on these algorithms.
- [[Reward Hacking]]: kernel optimization is a favourite target for gaming timers and correctness checks.
- [[Self-Hosted Inference]]: changing kernels or weights (FlashNorm) needs a serving stack you own, not a rented endpoint ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- [[Speculative Decoding]]: the drafter methods (EAGLE-3, DFlash, DSpark) behind the algorithmic gains, with Baseten's production numbers ([[2026-09-19 What's New in Inference Engineering]]).
- See also: [[Fine-Tuning]].
- See also: [[Inference Engines]].

## Open Questions

- Han is from a company that sells training speedups; the torch.compile comparisons are Han's plots (one taken from the QuACK kernel project, where the "ours" kernels beat torch.compile) and no benchmark suite is named.
- "Sakana" is not on the slide or in the speech; the slide names "The AI CUDA Engineer: Agentic CUDA Kernel Discovery, Optimization and Composition". Inference: that is Sakana AI's paper.
- Custom kernels or the compiler? Han says not to write custom kernels and shows torch.compile beating handwritten RMSNorm kernels ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]); Makraduli's deferred normalization needs hand-written CUDA, and his fused H100 kernel beats stock Hugging Face by 28 to 82%, but his own slides say the two-stream version is slower at decode and a hand-tuned baseline still wins 8 of 18 shapes ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). Inference: both point the same way in practice: the gain that ships (+12.77% from weight folding) is a checkpoint change, not a kernel. Neither names a common benchmark, and whether torch.compile can fuse a folded RMSNorm into its matmul as well as a custom kernel is not measured.
