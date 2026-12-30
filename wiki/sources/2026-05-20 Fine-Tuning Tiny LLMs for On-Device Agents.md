---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-00-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-01-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-02-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-03-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-03-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-06-22.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-07-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-09-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-10-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-11-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-12-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-13-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-15-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-16-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-16-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-17-30.jpg]]"]
related: ["[[Cormac Brick]]", "[[LiteRT-LM]]", "[[FunctionGemma]]", "[[Google AI Edge Gallery]]", "[[Gemini]]", "[[Fine-Tuning]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Post-Training]]", "[[Self-Hosted Inference]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Harness Engineering]]", "[[Maxime Labonne]]", "[[Liquid AI]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, on-device, small-language-models, fine-tuning, agent-skills, google]
aliases: [From 46% to 90%, Fine-Tuning Tiny LLMs for On-Device Agents, TLMs Tiny LLMs and Agents on Edge Devices, Cormac Brick On-Device Talk]
---

A 21-minute talk by [[Cormac Brick]] (Principal Engineer, Google AI Edge) at AI Engineer Europe 2026 (posted 2026-05-20), slide title "TLMs: Tiny LLMs and Agents on Edge Devices". It splits on-device AI into **system GenAI** (Gemini Nano via AICore, preinstalled, 2B-4B small language models) and **in-app GenAI** (tiny LLMs of 100M-1B shipped inside the app on [[LiteRT-LM]]), shows an on-device agent-skills harness on Gemma 4 in the [[Google AI Edge Gallery]] app, and reports that fine-tuning the 270M [[FunctionGemma]] on a synthetic dataset raised app-intent function calling from 46% to over 90% on eight of ten functions ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). Video: https://www.youtube.com/watch?v=-TiET_K-E_g

All numbers are Google's own (vendor-reported); none is independently checked.

Overlap: this is the short version of Brick's 81-minute workshop [[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]], which shares most slides (same deck title) and adds the Gemma 4 E4B speed table, the skills harness internals, the NPU path, synthetic-data scale, eval gains and LoRA guidance.

## Key Points

### Why on-device, and the Google AI Edge stack

- Motivations (01:25): latency, privacy, offline use, reliability and cost savings ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). See [[Local Inference]].
- Stack slide "Google AI Edge" (01:37): Your App → MediaPipe → LiteRT-LM → LiteRT (formerly TensorFlow Lite) → CPU / GPU / NPU. LiteRT-LM is the LLM layer "you can integrate with your app", where the developer downloads or ships the model with the app; LiteRT is the cross-framework runtime under both LiteRT-LM and MediaPipe; the developer chooses the backend per platform ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-01-36.jpg]]

- "Trusted at scale" slide (02:18): 100,000+ Android apps, 2.7 billion+ devices, 1 trillion+ average daily interpreter invocations in Android; a version of the LiteRT runtime is built into Android OS (vendor figures) ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-02-18.jpg]]

### System GenAI vs in-app GenAI

- System-level GenAI (03:01) is preinstalled with the OS: Gemini Nano via AICore (example: the summarization API on Android), and Apple Intelligence Writing Tools on iOS. For an app developer it is the first choice when it covers the use case: highly optimized, and "your app doesn't get any bigger" ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).
- Gemini Nano's base models are Gemma 4 E2B and E4B (03:40) ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). See [[Gemini]].
- In-app GenAI (04:03) runs on LiteRT-LM, loaded with your app "or even your web page", for a specific, highly customized or "boutique" task; it gives full customization and reach (smaller models run on more devices) at the cost of "definitely more work" ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).
- Slide "System vs In-app GenAI": System GenAI is most capable, highly optimized, preloaded, **SLMs 2B-4B**; In-app GenAI is customized to tasks, loaded with app or webpage, customization and reach, **TLMs 100M-1B**. He defines tiny LLMs as "LLMs that are smaller than a billion parameters" (00:15). The wrap-up slide (17:30) puts it as system GenAI on "'Large' (>1B) on-device foundation models built deeply into the system", in-app GenAI on "small models for greater reach, low-power consumption, and continuous use within individual applications" ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). See [[Small Language Models]].

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-03-40.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-03-00.jpg]]

### Agent skills on device (Google AI Edge Gallery)

- Google AI Edge Gallery (05:06) is Google's iOS and Android app for running LLMs locally: AI Chat, Ask Image, Audio Scribe, Agent Skills, example tiny models and third-party models such as Qwen or Phi, so you can "get a feel for how it performs on device". When AICore is on the device, it uses AICore to provide the Gemma model. The Android app is open source and built on LiteRT-LM, so it doubles as reference code ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). See [[Google AI Edge Gallery]].

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-06-22.jpg]]

