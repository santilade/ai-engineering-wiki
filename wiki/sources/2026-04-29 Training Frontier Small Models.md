---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-03-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-04-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-04-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-05-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-05-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-08-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-09-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-11-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-12-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-15-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-17-08.jpg]]"]
related: ["[[Maxime Labonne]]", "[[Liquid AI]]", "[[Small Language Models]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Doom Loop]]", "[[LLM-as-Judge]]", "[[Agent Benchmarks]]", "[[OpenClaw]]", "[[Brain and Hands Separation]]", "[[Reward Hacking]]", "[[Model Routing]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Long Context]]", "[[Pretraining]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, small-language-models, post-training, on-device, liquid-ai]
aliases: [Everything I Learned Training Frontier Small Models, Maxime Labonne Small Models Talk, LFM2.5 Recipe Talk]
---

A 20-minute talk by [[Maxime Labonne]] ([[Liquid AI]]) at AI Engineer Europe (posted 29 April 2026) on what makes edge models different from big ones: they are memory-bound, task-specific and latency-sensitive, so they need their own architecture (small embeddings, gated short convolutions picked by on-device profiling), heavy overtraining (a 350M model on 28T tokens) and a post-training recipe that fixes small-model failures such as doom loops with on-policy DPO and RL. His thesis: "small models are not just scaled-down versions of bigger models" ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). Video: https://www.youtube.com/watch?v=fLUtUkqYHnQ

All benchmark and speed numbers below are Liquid AI's own (vendor-reported, from slides).

## Key Points

### The LFM family

- Liquid AI focuses on edge models for on-device deployment, from 350M to 24B parameters, across text, vision and audio; weights are on Hugging Face (00:24) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- Slide (total vs active parameters): LFM2.5-350M (text, new), LFM2.5-VL-450M (vision, new, released "yesterday"), LFM2-700M, LFM2.5-1.2B, LFM2.5-Audio-1.5B, LFM2.5-VL-1.6B, LFM2-2.6B, and two mixture-of-experts text models, LFM2-8B-A1B (about 1.5B active) and LFM2-24B-A2B (about 2.8B active) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-00.jpg]]

### Three characteristics of edge deployment

Slide "Characteristics of edge model deployment" (01:02–02:00) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]):

| Characteristic | Meaning | Consequence |
|---|---|---|
| Memory-bound | the hardware (phone, car) is fixed, so the model stays small | low knowledge capacity |
| Task-specific | not general-purpose chatbots; narrow focus such as summarization or tool use | "easy to train and adapt to new data" |
| Latency-sensitive | sub-100 ms responses | needs very fast throughput |

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-50.jpg]]

### Architecture: the embedding-layer tax

- The smallest models of other families are hybrids: Gemma 3 270M interleaves sliding-window attention and GQA (5:1, 18 layers); Qwen3.5-0.8B interleaves Gated DeltaNet and gated attention (3:1, 24 layers) (02:26) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- Their embedding layers are huge: 63% of Gemma 3 270M's parameters (effective size about 100M) and 29% of Qwen3.5-0.8B's (effective size about 600M). The embeddings do not add reasoning or knowledge capacity, so the same memory could hold a stronger model. The cause is distillation: these are student models of teachers with huge vocabularies ([03:00](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=180s)) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-03-26.jpg]]

- LFM2.5-350M: 16 layers, a 3:1 hybrid of short convolutions and GQA, tied input/output embeddings; the embedding is 19% of parameters, effective size 287M (04:01, slide) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-04-28.jpg]]

### On-device profiling picks the operators

- Instead of theoretical work, Liquid profiled candidate operators on the two target devices and kept what was fastest in practice: a gated short convolution block (linear, Conv1D, gating, linear) (04:28–04:54) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-04-54.jpg]]

- Cost ratio of operators, M4 Max CPU decode, relative to ShortConv = 1: SWA (Gemma 3) about 1.7, GDN (Qwen3.5) about 1.6, GLA about 1.8, GQA about 2.0 (05:02, read from the chart) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-05-02.jpg]]

### Inference speed and memory

CPU inference, llama.cpp, 4-bit quantization, 2K-token input (05:28, slide; models differ in size, "a rough picture") ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]):

