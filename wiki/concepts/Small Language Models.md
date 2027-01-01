---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-03-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-05-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-08-30.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-03-40.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]", "[[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]", "[[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]", "[[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]", "[[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]", "[[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]", "[[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]", "[[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]"]
related: ["[[2026-04-29 Training Frontier Small Models]]", "[[Liquid AI]]", "[[Maxime Labonne]]", "[[Local Inference]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[Quantization]]", "[[Doom Loop]]", "[[Agent Benchmarks]]", "[[Model Routing]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[LiteRT-LM]]", "[[Cormac Brick]]", "[[Google AI Edge Gallery]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[Data Flywheel]]", "[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Pretraining]]", "[[Angelos Perivolaropoulos]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[Cassidy Hardin]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Superlinked]]", "[[2026-09-16 Where RL Will Take Search]]", "[[Brain and Hands Separation]]", "[[Long Context]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-10-14 How to Actually Tokenmaxx and Save Millions]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]", "[[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]", "[[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]", "[[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]", "[[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]", "[[Guardrail Classifiers]]", "[[Hugging Face]]", "[[Zed]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, small-language-models, on-device, retrieval, security]
aliases: [SLM, SLMs, Small Models, Tiny LLMs, TLMs, Edge Models, Small LLMs]
---

Models from roughly a few hundred million to a few billion parameters, small enough to run on a phone, laptop, car or a cheap GPU at high concurrency. The core claim so far: they are "not just scaled-down versions of bigger models" and need their own architecture, training and use patterns ([[2026-04-29 Training Frontier Small Models]]).

## Why and when small

- Edge deployment has three traits: memory-bound (fixed hardware, so low knowledge capacity), task-specific (narrow jobs such as extraction or tool use, easy to adapt) and latency-sensitive (sub-100 ms responses) ([[2026-04-29 Training Frontier Small Models]]).
- Pick a small local model when there is no reliable connection (in-car), when latency matters most, or for privacy in regulated domains such as finance and health care ([[2026-04-29 Training Frontier Small Models]]). See [[Local Inference]].
- Google's split (May 2026): **SLMs** of 2B-4B are the system models preinstalled on the device (Gemini Nano on Gemma 4 E2B/E4B), **TLMs** (tiny LLMs) of 100M-1B ship inside an app; Cormac Brick defines tiny LLMs as "smaller than a billion parameters" ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Local Inference#System versus in-app models]].

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-03-40.jpg]]

- Narrow or nothing at the tiny end: at 100-200M parameters a model "needs to have a very narrow and focused task", so you either use a fixed-function model (VLM, transcription) or fine-tune ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Fine-Tuning]].
- Google's bands (workshop, May 2026): fine-tuned 100M-500M models are reliable on single tasks; below 500M fine-tuning is required for production; from 500M up more general tasks become possible; general-purpose tiny models exist when trained narrowly from the start (Apple FastVLM at 500M, EmbeddingGemma at 300M, small transcription and pair-wise translation models) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Why tiny stays: phone memory "doesn't look to be getting larger anytime soon given the cost", so tiny models are "where it's at" for wide reach; system models on phones sit at 2B-5B ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Modularity playbook: separate tiny models (ASR, text polishing) instead of one, so other features reuse the same weights and the intermediate output stays inspectable ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Safety: tiny models ship behind narrow APIs and tasks, which narrows the safety problem; OS vendors add input and output checkers to system models ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Target a few capabilities and ignore the rest: Liquid's 350M model aims at data extraction and tool use; code and math do not matter because "people don't use it that way anyway" ([[2026-04-29 Training Frontier Small Models]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-50.jpg]]

- The pendulum view (Joseph Nelson, Roboflow, July 2026): vision had to specialize early because it runs on devices and robots with only the compute at hand; language is following, with specialized harnesses and last-mile fine-tunes for tax or legal work, after the "one model will rule them all" phase ([[2026-07-11 State of the Union Why Local Why Now]]).
- Start collecting data now: [[Ahmad Osman]] argues small specialized models per use case and workflow are the future, so businesses should gather agent traces and feedback today to decide later which use case goes to which model ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Data Flywheel]].
- Counterpoint from the same panel: Matthew Berman "keep[s] flip-flopping" between a generalist with the right context and a team of fine-tuned small models; end users only care whether it solves the use case within budget ([[2026-07-11 State of the Union Why Local Why Now]]).

- A 4B-parameter model on a phone is already "way more useful than GPT-4 was when it came out" (panelist, July 2026), and "most people probably do not need frontier level intelligence for like 90% of their tasks" (Chris Alexiuk, [[NVIDIA]]) ([[2026-08-07 Local Models Trust Control Optimization]]).
- **Serving many small models**: small models (embedders, rerankers, OCR, classifiers, 1B-4B LLMs) tend to have bursty, uneven traffic, so one model per GPU sits idle; [[Superlinked]]'s SIE packs several onto shared GPUs with LRU eviction (illustrative: five models on two GPUs, 75% warm-start hit rate, vs 21% utilization one-per-GPU). The speaker used it for small Llama models and small Hugging Face agents "so that you don't have to spend your money on GPU cost" ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[Self-Hosted Inference#Hardware and sizing]].

- Classifiers and small fine-tunes for volume work (Featherless AI, October 2026): much process traffic is "a multiple-choice question"; Jev-style decision models return a label and a confidence with no output tokens, commonly 10x cheaper; a telco's support moved from $250K to $7.6K a month by right-sizing, classifying and fine-tuning (vendor-reported). Laptop-size MoE models (27B to 32B) are "already much better than GPT-4" ([[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]).
- **A 2B model on one job** (Airbnb, November 2026, via [[Ahmad Osman]]): a fine-tuned Gemma4-E2B (2.3B dense) pricing-policy classifier went from F1 0.563 to 0.902 on 10,000 held-out examples, 35 ms median and 85 ms p99 on one RTX PRO 6000, against similar quality and about 900 ms median from frontier APIs; Airbnb's title is "frontier quality at 1% of the cost" ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Fine-Tuning]].
- **Encoders as guardrails** (Diego Carpintero, April 2026): a fine-tuned ModernBERT-large (395M) labels prompts safe or unsafe in about 35 ms, retrains in hours and runs self-hosted, where LLM-as-judge checks compound into seconds; 84.7% accuracy on his benchmark mix ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]). See [[Guardrail Classifiers]].
- **Small models on isolated steps** (AISLE vendor study, April 2026, via Osman): 8 of 8 small models found a showcased overflow in one isolated function, down to 3.6B active parameters; whole-codebase discovery was not tested. "The model was enough for the step. The system around it is the work" ([[2026-11-21 What Runs Where Local AI in Production]]).

