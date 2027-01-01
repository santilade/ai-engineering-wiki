---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-03-48.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-07-08.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-10-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-11-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-15-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-17-34.jpg]]"]
related: ["[[AI21 Labs]]", "[[Inference Engines]]", "[[KV Cache]]", "[[GPU Kernels]]", "[[Post-Training]]", "[[Self-Hosted Inference]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-09-16 Stop Chunking Like It's 2022]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, debugging, model-architecture, ai21]
aliases: [Two Bugs That Hid in Plain Sight, A vLLM Debugging Detective Story, Jamba vLLM Mamba State Bugs]
---

An 18-minute talk in the Inference track of the AI Engineer World's Fair (2 July 2026, posted 19 September 2026) by Asaf Gardin (inference engineer) and Yuval Belfer (senior developer advocate) of [[AI21 Labs]]. It tells two vLLM bugs found while GRPO-training and serving Jamba, AI21's hybrid of attention and Mamba (state-space) layers: a scheduler that ran decode before prefill on a fresh request, and a 32-bit index in the Mamba kernels that wrapped past about 4.29 billion. Both lived in the Mamba state cache, both were exposed by changing GPU memory pressure, both were found by comparing logprobs against a plain reference implementation, and neither crashed: "Stateful inference systems don't fail loudly. They lie confidently" ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]). Video: https://www.youtube.com/watch?v=btxG75rNJC4

This is a different talk from the same track's [[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]] (Filip Makraduli, Superlinked), which is also a kernel-level debugging story published the same day. The talk's fixes are described from AI21's side; the frames show the code changes but no PR numbers.

## Key Points

### Silent corruption is an engineering problem

- Slide "A smoke detector, not a quality metric" (02:00): bad output with low confidence is a quality problem; bad output with high confidence is corruption, which a research team cannot train away (01:36–02:00) ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).
- The life of a request on the slides: prompt → tokenization → forward pass (prefill, then decode) → detokenization (02:26) ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).

### Case 1: the impostor request (decode before prefill)

- Symptoms (02:50): about one gibberish answer in 1,000 requests ("rare enough to slip every test, common enough to ship"); only in vLLM ("the same checkpoint runs clean in transformers"); late onset, "never at init or the first pass, only after hundreds of requests". Setting: GRPO RL training of a Jamba foundation model with vLLM inference ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).
- **Reproduce by starving the GPU** (03:48): sending prompts did not reproduce it, so they lowered vLLM's `gpu_memory_utilization` from 0.9 to 0.2 and ran many requests at temperature 0; request 8,854 then returned gibberish deterministically on every run. "Comfortable conditions hid the bug" ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-03-48.jpg]]

- **Logprob comparison script** (05:18–07:08): generate with vLLM and keep its logprobs; feed the full prompt-plus-generation sequence through Hugging Face transformers (a plain, unoptimized implementation of the Mamba kernels) as prefill only; softmax the logits and compare token by token; assert the largest divergence stays below floating-point noise. vLLM is "the suspect", transformers "the witness" ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-07-08.jpg]]

- **Wrong suspects** (07:08–08:24): the CUDA prefill kernel's inputs and outputs looked right; NVIDIA's compute-sanitizer found no out-of-bounds or other memory errors; forcing every computation through the prefill path made the gibberish vanish, which pointed at the decode kernels, but "it's the prefill" was also a false lead. "The kernels were fine" ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).
- **Thread identity through** (08:48): inside the forward pass a request has no identity ("it's all just tensors"), so they added the request ID to vLLM's forward context, propagated it down to Mamba's forward pass, and set a conditional breakpoint on the guilty request ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).
- **The bug** (09:30–10:28): the scheduler classified the request as decode on its first forward pass (slide: `is_decode = num_scheduled_tokens == 1`), so a fresh request ran decode over the Mamba state left by earlier requests. "The kernels weren't doing the wrong thing, they were called at the wrong time for the wrong requests" ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-10-28.jpg]]

- **Why only Mamba** (10:34): attention writes the token's K/V before it reads, so stale data is overwritten first ("masking is a safety boundary, almost by accident"); a Mamba SSM reads the whole state vector first, then writes, so a misclassified request is "corrupted from token zero" with no boundary ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]). See [[KV Cache#State caches in hybrid models]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-11-04.jpg]]

- The fix (11:04): when the scheduler first sees a request whose tokens were never computed, it marks it as prefill (not decode, not chunked); the change was merged upstream "after some time" ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).

### Case 2: stride and prejudice (a 32-bit index wraps)

