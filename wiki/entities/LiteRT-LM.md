---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-01-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-10-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-11-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-12-32.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-44-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-18-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-42-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-54-46.jpg]]"]
related: ["[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[Cormac Brick]]", "[[Google AI Edge Gallery]]", "[[FunctionGemma]]", "[[Local Inference]]", "[[Small Language Models]]", "[[Quantization]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Gemma]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Fine-Tuning]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, on-device, inference, google]
aliases: [LiteRT, LiteRT LM, LiteRT-Torch, litert-torch, litert-lm, .litertlm, TensorFlow Lite, TFLite, Google AI Edge, Google AI Edge Stack, LiteRT-Torch Generative API, XNNPACK, ML Drift]
---

Google's open-source runtime for running LLMs on device (Android, iOS, Chrome, desktop) on CPU, GPU or NPU, the LLM layer of the Google AI Edge stack above LiteRT (formerly TensorFlow Lite). Apps ship or download a model as one `.litertlm` file and run it inside the app ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

## Details

### Stack

- Google AI Edge, top to bottom: your app → MediaPipe → LiteRT-LM → LiteRT (FKA TensorFlow Lite) → CPU / GPU / NPU; LiteRT is the cross-framework runtime under both LiteRT-LM and MediaPipe, and the developer picks the backend ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Scale of LiteRT (vendor): a version is built into Android OS; 100,000+ Android apps, 2.7 billion+ devices, 1 trillion+ average daily interpreter invocations ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-01-36.jpg]]

### LiteRT-LM

- Open source at https://github.com/google-ai-edge/LiteRT-LM. Architecture slide: cross-platform APIs (C++/C and Java available; Swift and JavaScript "coming soon" as of May 2026), an LLM pipeline component (tokenizer, multi-modality, multi-session, file loader), LLM model execution, and one LLM file underneath. Used by Chrome, Google Home, Gboard and Meet (logos on the slide) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- `.litertlm` format: one file that packages everything needed to run the model, including the tokenizer; for plain LLMs it replaced MediaPipe's `.task` files, which remain for tasks that bundle more code than an LLM, such as face mesh ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Runs [[Gemma]] 4 and "loads of other models"; a desktop reference build (`litert-lm run`) lets you try a model before deploying ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). Performance figures live in the Gemma LiteRT-LM model card ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-10-28.jpg]]

### Export pipeline

- Hugging Face Transformers model (safetensors, prebuilt or fine-tuned) → **LiteRT-Torch** (PyTorch-native optimization, LiteRT optimization, [[Quantization]]) → **LiteRT-LM** (accelerator inference, edge-optimized LLM pipeline with function calling and, Inference, constrained decoding) → deployment, showcased in [[Google AI Edge Gallery]] ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Commands from the slide ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]):

```
litert-torch export_hf --model=Qwen/Qwen3-0.6B --output_dir=/tmp/qwen3_0p6
litert-lm run /tmp/qwen3_0p6/model.litertlm --backend gpu
```

- NPU example: Apple FastVLM (500M-parameter VLM) on a Qualcomm NPU through the stack ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-11-28.jpg]]

### JIT and AOT paths

- One LiteRT/`.litertlm` file runs on CPU and GPU across Android, iOS, macOS, Linux, Windows, web and IoT (the **JIT** path: XNNPACK CPU kernels for ARM, x86 and WASM; ML Drift JIT shader generation for OpenCL, WebGPU and Metal). NPUs need an **AOT** build: the LiteRT Compiler calls a vendor compiler plug-in (Qualcomm, MediaTek, Samsung/Pixel, OpenVINO) and produces an NPU-specific artifact, dispatched at runtime to the vendor runtime (QNN, NeuroPilot, OpenVINO). The app API is the same on all three ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- NPU coverage in May 2026: Qualcomm for Gemma 4; MediaTek and Intel only for earlier small models ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-44-32.jpg]]

### APIs, tools and LoRA

- APIs: C++ and Java, Python (added the week of 2026-05-03, aimed at IoT developers), Swift coming ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-42-02.jpg]]

- `litert-lm run` on desktop and [[Google AI Edge Gallery]] on a phone both report prefill and decode speed for any `.litertlm` file from Hugging Face ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- **LoRA hot swap**: the runtime loads a base model once and swaps LoRA adapters without reloading it, built for robotics and IoT boards running one 2B model for several tasks; adapters are about 8-100 MB depending on rank ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[Fine-Tuning]].
- Constrained decoding is applied only while the model emits a tool call, limited to the declared tools ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- LiteRT-Torch Generative API (`ai-edge-torch/generative/examples`): PyTorch building blocks to re-author or train models for the edge; examples include amd_llama_135m, DeepSeek, Gemma, Gemma 3, Llama, Moonshine, OpenELM, PaliGemma, Phi, Qwen, Qwen-VL and SmolLM ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-54-46.jpg]]

- Non-LLM helper models (voice activity detection, denoising) run on plain LiteRT; LiteRT-LM adds the autoregressive loop. Web support was work in progress in May 2026 ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

### Performance (Gemma 4 E4B)

- Vendor snapshot of 2026-04-08 (prefill / decode tok/s): S26 Ultra CPU 195 / 17.7, OpenCL 1,293 / 22.1; iPhone 17 Pro CPU 159 / 9.7, Metal 1,189 / 25.1; RTX 4090 WebGPU 7,260 / 91.2; MacBook Pro M4 CPU 277 / 27.0, WebGPU 2,560 / 101.1; Intel Raptor Lake WebGPU 154 / 8.6; Raspberry Pi 5 CPU 51 / 3.2. Full table on the source page and [[Local Inference#Hardware and measured speeds]] ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-18-12.jpg]]

## Relationships

- [[Google AI Edge Gallery]] is built on LiteRT-LM and is its reference app ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- [[FunctionGemma]] and Gemma 4 E2B/E4B are the showcase models ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- [[Cormac Brick]] is a tech lead on the stack ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Compare llama.cpp, the CPU runtime behind [[Liquid AI]]'s device benchmarks ([[2026-04-29 Training Frontier Small Models]]); see [[Local Inference#Runtimes]].

## Open Questions

- No independent throughput or memory numbers yet; the only figures are Google's own E4B table ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]) and the FunctionGemma Pixel 7 figures ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]), neither with quantization settings.
- Which quantization schemes LiteRT-Torch applies (INT4, INT8, per-channel...) is not stated.
