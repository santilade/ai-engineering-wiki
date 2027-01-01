---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-07-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-14-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-18-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-21-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-25-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-27-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-39-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-44-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-48-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-53-30.jpg]]"]
related: ["[[Ahmad Osman]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[Inference Economics]]", "[[Quantization]]", "[[KV Cache]]", "[[Small Language Models]]", "[[Open-Weight Models]]", "[[Agent Benchmarks]]", "[[Continual Learning]]", "[[Harness Engineering]]", "[[Fine-Tuning]]", "[[Speculative Decoding]]", "[[Prefill-Decode Disaggregation]]", "[[NVIDIA]]", "[[Unsloth]]", "[[Together AI]]", "[[Modal]]", "[[EXO Labs]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]", "[[Guardrail Classifiers]]", "[[Fable]]", "[[Agent Permissions]]", "[[Data Flywheel]]", "[[Encode Lessons in Structure]]", "[[METR Time Horizon]]", "[[Model Routing]]", "[[Reward Hacking]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, local-inference, inference, hardware, quantization, inference-economics]
aliases: [What Runs Where, What Runs Where Local AI in Production]
---

A workshop by [[Ahmad Osman]] (founder and CEO of Osmantic) at the AI Engineer Code Summit, San Francisco, 10 November 2026, posted 21 November ([video](https://www.youtube.com/watch?v=GKSQYbELDzw)). His thesis: "you don't need frontier intelligence at every step"; which model, quantization, engine and box to use depends on the workload, and each must be tested on your own hardware and task. "Open source AI is an optimization problem. Local AI is a user experience problem." He ran through about 100 of 170 slides; the slides carry most of the numbers, often with their sources.

Many figures are second-hand (OpenRouter, Artificial Analysis, Airbnb, Unsloth, DeepSeek, Together) or come from Osmantic's own Local AI 201 runs with Hugging Face; the slides label vendor figures as such. Osmantic sells ODS, its local inference stack, so its own numbers are self-reported.

## Key Points

### Why now

- Local caught up on one task: Qwen3.6-27B (dense, FP8) on one RTX PRO 6000 answered a blind "explain how a transformer generates one token" prompt at 51 tok/s decode and 5.0 s total, against GPT-5.5 on OpenAI's cloud at 34 tok/s and 12.2 s; "one user, one question: the desktop wins" (03:09, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- A laptop built a playable game with Qwen3.8-Flash-Next (125B total, 6B active) on an ASUS ProArt laptop with RTX Spark and 128 GB: 60 tok/s decode (peak 87), 1,000-1,500 tok/s prefill, 37 W, 89 of 96 GB used, built locally with Osmantic's own Portal harness, no cloud (01:47, slide; Osmantic's numbers) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Agents now produce most tokens: per OpenRouter's October 2026 data, agents have generated more tokens than humans since February 2026 (04:37) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). METR task length doubles about every four months; "longer tasks burn more tokens. Where they run is now a budget question" (04:08, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[METR Time Horizon]].
- Open models rose from 13 to 51 on the Artificial Analysis Intelligence Index v4.1 in 17 months and in June 2026 matched the closed frontier of March (05:05, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Tokens versus dollars (OpenRouter, October 2026, slide): per task, open models lead by tokens (Jev 1.13 in classification, Step 5 Preview in summarization at 67%, GLM-5.3 Flash in data extraction, DeepSeek V4.1 Flash in debugging, tool dispatch and shell execution) while Opus 5.5 leads by spend in five of six tasks. "One job, two tiers: a cheap model for the volume, the frontier for the hard cases" (06:48) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Model Routing]].
- Most agent time is not decoding: an agent mostly waits on a shell command or tool result, so "you're still going to be bottlenecked more by processing time" than by tokens per second, and a single RTX 3090 is useful (07:15) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-07-58.jpg]]