- Symptoms (11:54–12:38): during RL post-training, logprob spikes between the rollout (vLLM) and the FSDP training step, before any weight update; with the same weights and inputs the two logprobs should be identical. The spikes came every ~12 steps, not at random ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]). See [[Post-Training#Reinforcement learning]].
- **Find the lever that changes how things fail, not how much** (12:38–13:12): "A louder error tells you nothing. An error whose shape moves when you turn a knob tells you what's organizing it." Raising rollouts per prompt from the default 8 through 16, 32 and 64 to 128 moved the spike earlier, until at 128 it hit on step 1, which gave a fast feedback loop ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).
- **The wrong lever** (14:12): lowering GPU memory utilization from 0.9 to 0.2, which exposed case 1, made this bug disappear ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).
- **The cause** (14:38): the Mamba kernels' `SSMParamsBase` used `index_t = uint32_t`; once an offset passed the 32-bit limit (about 4.29 billion) it wrapped silently instead of erroring. With less GPU memory vLLM allocated a small state buffer that ended before slot 47,935, where the offset crosses the limit, so the bug stayed hidden (slide: buffer of about 35,000 slots at about 50% memory utilization). The fix was one type: `index_t = size_t`, 64-bit on modern hardware, "multiply in 64-bit, no wrap" ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]). See [[GPU Kernels#Examples]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-15-12.jpg]]

### Two scenes, one criminal

- Both bugs: silent gibberish or silent logprob spikes; both in the Mamba state cache; both surfaced by memory pressure ("for worse or for the best"); both found by logprob forensics (15:42) ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).
- "Four things to steal" (16:28–17:34): build the logprob comparison script before you need it, against a baseline from another framework; reproduce under pressure (constrain memory, crank scale); look for what moves the failure's shape (timing, spacing, location); when tensors lose identity, thread identity through. Gardin adds: do not be afraid to read and change a complex engine's code yourself, because an LLM's explanation of how it works is no substitute ([[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-17-34.jpg]]

## Entities

- [[AI21 Labs]]: the speakers' lab; maker of Jamba.
- Asaf Gardin and Yuval Belfer (no pages; Belfer also gave [[2026-09-16 Stop Chunking Like It's 2022]]).
- vLLM, Hugging Face transformers, NVIDIA compute-sanitizer: see [[Inference Engines]].

## Concepts

- [[Inference Engines]]: correctness debugging of an engine against a reference implementation.
- [[KV Cache]]: the Mamba state cache as the hybrid-model counterpart of the KV cache.
- [[GPU Kernels]]: a 32-bit index overflow inside an SSM kernel.
- [[Post-Training]]: rollout versus trainer logprob mismatch in RL.
- [[Self-Hosted Inference]]: why owning the engine means owning these bugs.

## Notable Quotes

- "There is no crash, there's no warning, no error, and there's high confidence." (00:34)
- "The kernels weren't doing the wrong thing, they were called at the wrong time for the wrong requests." (10:28)
- "We wanted to find some lever that changes how things fail and not just how much they fail." (12:38)
- "Stateful inference systems don't fail loudly, they lie to you confidently." (16:08)

## Transcript Corrections

- 00:54 "Ival", 05:18 "Ival", 09:46 "Uval" → "Yuval" (Belfer; slide names Yuval Belfer, description)
- 00:54 "aaf", 03:43 "SF" → "Asaf" (Gardin; slide, description)
- 01:23 "mamba, which is an SSM state" → "Mamba, a state-space model (SSM)" (slide: "Mamba state-space layers")
- 02:08 "gpo" → "GRPO" (slide: "GRPO RL-training"; VOCABULARY.md)
- 03:18, 03:48 and throughout "VLM", "BLM" → "vLLM" (slides; VOCABULARY.md)
- 05:48 "log props" → "logprobs" (slide: "logprob comparison script")
- 07:37 "pre-filled kernels" → "prefill kernels" (slide: "CUDA prefill kernel")
- 11:04 "theuler" → "the scheduler" (slide: "Scheduler · classification")
- 11:54 "FSTP" → "FSDP" (slide: "between rollout and FSDP")
- 14:38 "in 32 unsigned", 15:12 "u in32" → "uint32_t" (slide)
- 15:12 "size t" → "size_t" (slide)

## Open Questions

- Memory figure for case 2: Gardin says the bug vanished when memory went from 0.9 to 0.2 (14:12); the slide that illustrates it is labeled "GPU memory utilization ≈ 50%". Both describe a smaller buffer; which setting they measured is not stated.
- The talk gives no vLLM PR or issue numbers, and no date for the merges; the description's QR-code blog post was not captured. Inference: anyone serving Jamba or other Mamba hybrids on an older vLLM build should check that both fixes are present.
- No source in the wiki yet says how common such silent engine bugs are across providers; compare [[Daniel Han]]'s finding that providers of the same open model differ in accuracy by up to about 14 points ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Inference: a logprob comparison against a reference would be one way to tell an accuracy-losing serving config from a model problem.
