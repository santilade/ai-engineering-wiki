---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-13-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-15-44.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-46-26.jpg]]"]
related: ["[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[Cormac Brick]]", "[[LiteRT-LM]]", "[[Google AI Edge Gallery]]", "[[Fine-Tuning]]", "[[Small Language Models]]", "[[Open-Weight Models]]", "[[Local Inference]]", "[[Gemini]]", "[[Gemma]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Liquid AI]]", "[[Post-Training]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, llm-models, small-language-models, fine-tuning, google]
aliases: [Function Gemma, FunctionGemma 270M, FunctionGemma Tuning Lab, Function Gemma Tuning Lab, Mobile Actions, Tiny Garden, TinyGarden-270M]
---

A 270M-parameter function-calling model from Google (Google AI Edge with Google DeepMind), published December 2025 and based on Gemma 3 technology. It is meant to be fine-tuned on your own functions and run on device; Google reports it went from 46% to over 90% on eight of ten app-intent functions after synthetic-data fine-tuning ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

## Details

- Slide (vendor figures): 270M parameters; "robust function calling when fine tuned"; fast even on legacy devices, on a Pixel 7 1,916 tokens/s prefill and 142 tokens/s decode. Uses: text-to-function-calling and voice-to-function-calling (for example "Create a calendar event for 2:30 PM tomorrow for cooking") ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-13-36.jpg]]

- **FunctionGemma Tuning Lab**, a Hugging Face Space: (1) prepare the dataset: define tools as a JSON schema and optionally upload a header-less CSV, one row per example, `[User Prompt, Tool Name, Tool Args JSON]`; (2) training and eval; (3) export, optionally to the Hugging Face Hub ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-15-44.jpg]]

- App-intents result: out of the box about 46% on the Gallery's app-intents task (add calendar event, add email...); after fine-tuning on a dataset synthesized with Gemini Flash, over 90% on eight of ten functions, two lower. With a larger model or AICore you would describe the functions in a system prompt instead ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). Recipe details on [[Fine-Tuning#Results]].
- Runs on [[LiteRT-LM]] and in [[Google AI Edge Gallery]] ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- The same result in the long workshop: "40-something percent" to an **86% average** over 10 functions; eight simple functions reached about 93%, two pulled the average down; earlier in the talk "85 to 90%" on Google's internal eval. The fine-tune is called **Mobile Actions**; a second fine-tune, **Tiny Garden** (TinyGarden-270M, 289.0 MB in the Gallery model list), drives a voice-to-function-calling game ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Published as an instruction-tuned (IT) checkpoint on purpose: function calling is taught by instruction tuning, so the model already has a "function calling personality" to fine-tune further. Colab notebooks show how to format datasets and fully fine-tune it ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[Fine-Tuning]].

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-46-26.jpg]]

## Relationships

- Built on Gemma 3 technology; see [[Gemma]] for the family ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Training data generated with [[Gemini]] Flash ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- See also: [[Post-Training]].

## Open Questions

- Training details are partial: Google's notebooks do full fine-tuning and its tiny-model playbook uses low millions to tens of millions of synthetic examples ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]), but the Mobile Actions dataset size, hyperparameters and eval set are not given. Headline framing differs: "over 90% on eight of ten" ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]) vs "86% average" ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]); both are compatible.
- Inference: FunctionGemma probably shares Gemma 3 270M's architecture, which [[Liquid AI]] criticizes for spending 63% of parameters on embeddings ([[2026-04-29 Training Frontier Small Models]]); no source compares FunctionGemma with LFM2.5-350M on BFCL or similar. The Gemma 4 talk does not cover Gemma 3 270M; see [[Gemma#Open Questions]].
