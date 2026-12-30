---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-04-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-05-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-06-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-13-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-18-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-21-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-23-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-27-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-29-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-33-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-34-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-37-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-38-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-42-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-44-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-46-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-54-46.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-57-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-58-30.jpg]]"]
related: ["[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[Cormac Brick]]", "[[LiteRT-LM]]", "[[FunctionGemma]]", "[[Google AI Edge Gallery]]", "[[Gemma]]", "[[Gemini]]", "[[Fine-Tuning]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Quantization]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Structured Outputs]]", "[[Open-Weight Models]]", "[[Post-Training]]", "[[Harness Engineering]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-04-29 Training Frontier Small Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, on-device, small-language-models, fine-tuning, agent-skills, google]
aliases: [TLMs Tiny LLMs and Agents on Edge Devices with LiteRT-LM, LiteRT-LM Workshop, Cormac Brick LiteRT-LM Workshop]
---

An 81-minute workshop by [[Cormac Brick]] (Google AI Edge) at AI Engineer Europe 2026 (posted 2026-05-03), a week after the Gemma 4 launch. It is the long version of his 21-minute talk [[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]] and shares most of its slides. New here: a Gemma 4 E4B speed table on [[LiteRT-LM]] across seven device and backend pairs, Gemma 4 memory at 8 bits, how the [[Google AI Edge Gallery]] skills harness works inside (three tools, constrained decoding limited to tool calls), the NPU path (ahead-of-time compile), the synthetic-data scale and gains Google sees when fine-tuning tiny models (low millions to tens of millions of examples, +20 to 40 eval points), and when to use LoRA adapters instead of full fine-tuning ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). Video: https://www.youtube.com/watch?v=BKWpYIWvAo4

All numbers are Google's own (vendor-reported). This page compiles only what the 2026-05-20 page lacks; shared slides (stack, system vs in-app GenAI, LiteRT-LM architecture, export commands, FunctionGemma, Eloquent) are cited here briefly and covered in full there.

## Key Points

### Overlap with the 2026-05-20 talk

- Same slide deck title ("TLMs: Tiny LLMs and Agents on Edge Devices") and the same story: edge benefits, the "Trusted at scale" slide (100,000+ Android apps, 2.7 billion+ devices, 1 trillion+ daily interpreter invocations), system GenAI vs in-app GenAI, Gallery skills, the HuggingFace-to-edge pipeline and `litert-torch export_hf` / `litert-lm run` commands, FunctionGemma and Eloquent ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]].

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-04-50.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-05-38.jpg]]

- Edge use cases he names (03:18): live voice translation on Pixel ("very challenging to do that with the required latency using a cloud service"), private assistance inside messaging apps, offline use, and savings for laptop users who move some agentic-workflow tokens to a small local model ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Local Inference]].

### One file, many devices; NPUs need a separate build

- The same LiteRT file deploys to Android, iOS, macOS, Linux, Windows, web and IoT on **CPU and GPU**; for an **NPU** you compile a separate, NPU-specific file (06:13). This holds for the Gemma 4 models too ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-06-50.jpg]]

- "Unified stack" slide (44:32): train (TensorFlow, PyTorch, JAX) → LiteRT Compiler (with vendor NPU compiler plug-ins from Qualcomm, MediaTek, Samsung/Pixel, OpenVINO) → LiteRT model file (shared weights, ML submodels with ML ops and NPU bytecode) → LiteRT Runtime APIs (Apple, Android, Chrome) → **XNNPACK** (CPU kernel library; ARM, x86, WASM), **ML Drift** (JIT shader code generation; OpenCL, WebGPU, Metal) or **NPU Dispatch** (vendor runtimes such as QNN, NeuroPilot, OpenVINO) → CPU, GPU, NPU/eTPU ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
  - CPU and GPU use the **JIT** path: one artifact for many devices. NPUs use **AOT** (ahead-of-time) compilation through the vendor plug-in, producing an artifact for one NPU, but the app-side API stays the same across CPU, GPU and NPU (45:27) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
  - Google funds XNNPACK and ML Drift because many of its first-party apps rely on them (44:58) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-44-32.jpg]]