- Demo (07:00): a "restaurant roulette" skill on Gemma 4 picks a restaurant and spins a custom JavaScript roulette wheel, built with "a simple agent harness on top of Gemma 4" in "a few lines of code or a few lines of the right vibe coding prompt" ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-07-04.jpg]]

- How the harness works ([07:41](https://www.youtube.com/watch?v=-TiET_K-E_g&t=461s)): it is "built just using a prompt". The app's own system prompt plus the skill descriptions go into the prompt, so the model knows which skills exist without seeing their functions and details, which load on demand through a `load skill` tool call. Example: "show us the location of the Google office" → the model picks the map skill → loads it → the tool responds → it calls a show-JS tool to render a Google Maps JavaScript UI in the app. Skills can carry simple JavaScript that the app runs as part of the skill ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). See [[Agent Skills]] and [[Progressive Disclosure]].
- Writing skills with skills (09:14): his team wrote "about 80 skills" with Gemini CLI or a coding agent, using a prompt with context (the Gallery skills README and examples on GitHub), a spec and a debug step; Gemini CLI has an ADB skill, so the agent can install and test the skill on a phone over ADB. Slide example: a "Read it Later" offline archiver whose multi-step tool flow is on-device vision classification, a keyless Wikipedia API fetch, and a local HTML or text file saved to Downloads. Skills load into the app from a URL (for example your own GitHub) via the "..." menu, and the community shares them in the GitHub discussions; skills had been out "since last Thursday" ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-09-58.jpg]]

- Limits (Q&A, [17:55](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1075s)): on the 4B model the app enables about eight skills by default and the model chooses among them "reasonably well". Skill after skill across turns of one conversation (Wikipedia fact, then Google Maps) "works really robustly"; calling several skills inside a single answer "works sometimes" and is still being worked on. They had used the model for 2-3 weeks, public for about one week ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

### LiteRT-LM runtime

- Slide "LiteRT-LM: Access powerful LLMs on Android, Chrome, and iOS" (10:28): open source, fast (CPU, GPU, NPU), multiple platforms; https://github.com/google-ai-edge/LiteRT-LM. Diagram: apps (Chrome, Google Home, Gboard, Meet, "Your App") on top of LiteRT-LM, which has cross-platform APIs (C++/C, Java, Swift, JavaScript), an LLM pipeline component (tokenizer, multi-modality, multi-session, file loader) and LLM model execution, reading one LLM file. C++ and Java are on GitHub; Swift and JavaScript APIs are "coming soon", and the iOS Gallery app will be open-sourced with the Swift API ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). See [[LiteRT-LM]].
- Models run in the `.litertlm` format, "a single file that packages everything we need to know about the model in order to be able to run it", including the tokenizer (10:28, 19:28). For plain LLMs it replaces the `.task` file (a transition made "last year"); `.task` files stay for MediaPipe tasks that bundle more than an LLM, such as face mesh ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).
- Supports Gemma 4 on all these devices and "loads of other models" (11:16) ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-10-28.jpg]]

### From Hugging Face to the edge

- Pipeline slide "HuggingFace TLM to Edge" (11:29): **Transformers** (PyTorch SLMs with safetensors hosted on Hugging Face; prebuilt or fine-tune) → **LiteRT-Torch** (PyTorch-native optimization, LiteRT optimization, [[Quantization]]) → **LiteRT-LM** (cross-platform accelerator inference; edge-optimized LLM pipeline with advanced features such as function calling and constrained decoding) → **Deployment** (showcase in AI Edge Gallery, production with LiteRT-LM). A desktop reference version of LiteRT-LM lets you try a model before loading it on a phone ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).
- Inference: "FC, CD" on the slide most likely means function calling and constrained decoding; the talk does not expand them.

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-11-28.jpg]]

- Small models need a narrow task (11:29–12:31): pick either a fixed-function model (a vision language model, a transcription model; some prebuilt on Google's Hugging Face page) or fine-tune, because "once you get down to like 200 or 100 million parameters, for that model to work, it needs to have a very narrow and focused task"; Google has "had a lot of success" deploying such models internally by fine-tuning on synthetic data ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]). See [[Fine-Tuning]].
- Export and inference commands (slide, 12:32) ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]):

