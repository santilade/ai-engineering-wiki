---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-15-44.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]", "[[raw/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai]]", "[[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]"]
related: ["[[2026-04-29 Training Frontier Small Models]]", "[[Post-Training]]", "[[Small Language Models]]", "[[Open-Weight Models]]", "[[Liquid AI]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[LiteRT-LM]]", "[[Cormac Brick]]", "[[Local Inference]]", "[[Gemini]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[LLM-as-Judge]]", "[[Continual Learning]]", "[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Pretraining]]", "[[Gemma]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[Will Brown]]", "[[prime-rl]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Google AI Edge Gallery]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]", "[[GPU Kernels]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[LangChain]]", "[[Self-Hosted Inference]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[Hugging Face]]", "[[2026-06-02 What Lies Beneath the API]]", "[[Modal]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, fine-tuning, post-training, synthetic-data, evals]
aliases: [Finetuning, Fine-tuning, LoRA, QLoRA, Supervised Fine-Tuning, SFT, Task-Specific Fine-Tuning, Synthetic Data Fine-Tuning]
---

Adapting an open-weight model to one task with your own data, usually by supervised fine-tuning (full or with adapters such as LoRA/QLoRA). This page collects practical recipes, data preparation and results; the full lab pipeline (SFT, preference alignment, RL) is on [[Post-Training]] ([[2026-04-29 Training Frontier Small Models]]).

## When to fine-tune

- Narrow beats broad, especially for small models: take a small model from Hugging Face and fine-tune it on your use case, such as one particular function you want called; "the more narrow you can find it or design it the better it is" ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models]].
- Small models are "easy to train and adapt to new data" (slide) ([[2026-04-29 Training Frontier Small Models]]).
- Below about 1B parameters fine-tuning is close to mandatory: "once you get down to like 200 or 100 million parameters, for that model to work, it needs to have a very narrow and focused task"; the alternative is a prebuilt fixed-function model (a VLM, a transcription model) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Fine-tune instead of prompt: with a larger model (or Gemini Nano via AICore) you would describe the app's functions in the system prompt; for a tiny model you train them in. "It's a bit more work than just prompting a larger model, but it does allow you to ... ship something robust in your app at scale" ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Local Inference]].
- Google's size rule (May 2026 workshop): below 500M parameters "you need to fine-tune to get kind of production level reliability"; fine-tuned 100M-500M models are reliable on single tasks such as summarization, transcription or voice-to-action; 2B-4B models (E2B, E4B) are customized with skills or prompting, not fine-tuning ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Skip fine-tuning when a tiny model was already trained for your narrow task (small transcription or pair-wise translation models, Apple FastVLM for scene description) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Train your own when knowledge is a pattern, not a rule ([[Will Brown]], November 2026): preferences, friction, heuristics and trends "live in data", while scripts, skills and procedures "live in code" and can stay in context; the training step comes after workflow discovery, skills, evals and routing ([[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Post-Training#Why a company would post-train its own model]].
- Cost framing: a partner's knowledge-work model for about $300K is "an employee scale investment", the price of hiring one engineer (self-reported) ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

- Narrow beats general for most work (Chris Alexiuk, [[NVIDIA]], July 2026): "most people probably do not need frontier level intelligence for like 90% of their tasks"; pick the one or two things you do and fine-tune for them. Traces kept from an open model in your harness can train a smaller model directly "so you're not spending as much" ([[2026-08-07 Local Models Trust Control Optimization]]).

- After the harness ceiling ([[Vivek Trivedy]], [[LangChain]], July 2026): fine-tune once harness tweaks stop paying, then go back to harness engineering; on a narrow vertical a fine-tuned base model can "reach and then also go beyond frontier performance" (vendor claim, no numbers). It also moves spending from tokens to hardware: "for like very high inference workloads, we find it to be way cheaper just to like run a cluster" ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). See [[Harness Engineering]].

- **Three signals to train** (Benjamin Cowen, [[Modal]], 2026, vendor): evals plateau despite prompt work; you need lower latency or higher throughput than a shared endpoint gives; unit economics do not scale (paying the API more than customers pay you). Not yet if core functionality is still changing or no data has been collected. A team with an agent harness, an eval suite and data already has the hard part; "it's just a matter of time until your product" becomes domain-specific ([[2026-06-02 What Lies Beneath the API]]).

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-07-06.jpg]]