- The open-closed gap depends on the test (November 2026, slide above): 43 points behind on HLE Diamond (80.2 vs 37.3), 32 on WeirdML v3, 21 on FrontierCode 2.0, 18 on the AA Intelligence Index v5, 1 on GDP.pdf, and 2 ahead on Terminal-Bench 4.0 (67.2 vs 65.2). "So we have an eval problem" (07:58) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). He distrusts the AA Index v5 ranking Claude Haiku 5.5 above DeepSeek V4.1 Flash (03:35, 36:39) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Small models found the showcase bugs too: the security vendor AISLE reran a frontier model's showcase bugs on small models; 8 of 8 spotted the overflow in an isolated function, down to 3.6B active parameters at $0.11 per million tokens, and small open models beat most frontier ones at telling a real bug from a look-alike; recognizing patched code was shaky and whole-codebase discovery was not tested ("vendor study; isolated code", slide). "The model was enough for the step. The system around it is the work" (08:52) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Opus 5.5 as a specialist: RL'd "to an extreme extent for coding", trusted to execute and write good code but not for novel problem solving or out-of-distribution research; Osman calls it "a small and specialized model" next to GPT-6 Astra or Fable, and predicts Opus 5.5's level will reach open weights around March 2027 (slide) and a 1B model that beats it "in three years or less" (06:10, 09:22, 38:52; forecasts) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Fable]].

### "Local" and the agent-made trailer

- Claude Opus 5.5 made the talk's trailer end to end in about six hours: it found clips and music and built the overlays, while two RTX PRO 6000s ran Qwen3-VL-8B to tag photos and SeedVR2-7B to upscale video, a MacBook did FFmpeg cuts and the final encode, and a human picked the A/B winners. Moving the Mac's 8 minutes to the GPUs would have saved 2-4 minutes, "not worth the setup" (11:00, slides) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- "The cloud is pretty much someone else's basement": "local" is three places, this machine, a box you run (owned or rented), or someone's API; the three questions are who runs it, where it runs and what crosses the link (12:34, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Local Inference]].

### Will it fit?

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-14-06.jpg]]

- "Capacity sets the biggest model. Bandwidth sets how fast it talks" (slide above): at 4-bit weights with 20% headroom, an RTX 5090 (32 GB, 1,792 GB/s) fits about 45B and caps a 15 GB dense model at about 120 tok/s; RTX PRO 6000 (96 GB) about 135B at the same ceiling; DGX Spark and Strix Halo (128 GB, 273 and 256 GB/s) about 180B at 17-18 tok/s; M5 Ultra Studio (512 GB, about 1,200 GB/s) about 700B at 80 tok/s. The slide says these are ceilings from vendor specs ("not measured speed") (14:06) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Offload makes a giant model runnable, not fast: in February 2025 KTransformers ran DeepSeek R1 (671B) on his 14x RTX 3090 box with about 13 GB of attention layers on one GPU and about 390 GB of experts in system RAM, at 8.24 tok/s for one user, with 13 cards idle. "Inventory is not placement" (14:08, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Open models shrink fast: gpt-oss (120B) arrived about four months after R1 at about a fifth of its size and "way more capable" (14:36) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Quantization is not one thing (15:57): PTQ (plain or calibrated), QAT, QAT plus LoRA and QAD differ in what changes and what the target is ("calibration reads the model; training changes it; distillation changes it toward the teacher", slide). Dynamic recipes like [[Unsloth]]'s keep heavily used layers at 16 or 8 bits and push rarely used ones down to 1 bit; "just putting everything at four bits is probably going to nuke the model" (17:10) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Quantization#Dynamic quantization]].

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-18-14.jpg]]

- "Test the job, not the label" (slide above, Unsloth's vendor figures): on DeepSeek V3.1 (thinking) Aider Polyglot pass-2 accuracy went 76.1% baseline, 75.6% "3-bit", 66.7% "2-bit", 57.8% "1-bit" (a 24% loss); on GLM-5.3 top-1 next-token agreement with the full model was 94.3% at "4-bit" (467 GB), 88.9% "3-bit", 78.5% "2-bit" and 72.6% "1-bit" (217 GB), which the slide says is not task accuracy (18:14) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

### Will it be fast?

- Prefill is compute-bound and decode memory-bandwidth-bound, so a long prompt raises time to first token, and the hardware to buy depends on the workload (18:56). "Max tok/s ≈ memory bandwidth ÷ model size": the same 13.5 GB model caps at about 20 tok/s on a DGX Spark (273 GB/s) and about 133 tok/s on an RTX 5090 (1,792 GB/s), 6.6x apart (slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Dense versus MoE on a Spark: a 27B dense model reads all 27B parameters per token, so it is much slower there than an MoE (19:50) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-21-06.jpg]]