```
litert-torch export_hf --model=Qwen/Qwen3-0.6B \
    --output_dir=/tmp/qwen3_0p6

litert-lm run \
   /tmp/qwen3_0p6/model.litertlm \
   --backend gpu
```

- The same slide's right side: Apple's FastVLM, a 500M-parameter vision language model, running on a Qualcomm NPU through the LiteRT stack's NPU path, "really quick cuz it's using hardware acceleration" ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-12-32.jpg]]

### FunctionGemma: 46% to over 90%

- [[FunctionGemma]] (13:19), published with Google DeepMind in December 2025 and based on Gemma 3 technology. Slide: 270M parameters; robust function calling when fine-tuned; fast even on legacy devices, on a Pixel 7 **1,916 tokens/s prefill and 142 tokens/s decode** (vendor figures; quantization and backend not stated). Uses: text-to-function-calling and voice-to-function-calling; the slide demo turns "Create a calendar event for 2:30 PM tomorrow for cooking" into an action ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-13-36.jpg]]

- FunctionGemma Tuning Lab (14:08), a Hugging Face Space, slide: three tabs, 1. Preparing Dataset, 2. Training & Eval, 3. Export (optionally push to the Hub after signing in with Hugging Face). Step 1 defines the tools as a JSON schema (`{"type": "function", "function": {"name": "search_knowledge_base", ...}}`); step 2 optionally uploads a CSV with no header, one row per example in the format `[User Prompt, Tool Name, Tool Args JSON]`, for example `"What is the weather in London?", "get_weather", "{""location"": ...}"`, to replace the default dataset ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-15-44.jpg]]

- The result ([14:35](https://www.youtube.com/watch?v=-TiET_K-E_g&t=875s)): the Gallery's "app intents" example (add a calendar event, add an email and the like) scored "I think 46% or something like that" with FunctionGemma out of the box. Instead of describing the app functions in a system prompt, which is what you do with a larger model or with AICore, they generated a synthetic dataset with Gemini Flash, uploaded it to the Tuning Lab (or Google's internal tools) and fine-tuned: success went to "over 90% for eight of the 10 functions", with two functions lower. "It's a bit more work than just prompting a larger model, but it does allow you to kind of ship something robust in your app at scale" ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).
- Not given: dataset size, number of synthetic examples per function, training method (full or LoRA), hyperparameters, the eval set, or the scores of the two weaker functions ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

### Eloquent: chained tiny models in production

- Google AI Edge Eloquent (16:01) is an offline transcription app with personalization: dictation history (original with fillers struck through next to the polished text), usage stats, custom dictionaries and a Gmail and Calendar integration that locally extracts vocabulary for your dictionary. iOS only, not yet in Europe ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).
- Architecture slide "On-Device First" (16:30): mic input → **ASR engine** (speech to text) → **text polishing engine** (fix spelling, filler-word removal, false-start correction, grammar correction) → Eloquent UI. A personal dictionary (names, jargon) fed by personal context (Gmail) and manual dictionaries passes relevant terms to the polishing engine. Both engines are built on Gemma 3 technology and are "only a few hundred million parameters" each, "but chained together they can create a really compelling offline transcription service"; fully offline by default, with optional Gemini-enhanced polishing. He presents it as "a proof of life example" that fine-tuned tiny models work in production ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-16-30.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-16-12.jpg]]

### Wrap-up and performance data

- Takeaway: system GenAI or in-app GenAI, by task (17:30) ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).
- For CPU/GPU/NPU performance he points to a colleague's talk the next day and to the Gemma LiteRT-LM model card, which Google updates "whenever we have new performance numbers on new platforms" (20:00) ([[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-17-30.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-00-40.jpg]]

## Entities

- [[Cormac Brick]]: speaker; Principal Engineer and tech lead on the Google AI Edge stack.
- [[LiteRT-LM]]: Google's open-source on-device LLM runtime (with LiteRT, LiteRT-Torch, the `.litertlm` format).
- [[FunctionGemma]]: 270M function-calling model and its Tuning Lab.
- [[Google AI Edge Gallery]]: the on-device demo app with the agent-skills harness.
- [[Gemini]]: Gemini Nano via AICore (system GenAI); Gemini Flash generated the synthetic fine-tuning data; Gemini CLI writes skills.
- [[Gemma]]: Gemma 4 E2B/E4B and Gemma 3 (architecture in [[2026-04-27 Gemma 4 Deep Dive]]); Qwen3-0.6B is tracked on [[Open-Weight Models]].
- Passing mentions: MediaPipe, AICore, Apple Intelligence, Apple FastVLM, Qualcomm NPU, Phi, Hugging Face, Pixel 7, ADB, Google AI Edge Eloquent.