- Domain fine-tunes of open frontier models: [[Harvey]] fine-tunes GLM (Li says "GLM 4.1") for legal work and may move to GLM-5.2; Z.ai says other application companies plan the same to differentiate (2026) ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]).

## Data

- If you also run RL on a task, include similar samples in the SFT data first (cold-start data); missing cold-start data is the usual reason an RL task fails to train on a small model ([[2026-04-29 Training Frontier Small Models]]).
- Synthetic data from a big model: Google generates the training set for a tiny function-calling model with Gemini Flash, then fine-tunes; Google says it has "had a lot of success" deploying tiny models internally this way ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Gemini]].
- Scale of that synthetic data: "low-digit millions or tens of millions depending on how ambitious you want to be", generated by "a much stronger LLM in the cloud", then used to fine-tune an off-the-shelf base such as Gemma 3 270M, then quantized and shipped (Cormac Brick, May 2026) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Behavior can be trained in instead of prompted: Eloquent's text-polishing model was instruction-tuned to take a system prompt listing "your special words" and fix near-matches, fillers and "scratch that" corrections ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Function-calling data format ([[FunctionGemma]] Tuning Lab): the tools as a JSON schema (`{"type": "function", "function": {"name": ..., "description": ..., "parameters": {...}}}`) plus a header-less CSV, one example per row, `[User Prompt, Tool Name, Tool Args JSON]`, for example `"What is the weather in London?", "get_weather", "{""location"": ...}"` ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-15-44.jpg]]
- From your own work: traces from using agents hold prompts and feedback, the raw material for evals and training; routing pairs (did the small model match the big one?) and human decisions captured as decision cards are labelled data "close to" what a training pipeline wants ([[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Continual Learning]].

## Methods (SFT, LoRA, QLoRA)

- Hosted tooling: the FunctionGemma Tuning Lab, a Hugging Face Space, runs the whole loop in three tabs (prepare dataset, training and eval, export to the Hugging Face Hub); Google also uses internal tools ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Deploying the result on device: fine-tuned Transformers checkpoint (safetensors) → LiteRT-Torch export with [[Quantization]] → a `.litertlm` file run by [[LiteRT-LM]] ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- **Full fine-tuning vs LoRA by deployment** (Google, May 2026) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]):
  - Tiny models (270M): full fine-tuning; the Colab notebooks for Gemma 3 270M and FunctionGemma do full fine-tuning.
  - Small models on embedded hardware (a 2B model on a robotics board): "absolutely you should fine-tune [LoRAs] for each of your ... tasks"; [[LiteRT-LM]] keeps the base model loaded and hot-swaps adapters of about 8-100 MB depending on rank. Apple's Foundation Models framework also supports LoRA adapters.
  - Small models on phones (system GenAI): skills or prompting, not fine-tuning.
  - Large corpus (sovereign or enterprise data): start from the PT (pre-trained) checkpoint, not IT, and fully fine-tune, up to 27B.
- **IT vs PT checkpoints**: PT avoids unlearning Google's instruction tuning and lets you set the model's personality; IT is the better start when the capability you want (function calling, for FunctionGemma) is itself taught by instruction tuning ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- QLoRA, specific ranks, learning rates and epochs: still not covered by an ingested source.

- LoRA vs full fine-tuning as hosted products ([[Prime Intellect]] Lab, July 2026): multi-tenant LoRA RL trains an adapter on your environment and serves it from a shared base-weight copy and KV pool with hot-swapped adapters, priced per token with no GPU reservation; full-parameter fine-tuning needs dedicated GPUs and is for large-scale SFT or mid-training, where "you will want to kind of have more than just a LoRA adapter" ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training]].
- SFT data as rollouts: Will Brown argues SFT datasets are really offline rollouts from an environment with a teacher, so generate, filter (rejection sampling) and train in one environment tool instead of exporting and reformatting files ([[2026-07-13 Modern Post-Training Deep Dive]]).