- NPU coverage (42:40): Qualcomm for Gemma 4; MediaTek and Intel NPUs had been supported for earlier, smaller models, not yet for Gemma 4; broader NPU support is expected "as there are more and more smaller models" ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

### Gemma 4 on device: memory and speed

- System GenAI models sit in the **2B-5B** range on both Android (AICore, with summarization and prompt APIs on premium devices) and Apple; apps should not each download a 4B model (07:16) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). The 2026-05-20 talk says 2B-4B.
- Effective parameters (11:30): E2B needs about 2B parameters resident in RAM, E4B about 4B; the rest are per-layer embeddings, which [[LiteRT-LM]] memory-maps and reads one row at a time per decoded token ("a few hundred bytes or thousands of bytes"), so the whole PLE table is never loaded and the OS evicts old pages ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Gemma]].
- Memory slide (13:16, only partly visible in the frame): parameters in VRAM and memory consumption at 8 bits, roughly E2B 2B / 4.6 GB, E4B 4B / 7.5 GB, 26B A4B 26 GB, 31B 31 GB; E2B/E4B are labeled for edge and iOS. The 26B and 31B models target laptops "that have maybe 32 gigs of RAM" ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Quantization]].

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-13-16.jpg]]

- Capabilities that matter on device (14:49): built-in function calling plus built-in thinking "is what unlocks our ability to now do skills on device"; E2B/E4B take audio, image and text, the larger models image and text; first Gemma release under plain Apache 2.0 ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- **Gemma 4 E4B on LiteRT-LM** (slide, 18:12; "snapshot as of 4/8/2026, further optimization WIP") ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]):

| Platform + device | Backend | Prefill tok/s | Decode tok/s |
|---|---|---|---|
| Android, Samsung S26 Ultra | CPU | 195 | 17.7 |
| Android, Samsung S26 Ultra | OpenCL (GPU) | 1,293 | 22.1 |
| iOS, iPhone 17 Pro | CPU | 159 | 9.7 |
| iOS, iPhone 17 Pro | Metal (GPU) | 1,189 | 25.1 |
| Linux, NVIDIA GeForce RTX 4090 + Arm 2.3 & 2.8 GHz | CPU | 82 | 17.5 |
| Linux, NVIDIA GeForce RTX 4090 | WebGPU | 7,260 | 91.2 |
| macOS, MacBook Pro M4 | CPU | 277 | 27.0 |
| macOS, MacBook Pro M4 | WebGPU | 2,560 | 101.1 |
| Windows, Intel Raptor Lake + UHD 770 | CPU | 95 | 4.2 |
| Windows, Intel Raptor Lake + UHD 770 | WebGPU | 154 | 8.6 |
| Raspberry Pi 5 16GB | CPU | 51 | 3.2 |

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-18-12.jpg]]

- E2B (spoken, slide not captured, 17:12): "thousands of tokens per second" on a high-end Android GPU and on a MacBook; about 133 tokens/s on a Raspberry Pi, "sufficient to do ... simple image analysis use cases"; much faster on a Qualcomm IoT robotics board using its NPU. Inference: 133 tok/s on a Pi is probably prefill, given E4B's 51 prefill and 3.2 decode. The table does not state quantization or context length ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- Context (Q&A, 01:16:14): an audience member says E2B/E4B support 32K and the speaker agrees, with 128K for the medium models; Gallery defaults to "8K or 12K or something just for performance reasons". He defers to the Gemma team for official numbers and says KV cache per input token was optimized for edge ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). This conflicts with the Gemma 4 deep dive (see Open Questions).

### How the on-device skills harness works