- "Decode speeds up with the bytes. Prefill does the same math and pays to unpack" (slide above, measured by others): Phi-4-mini on an iPhone went 14 to 18 tok/s from PTQ to QAT and 18 to 27 tok/s from 4-bit to 2-bit with TorchAO kernels; Gemma 3 27B on a B200 from BF16 to NVFP4 used a quarter of the HBM for 1.35x; llama.cpp Llama 3.1 8B from F16 to Q4_K_M went 29 to 72 tok/s in decode but 923 to 822 tok/s in prefill (21:06) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Software lags on Apple: an M5 Ultra is said to have about 1.2 TB/s against the DGX Spark's 273 GB/s, "somehow two DGX Sparks still beat the M5" in decode; "if you have a lot of time, go buy an Intel GPU", otherwise NVIDIA and CUDA, which an agent can help optimize (21:06) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). Inference: the slide in the previous section gives the M5 Ultra Studio an 80 tok/s ceiling against the Spark's 18, so "beat" refers to measured software, not specs.

### Will it serve?

- One user per machine (Local AI 201 with Hugging Face, Qwen3.6-27B on all four): RTX PRO 6000 tower (FP8, vLLM) 51 tok/s with 0.04 s TTFT, M5 MacBook Pro (Q4_K_M, llama.cpp) 23 tok/s, Strix Halo 12, DGX Spark 11 (23:14, slides; Osmantic's runs) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-25-00.jpg]]

- Fifty users per machine (slide above): the tower reached 1,291 tok/s aggregate and finished all 50 streams in 4.1 s, while the Spark, Strix Halo and MacBook each stayed at 32 tok/s and took about two and a half minutes, because their stacks ran requests sequentially. "This is a software problem", and "'It runs' is a demo. 'It serves' is system design" (23:39, 25:48) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Inference Engines]].
- One engine per model per chip: llama.cpp supports NPUs and Raspberry Pis, so it takes shortcuts and cannot optimize for one platform; Osman wants engines tuned per model and chip, contributed to ODS, which picks "the best inference engine out there for the model of your choice", not only llama.cpp or vLLM (24:07, 31:18) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). He expects most of the next year's engines and formats to be "thrown in the trash", and suggests starting with an agent on kernels for a 0.8B model (25:50, 26:34) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Nine questions before you pick an engine (slide): hardware, does it fit in fast memory, prefill or decode bottleneck, context and concurrency, dense/MoE/multimodal, local or fleet, which quant has fast kernels on your engine, interconnect, and latency/throughput/cost/privacy (26:34) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-27-16.jpg]]

- Same open weights, different host, different score (slide above, OpenRouter export, November 2026, observational): GLM-5.3 on GPQA Diamond scored 87.9% on DigitalOcean, 87.0% on Z.ai and Wafer, 82.9% on Morph and 81.5% on Tenstorrent, with output tokens per task from 16.9K to 61.3K. "Measure the endpoint, not the name" (27:16) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Your scoreboard can be wrong too (slide): 50 tasks a day needs a ±12.8% swing to count (MarginLab tracker); a SWE-Bench Pro audit found 24% false negatives and agents that read the answer from git in 33 of 38 cheated trials; a new answer parser moved scores 4.66 points across 3,751 models (Hugging Face); the space after "Answer:" swings accuracy up to 11% (EMNLP 2025); FrontierMath v2 corrected 42% of problems. "Enough cases, a checked grader, a frozen harness. Then compare" ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Agent Benchmarks]], [[Reward Hacking]].
- Measure TTFT, tokens per second per user ("and again per agent"), requests per second and task accuracy on your own hardware; "you can't just ... trust the numbers being posted online" (27:57) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

### Three levers