- **Compress a big model or use a small one?** ([[Daniel Han]], August 2026): a big model quantized to 4 bit beats a smaller BF16 model of the same size (unnamed paper), but on weak hardware the big quant runs at 5 to 10 tokens per second against 200 for a small model, so plan with the big one and execute with the small one. The Qwen 3.6 community vote for a mid-size checkpoint, to quantize, points the same way (Merve Noyan) ([[2026-08-07 Compression at the Edge]]). See [[Quantization#How to judge a quant]], [[Model Routing]].
- Own models for classification and extraction (Wisedocs, 2026): LLMs are not the right tool for every step; cost, accuracy and hallucinations led them to train their own classifiers and extraction models after a period of "token max reasoning for every problem" ([[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]).

## Architecture

- "Effective" parameters (Google, April 2026): Gemma 4 E2B runs on 2.3B effective parameters out of 5.1B total, because its per-layer embedding tables (256-dim, one per layer over a 262K vocabulary) sit in flash rather than VRAM; E2B and E4B target Pixel and Qualcomm devices with 128K context and text, vision and audio input (vendor-reported) ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma]].
- Embedding tax: small models distilled from big-vocabulary teachers carry huge embeddings, 63% of Gemma 3 270M (effective size about 100M) and 29% of Qwen3.5-0.8B (about 600M); LFM2.5-350M keeps it to 19% (effective 287M) with tied embeddings ([[2026-04-29 Training Frontier Small Models]]).
- Hybrid layers are the norm: SWA/GQA (Gemma 3), Gated DeltaNet/gated attention (Qwen3.5), short convolution/GQA (LFM2). On an M4 Max CPU decode, gated short convolutions cost about half as much as GQA and about 0.6x SWA or GDN (vendor chart) ([[2026-04-29 Training Frontier Small Models]]).
- Choose operators by profiling on the target device, not by theory ([[2026-04-29 Training Frontier Small Models]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-03-26.jpg]]

## Pretraining and scaling laws

- Overtrain: LFM2.5-350M saw 28T tokens, far beyond Chinchilla-optimal, and kept improving; under the test-time-aware scaling laws of Roberts et al. (arXiv 2604.01411, April 2026) it is still under-trained. Small models are cheap enough to make this affordable ([[2026-04-29 Training Frontier Small Models]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-32.jpg]]

- At the toy end: a ~10M character-level GPT on ~1M characters of Shakespeare (10:1 parameters to data) gets the best samples fastest but overfits by step ~1,500-2,500, while a 0.5M model barely overfits but writes worse; on an M3 Pro the 10M, 4M and 0.5M models take ~45, ~20 and ~5 minutes for 5,000 steps (repo slide). "Scale the model with the data" ([[2026-05-04 Training an LLM From Scratch Locally]]). Full recipe on [[Pretraining]].
- Inference: the two sources pull opposite ways only on the surface. Liquid AI overtrains (far more data than parameters justify), the workshop overfits (more parameters than the data justifies); both say data size, not model size, is the binding constraint.

## Post-training

- Same stages as big models (SFT, preference alignment, RL), run differently: narrow SFT, on-policy DPO for general quality, RL across many environments, and cold-start SFT data for every RL task ([[2026-04-29 Training Frontier Small Models]]). See [[Post-Training]] and [[Fine-Tuning]].
- Small reasoning models doom-loop on hard tasks; DPO and RL fix it, SFT does not ([[2026-04-29 Training Frontier Small Models]]). See [[Doom Loop#In model output]].

- Distillation from RL experts and on-policy self-distillation, now standard recipes for open models, are described on [[Post-Training#The post-training family]] ([[2026-07-13 Modern Post-Training Deep Dive]]).

## Agentic use

- Function calling at 270M: [[FunctionGemma]] goes from about 46% to over 90% on eight of ten app-intent functions after synthetic-data fine-tuning, and runs at 1,916 / 142 tok/s prefill/decode on a Pixel 7 (vendor-reported) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Agent skills on a 4B on-device model: Gemma 4 in [[Google AI Edge Gallery]] chooses among about eight skills "reasonably well" and chains skills across turns, but several skills in one answer "works sometimes" ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Small models need a short context: loading only skill descriptions keeps context condensed, which "will ... up your batting average" on quality; constrained decoding limited to the declared tools "helps a lot" at 2B and matters less above 10B ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Chain tiny models: Google AI Edge Eloquent pipes an ASR model into a text-polishing model, each a few hundred million parameters ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

- Make up for low knowledge capacity with tools: web search against hallucination, a recursive language model environment (Python over the context) against weak long context. Small models with agentic tools are "currently underexplored" ([[2026-04-29 Training Frontier Small Models]]).

- Tool calling is where small open models fail ([[Daniel Han]], July 2026): consumer-GPU favourites (Qwen 3.6 35B and 27B, Gemma 26B, GLM 4.7 Flash) "fail very bad at tool calling", looping continuously "because they're small"; his remedy is the harness, "how do you actually call the model" ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Harness Engineering]].
- Specialized search model (SID.ai, June 2026): "we don't actually need most of the parts of a language model to be extremely performant at search"; like a GPU or ASIC against a CPU, an RL-specialized searcher (SID-1) reports frontier-level recall at about 5 seconds and over 100x lower cost (vendor-reported; model size not given) ([[2026-09-16 Where RL Will Take Search]]).
- Search instead of size ([[Alex Cheema]], April 2026): with best-of-N, beam or lookahead search and a trained verifier, a 1B model given more test-time compute can match bigger models (he cites Hugging Face research), and the parallel samples batch well on local hardware ([[2026-05-26 Run Frontier AI at Home]]). Diminishing returns per use case (dictation, summaries, to-do lists) are his case for most consumer work running on small local models ([[2026-05-26 Run Frontier AI at Home]]).

- Distilling a prompt, not weights: OutRival ran DSPy/GEPA with a small model searching its own prompt space to match a large model's labels; it introduced new failure points and overfitting, and many downsizing attempts were not good enough to release (October 2026) ([[2026-10-14 How to Actually Tokenmaxx and Save Millions]]).
- RL on a narrow tool-use task (Snorkel AI, June 2026, self-reported): Qwen3-4B trained for under $500 beat Qwen3-235B-A22B on FinQA (59.7% vs 51.4%) and on unseen multi-table questions (26.6% vs 18.9%), with BFCL general tool-calling slightly up; the pitch is deployment economics, one GPU instead of a multi-node cluster ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).
- A 2.6B model beating its teacher (Fiorucci, April 2026): LFM2-2.6B after SFT warm-up and RL drew an optimal tic-tac-toe player 97% of the time against gpt-5-mini's 76%. His advice: start from an instruct model rather than a reasoning model (long traces get truncated), expect models under 2B to struggle, and pick a base that shows promising behaviour in your environment ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).
- Edit prediction as a small-model job (Zed, 2026): it runs on every keystroke with a latency budget under 300 ms, so Zed fine-tunes a small specialized model (Zeta2, reportedly Seed-Coder-based) on distilled production data ([[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]).

## Benchmarks and comparisons

- Vendor-reported, post-trained, April 2026: LFM2.5-350M beats Gemma 3 1B IT and Qwen3.5-0.8B on GPQA Diamond (30.64), IFBench (40.69), CaseReportBench (32.45), BFCLv4 (21.86) and τ²-Bench Telecom/Retail (18.86/17.84). Full table and speed numbers on the source page ([[2026-04-29 Training Frontier Small Models]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-08-30.jpg]]

## Related Ideas

- [[Local Inference]]: where small models usually run.
- [[Self-Hosted Inference]]: small models also serve tens of thousands of tokens per second on one GPU (SGLang chart on the source page).
- [[Model Routing]]: Inference: small task-specific models are natural routing targets for narrow jobs, though no source in the wiki routes to one yet.
- [[Pretraining]]: training small models from scratch, from a 10M laptop toy to Liquid AI's 28T-token run.
- [[Quantization]], [[Open-Weight Models]].
- See also: [[Brain and Hands Separation]], [[Long Context]].
- [[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]: LLM reasoning distilled offline into small production retrievers and rankers instead of served.
- See also: [[Hugging Face]], [[Zed]].

## Open Questions

- Two vendor sources so far (Liquid AI, Google); independent comparisons are missing.
- Naming: Liquid AI calls 350M models "small" ([[2026-04-29 Training Frontier Small Models]]); Google calls anything under 1B a "tiny" LLM (TLM) and reserves SLM for 2B-4B ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). This page uses SLM for both.
- Base-model quality at 270M: Liquid AI says Gemma 3 270M is mostly embeddings (63%) ([[2026-04-29 Training Frontier Small Models]]); Google ships a Gemma 3-based 270M function caller that reaches over 90% after fine-tuning ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). Neither tests the other's claim. Google's Gemma 4 design keeps large embeddings but offloads per-layer tables to flash instead of shrinking them ([[2026-04-27 Gemma 4 Deep Dive]]); see [[Gemma#Open Questions]].