| Device | Model | Prefill tok/s | Decode tok/s | Memory MB |
|---|---|---|---|---|
| AMD Ryzen AI Max+ 395 | LFM2.5-350M | 2,991 | 313 | 434 |
| | Granite-4.0-350M | 2,073 | 180 | 449 |
| | Granite-4.0-H-350M | 2,262 | 211 | 383 |
| | Gemma 3 1B IT | 1,451 | 113 | 881 |
| | Qwen3.5-0.8B | 905 | 109 | 726 |
| Snapdragon 8 Gen 4 (Samsung Galaxy S25 Ultra) | LFM2.5-350M | 1,286 | 188 | 425 |
| | Granite-4.0-350M | 521 | 107 | 520 |
| | Granite-4.0-H-350M | 995 | 152 | 432 |
| | Gemma 3 1B IT | 506 | 67 | 1,409 |
| | Qwen3.5-0.8B | 471 | 74 | 999 |

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-05-28.jpg]]

- GPU, SGLang, 1,024 input / 256 output tokens: LFM2.5-350M keeps scaling with concurrency to about 40K output tokens/s at 4,096 concurrent requests, against about 26K for Granite-4.0-350M, about 22K for Gemma 3 1B IT, about 17K for Qwen3.5-0.8B and about 12K for Granite-4.0-H-350M (05:56, read from the chart) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). See [[Self-Hosted Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-06.jpg]]

### Overtraining: 350M parameters on 28T tokens

- The LFM2.5 recipe has the usual stages: pre-training and mid-training on 28 trillion tokens, then supervised fine-tuning, preference alignment and reinforcement learning (06:10) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- By Chinchilla scaling laws (Hoffmann et al., 2022) 28T tokens for 350M parameters is far past compute-optimal, but performance still grows with more pre-training tokens. Against the test-time-aware T² scaling laws of Roberts et al., "Test-Time Scaling Makes Overtraining Compute-Optimal" (arXiv 2604.01411, April 2026), LFM2.5-350M is still *under*-trained: "we should pre-train even more" ([06:32](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=392s)) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- Small models are cheap to train, so overtraining them is affordable (07:34) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-32.jpg]]

### Benchmarks: target capabilities, not averages

Post-trained models, slide "More pre-training works, even at the smallest scale!" (07:34) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]):

| Benchmark (capability) | LFM2.5-350M | LFM2-350M | Granite-4.0-H-350M | Gemma 3 1B IT | Qwen3.5-0.8B (Instruct) |
|---|---|---|---|---|---|
| GPQA Diamond (knowledge) | 30.64 | 27.58 | 22.32 | 23.89 | 27.41 |
| IFBench (instruction following) | 40.69 | 18.20 | 17.22 | 20.33 | 22.87 |
| CaseReportBench (data extraction) | 32.45 | 11.67 | 12.44 | 2.28 | 13.83 |
| BFCLv4 (tool use) | 21.86 | 12.29 | 13.28 | 7.17 | 18.70 |
| τ²-Bench Telecom (tool use) | 18.86 | 10.82 | 13.74 | 9.36 | 12.57 |
| τ²-Bench Retail (tool use) | 17.84 | 5.56 | 6.14 | 6.43 | 6.14 |

- The 350M model was aimed at data extraction and tool use; if it is not the best at code or math "it doesn't matter. Like people don't use it that way anyway." Target some capabilities rather than "be average on everything" (08:00) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). See [[Agent Benchmarks]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-08-30.jpg]]

### Post-training small vs big models

Same stages as for big models; the difference is how you run them (slide "Post-training small vs. big models", 08:34) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]):

- **SFT: more task-specific is better.** True for general post-training and for your own fine-tunes: take a model from Hugging Face and fine-tune it on your use case, for example one particular function you want called; "the more narrow you can find it or design it the better" ([08:34](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=514s)). See [[Fine-Tuning]].
- **Preference alignment: general improvements beyond benchmarks.** Liquid uses an on-policy, length-normalized DPO; after it "the model is better. It sounds better" (09:18).
- **RL: extremely efficient even at very small scale**, but narrow in focus, so use as many environments and tasks as possible to generalize (09:47).
- **Small models are sensitive to cold-start SFT data**: for each RL task, have similar samples in the SFT mixture. If a task does not train well in RL, the likely cause is missing cold-start data (or a task that is too hard); go back to SFT, add data and retry (10:18).