- The whole pipeline matters: a tokenizer rewrite 100x faster made the whole request only 1.1% faster; "it's system engineering, and you need to optimize every part of that pipeline" (28:25; company name unclear) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Speculative decoding: a cheap drafter guesses several tokens and the model checks them in one pass, "the output is the model's own. Only the time to produce it changes" (slide); over the summer many llama.cpp forks added DFlash support (29:27) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Speculative Decoding]].
- FlashStates (Together AI, UIUC and UT Austin, a vLLM v0.33 fork released 9 November 2026, Apache-2.0): vLLM saves a hybrid model's recurrent state only at block boundaries, so the gap to the turn's end is prefill paid again; FlashStates captures the state at a request's exact end, stores it with the KV blocks it depends on and evicts them together (outputs bit-identical per the authors), and keeps only checkpoints whose prefill seconds saved per block of memory pay. Osman read the paper the day before and warned he might be wrong; he reports about 1.5x to 3.14x gains (29:57, slides) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[KV Cache#State caches in hybrid models]].
- Strata (an MIT-licensed engine on GitHub, v0.2.13): an engine built around one model and one PC, running Qwen3.8-Flash-Next (125B/6B active) on a 12-24 GB GPU and 64 GB of RAM by placing weights by how often they are read: attention and DeltaNet layers, routers, shared experts, the hot KV cache and an expert cache on the GPU; all 24,576 experts pinned in RAM with the CPU computing those the GPU lacks; the 28.8 GB n-gram (Engram) table on the SSD. "The slowest link you cross sets the pace" (32:46, slide; the author's description) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

### The catch: the system around the model

- A local agent with Qwen 3.5 27B on an RTX 5090 in Claude Code could not change the GPU's RGB lights until it was given a search engine; Claude Code ships with web search, a local setup may not. "We shouldn't be asking a model [to do] tasks without ... search access" when its training data predates the tool or hardware; ODS ships with one. A bad first experience means people "will never try again" (32:56) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Harness Engineering]].
- Exo (a research agent runtime, arXiv 2611.00463, October 2026, unrelated to [[EXO Labs]]): the agent may edit its harness (tools, prompts, context rules, memory) but not the weights, the append-only run history, earlier versions or credentials, and a guardian admits each edit (default check: it builds). On held-out work it cut model cost 35-61% on repeated tasks with comparable correctness; on one-off quests it cost $0.28 a point against $0.24 for Codex and $0.21 for Pi (authors' runs on hosted models). "Decisions it kept repeating became code. Novel work still needs fresh reasoning" (35:08, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Encode Lessons in Structure]].
- "A probability is not a permission" (slide): a classifier's 0.99 is the model's preference for one label, not a calibrated probability; it can route an email but not refund or send it out, which needs a ledger check, scoped code and a written policy (36:00) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Agent Permissions]].

### The money

- Specialize from your traces: at OpenRouter about 53% of general-coding accounts switched models, while translation and summarization users stay put (36:13). Airbnb's November 2026 post: a fine-tuned Gemma4-E2B (2.3B dense) pricing-policy classifier went from F1 0.563 to 0.902 on 10,000 held-out examples, 35 ms median and 85 ms p99 on one RTX PRO 6000, against similar quality and about 900 ms median from frontier APIs, "frontier quality at 1% of the cost" (37:06, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Fine-Tuning]], [[Small Language Models]].
- Recipe: with traces from frontier-model agents, build an eval pipeline, then a synthetic data pipeline, then RL a small model (37:30) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). Specialization and placement are separate choices: Fireworks' Ember-1, built on Kimi K3, claims about 40% fewer reasoning tokens at comparable quality on its own evals behind an API (vendor-reported, slide) (38:36) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-39-32.jpg]]

- "Same GPU. Same model. Utilization moves the cost 100x" (slide above, illustrative): at $2 per GPU-hour and the 1,291 tok/s burst rate, Qwen3.6-27B costs $43.03 per million output tokens at 1% busy, $4.30 at 10% and $0.43 at 100%, against $20 for Opus 5.5 and $0.60 for DeepSeek Flash off-peak; GPU floor = $/hour ÷ (tok/s × 3,600 × busy fraction) × 10⁶ (39:32) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Inference Economics]].
- Below a threshold, rent, do not buy, and do not trust cheap APIs blindly: a provider can advertise Kimi K3.1 Pro at about $0.30 per million tokens and route you to a Qwen 3.5 35B MoE behind it; "trusting the infrastructure of the models that you run is very important" (39:32) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- Price does not track quality (LM Arena WebDev, November 2026, slide): Opus 5.5 max leads at $8 blended per million tokens, GPT-6 Astra max costs $20, DeepSeek V4.1 Flash-1017 ranks close behind at $0.26, "30x cheaper. Price your own job" (41:21) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).
- "APIs bill per token. GPUs bill per hour": Airbnb's crossover for the same job is about 15-30 requests per minute; below it the API is cheaper, at thousands of requests per minute one RTX PRO 6000 is about 100x cheaper (cloud rental vs October 2026 list prices, 71% cache hits assumed, slide). Renting GPUs on the fly from a CLI (Modal's, per the speaker), started and stopped by an agent, covers short jobs (42:15) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Modal]].

