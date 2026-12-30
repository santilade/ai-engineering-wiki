---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]"]
related: ["[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[LiteRT-LM]]", "[[FunctionGemma]]", "[[Google AI Edge Gallery]]", "[[Gemini]]", "[[Fine-Tuning]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Gemma]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Agent Skills]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, person, google, on-device]
aliases: [Cormac Brick Google, cbrick]
---

Principal Engineer at Google AI Edge and a software engineering tech lead on its on-device stack (MediaPipe, [[LiteRT-LM]], LiteRT). He spoke at AI Engineer Europe 2026 on tiny LLMs and agents on edge devices, as an 81-minute workshop (posted 2026-05-03) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]) and a 21-minute talk (posted 2026-05-20) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

## Details

- Frames on-device AI as a choice between **system GenAI** (Gemini Nano via AICore, 2B-4B models preinstalled) and **in-app GenAI** (tiny LLMs of 100M-1B shipped in the app on LiteRT-LM) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Local Inference]] and [[Small Language Models]].
- Positions: tiny models need "a very narrow and focused task" once they reach 100-200M parameters, and fine-tuning on synthetic data is how Google makes them work; it is "a bit more work than just prompting a larger model" but lets you ship something robust at scale ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Fine-Tuning]].
- Reported results (vendor): [[FunctionGemma]] from 46% to over 90% on eight of ten app-intent functions after synthetic-data fine-tuning; Google AI Edge Eloquent chains two few-hundred-million-parameter Gemma 3-based models (ASR and text polishing) into an offline transcription app ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- His team built an on-device agent-skills harness on Gemma 4 in [[Google AI Edge Gallery]] and wrote about 80 skills with coding agents ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Agent Skills]].
- Background: on edge AI for about ten years; in 2016 ran GoogLeNet on a USB hardware accelerator plugged into a Raspberry Pi at NeurIPS; then at Intel led the architecture of the NPU in its laptops; joined Google about three years before 2026 as tech lead on edge AI ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Workshop positions (May 2026): below 500M parameters fine-tuning is required for production reliability; fine-tuning gains 20-40 eval points on tiny models; customize 2B-4B models with skills or prompting, tiny models with fine-tuning, and embedded 2B deployments with per-task LoRA adapters hot-swapped by [[LiteRT-LM]] ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[Fine-Tuning]].
- Explains the Gallery skills harness: three tools (load skill, run JavaScript, run intent) and constrained decoding restricted to tool calls, which "helps a lot" for the 2B model ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

## Relationships

- Works on [[LiteRT-LM]], [[Google AI Edge Gallery]] and with Google DeepMind on [[FunctionGemma]] ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

## Open Questions

- His two May 2026 talks share most slides; the workshop ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]) adds recipe details missing from the short talk ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]), but still no dataset sizes per function, hyperparameters or LoRA ranks used.
