---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-02-42.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-13-50.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-25-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]"]
related: ["[[Self-Hosted Inference]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[Quantization]]", "[[Model Routing]]", "[[Factory Benchmarks]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Together AI]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Small Language Models]]", "[[Liquid AI]]", "[[Local Inference]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[LiteRT-LM]]", "[[Google AI Edge Gallery]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[Cassidy Hardin]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[prime-rl]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, llm-models]
aliases: [Open Models, Open-Source Models, Open Weights, Open-Weights Models, Open Source LLMs, GLM, GLM 5.1, GLM 5.3, Qwen, Qwen3.5, Granite, "GLM 5.2"]
---

Models whose weights are published, so anyone can serve them on their own or rented GPUs ([[Self-Hosted Inference]]). This page tracks the landscape (GLM, Qwen, Gemma, Llama, DeepSeek, Kimi...), how they compare with frontier APIs on real work, licensing and provenance questions, and how teams evaluate them. First evidence in the wiki is from coding: [[Revolut]] made GLM its default coding model ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Models

### GLM

- Revolut is "a big fan of GLM for coding": it started self-hosting GLM 5.1 in April 2026 and serves GLM 5.3, "about 800 billion parameters", to ~2,000 engineers on 56 B200s ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- GLM is text-only; Revolut routes image work to a vision model rather than trade down to a weaker multimodal one ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- GLM 5.3 fits on tensor-parallel 4 (TP4), but TP8 leaves more room for KV cache ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Other sources: [[Warp]]'s router sends database migrations to GLM 5.2 and found "UI tasks are really well done with GLM" ([[2026-09-27 Building Self-Improving Agent Software Factories]]); on one WarpBench run glm 5.3 flash scored 0.93 correctness at $1.99 per trial, next to gpt-5.6-sol (high) at 0.95 ([[2026-11-30 Warp Factories Talk]]); Factory lists "better default models (GLM 5.2)" as a cost lever ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

- GLM 5.2 is "Opus level" in Alex Cheema's view and ran on a desk-side DGX Station at the July 2026 Local AI Summit ([[2026-07-11 State of the Union Why Local Why Now]]).

- RL on GLM-5 ([[Prime Intellect]], self-reported, July 2026): one [[prime-rl]] step on 28 nodes in under 5 minutes for long-horizon coding at 131K context, a 1,000-step run in 3 days for about $50K at rental prices ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training#Asynchronous RL]].

- GLM 5.2 (as of June 2026): Han says its release "shocked the world" by showing open models had not died; it sits on the Arena cost-quality Pareto front, quantizes well (1-bit dynamic GGUF 86% smaller than 1.5 TB), and its report describes an RL "anti-hack" module ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Reward Hacking#Reward hacking in RL training]].

### Other families

- Timeline from the July 2026 Local AI Summit panel ([[2026-07-11 State of the Union Why Local Why Now]]):
  - Llama: the first time "I can actually download this intelligence" (Matthew Berman); Llama 2 on an RTX 4090 (Ahmad Osman); Llama 405B, "the first really big open source model", closed much of the gap with frontier models but ran at about 2 tok/s locally because it is dense.
  - DeepSeek V3 and R1: a massive sparse model at decent local speed on a Mac Studio or DGX Spark.
  - Qwen: Qwen 3.5 4B on an iPhone is "basically the same quality" as GPT-4o (Alex Cheema, no benchmark); Qwen 3.5 and Qwen 3.6 27B run "with excellent performance" on RTX 3090s (Ahmad Osman).
  - Nemotron ([[NVIDIA]]): released with data, weights and training recipes all open so it can be customized; Nemotron 3 Ultra (550B) runs on four DGX Sparks at 30 tok/s.
- Kimi and Qwen appear as routing targets in Warp's router demo (scaffolding to Kimi; release notes, runbooks and API docs to Qwen) ([[2026-09-27 Building Self-Improving Agent Software Factories]]). No ingested source in this line covers them in depth yet.

### Small open models

- Smallest members of the big families (April 2026): [[Gemma]] 3 270M and Gemma 3 1B IT (Google), Qwen3.5-0.8B (Alibaba), Granite-4.0-350M and Granite-4.0-H-350M (IBM), and [[Liquid AI]]'s LFM2 and LFM2.5 (350M to 24B) ([[2026-04-29 Training Frontier Small Models]]).
- Liquid AI argues the Gemma and Qwen small models are distilled, scaled-down versions of their big siblings, with 63% (Gemma 3 270M) and 29% (Qwen3.5-0.8B) of parameters in the embedding layer, and that Qwen3.5-0.8B doom-loops in reasoning mode over 50% of the time (vendor claims about competitors) ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models]].

- Consumer-GPU favourites (Han, July 2026): Qwen 3.6 35B and 27B, Gemma 26B and GLM 4.7 Flash; their weak point is tool calling, where they loop ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Small Language Models]].

### Gemma

Google DeepMind's open family now has its own page, [[Gemma]] (versions, architecture, benchmarks, licensing, deployment). In brief:

