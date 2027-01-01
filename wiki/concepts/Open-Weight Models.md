---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-02-42.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-13-50.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-25-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]", "[[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]", "[[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]", "[[raw/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]", "[[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]", "[[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]", "[[raw/evals/ai-engineer/2026-07-13-stop-evaluating-models-like-its-the-50s-alejandro-vidal-mind]]", "[[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]", "[[raw/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison]]"]
related: ["[[Self-Hosted Inference]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[Quantization]]", "[[Model Routing]]", "[[Factory Benchmarks]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Together AI]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Small Language Models]]", "[[Liquid AI]]", "[[Local Inference]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[LiteRT-LM]]", "[[Google AI Edge Gallery]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[Cassidy Hardin]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[prime-rl]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Arcee AI]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[FriendliAI]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[MiniMax]]", "[[Long Context]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[2026-07-26 State of Data]]", "[[Warp]]", "[[LLM-as-Judge]]", "[[Pretraining]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]", "[[Inference Economics]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[Alex Cheema]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-10-28 Stop Guessing Your vLLM Config]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[Z.ai]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[AI Sovereignty]]", "[[2026-10-19 The Model Swap Workshop]]", "[[2026-08-22 Agent Frameworks Considered Harmful]]", "[[2026-07-29 SimulationMaxxing How We Ship Agents 20x Faster]]", "[[2026-07-13 Stop Evaluating Models Like It's the 50s]]", "[[2026-09-03 Tethered Our Agents Are Us]]", "[[2026-07-12 The AI Bugpocalypse Is Here Now What]]", "[[Secure by Design]]", "[[2026-11-17 2026 in LLMs]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, llm-models, evals, software-factories, security]
aliases: [Open Models, Open-Source Models, Open Weights, Open-Weights Models, Open Source LLMs, GLM, GLM 5.1, GLM 5.3, Qwen, Qwen3.5, Granite, "GLM 5.2", Kimi K3, Qwen 3.6, GLM-5.2, Zhipu GLM, Kimi K2.6, DeepSeek V4 Flash, Mistral Large 3]
---

Models whose weights are published, so anyone can serve them on their own or rented GPUs ([[Self-Hosted Inference]]). This page tracks the landscape (GLM, Qwen, Gemma, Llama, DeepSeek, Kimi...), how they compare with frontier APIs on real work, licensing and provenance questions, and how teams evaluate them. First evidence in the wiki is from coding: [[Revolut]] made GLM its default coding model ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Models

### GLM

- Revolut is "a big fan of GLM for coding": it started self-hosting GLM 5.1 in April 2026 and serves GLM 5.3, "about 800 billion parameters", to ~2,000 engineers on 56 B200s ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- GLM is text-only; Revolut routes image work to a vision model rather than trade down to a weaker multimodal one ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- GLM 5.3 fits on tensor-parallel 4 (TP4), but TP8 leaves more room for KV cache ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Other sources: [[Warp]]'s router sends database migrations to GLM 5.2 and found "UI tasks are really well done with GLM" ([[2026-09-27 Building Self-Improving Agent Software Factories]]); on one WarpBench run glm 5.3 flash scored 0.93 correctness at $1.99 per trial, next to gpt-5.6-sol (high) at 0.95 ([[2026-11-30 Warp Factories Talk]]); Factory lists "better default models (GLM 5.2)" as a cost lever ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

- GLM 5.1 was "probably the frontier model now for for open source" the day after its release (Inference: about 7 April 2026, from the demo screen's date): about 1T parameters, about 1.5 TB at native precision, almost 400 GB at 4-bit; [[EXO Labs]] ran it on four Mac Studios at about 20 tok/s ([[Alex Cheema]]) ([[2026-05-26 Run Frontier AI at Home]]).
- GLM 5.2 is "Opus level" in [[Alex Cheema]]'s view and ran on a desk-side DGX Station at the July 2026 Local AI Summit ([[2026-07-11 State of the Union Why Local Why Now]]).

- RL on GLM-5 ([[Prime Intellect]], self-reported, July 2026): one [[prime-rl]] step on 28 nodes in under 5 minutes for long-horizon coding at 131K context, a 1,000-step run in 3 days for about $50K at rental prices ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training#Asynchronous RL]].

- GLM 5.2 (as of June 2026): Han says its release "shocked the world" by showing open models had not died; it sits on the Arena cost-quality Pareto front, quantizes well (1-bit dynamic GGUF 86% smaller than 1.5 TB), and its report describes an RL "anti-hack" module ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Reward Hacking#Reward hacking in RL training]].

- **GLM-5.2 at launch** ([[Z.ai]]'s keynote, 2026, vendor-reported): averaged over Terminal-Bench 2.1, DeepSWE and SWE-Atlas QnA in Claude Code, about 72% at "high" and 74% at "max" effort, between Claude Opus 4.7 (about 71% max) and 4.8 (about 78%), with non-thinking GLM-5.2 above GLM-5.1 at max; 51 on the Artificial Analysis Intelligence Index, first among open weights on the slide (MiniMax-M3 44, DeepSeek V4 Pro 44, Kimi K2.6 43). Z.ai also trained it for GDPval, math, role play and chat, not only coding ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai/00-04-00.jpg]]

### Other families

- Timeline from the July 2026 Local AI Summit panel ([[2026-07-11 State of the Union Why Local Why Now]]):
  - Llama: the first time "I can actually download this intelligence" (Matthew Berman); Llama 2 on an RTX 4090 ([[Ahmad Osman]]); Llama 405B, "the first really big open source model", closed much of the gap with frontier models but ran at about 2 tok/s locally because it is dense.
  - DeepSeek V3 and R1: a massive sparse model at decent local speed on a Mac Studio or DGX Spark.
  - Qwen: Qwen 3.5 4B on an iPhone is "basically the same quality" as GPT-4o (Alex Cheema, no benchmark); Qwen 3.5 and Qwen 3.6 27B run "with excellent performance" on RTX 3090s (Ahmad Osman).
  - Nemotron ([[NVIDIA]]): released with data, weights and training recipes all open so it can be customized; Nemotron 3 Ultra (550B) runs on four DGX Sparks at 30 tok/s.
- Kimi and Qwen appear as routing targets in Warp's router demo (scaffolding to Kimi; release notes, runbooks and API docs to Qwen) ([[2026-09-27 Building Self-Improving Agent Software Factories]]). No ingested source in this line covers them in depth yet.

- Nemotron ([[NVIDIA]]) and Trinity ([[Arcee AI]]), July 2026 panel: Vincent Weisser ([[Prime Intellect]], a partner of both) offers that they "might be the best two open models right now outside of China", adding "we need to fact-check that"; Arcee pretrained a 400B-parameter model in six months (Inference: Trinity) ([[2026-08-07 Local Models Trust Control Optimization]]). Nemotron is designed around speed ("faster models are smarter models") and to work across many harnesses ([[2026-08-07 Local Models Trust Control Optimization]]).

- MiniMax M3 and Kimi K2.7 appear with GLM-5.2 as "open-weight frontier" models on FriendliAI's July 2026 production-stack slide ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- [[MiniMax]] M3 (June 2026): an MoE of about 400B total and 20B active parameters (Thomas Wolf says 428B and 23B), with a 1M-token context through MiniMax Sparse Attention and native text, image and video understanding. Wolf ranks GLM number two and MiniMax number four on the Artificial Analysis leaderboard (leaving out Fable, "because nobody can use it") and calls M3 the only multimodal model in the open top five. He groups MiniMax with DeepSeek, Moonshot (Kimi) and Z.ai (GLM) as China's "AI dragons" ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- Open-sourcing as a feedback loop: MiniMax's model research team hopes to keep releasing weights because community bug reports and PRs flow into later versions. Olive Song asks especially for multimodal issues and feature requests such as a thinking-effort control ([[2026-09-04 Why AI Agents Need Million-Token Context]]).

- Qwen 3.6 release (2026): the Qwen team asked the community which single checkpoint to release and the community chose the mid-size one, to quantize it; Merve Noyan ran [[OpenClaw]] and [[Hermes Agent]] on long-horizon tasks with Qwen 3.6 quants ([[2026-08-07 Compression at the Edge]]).

- Kimi K3 on one 8xB300 [[Runpod]] pod (October 2026): 1.45 TiB of weights, served at 524,288 of its 1M-token design context with fp8 KV cache; Runpod's engineers use it for coding agents and run DeepSeek on four H200s for lighter work, saying the frontier open model is not always needed ([[2026-10-28 Stop Guessing Your vLLM Config]]).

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

- One task, two bills ([[FriendliAI]], July 2026, vendor-reported): the same coding agent built a tower-defense game with GLM-5.2 on FriendliAI and with Opus 4.8. Both outputs were "clearly usable", at $0.269 (259,332 tokens) against $1.523 (407,296 tokens), "5.6x cheaper". Inference: about 3.6x of that is price per token and the rest is GLM using fewer tokens on this run ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-02-46.jpg]]

- Bootstrap open from frontier: Alex Cheema expects 2026-2027 to see "monster frontier models" used "to bootstrap ... a more efficient setup that runs on open source", which is how many open models were built and is "proving to be ... quite hard to stop" ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Fine-Tuning#Distillation]].
- Advocacy: Joseph Nelson warns that "the importance of open models is becoming increasingly in question"; "if you think local AI is important, then you think open source AI is important" ([[2026-07-11 State of the Union Why Local Why Now]]).
- Open as a training base ([[Will Brown]], [[Prime Intellect]], November 2026): "the open models are good enough that you can get them to be much better and also much more personalized" by training on your domain, harness and environment; his routing slide puts "your trained model (fast, cheap, fits the work)" beside "a smaller open model (fast, cheap)" and "a frontier model (slow, expensive)", and the company's own checkpoints sit next to frontier and open models in his "types of learning" ([[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Post-Training]].

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-13-50.jpg]]

- The gap in months ([[Daniel Han]], July 2026): Artificial Analysis and WeirdML both show open models behind closed ones. After o1-preview came an "open source drought" of six to eight months while open labs could not reproduce reasoning; DeepSeek R1 (GRPO) closed it again, and with GLM 5.2 Han puts open models about four months behind; a trend extrapolation (blog.doubleword.ai) has them catching up by December 2026 ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-25-44.jpg]]

- Distillation is part of how open labs catch up: frontier traces plus RL to reconstruct reasoning; Han expects the gap to widen to about eight months without it, then close again as labs innovate ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Post-Training#Distillation]].
- Security view of the gap (Jack Cable, Corridor, July 2026): distillation attacks, where open-weight providers train on closed models' outputs, shrink the time until open models match a frontier release, so "adversaries already have access to incredibly powerful models"; he told the US Congress to foster American-made open-weight models, partly because fine-tuning needs open weights ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]). See [[Secure by Design]].
- "The Harness (tool) is everything, NOT the model anymore": Han argues open and closed models are now "generally the same" and the experience depends on the harness and on who serves the model ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Harness Engineering]].

- Trust as guaranteed access (Lucas Atkins, [[Arcee AI]], July 2026): when Anthropic restricted [[Fable]], "a tremendous number of enterprises and developers" moved to Chinese open models "because they could trust that they would always have access to them"; open weights can be inspected and the serving code read, while a closed API cannot be verified ([[2026-08-07 Local Models Trust Control Optimization]]).
- You rarely need the frontier (Chris Alexiuk, [[NVIDIA]]): "most people probably do not need frontier level intelligence for like 90% of their tasks"; open weights let you make a model very good at your one or two tasks "at the expense of almost everything else" ([[2026-08-07 Local Models Trust Control Optimization]]). See [[Fine-Tuning#When to fine-tune]].
- Panel predictions for mid-2027 (vendor panel, July 2026): open models with "better than Fable"-level capabilities within 12 months (Weisser); GLM 5.2 felt "similar to the Opus inflection point" that made Cursor take off; a sufficiently capable daily-work model on a MacBook (Alexiuk) ([[2026-08-07 Local Models Trust Control Optimization]]). Compare Han's "about four months behind" above and Steve Yegge's "Fable-class models for all by mid-2027" ([[Fable]]).
- Margins: per Weisser, the open ecosystem (NVIDIA, vLLM, model labs) keeps cutting inference and training cost for GLM, Trinity and Nemotron, while closed APIs keep "a huge margin on top" and may not pass savings on ([[2026-08-07 Local Models Trust Control Optimization]]).

- Minimum intelligence per task ([[Vivek Trivedy]], [[LangChain]], July 2026): open models "hit an inflection point in intelligence" in the six months before the talk, so LangChain starts with Opus or GPT-5.5 to learn whether a task is possible, then checks the traces to see whether an open model can do the same; on Harvey's LAB benchmark open models judged traces about as well as Opus at one to two orders of magnitude lower cost (vendor-reported) ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). See [[LLM-as-Judge]].

- App layer decoupling (Sean Cai, July 2026): his slide calls "GLM 5.1 surpassing GPT on real-world rubrics" the first hard proof that the app layer is no longer bottlenecked on a single lab; since models differ on efficiency and modality they are not fungible like electricity, so he expects no durable lock-in ([[2026-07-26 State of Data]]).

- Measured on 64 SWE-Bench Pro tasks (imec, October 2026, own runs): Qwen3.6-35B 35.4%, DeepSeek-V4-Flash 39.1%, GLM-5.2 62.5% (equal to Opus 4.8 on the API) and Kimi K3 86.4%, which Latré suspects is partly in its training set; the hardware each needs rises in steps (1x H200 to 8x B300), not with accuracy ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-09-48.jpg]]

- Field guide by task (Eugene Cheah, Featherless AI, October 2026, "will probably be outdated in a month"): StepFun 5 for finance and agentic work (near Opus in customer finance benchmarks at about 10x smaller), MiniMax M3 for general web agents, GLM 5.3 and GLM 5.3 Flash for coding, Kimi K3 and GLM 5.3 Flash for design (Kimi K3 beat Opus on public UI benchmarks before Opus 5.5), Simple Jev with Qwen 27B as classifier, Qwen and Gemma for fine-tunes and vision, and DeepSeek V4.1 Flash as a popular all-rounder because it is easy to prompt, "though benchmark score doesn't seem to justify" it (vendor view; Featherless sells open-model inference) ([[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-10-54.jpg]]
- **Tokens versus dollars** (OpenRouter, October 2026, via [[Ahmad Osman]]): open models lead token share in most tasks (DeepSeek V4.1 Flash in debugging, tool dispatch and shell execution; Step 5 Preview with 67% of summarization) while Opus 5.5 leads spend in five of six; "one job, two tiers: a cheap model for the volume, the frontier for the hard cases" ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Model Routing]].
- **What to run on each box** (Osman, 9 November 2026, capacity estimates with Artificial Analysis v5.0.1 scores, not local benchmarks): 32-128 GB at 4-bit, Nanbeige4.3-33B or Qwen3.8-27B (AA 20); 256 GB, GLM-5.3 Flash or MiMo-V2.6-Flash (28/27); 512 GB, Ling 3.1 Flash or MiniMax-M3.1-Flash (30/29); about 750 GB, DeepSeek V4.1 Flash-1017 or GLM-5.3 NVFP4 (33/32); an 8x B300-class node, Kimi K3.1 Pro (46); hosted Fable 5.2, Gemini Carbon and Opus at 65/60/59. "An index chooses candidates. Your task eval chooses the deployment" ([[2026-11-21 What Runs Where Local AI in Production]]).
- **Density per parameter**: Qwen 3.6 27B (dense) beat the 15x larger Qwen 3.5 397B MoE a month after release, and Osman says it met his January 2026 forecast of Opus 4.5-quality coding on one RTX PRO 6000 by April ([[2026-11-21 What Runs Where Local AI in Production]]).