Source for the list: ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). See [[Post-Training]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-09-18.jpg]]

### Doom loops in small reasoning models

- Doom looping: the model repeats a sequence of words "over and over" and never stops. It happens with big models too, but the worst case combines a small model, a reasoning model and a task too hard for it, for example a tiny reasoning model on very hard math ([10:43](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=643s)) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). See [[Doom Loop]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-11-34.jpg]]

- **Fix 1, on-policy preference data** (11:34): from about 1 million prompts, sample five rollouts from the policy model with temperature above 0 (diverse, so at least one should not loop) and one rollout at temperature 0 (expected to loop). An LLM jury scores all six; the best becomes the chosen answer and the worst the rejected one, followed by heuristic filtering. Looping answers end up rejected, so DPO trains the model away from looping ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). Slide reference: Liquid AI, "LFM2.5-1.2B-Thinking: On-Device Reasoning Under 1GB", January 2026. See [[LLM-as-Judge]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-12-56.jpg]]

- **Fix 2, RLVR plus an n-gram repetition penalty** (12:56): with verifiable rewards, a looping answer never reaches an extractable final answer and gets no positive reward; a small n-gram repetition penalty and temperature sampling during rollouts reduce loops further ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- Result on LFM2.5-1.2B-Thinking, doom-loop ratio across many benchmarks (13:58, slide): 15.74% after mid-training, 14.98% after SFT ("SFT is not the right stage to fix this"), 4.32% after DPO, 0.36% after RL ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- Qwen3.5-0.8B in reasoning mode loops "over 50%" of the time, which people complain about online; he reads this as a sign that it is "just a scaled-down version of bigger models" (claim, no chart shown) ([14:49](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=889s)) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-15-26.jpg]]

### Next: agentic RL to escape the memory limit

- Low knowledge capacity means hallucination; give the model a web search tool and a tiny model that can look everything up does much better than the base model. Small models are "very good at agentic task[s], and this is how we should use them"; what they need is reliable reasoning to use tools (15:29) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- Small models are weak at long context, but a recursive language model (RLM) environment, where the model uses Python to work over the context, is a shortcut. "Everything about this is fixable" with creativity rather than big-model thinking (16:33) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).
- Slide "Agentic Reinforcement Learning": a GRPO-style loop (policy and reference model, G rollouts, rewards, group computation of advantages, loss) over four environments: Terminal, Search, [[OpenClaw]] and RLM (17:08) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). Inference: "Group Computation" of advantages is GRPO's group-relative baseline; the slide does not name the algorithm.
- Takeaway: small models with agentic tools are "currently underexplored"; agentic workloads with big models are "not necessarily the best fit all the time". Liquid is working on LFM3 (17:09) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-17-08.jpg]]

### Q&A: when to pick a small model

- Use small local models when there is no reliable internet (in-car deployment), when the workload is latency-sensitive ("small models running locally are always going to be better"), and for privacy in regulated settings such as finance or health care ([17:58](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1078s)) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]). See [[Local Inference]].
- Can a big model's doom-loop fix be distilled into a small one without redoing DPO and RL? He thinks not fully: distillation is "too close to SFT", which barely moved the ratio; with enough top-k logits it might help, but several rounds would still be needed (19:19) ([[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]).

## Entities

- [[Maxime Labonne]]: speaker.
- [[Liquid AI]]: his company; the LFM2 and LFM2.5 models.
- [[OpenClaw]]: one of the agentic RL environments on the slide.
- Compared models: Gemma 3 (270M, 1B IT; Google), Qwen3.5-0.8B (Alibaba), Granite-4.0-350M and Granite-4.0-H-350M (IBM). See [[Open-Weight Models]].
- Tools and hardware in passing: llama.cpp, SGLang, Hugging Face, AMD Ryzen AI Max+ 395, Snapdragon 8 Gen 4 (Galaxy S25 Ultra), Apple M4 Max.

## Concepts