### Owning it

- Owning hardware means maintenance: dependencies, silent failures, dying hardware and redundancy. From Osmantic's render pipeline: a DGX Station driver mismatch with a 93% full disk, one `pip install` that pulled the wrong CUDA build, a script that printed DONE after FFmpeg died. "Own the box, own the on-call: health checks, pinned images, a fallback route" (43:29, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-44-10.jpg]]

- "The deployable unit is a tested configuration" (slide above): identity (model and file revision, tokenizer and chat template, tool schema and parser), execution (runtime, kernels, GPU, context, concurrency, precision, sampling) and acceptance (task cases and thresholds, p99 latency under load, rollback and fallback). "Users shouldn't need a model menu. Engineers need a manifest. Change one part, rerun the checks that depend on it" (44:10) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Self-Hosted Inference#Production setup]].

### The line moves

- Plan for the model you will run next year: intelligence per parameter, specialist models and better engines keep moving capability onto smaller hardware. His 14x RTX 3090 box ran Llama 2 7B in 2023 and each GPU now runs a Qwen 3.5-class model; RTX 3090s that cost him about $400 now sell for $2,700 in Canada (44:21). Qwen 3.6 27B dense beat the 15x larger 397B MoE (17B active) a month after Qwen 3.5's dense model had not (45:34) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-48-16.jpg]]

- DeepSeek's global KV cache at 32K tokens per user shrank 437x (slide above, vendor-reported): V1 (November 2023) 12.8 GB, V3.2 (December 2025) 1.6 GB, V4 Flash (April 2026) 115 MB, V4.1 Flash (September 2026) 29 MB, against 4.3 GB for the talk's plain GQA example. "Recompute the full memory budget for each architecture" (46:56) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[KV Cache#Shrinking the cache]].
- Software only, same silicon (slide): DSpark +60-85% speed per user and Together up to 2.6x throughput (vendor), DistServe 7.4x more requests within SLO (paper), and ODS on RTX Spark running Qwen3.8 Flash Next in NVFP4 at 72 tok/s decode on Osmantic's own engine (its measurement). Together's compiler agents hot-reload engine candidates instead of restarting, cutting setup from 467 s to 9 s per experiment for 252x more experiments (vendor report) (49:36, 50:10) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Together AI]], [[Prefill-Decode Disaggregation]].
- What to run on each box (9 November, slide, capacity estimates from Artificial Analysis v5.0.1, "not local benchmarks"): 32-128 GB at 4-bit, Nanbeige4.3-33B or Qwen3.8-27B (AA 20); 256 GB, GLM-5.3 Flash or MiMo-V2.6-Flash (28/27); 512 GB, Ling 3.1 Flash or MiniMax-M3.1-Flash (30/29); about 750 GB, DeepSeek V4.1 Flash-1017 or GLM-5.3 NVFP4 (33/32); an 8x B300-class node, Kimi K3.1 Pro at 2.8T/104B (46); hosted references Fable 5.2, Gemini Carbon and Opus at 65/60/59. "An index chooses candidates. Your task eval chooses the deployment" (50:24) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Open-Weight Models]].
- A checkable prediction: on 16 January 2026 he predicted Claude Code with Opus 4.5-quality models running locally on one RTX PRO 6000 before the end of the year; he says Qwen 3.6 27B did it by April (50:32, slide) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

### Continual learning