- Training-stack bugs matter: [[Unsloth]]'s gradient accumulation fix (the loss was computed incorrectly across accumulation steps) raised accuracy 1-3% and went into Hugging Face's and others' trainers; gradient checkpointing cuts memory about 70% for 10-15% slower training; Unsloth and Snowflake made 500K-context fine-tuning work, all software changes (self-reported) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[GPU Kernels]].
- Pruning layers instead of quantizing needs further training (QAT or more fine-tuning) so the remaining weights absorb the knowledge; post-training quantization does not ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Quantization]].

- QLoRA made fine-tuning possible on the free Colab T4; [[Hugging Face]]'s TRL and bitsandbytes run even GRPO on very little VRAM (Merve Noyan, August 2026) ([[2026-08-07 Compression at the Edge]]).

- Fine-tuning by a coding agent: "Fine-tune Qwen3-0.6B on the dataset open-r1/codeforces-cots" as one prompt to Claude Code with Hugging Face skills, which runs SFT, DPO or GRPO on Hugging Face Jobs (blog, December 2025; an [[Unsloth]] variant in February 2026); the video description reports 35% on LiveCodeBench ([[2026-05-21 Your Coding Agent Should Do AI System Engineering]]).

## Distillation

- Roboflow's general-to-specific flow (Joseph Nelson, July 2026): deployed models usually face "an object in your fridge", not "any object" ([[2026-07-11 State of the Union Why Local Why Now]]):
  1. Several large models (Segment Anything 3 and others) each label the raw data in an auto-labeling pipeline.
  2. [[LLM-as-Judge]] keeps labels with enough consensus, giving a specialized dataset.
  3. Train a small specific model on it and deploy that. MBARI runs the result on a deep-sea submarine in real time and to speed up post-processing of footage.
- Do not fine-tune the generalist itself: fine-tuning SAM 3 loses its open-vocabulary ability, the thing that makes it good; for a fixed class list, drop SAM's large encoder and train a smaller specialized detector (a DETR-family model, name unclear in the captions) for speed and accuracy ([[2026-07-11 State of the Union Why Local Why Now]]).
- Frontier-to-open bootstrapping is the same pattern for language: use "monster frontier models to bootstrap ... a more efficient setup that runs on open source" (Alex Cheema) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Inference: the Google recipe above (Gemini Flash synthetic data for a 270M model) is a language version of the same flow, minus the consensus judge.
- Loss choice: logit distillation uses KL divergence against the teacher's token distribution rather than cross-entropy on text ([[2026-05-04 Training an LLM From Scratch Locally]]).

- Topic coverage in distillation: distilling only one domain makes the student "very dumb" elsewhere; [[Daniel Han]]'s fix is many diverse teacher calls, sampling widely (for example about 1% of a pretraining-scale prompt pool) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

- From your own good traces (Trivedy): if GLM 5.2 does a task well, collect its good traces into a dataset and fine-tune a 9B or 13B model "to like mimic behavior" (distillation, SFT); trace mining is how that data is found ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).