- Why a lab opens near-frontier weights (Zixuan Li, [[Z.ai]], 2026): users' security and control builds the lab's trust; users' fine-tuning for legal, finance and security ([[Harvey]]) shows the model's potential; customers who can see architecture and recipes co-design the roadmap ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]).
- Background agents off third-party APIs (Rémi Louf, .txt, July 2026): after replaying logged requests against open-source models, he dropped all third-party APIs for his 20 company agents, including a local model on his laptop; "good enough for what I do with it. For coding, I don't know" ([[2026-08-22 Agent Frameworks Considered Harmful]]).
- [[Simon Willison]] (November 2026) says Kimi K3.1 "might be" a Fable class model but he had not spent enough time with it ([[2026-11-17 2026 in LLMs]]).

## Provenance, licensing and compliance

- Chinese-origin weights: Revolut argues the risk is the model maker's hosted endpoint, not the weights; served on US infrastructure the data never goes to China, which satisfied an EU bank's compliance ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Licensing: Gemma 4 moved to Apache 2.0 to make it easier to adopt from testing to deployment ([[2026-04-27 Gemma 4 Deep Dive]]). Terms of other specific models: not covered yet.

- OpenMDW license (July 2026): Nemotron and Arcee's Trinity adopted the OpenMDW (model, data, weights) license, which makes "crystal clear" that using a model's outputs to train another model is permitted, against closed providers' terms of service that bar training on Claude Opus, Fable or GPT-5 outputs (Chris Alexiuk, NVIDIA) ([[2026-08-07 Local Models Trust Control Optimization]]). Terms beyond that are not described.
- Open data as provenance: NVIDIA releases datasets and RL environments with Nemotron ("a spreadsheet ... here's a couple trillion tokens of this data set"), and Hugging Face hosts NVIDIA, Prime Intellect and Arcee datasets ([[2026-08-07 Local Models Trust Control Optimization]]).
- Geopolitics: Arcee started pretraining its own western model because enterprise buyers worried "where those models are coming from" with Chinese weights ([[Arcee AI]]) ([[2026-08-07 Local Models Trust Control Optimization]]). Contrast Revolut's view above that the risk is the endpoint, not the weights.