- "Why use Skill?" slide (23:40): efficiency gap (instructions loaded on demand), tool access (discover and integrate new tools dynamically) and expertise gap (domain-specific knowledge missing from base models); it cites the Claude Skill format ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Agent Skills]].

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-23-40.jpg]]

- Why [[Progressive Disclosure]] matters more on small models (24:35): loading every skill's details would give a light model "a lot of context ... to reason over", which hurts quality; a condensed context "will ... up your batting average" on the quality metrics you need to ship. Unlike MCP, where you describe all functions up front, the agent sees one-line descriptions and "we teach it a skill to load a skill" ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- Input and output skills (25:06): input skills fetch information (Wikipedia, weather, a CRM, a local RAG store); output skills present results (maps, cards, flashcards, music) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- Execution flow slide (27:04): agent system prompt + appended skill descriptions (pdf-processing, github-issue-creator, map navigation...) → user asks → model calls `load_skill` → tool response is the `SKILL.md` contents → model calls `run_js` with the skill's script → webview rendered ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-27-04.jpg]]

- The orchestrator has a skill registry and only **three predefined tools**: load skill, run JavaScript, run intent (Android native intents, such as toggling Wi-Fi). Skills are JavaScript that runs fully offline, or call a web API with a user-supplied secret (32:42) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- **Constrained decoding scoped to tools** (27:34): the runtime applies constrained decoding only while the model is emitting a tool call, and constrains it to the finite set of tools that exist rather than generic JSON ("strict constraint decoding"). It "helps a lot" for the 2B model; the margin shrinks for 10B-plus models ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Structured Outputs]].
- `SKILL.md` example (34:04): `restaurant-roulette/` with `SKILL.md`, `scripts/index.html`, `scripts/index.js`, `assets/ui.html`, `assets/webview.html`; frontmatter has `name`, `description` and `metadata: require-secret: true` with a `require-secret-description` pointing to the Gemini API key page; the body has examples ("Suggest Mexican food in San Jose.") and instructions to call `run_js` with a JSON `data` string of `location` and `cuisine` ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-34-04.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-33-30.jpg]]

- Users toggle which skills (and so which descriptions) are live and load custom skills from a URL (29:18) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-29-42.jpg]]

- Skills writing skills (34:56): the team wrote about 80 skills with Gemini CLI, Antigravity or Claude Code; "maybe more than half" were vibe-coded at least initially. Gemini CLI tests a skill through its Android ADB skill on a connected phone and iterates (36:14) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-37-00.jpg]]

- Community skills on GitHub discussions (Blackjack, proxy-parser, calculate-equation, Catan board generator, National Trust planner, cat entertainment...), with the best promoted to featured skills in the app (38:36) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-38-36.jpg]]

- Model size and limits: all demos run on **E4B**; skills work on E2B but "your mileage may vary like simpler skills, fewer skills" (37:52). Multi-skill chaining works when the prompt is explicit ("look up this topic in Wikipedia, summarize to three bullets, and then ... display as flashcards"), but the boundaries are still being explored (01:12:52). Nothing in Gemma was trained for this skill pattern; it relies on general function calling and thinking, so "there's no hidden secret sauce" (01:14:56) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Harness Engineering]].

### LiteRT-LM APIs and tools

- APIs (42:02): C++ and Java; **Python API added the week of the talk** (for IoT developers); Swift coming soon. It takes an LLM file and runs the whole autoregressive loop ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[LiteRT-LM]].

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-42-02.jpg]]

- Gallery loads any `.litertlm` file from Hugging Face and shows prefill and decode stats under each chat, so you can benchmark a model on your own phone; `litert-lm run` does the same on desktop (46:55, 47:48). Slide app list: Qwen2.5-1.5B-Instruct (1.6 GB) and TinyGarden-270M (289.0 MB, a fine-tuned FunctionGemma 270M) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-46-26.jpg]]