## Concepts

- [[Fine-Tuning]]: the FunctionGemma synthetic-data recipe and its before/after numbers.
- [[Small Language Models]]: the SLM (2B-4B) vs TLM (100M-1B) split; narrow tasks for tiny models.
- [[Local Inference]]: motivations, system vs in-app GenAI, LiteRT-LM, device speeds.
- [[Agent Skills]] and [[Progressive Disclosure]]: an on-device skills harness with `load skill` on demand.
- [[Quantization]]: one step of the LiteRT-Torch export.
- [[Open-Weight Models]]: Gemma 4 and Gemma 3 derived models.
- [[Harness Engineering]]: the "really simple" prompt-based harness and its multi-skill limit.

## Notable Quotes

- "Once you get down to like 200 or 100 million parameters, for that model to work, it needs to have a very narrow and focused task." (12:01)
- "It's a bit more work than just prompting a larger model, but it does allow you to kind of ship something robust in your app at scale." (15:10)
- "You can use skills to write skills." (09:14)
- "Both each of these models are only a few hundred million parameters, but chained together they can create a really compelling offline ... transcription service." (16:30)

## Transcript Corrections

- 01:37, 04:03, 05:58, 10:28, 11:29, 19:26 "lighter TLM", "lighter TLN", "lighter GLM", "lighter or TLM", "Light or TLM" → "LiteRT-LM" (slides)
- 01:37, 02:18 "lighter T" → "LiteRT" (slide "LiteRT (FKA TensorFlow Lite)")
- 11:29 "lighter or T torch" → "LiteRT-Torch" (slide)
- 00:15, 03:01, 05:33 "AI core", "AI Core" → "AICore" (slide "uses AICore when available")
- 04:03 "App Gen AP Gen AI" → "in-app GenAI" (slide)
- 11:16 "Java 4" (twice) → "Gemma 4" (context: Gemma 4 is the model on every surrounding slide)
- 05:33 "quan or phi" → "Qwen or Phi" (Inference: context; third-party model families)
- 12:32 "quant 0.6 model" → "Qwen3-0.6B model" (slide command)
- 12:32 "Apple's fast VLM" → "Apple's FastVLM" (slide "AppleFastVLM on NPU")
- 13:19, 14:08 "function journal", "function Gemma" → "FunctionGemma" (slide)
- 14:35 "40 6%" → "46%" (description)
- 15:10 "We use flash" → "we use [Gemini] Flash" (Inference: context, a Google team generating data)
- 15:10 "a bit lower in their kind of ACs" → "a bit lower in their accuracies" (Inference: context)
- 09:14 "Gemini CLI or code coach" → "Gemini CLI or Claude Code" (Inference: context, a second coding agent; unconfirmed)
- 18:25 "using a Wikipedia scale" → "using a Wikipedia skill" (context)
- 19:28 "dot task file" → "`.task` file" (context: MediaPipe task bundle)
- 20:00 "Gemma light or TLM model card" → "Gemma LiteRT-LM model card" (context)
- 16:01 "Eloquent" kept; slide spells "Google AI Edge Eloquent"

## Open Questions

- The 46% → 90% result has no recipe details here; the workshop adds that Google's notebooks do full fine-tuning on low millions to tens of millions of synthetic examples and restates the result as "40-something" to an 86% average (about 93% on eight simple functions) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). Epochs, hyperparameters and the eval set remain unstated.
- Does the distilled-small-model critique apply here? [[Maxime Labonne]] ([[Liquid AI]]) argues Gemma 3 270M spends 63% of its parameters on embeddings and is a scaled-down big model ([[2026-04-29 Training Frontier Small Models]]); Brick reports a Gemma 3-based 270M model reaching over 90% after fine-tuning. Inference: FunctionGemma likely shares Gemma 3 270M's architecture; neither source tests the other's claim.
- Speed numbers are not comparable across sources: FunctionGemma 270M on a Pixel 7 (1,916 / 142 tok/s, runtime settings unstated) vs LFM2.5-350M on a Snapdragon 8 Gen 4 with llama.cpp 4-bit (1,286 / 188 tok/s) ([[2026-04-29 Training Frontier Small Models]]).
- Q&A at 20:00 asks about performance "On TPU? CPU?" [?]; probably NPU, unanswered in the talk.