- Bootstrapping with a shadow (Eugene Cheah, Featherless AI, October 2026, slide): start on a frontier model, collect then fine-tune, split the traffic while measuring quality, then cut over but keep a small percent on the large model to build the next round's dataset, so the specialized model rides the frontier's progress. Check the frontier lab's terms of service first. AT&T's OTel models (27B and 7B for different call-center tiers, classifier-triggered escalation) and Shopify's model for its proprietary store-configuration language are his examples; "models age. A 2.0 means fine-tuning is a recurring cost" ([[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]).
- Method vs evals (Cheah): customers mostly use SFT, since finance has no RL environments; keep a smaller golden-trace set and weight it more heavily; his prompt-tuned Qwen 27B beat most 27B fine-tunes on a Jev-style classification benchmark, so "what's your evals" matters more than the tuning method ([[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]).

- Companies distill mid-size models into very small ones for jobs like reranking that need no LLM output, "cutting like millions of costs" (Noyan, anecdotal) ([[2026-08-07 Compression at the Edge]]). Quantization-aware distillation (QAD) is the recovery step for quantized models under about 20B ([[Quantization#Number formats and hardware]]).

## Why fine-tuning as a service stalled

- Panel answer to a swyx tweet (July 2026): model customization is a hard problem, and it needs models you can legally and practically hack on, which is why [[NVIDIA]] publishes Nemotron's data, weights and recipes ([[2026-07-11 State of the Union Why Local Why Now]]).
- Users do not want to run the process: "what the end user cares about is does it solve my use case and can it do so within my budget", with fine-tuning abstracted away; Roboflow sells a platform and recipes plus forward-deployed engineers who do it for you ([[2026-07-11 State of the Union Why Local Why Now]]).
- [[Ahmad Osman]]'s argument for local fine-tuning: cloud providers train on everyone's average feedback, while a business's specialized models need its own traces, so continual weight updates "need to happen locally" ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Continual Learning]].
- [[Will Brown]] (November 2026) makes the same argument from the vendor side: frontier models learn a domain through a "game of telephone" of expert networks and environment vendors, while a company can train on its own experts' corrections directly; he reports demand for this "growing month after month" (self-reported) ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

## Results

- [[FunctionGemma]] (270M) on an app-intents task (add calendar event, add email...): about 46% out of the box ("I think 46% or something like that"), over 90% on eight of ten functions after fine-tuning on Gemini Flash synthetic data, two functions lower (vendor-reported, May 2026) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
  - Same result in the long workshop: "40-something percent" to an 86% average over 10 functions, about 93% on the eight simple ones ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Typical gain: "fine-tuning is between 20 and 40 points on the eval" for tiny models, so at 200-270M parameters it "is essential for most things" (Google's experience, vendor-reported) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Google AI Edge Eloquent: an ASR engine and a text-polishing engine, each a few hundred million parameters on Gemma 3 technology, chained into an offline transcription app with a personal dictionary; presented as "a proof of life example" that fine-tuned tiny models work in production ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Liquid AI's own post-training numbers are on [[Post-Training]] ([[2026-04-29 Training Frontier Small Models]]).
- Airbnb (November 2026, via [[Ahmad Osman]]): fine-tuned Gemma4-E2B (2.3B) for pricing-policy classification, F1 0.563 to 0.902 on 10,000 held-out examples at 35 ms median on one RTX PRO 6000, frontier-like quality at "1% of the cost". Osman's recipe: traces from frontier-model agents, an eval pipeline, a synthetic data pipeline, then RL a small model ([[2026-11-21 What Runs Where Local AI in Production]]).

- Adopters cited second-hand (2026): Intercom beating its frontier API at "1/5 the cost" (talk) or one tenth (video description); Pinterest "orders of magnitude"; a Clément Delangue tweet lists Pinterest, Airbnb, Notion, Cursor and Intercom as training open models in-house ([[2026-06-02 What Lies Beneath the API]]). No numbers shown.

## Related Ideas

- [[Post-Training]], [[Small Language Models]], [[Open-Weight Models]].
- [[Local Inference]]: fine-tuned tiny models are the "in-app GenAI" option next to system models such as Gemini Nano ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- [[Pretraining]]: training the base model from scratch, the alternative to adapting an existing one.
- See also: [[Self-Hosted Inference]].

## Open Questions

- No source yet gives hyperparameters or a LoRA rank used in practice (the July 2026 Unsloth seminar does not either ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]])). Google now gives data scale (low millions to tens of millions of synthetic examples), method (full fine-tuning for tiny models, LoRA for embedded 2B) and typical gains (+20-40 eval points) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]), but not per-task dataset sizes or the eval sets behind FunctionGemma's 46% → 86-90% ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Narrow SFT on tiny models works per both sources so far, but Liquid AI argues distilled small models such as Gemma 3 270M are weak bases ([[2026-04-29 Training Frontier Small Models]]), while Google fine-tunes a Gemma 3-based 270M model to over 90% ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). No source compares base models for the same fine-tune.

- Intercom's saving is reported three ways: 1/5 the cost (Cowen's talk), one tenth (its description) and about $250K/month (Superlinked slide) ([[2026-06-02 What Lies Beneath the API]]; [[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). No primary source.