- Advanced: the LiteRT-Torch Generative API (`ai-edge-torch/generative/examples`) offers PyTorch building blocks to write or re-author models from scratch; the examples cover amd_llama_135m, DeepSeek, Gemma, Gemma 3, Llama, Moonshine, OpenELM, PaliGemma, Phi (Phi-4), Qwen, Qwen-VL, SmolLM and Stable Diffusion, with LoRA support commits (54:47) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-54-46.jpg]]

- Non-LLM helpers (54:05): real apps need models around the LLM, such as voice activity detection or denoising; these run on plain LiteRT, while LiteRT-LM adds the autoregressive loop ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- Web support for LiteRT-LM was work in progress (01:06:54); on an RTX 5090 he points to NVIDIA's own Gemma support via TensorRT-LLM (01:11:42) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

### Tiny models in practice

- Size bands (09:42, 11:12): fine-tuned single-task models of **100M-500M** give "really reliable performance" on summarization, transcription or voice-to-action; **below 500M you need to fine-tune** for production reliability; from 500M up, more general tasks become possible ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Small Language Models]].
- General-purpose tiny models exist when scoped narrowly at training time: Apple FastVLM (500M VLM, run in a "describe the scene" loop on video on a Qualcomm NPU in a Samsung S25, not 4-bit quantized; he estimates 4-bit would add "maybe 250 or 260 megabytes" to an app), small transcription models, pair-wise translation models, and **EmbeddingGemma** (300M text embedding model for RAG, published September 2025) (47:48–53:18) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- Google fine-tunes: **Mobile Actions** (FunctionGemma fine-tuned on 10 Android actions) and **Tiny Garden** (a voice-to-function-calling game in Gallery) (50:46) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[FunctionGemma]].

### Fine-tuning recipe details

- **IT vs PT checkpoints** (51:24): PT is published right after pre-training, for experts who want full control of instruction tuning and personality without unlearning Google's; IT is instruction-tuned. FunctionGemma is published as IT for further fine-tuning, because function calling itself is taught by instruction tuning. For a large corpus (sovereign or enterprise data) start from PT and fully fine-tune, up to a 27B model ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Post-Training]].
- **Synthetic-data playbook** (01:01:23, 01:03:28): a much stronger cloud LLM generates synthetic data of the target behavior, "a few ... low-digit millions or tens of millions depending on how ambitious you want to be"; fine-tune an off-the-shelf base such as Gemma 3 270M; combine with quantization; ship "a pretty compelling narrow feature to a very wide set of users" ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]). See [[Fine-Tuning]].
- **Gains** (01:05:26): "fine-tuning is between 20 and 40 points on the eval" for tiny models, so at 200-270M parameters it "is essential for most things", unless a model was already built for your narrow task ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- **Mobile Actions numbers** (01:04:36, answering an audience question): from "40-something percent" to an **86% average** over 10 functions; eight simple functions reached about 93%, two hard ones pulled the average down. Earlier in the talk he gives "85 to 90%" on Google's internal eval (09:42). A blog post has the details ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- Method: the published Colab notebooks for Gemma 3 270M and FunctionGemma do **full fine-tuning**; fine-tuning recipes for Gemma 4 exist on Vertex AI and elsewhere for the larger models (01:04:01, 01:07:51) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- **Customization by size** (01:18:50): E2B and other small (2B-4B) models: customize with skills or prompting, not fine-tuning; tiny models: fine-tune. On embedded systems (a robotics platform with the 2B model) "absolutely you should fine-tune LoRAs for each of your ... tasks": LiteRT-LM loads the base model once and **hot-swaps LoRA adapters** without reloading, and adapters weigh "8 to 100 megabytes ... depending on the [rank]" you choose. Apple's Foundation Models framework also supports LoRA adapters ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

### Eloquent internals

- Core user journey and personalization slides (57:28, 58:30): onboarding, dictate, automatic polish and copy, text output styles, optional manual edit; dictation history, gamification stats, custom dictionaries and Gmail vocabulary extraction ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-57-28.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-58-30.jpg]]