- Gemma 4 (early April 2026, Apache 2.0): E2B and E4B on-device models with per-layer embeddings, a 26B A4B mixture of experts and a 31B dense model; Google reports 1452 and 1441 Arena AI scores for the two large ones, in the top six open models next to much larger GLM, Kimi and Qwen models (vendor-reported) ([[2026-04-27 Gemma 4 Deep Dive]]).
- Gemma 4 E2B and E4B are the base models of Gemini Nano on Android and run agent skills on device in [[Google AI Edge Gallery]]; [[FunctionGemma]] and the Google AI Edge Eloquent models derive from Gemma 3 ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Other small open models run the same way on [[LiteRT-LM]]: Qwen3-0.6B exported from Hugging Face, Apple FastVLM (500M) on a Qualcomm NPU, Qwen and Phi in the Gallery app ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

## Open versus frontier

- Revolut's split: "open source as priority", "frontier as exception" for tasks GPT or Claude do best; it reports 60-70% faster coding and lead time after moving to self-hosted GLM, at 1/10 of the frontier bill (self-reported, correlation over time) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-02-42.jpg]]

- Bootstrap open from frontier: Alex Cheema expects 2026-2027 to see "monster frontier models" used "to bootstrap ... a more efficient setup that runs on open source", which is how many open models were built and is "proving to be ... quite hard to stop" ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Fine-Tuning#Distillation]].
- Advocacy: Joseph Nelson warns that "the importance of open models is becoming increasingly in question"; "if you think local AI is important, then you think open source AI is important" ([[2026-07-11 State of the Union Why Local Why Now]]).
- Open as a training base ([[Will Brown]], [[Prime Intellect]], November 2026): "the open models are good enough that you can get them to be much better and also much more personalized" by training on your domain, harness and environment; his routing slide puts "your trained model (fast, cheap, fits the work)" beside "a smaller open model (fast, cheap)" and "a frontier model (slow, expensive)", and the company's own checkpoints sit next to frontier and open models in his "types of learning" ([[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Post-Training]].

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-13-50.jpg]]

- The gap in months ([[Daniel Han]], July 2026): Artificial Analysis and WeirdML both show open models behind closed ones. After o1-preview came an "open source drought" of six to eight months while open labs could not reproduce reasoning; DeepSeek R1 (GRPO) closed it again, and with GLM 5.2 Han puts open models about four months behind; a trend extrapolation (blog.doubleword.ai) has them catching up by December 2026 ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-25-44.jpg]]

- Distillation is part of how open labs catch up: frontier traces plus RL to reconstruct reasoning; Han expects the gap to widen to about eight months without it, then close again as labs innovate ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Post-Training#Distillation]].
- "The Harness (tool) is everything, NOT the model anymore": Han argues open and closed models are now "generally the same" and the experience depends on the harness and on who serves the model ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Harness Engineering]].

## Provenance, licensing and compliance

- Chinese-origin weights: Revolut argues the risk is the model maker's hosted endpoint, not the weights; served on US infrastructure the data never goes to China, which satisfied an EU bank's compliance ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Licensing: Gemma 4 moved to Apache 2.0 to make it easier to adopt from testing to deployment ([[2026-04-27 Gemma 4 Deep Dive]]). Terms of other specific models: not covered yet.

## Evaluating open models

- Private benchmarks on your own tasks are how Warp found where GLM is good enough ([[2026-11-30 Warp Factories Talk]]). See [[Factory Benchmarks]].

- Open small models on device (May 2026): Google's LiteRT-Torch examples convert Llama, Qwen, Phi, DeepSeek, SmolLM, OpenELM, Moonshine and Gemma variants for the edge, and Google AI Edge Gallery runs third-party `.litertlm` models such as Qwen2.5-1.5B-Instruct ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[LiteRT-LM]].

- Check the provider, not only the model: OpenRouter's daily runs show the same open model scoring very differently by provider (GLM 5.2 on τ²-Bench Airline from 76.4% at io.net to 62.4% at DeepInfra; DeepSeek V4 Pro similarly), so "before you use the open source model please check the accuracy"; bad providers, not the weights, give open models "a bad name" ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]

- Launch bugs: [[Unsloth]] reports fixing bugs in nearly every major open release (chat templates, BOS/EOS tokens, RoPE, activations, precision, tool calling) and pushing fixes upstream; enterprises often wait about a week after a release for such fixes, which Han discourages because bugs only surface at scale ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

## Related Ideas

- [[Self-Hosted Inference]], [[Quantization]], [[Model Routing]], [[Gemma]].

## Open Questions

- Gemma 3 270M as a base: Liquid AI calls it embedding-heavy and scaled-down ([[2026-04-29 Training Frontier Small Models]]); Google fine-tunes a Gemma 3-based 270M model to over 90% on its task ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). The Gemma 4 talk does not address it directly; Gemma 4's on-device models keep a 262K vocabulary and offload per-layer embeddings to flash instead of shrinking them ([[2026-04-27 Gemma 4 Deep Dive]]). Detail on [[Gemma#Open Questions]].
- Revolut's quality claim for GLM rests on lead-time trends, not a task benchmark against frontier models.
- Use as-is or train? Revolut serves GLM off the shelf ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Brown argues open models' main value is as a base to train on company data ([[2026-11-02 Your Company Should Train Its Own AI Models]]). No source compares the two on the same workload.