- [[Small Language Models]], [[Local Inference]], [[Post-Training]], [[Fine-Tuning]]
- [[Self-Hosted Inference]] (SGLang GPU throughput), [[Open-Weight Models]], [[Quantization]] (4-bit llama.cpp)
- [[Doom Loop]], [[LLM-as-Judge]] (LLM jury), [[Agent Benchmarks]] (BFCL, τ²-Bench)
- [[Model Routing]] (small vs big model choice), [[Reward Hacking]] (reward shaping on the RL side)
- Recursive language models as an environment: see [[Brain and Hands Separation]] for the same idea from the context side.

## Notable Quotes

- "Small models are not just [scaled-down] versions of bigger models." (02:00)
- "The more narrow you can find it or design it the better it is." (09:00)
- "SFT is not the right stage to fix this." (14:24)
- "These tiny models are actually very good at agentic task[s], and this is how we should use them." (16:07)

## Transcript Corrections

- 00:14 "Maxim Labonne" → "Maxime Labonne" (description, title)
- 00:14 "lessons I've learned pre-training small models"; 00:24 "head of pre-training" → "post-training" (Inference: description "how to post-train frontier small models", talk is about post-training; [?] he may also have said pre-training deliberately)
- 01:24 "the models are task" → "task-specific" (slide)
- 01:24 "summarization to use" → "summarization [or tool] use" (Inference: context; the slide shows only "task-specific")
- 02:06 "scaled on versions" → "scaled-down versions" (slide)
- 02:26 "Gemma 2.5 0.8B" → "Qwen3.5-0.8B" (slide); "gated Delta Net" → "Gated DeltaNet" (slide "GDN")
- 04:24 "90% of the parameters" → "19%" (slide)
- 05:28 "the 2 CPU, the AMD Ryzen Max Plus 395" → "two CPUs, the AMD Ryzen AI Max+ 395" (slide)
- 06:32 "compute optimal at like I don't know like maybe 1 billion not not even 1 trillion" → paraphrased; Chinchilla-optimal token count for 350M is far below 28T (slide)
- 07:04 "Roberts et al ... test time scaling laws" → Roberts et al., "Test-Time Scaling Makes Overtraining Compute-Optimal" (slide)
- 08:00 "IF bench" → "IFBench"; "case report bench" → "CaseReportBench"; "BFCL" → "BFCLv4"; "Dow 2 bench" → "τ²-Bench" (slide)
- 08:00 "best model at encode" → "at code" (context)
- 08:34 "Pre-training small and big models" → "Post-training" (slide "Post-training small vs. big models")
- 09:18 "during pre-training we have our on on policy length normalized direct preference optimization" → "during post-training" (Inference: context; DPO is a post-training stage)
- 14:00 "after pre-training, the doom loop ratio" → "after mid-training" (slide "Midtraining")
- 14:49, 18:50 "Gwen 3.5" → "Qwen3.5" (slide, VOCABULARY.md)
- 19:19 "If you stop K and you have like enough uh K" → "if you [do top-k] and you have enough k" (Inference: context, logit distillation)

## Open Questions

- All speed and benchmark numbers are Liquid AI's own; models in the CPU chart differ in size (350M vs 0.8B and 1B), which the speaker flagged.
- The "over 50%" doom-loop ratio for Qwen3.5-0.8B in reasoning mode is a spoken claim without a chart or method.
- How the doom-loop ratio is measured (which benchmarks, what counts as a loop) is not given.
- The description promises "curriculum training with iterative model merging" and "capability interference"; the talk did not cover them.
- The talk does not say how large the LLM jury is or which models sit on it.
- The Gemma 3 270M critique (63% embeddings) meets a counterclaim: Google fine-tunes the Gemma 3-based 270M [[FunctionGemma]] to over 90% on eight of ten app-intent functions ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). Neither talk tests the other's model. Google's Gemma 4 talk takes the opposite design path for its on-device models, offloading large per-layer embedding tables to flash instead of shrinking embeddings ([[2026-04-27 Gemma 4 Deep Dive]]); see [[Gemma#Open Questions]].
- Google's counter-evidence on small bases: Cormac Brick reports fine-tuning gains of 20-40 eval points on Gemma 3 270M-class models and ships two Gemma 3 270M-lineage models in Eloquent ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]); no source compares that base with LFM2.5-350M on the same task.