- Model sovereignty (deepset, May 2026): freedom to switch models without architectural change is the test; training-data origin is unknowable in practice, though a European provider counts as an advantage for EU buyers ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]). See [[AI Sovereignty]].

## Evaluating open models

- Private benchmarks on your own tasks are how Warp found where GLM is good enough ([[2026-11-30 Warp Factories Talk]]). See [[Factory Benchmarks]].

- Open small models on device (May 2026): Google's LiteRT-Torch examples convert Llama, Qwen, Phi, DeepSeek, SmolLM, OpenELM, Moonshine and Gemma variants for the edge, and Google AI Edge Gallery runs third-party `.litertlm` models such as Qwen2.5-1.5B-Instruct ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[LiteRT-LM]].

- Check the provider, not only the model: OpenRouter's daily runs show the same open model scoring very differently by provider (GLM 5.2 on τ²-Bench Airline from 76.4% at io.net to 62.4% at DeepInfra; DeepSeek V4 Pro similarly), so "before you use the open source model please check the accuracy"; bad providers, not the weights, give open models "a bad name" ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]

- Launch bugs: [[Unsloth]] reports fixing bugs in nearly every major open release (chat templates, BOS/EOS tokens, RoPE, activations, precision, tool calling) and pushing fixes upstream; enterprises often wait about a week after a release for such fixes, which Han discourages because bugs only surface at scale ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

