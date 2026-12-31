---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark/00-04-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark/00-07-30.jpg]]"]
related: ["[[NVIDIA]]", "[[Local Inference]]", "[[Quantization]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-08-07 Compression at the Edge]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, on-device, inference, quantization]
aliases: [Practical LLM Performance on DGX Spark]
---

A 10-minute talk (posted 10 April 2026) by Mozhgan Kabiri Chimeh, developer relations manager at [[NVIDIA]], benchmarking 1.5B to 14B open models served with vLLM on one DGX Spark. Her point: on the Spark, memory capacity lets big models fit, but memory bandwidth sets speed, so the quantization format (NVFP4) matters as much as the hardware. Vendor talk on vendor hardware; numbers are self-reported from her own harness. Video: https://www.youtube.com/watch?v=c5-kx2bwoCk

## Key Points

### Why a desk-side box

- Local systems fail AI work in two ways: not enough memory, or not the right software stack, so work moves to the cloud or data center; production concerns are cost predictability, data residency and deterministic latency, and shared clusters slow iteration because jobs queue behind other workloads (00:38–01:37) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]).
- DGX Spark (slide 01:48): GB10 Grace Blackwell superchip, Blackwell GPU with FP4 support "up to 1 petaFLOP", 20-core Arm CPU (10 performance, 10 efficiency), NVLink C2C at about 5x PCIe bandwidth, and 128 GB of coherent LPDDR5x unified memory shared by CPU and GPU; she says it handles models up to about 200B parameters and runs the same NVIDIA software stack as the data center (01:48–02:38) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]). See [[Local Inference#Desk-side hardware]].

### A reproducible benchmarking harness

![[raw/assets/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark/00-04-12.jpg]]

- vLLM inside an NVIDIA-optimized container, so the environment matches a data-center deployment. Every model run follows the same protocol: Docker isolation, three mandatory warm-up runs, GPU metrics logged every second in the background, and an orchestrator that writes each run to a directory named by timestamp and sanitized model ID, holding the endpoint response, metadata and benchmark results (02:40–04:12) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]). See [[Inference Engines]].
- Time to first token is measured on the streaming response: the script timestamps the first content chunk from the vLLM server; she calls TTFT "the metric that defines the user's perceived performance" (04:13–05:02) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]).

### Results

![[raw/assets/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark/00-07-30.jpg]]

- Decode throughput (spoken; the bar chart is not in the captured frames): 61.73 tok/s for the 1.5B instruct model, 20.19 tok/s for the 14B in NVFP4, 8.40 tok/s for the 14B base (unquantized) model. She calls the 14B NVFP4 the "engineering sweet spot", still faster than human reading speed (05:30–07:11) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]).
- TTFT p50 (slide 07:30): 1.5B Instruct 0.03 s, 8B FP8 0.06 s, 8B Base 0.08 s, 14B FP8 0.09 s, 14B NVFP4 0.07 s, 14B Base 0.24 s; the 14B NVFP4 is "3.4x faster" to first token than the 14B base (07:31–08:37) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]). The prompt lengths behind these TTFTs are not given.
- Takeaway: "memory capacity is not the same as the memory bandwidth"; 128 GB lets very large models fit, but throughput depends on how efficiently data moves, so NVFP4 "effectively increases our intelligence per byte" (08:37–09:21) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]). See [[Quantization#Number formats and hardware]].
- Inference: 8.40 tok/s for a 14B model in 16-bit (about 28 GB of weights) sits close to the bandwidth ceiling of a box with about 270 GB/s, which matches [[Ahmad Osman]]'s capacity-versus-bandwidth arithmetic ([[2026-11-21 What Runs Where Local AI in Production]]).

### When to use it

- For steady-state workloads, privacy-sensitive data and rapid prototyping; build and fine-tune locally on the same stack, then scale to the data center or cloud. NVIDIA's playbooks are at build.nvidia.com/spark (09:23–10:10) ([[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]).

## Entities

- [[NVIDIA]] (speaker's employer, DGX Spark). The model on the harness slide is Qwen2.5-Math-1.5B-Instruct; the 8B and 14B models are not named.

## Concepts

- [[Local Inference]], [[Quantization]], [[Self-Hosted Inference]], [[Inference Engines]].

## Notable Quotes

- "Memory capacity is not the same as the memory bandwidth." (08:37)
- "On Blackwell hardware, the choice of quantization format is just as important as the hardware itself." (06:38)

## Transcript Corrections

- 00:01 "Moska Gabricima" → "Mozhgan Kabiri Chimeh" (title, title slide)
- 00:01 and throughout "Jetson Spark", "J uses Spark" → "DGX Spark" (title, slides, VOCABULARY.md)
- 01:48 "NV4" → "NVFP4" (description)
- 05:30 and throughout "NVFB4" → "NVFP4" (description, slide 07:30)

## Open Questions

- The throughput figures are spoken only; the 8B and 14B model names, prompt lengths and concurrency (apparently one stream) are not stated, so they cannot be compared directly with Osmantic's 50-stream runs ([[2026-11-21 What Runs Where Local AI in Production]]).
- "Up to around 200 billion parameters" versus Osman's "about 180B" fit at 4-bit with 20% headroom on a 128 GB box: a difference of headroom assumptions, not measured.
