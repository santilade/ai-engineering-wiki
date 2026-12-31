---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-06-22.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-07-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-09-58.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-27-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-34-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-38-36.jpg]]"]
related: ["[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[LiteRT-LM]]", "[[FunctionGemma]]", "[[Cormac Brick]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Local Inference]]", "[[Harness Engineering]]", "[[Gemini]]", "[[Gemma]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Structured Outputs]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Small Language Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, on-device, agent-skills, google]
aliases: [AI Edge Gallery, Gallery app, Google AI Edge Gallery app]
---

Google's app for iOS and Android that runs LLMs locally: chat, image questions, audio transcription, example tiny models, third-party models (such as Qwen or Phi) and, since May 2026, agent skills on Gemma 4 E2B and E4B. It uses AICore's Gemma model when available, and the Android app is open source and built on [[LiteRT-LM]] ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

## Details

- Features: AI Chat, Ask Image, Audio Scribe, Agent Skills, app intents (the [[FunctionGemma]] example), model loading to test on-device performance; "System GenAI" uses AICore when available ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-06-22.jpg]]

### Agent skills harness

- "Built just using a prompt": the app's system prompt plus each skill's description; full skill details load on demand through a `load skill` tool call; skills may include JavaScript that a show-JS tool renders in the app (a Google Maps view, the "restaurant roulette" wheel) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Agent Skills]] and [[Progressive Disclosure]].

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-07-04.jpg]]

- Creating skills: instructions and examples live in the gallery repo on GitHub (`google-ai-edge/gallery`, `skills/README.md`); Google's team wrote about 80 skills with coding agents and tests them on a phone over ADB; skills load from a URL via the "..." menu, and the community shares them in GitHub discussions ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-09-58.jpg]]

- Limits as of May 2026 (4B model): about eight skills enabled by default, chosen "reasonably well"; sequential skills across turns are robust, several skills inside one answer "works sometimes" ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Internals (workshop): the orchestrator holds a skill registry and three predefined tools, `load_skill`, `run_js` and run intent (Android native intents); the tool response to `load_skill` is the `SKILL.md` contents, then `run_js` runs the skill's script and the app renders a webview ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-27-04.jpg]]

- Skill folder: `SKILL.md` plus `scripts/` (index.html, index.js) and `assets/`; frontmatter can set `metadata: require-secret: true` so the app prompts the user for an API key ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-34-04.jpg]]

- Reliability: constrained decoding is applied only during tool calls and restricted to the declared tools, which "helps a lot" for the 2B model ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[Structured Outputs]].
- Demos run on Gemma 4 E4B; E2B works with "simpler skills, fewer skills". Explicit prompts can chain several skills in one turn. Gemma got no training for this skill pattern ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Benchmarking: load any `.litertlm` file from Hugging Face and read prefill and decode stats under each chat ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Community skills are posted to GitHub discussions and the best become featured skills; the Android app has been out since mid-2025, iOS since January 2026 ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-38-36.jpg]]

## Relationships

- Reference app for [[LiteRT-LM]]; iOS source to follow with the Swift API ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- [[Cormac Brick]]'s team builds it ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- See also: [[Fine-Tuning]], [[Open-Weight Models]], [[Small Language Models]].

## Open Questions

- No eval numbers for skill selection accuracy on device in either talk ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]; [[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