- Both engines derive from the Gemma 3 270M lineage (01:00:38). The polishing engine was instruction-tuned to take a system prompt with "your special words", correct near-matches to them, and remove interjections, false starts and "scratch that" corrections; the behavior is trained in, not a skill (01:02:51) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).
- **Modularity playbook** (59:39): one model could do both jobs, but separate models let other app features reuse the ASR weights ("recoup the cost of those weights by using them in multiple places") and make the intermediate output inspectable and easier to debug ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

### Safety on tiny models

- Gemma models get safety work from the Gemma team; OS vendors add their own input and output safety checkers when shipping system GenAI. Tiny models are deployed behind a narrow API or task, which narrows the safety problem; Eloquent is "more of a [re]generative app than a generative app" (01:10:06) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

### Wrap-up

- System GenAI on small (2B-4B) models will arrive in mobile devices and also suits embedded platforms; given phone memory, which "doesn't look to be getting larger anytime soon given the cost", tiny models are "where it's at" for wide deployment (01:08:51) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]).

## Entities

- [[Cormac Brick]]: speaker; Google AI Edge tech lead, previously led NPU architecture at Intel.
- [[LiteRT-LM]]: runtime, APIs (C++, Java, Python), JIT/AOT paths, LoRA hot swap.
- [[Google AI Edge Gallery]]: skills harness internals and benchmarking.
- [[FunctionGemma]]: Mobile Actions and Tiny Garden fine-tunes, 86% average.
- [[Gemma]]: Gemma 4 E2B/E4B memory, speed and context; Gemma 3 270M as base; EmbeddingGemma.
- [[Gemini]]: Gemini CLI for writing and testing skills.
- Passing mentions: MediaPipe, AICore, Apple Intelligence, Apple Foundation Models framework, Apple FastVLM, Qualcomm, MediaTek, Intel, Samsung, Raspberry Pi, XNNPACK, ML Drift, OpenVINO, Antigravity, Claude Code, TensorRT-LLM, Vertex AI, Hugging Face, Google AI Edge Eloquent, EmbeddingGemma.

## Concepts

- [[Fine-Tuning]]: data scale, eval gains, IT vs PT, full fine-tuning vs LoRA by model size.
- [[Small Language Models]]: 100M-500M bands, general-purpose tiny models, modularity.
- [[Local Inference]]: JIT vs AOT, NPU path, E4B speed table.
- [[Quantization]]: Gemma 4 memory at 8 bits, FastVLM 4-bit estimate, quantization in the export step.
- [[Agent Skills]] and [[Progressive Disclosure]]: three-tool orchestrator, context budget on small models.
- [[Structured Outputs]]: constrained decoding scoped to the tool list.
- [[Post-Training]]: IT vs PT checkpoints.
- [[Harness Engineering]]: a general-purpose model plus a simple harness, no skill-specific training.

## Notable Quotes

- "For the really really tiny models, certainly less than 500 [million], in our experience you need to fine-tune to get kind of production level reliability." (11:12)
- "We teach it a skill to load a skill." (24:06)
- "Fine-tuning is between 20 and 40 points on the eval. So it's ... a really really significant win for tiny models." (01:05:26)
- "Absolutely you should fine-tune [LoRAs] for each of your ... tasks." (01:19:50)
- "There's no hidden secret sauce in what we've shown." (01:15:22)

## Transcript Corrections