- A one-line shim beats a model upgrade (Cai): on his finance tasks GLM 5.1 "looks unusable until a stop-token fix lifts it 0.34 reward and ties the Anthropic flagship" ([[2026-07-26 State of Data]]). Inference: the same lesson as [[Unsloth]]'s launch-bug fixes; check an open model's chat template and stop tokens before judging it.

- **Swap and test in your scenario** (Pamela Fox, Microsoft, June 2026; one live run each): against GPT-5.5, Kimi K2.6 matched it on counting, RAG grounding and image input but did not parallelize tool calls; DeepSeek V4 Flash (text-only) miscounted (6 of 13) and took four calculator calls where GPT-5.5 took one; Mistral Large 3 answered from its weights in RAG, misread images and stopped mid-agent. On Microsoft Research's ASSERT travel-planner eval Kimi and DeepSeek had 33-35% tool-routing violations against 7% for GPT-5.5 (single GPT-5.5 judge pass) ([[2026-10-19 The Model Swap Workshop]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-42-10.jpg]]
- Screening open models in simulation (Nubank, July 2026): 12 variants across open models, reasoning levels and quantizations ran in parallel against a support agent's simulated conversations, scored on eval metrics and deterministic safety checks, and only a few configs went to production A/B tests; about 6 weeks of online experiments saved (Nubank-reported) ([[2026-07-29 SimulationMaxxing How We Ship Agents 20x Faster]]).
- Differential item functioning (Alejandro Vidal, 2026): on GPQA Diamond some items behave differently for open- and closed-weight models at matched ability, and residual correlations cluster models by lineage, including distillations with their base, which could expose distillation without consent ([[2026-07-13 Stop Evaluating Models Like It's the 50s]]).

## Related Ideas

- [[Self-Hosted Inference]], [[Quantization]], [[Model Routing]], [[Gemma]].
- See also: [[Pretraining]].

## Open Questions

- Gemma 3 270M as a base: Liquid AI calls it embedding-heavy and scaled-down ([[2026-04-29 Training Frontier Small Models]]); Google fine-tunes a Gemma 3-based 270M model to over 90% on its task ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). The Gemma 4 talk does not address it directly; Gemma 4's on-device models keep a 262K vocabulary and offload per-layer embeddings to flash instead of shrinking them ([[2026-04-27 Gemma 4 Deep Dive]]). Detail on [[Gemma#Open Questions]].
- Revolut's quality claim for GLM rests on lead-time trends, not a task benchmark against frontier models.
- Use as-is or train? Revolut serves GLM off the shelf ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Brown argues open models' main value is as a base to train on company data ([[2026-11-02 Your Company Should Train Its Own AI Models]]). No source compares the two on the same workload.

- Best open models: Weisser ranks Nemotron and Trinity the best outside China (partner claim, unverified) ([[2026-08-07 Local Models Trust Control Optimization]]); [[Daniel Han]] puts GLM 5.2 on the Arena cost-quality front ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). No ingested source benchmarks Trinity.
- The GLM-5.2 vs Opus 4.8 cost comparison is a single vendor-run task with no quality score beyond "both complete the workflow" ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- Parameter count of MiniMax M3: about 400B/20B active (Song) vs 428B/23B active (Wolf) in the same talk ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- Text-only vs native multimodal: Revolut accepts text-only GLM and routes images elsewhere ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); MiniMax M3 is multimodal from the first training step ([[2026-09-04 Why AI Agents Need Million-Token Context]]). No source compares the two setups on cost or quality.
- GLM 5.1 or 5.2? Cai's slides say GLM 5.1 for both his stop-token shim and "surpassing GPT on real-world rubrics", but he says "GLM 5.2" aloud ([[2026-07-26 State of Data]]); the wiki's other sources date GLM 5.2 to June 2026.
- Cheema (April 2026) sides with Han: the same model in Claude Code and OpenCode gives "completely different performance" (no numbers) ([[2026-05-26 Run Frontier AI at Home]]).
- Harness vs model: Han says "the Harness (tool) is everything, NOT the model anymore" ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]); imec found resolve rate varied little across Codex, Claude Code and Pi for the same open model but by 18-50 points across models, while the harness changed GPU cost by 2x ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]). The two may measure different things (experience vs benchmark resolve rate).

- GLM-5.2 versus Opus 4.8: Z.ai places it below Opus 4.8 on its agentic coding average ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]), while imec's SWE-Bench Pro run found them equal at 62.5% ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]). Different benchmarks; both one-party.