- His next bet: continual learning "will not happen from cloud platforms" because providers train for their "normal distribution of users"; otherwise "we're stuck with markdown files and ... memory hacks", harnesses whose skill and memory files become "bloated and useless" (48:07) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). See [[Continual Learning]].

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-53-30.jpg]]

- Four things called "learning in the weights" are not the same (slide above): Engram memory writes lookup embeddings and ships in a 748B model (DeepSeek V4.1 Flash); EngramEdit writes one fact into that memory, 2,000 edits in a row shown; weight-space edits change 0.016% of a 0.8B model and repaired one loop; the combined system, writing your outcomes while the routed models stay frozen, has shown "nothing yet: the bet". His recipe: Engrams plus decision models plus weight edits equals continual learning, and Engram lookups run on CPU with RAM or SSD (52:21) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]). Looped models (one model running its own layers again) trade time for memory, more depth from the same parameters (54:04, slide).
- Guard against reward hacking when you evaluate; "having high taste is very important [in] data and evaluations. There's a reason that every eval out there is being hacked right now" (54:34) ([[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]).

## Entities

- [[Ahmad Osman]]: founder and CEO of Osmantic; ODS and the Portal harness.
- [[NVIDIA]]: RTX PRO 6000, RTX Spark, DGX Spark, DGX Station; CUDA as the reason to buy NVIDIA.
- [[Unsloth]]: dynamic quantization recipes and the quantization accuracy figures.
- [[Together AI]]: FlashStates (with UIUC and UT Austin) and the Together Compiler.
- [[Modal]]: CLI for renting GPUs on the fly (per the speaker).
- [[EXO Labs]]: named only to say the Exo paper is unrelated.
- [[Fable]]: Anthropic model family used as a reference point.
- Mentioned without pages: Airbnb, AISLE, OpenRouter, Artificial Analysis, Hugging Face, DeepSeek, Fireworks, KTransformers, Strata, DigitalOcean, Tenstorrent, MarginLab, Chris Alexiuk (thanked).

## Concepts

- [[Local Inference]], [[Self-Hosted Inference]], [[Inference Engines]], [[Inference Economics]], [[Quantization]], [[KV Cache]], [[Speculative Decoding]], [[Prefill-Decode Disaggregation]], [[Small Language Models]], [[Open-Weight Models]], [[Fine-Tuning]], [[Model Routing]], [[Agent Benchmarks]], [[Reward Hacking]], [[Harness Engineering]], [[Encode Lessons in Structure]], [[Agent Permissions]], [[Continual Learning]], [[METR Time Horizon]].

## Notable Quotes

- "Open source AI is an optimization problem. Local AI is a user experience problem." (01:20)
- "You don't need frontier intelligence at every step." (10:24)
- "The cloud is pretty much someone else's basement." (12:34)
- "'It runs' is a demo. 'It serves' is system design." (slide, 25:48)
- "Measure the endpoint, not the name." (slide, 27:16)
- "Continual learning will not happen from cloud platforms." (48:17)

## Transcript Corrections

- 01:47, 02:14 "RTX Park" → "RTX Spark" (slide)
- 01:47 "portal harness" → "Portal harness" (description)
- 03:09 "6 27 billion parameter" → "Qwen3.6-27B" (slide)
- 03:35, 05:26, 36:39 "Anthropic Haiku 5.5", "high Q5.5", "Hiku" → "Claude Haiku 5.5" (VOCABULARY.md, context)
- 06:10, 08:56, 38:52, 41:21 "O best 5.5", "Ovis 5.5", "Obis 5.5" → "Opus 5.5" (slides)
- 06:48 "DeepSeek V4 Brain 1 Flash and Jeff" → "DeepSeek V4.1 Flash and Jev" (slide, VOCABULARY.md)
- 07:58 "HELLE Diamond" → "HLE Diamond" (slide)
- 09:54, 10:24 "Ahmed Osman", "Osmotic" → "Ahmad Osman", "Osmantic" (metadata, slide)
- 11:39 "of scaling videos, of scaling audio" → "upscaling" (slide: SeedVR2-7B upscales)
- 11:39 "baking AB winners" → "picking A/B winners" (slide)
- 14:36 "01" → "o1" (context)
- 14:36 "GBT OSS" → "gpt-oss" (VOCABULARY.md)
- 16:32 "Daniel and Mike all from Unsloth" → "Daniel and Michael from Unsloth" (wiki page Unsloth; Inference: "Mike all" is Michael Han)
- 19:24 "patching" → "batching" (context)
- 19:50, 32:56 "one 3.5 27 billion", "Queen 3.5 27 B" → "Qwen 3.5 27B" (context, VOCABULARY.md)
- 20:36, 46:26 "GPT-4 all" → "GPT-4o" (VOCABULARY.md)
- 21:37 "Max Apple", "Coda NVIDIA" → "Mac/Apple", "CUDA" (context)
- 22:25, 50:54 "Quince 3.6 27", "Quince 3.6 27 day" → "Qwen3.6-27B" (slide)
- 24:07 "open a BR into ODS" → "open a PR into ODS" (context)
- 29:27 "the flash" → "DFlash" (VOCABULARY.md)
- 29:57 "flash data" → "FlashStates" (slide)
- 30:14, 31:18 "VLM", "VLLM", "llama CBB" → "vLLM", "llama.cpp" (slide, VOCABULARY.md)
- 31:45 "Ngram table tables" → "Engram tables" (slides: "n-gram table", "Engram memory")
- 33:22 "GB fans" → "GPU fans" (context)
- 34:23 "locomotives" → "local models" (context)
- 35:08 "X Labs" → "EXO Labs" (wiki page)
- 39:32 "Kimi K 3.1 Pro" → "Kimi K3.1 Pro" (slide)
- 42:15 "model has an amazing CLI" → "Modal has an amazing CLI" (wiki page Modal; Inference: context only)
- 47:24 "100 times faster to can I use her" → "100 times faster tokenizer" (context, 28:25)
- 49:09, 53:30 "plotted", "markdown plot" → "bloated", "markdown bloat" (context)
- 49:36 "Quince 3.8 Flash Next" → "Qwen3.8-Flash-Next" (slide)
- 50:32 "Obas 4.5" → "Opus 4.5" (slide: tweet)
- 51:55 "1 billion by GPU" → "Buy a GPU" (slide)
- 51:55 "Chris Alex from NVIDIA" → "Chris Alexiuk from NVIDIA" (VOCABULARY.md)
- 52:21, 53:28 "anagrams", "any graphs" → "Engrams" (chapter title, slide)
- 53:28 "innovate programming" → "weight-space programming" (slide footnote)
- 54:04 "container learning" → "continual learning" (context)

## Open Questions

- Quantization accuracy, talk versus slide: he says GLM 5.3 at 4-bit "is able to recall about 94% of its accuracy, while a year ago DeepSeek-V3.1 was only able to do 76.1" (18:14); the slide shows 76.1% is DeepSeek V3.1's unquantized baseline on Aider Polyglot and 94.3% is GLM-5.3's top-1 next-token agreement, "not task accuracy". The wiki follows the slide.
- DeepSeek KV figure: spoken "13 gigabytes for 400,000 tokens to 29 megabytes ... for 1,000 tokens" (46:56); the slide says 12.8 GB to 29 MB per user at 32K tokens (vendor-reported). The wiki follows the slide.
- FlashStates gains: "referral tokens per minute [?] being almost tripled", 1.5x to 3.14x depending on the model, read from a paper skimmed the day before, with his own disclaimer (30:14). The metric name is unclear.
- The faster tokenizer at 28:25 comes from "a company called Actual Inc. [?]"; name not on the frames kept.
- "D D tree support [?]" in llama.cpp forks (29:27): possibly a speculative-decoding tree method; unclear.
- Harness debate: the search-engine example and Exo's harness rewriting support the view that the system around the model decides results ([[Daniel Han]], [[Alex Cheema]]); imec found the harness barely changes resolve rate ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]). Osman's examples are capability failures (no search), not resolve rates, so they do not settle it.
- Host spread: GLM-5.3 differs by about 6 points on GPQA Diamond across OpenRouter hosts (observational); Daniel Han found up to about 14 points on τ²-Bench for GLM 5.2 ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Different benchmarks and dates; both say measure the endpoint.
- Possible new line: the trailer pipeline and agent-made media (11:00) touch AI video production, out of scope here.