- 00:14 "Cormbrick" → "Cormac Brick" (metadata)
- 00:14 "Edgi" → "edge AI" (context)
- 00:44 "Google Net" → "GoogLeNet" (Inference: context, a 2016 vision model on a USB accelerator)
- 00:44 "Nurips's" → "NeurIPS" (context)
- 04:51, 06:50, 16:10, 38:36, 42:02, 53:34, 01:06:54 "lighter TLM", "light RT", "lighter t", "light or t", "lightorty", "lid or TLM" → "LiteRT-LM" / "LiteRT" (slides, VOCABULARY.md)
- 43:12, 43:38, 45:52 "lighter t torch", "light or ttor torch generative API" → "LiteRT-Torch", "LiteRT-Torch Generative API" (slide, VOCABULARY.md)
- 07:42, 13:16 "AI core" → "AICore" (VOCABULARY.md)
- 12:41, 13:16 "parlayer embedding table", "PL tokens" → "per-layer embedding table", "PLE" (VOCABULARY.md, [[Gemma]])
- 13:51, 50:17, 01:08:51 "deep mind", "GDM", "JDM" → "Google DeepMind" (context)
- 20:08, 21:14 "journal scale app", "scale" (passim) → "journal skill app", "skill" (context)
- 27:04 "skill.mg" → "SKILL.md" (slide)
- 27:34 "constraint decoding" → "constrained decoding" (context)
- 33:30, 34:56 "anti-gravity" → "Antigravity"; "cloud code" → "Claude Code" (VOCABULARY.md)
- 35:29 "offline arc archiver" → "offline archiver" (2026-05-20 slide "Read it Later")
- 44:32 "We've X and" → "XNNPACK"; "ML drift" → "ML Drift" (slide)
- 46:26 "quen 6b parameter model" → "Qwen3-0.6B" (slide command)
- 47:48 "fast VLM" → "FastVLM" (VOCABULARY.md)
- 49:10, 01:00:38, 01:03:28, 01:04:01 "GMA 3270M", "Gemma 3270M", "Gemma 327M", "3M" → "Gemma 3 270M" (context, [[Gemma]] aliases)
- 50:17 "function demo" → "FunctionGemma" (VOCABULARY.md)
- 50:46 "tiny gardens" → "Tiny Garden" (slide "TinyGarden-270M")
- 52:51 "embedding Gemma" → "EmbeddingGemma" (context; Google's model name)
- 54:47 "moonshine or fi or quen" → "Moonshine, Phi, Qwen" (slide); "codance directory" → "examples directory" (Inference: slide shows `generative/examples`)
- 55:41 "AI edge eloquent" → "Google AI Edge Eloquent" (VOCABULARY.md)
- 56:36, 58:23, 01:19:00 "Laura", "Lauras" → "LoRA", "LoRAs" (VOCABULARY.md)
- 01:07:51 "Vert.Ex checks" → "Vertex AI" (Inference: context)
- 01:12:21 "tensor TLM" → "TensorRT-LLM" (Inference: context, NVIDIA's runtime)
- 01:13:16 "putting models in the clock" → "putting miles on the clock" (context; he repeats "miles on the clock")
- 01:20:08 "radics" → "ranks" (Inference: context, LoRA rank)

## Open Questions

- Context window conflict: here E2B/E4B are said to support 32K and the medium models 128K (audience figure accepted by the speaker, who defers to the Gemma team) ([[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]); the Gemma 4 deep dive slide gives 128K for E2B/E4B and 256K for 26B A4B and 31B ([[2026-04-27 Gemma 4 Deep Dive]]). The researcher's slide is likely authoritative; the 32K may be a runtime or app limit.
- FunctionGemma result framing differs between Brick's two talks: "46% to over 90% on eight of ten" ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]) vs "40-something to 86% average, eight simple functions about 93%" and "85 to 90%" here. Compatible readings, but the headline "90%" is per-function on the easy eight, not the average.
- The E4B speed table gives no quantization, context length or prompt size; the memory slide is only partly legible.
- Inference: TinyGarden-270M at 289 MB suggests roughly 8-bit weights for a 270M model; the talk does not say.
- Audience question about running skills through a "Chrome CP" / "Chrome CVP" [?] (perhaps Chrome DevTools Protocol or MCP) with a local model; unanswered ("we haven't").
- "Diorization app" [?] at 01:13:44 refers to one of the demos; unclear which.
- Possible new line: on-device speech (biasing lists for ASR, text polishing) is adjacent to but outside self-hosting LLMs.
