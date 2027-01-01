---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-11-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-13-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-18-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-58-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-05-24.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-17-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-43-34.jpg]]"]
related: ["[[Alex Cheema]]", "[[EXO Labs]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Prefill-Decode Disaggregation]]", "[[Inference Economics]]", "[[KV Cache]]", "[[Quantization]]", "[[GPU Kernels]]", "[[Continual Learning]]", "[[Small Language Models]]", "[[Open-Weight Models]]", "[[Harness Engineering]]", "[[Prompt Caching]]", "[[NVIDIA]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-08-07 Compression at the Edge]]", "[[Tailscale]]", "[[Andrej Karpathy]]", "[[Agents as Distributed Systems]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, local-inference, inference, prefill-decode-disaggregation, hardware]
aliases: [Run Frontier AI at Home, Frontier AI at Home Literally]
---

A 1h45 workshop by [[Alex Cheema]] ([[EXO Labs]]) at AI Engineer, posted 26 May 2026 ([video](https://www.youtube.com/watch?v=ESbWpPT_9-o)). His case: local inference is decode-bound, so what counts is memory capacity, memory bandwidth and energy per byte; there is "a 100x" in price-performance left across kernels, orchestration, harness, models and hardware; and the cloud's batching advantage shrinks once agents, search and per-user weights run locally. The live demo runs GLM 5.1 (about 1T parameters, 4-bit) across four Mac Studios over Thunderbolt 5 with RDMA, and offloads prefill from a MacBook to an NVIDIA Spark-class box.

Most of the session is Q&A and live demo. All speeds are spoken or read from the demo screen, on EXO's own setup, without controlled benchmarks (self-reported). Inference: the workshop ran around 8 April 2026, the date on the demo screen and the day after GLM 5.1's release, so it is earlier than Cheema's July 2026 panel ([[2026-07-11 State of the Union Why Local Why Now]]).

## Key Points

### Why local

- "Not your weights, not your brain" (Cheema quoting [[Andrej Karpathy]], 02:31). EXO's name comes from exocortex: if AI becomes an extension of yourself, "do I actually want to rent my brain?" ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- Access risk (03:30): a friend doing penetration testing was locked out of three API providers (Claude, Gemini, ChatGPT); with centralized systems "you're relying on a few organizations", which he expects to "rent seek" in a power-law closed world ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- Inference, not training, is EXO's focus: "if the only option is to buy a million dollars of hardware to run [a] frontier model, then that's like a massive barrier" (05:54). He cites Sara Hooker's "The Hardware Lottery": research follows the hardware built for training (data-center GPUs and FLOP economics), leaving inference-friendly ideas unexplored (06:29) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

### Low-hanging fruit across the stack

- Kernels (07:40): Qwen 3.5 on Apple silicon ran about 50% slower than its theoretical speed (about 150 tok/s, under 10 ms per token), because many small kernels were launched separately; fusing them gave +30% (self-reported) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[GPU Kernels]].
- Harness (09:50): the same model in Claude Code and in OpenCode gives "completely different performance", which matters most locally "because you're super resource constrained"; a hardware-aware harness can gain a lot (no numbers) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[Harness Engineering]].
- The 100x thesis (22:05): changes to harness, models and kernels compound, so "there's still ... a 100x in terms of like price to performance in there"; within about 18 months $5,000 should buy "close to frontier level performance running quite fast", through co-design across the stack, as data centers already do (he names NVIDIA's Groq deal and MoE-specific hardware) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

### Local inference is a decode problem

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-11-20.jpg]]

- Training is FLOP-bound; inference is mostly memory-bound, and a single local user cannot batch, so everything runs at low batch size (10:35) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- Prefill (compute-bound, builds the [[KV Cache]]) "doesn't actually matter that much" locally, he argues, because a good harness keeps the prompt stable and gets cache hits; Claude Code's `/context` shows most of the prompt is system prompt and tools that rarely change. Long-prompt benchmarks overstate it (11:28–12:28) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[Prompt Caching]].
- Decode needs three things (13:07, slide 13:58): (1) memory capacity in GB, a hard requirement, since a model that does not fit is loaded from disk; (2) memory bandwidth in GB/s, which sets the speed; (3) energy per byte in J/GB, which sets power ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-13-58.jpg]]

- Phones (14:24): an iPhone battery holds about 10-15 Wh and inference draws about 10-15 W, so about an hour of battery; EXO's phone runs some 18 months earlier got too hot to hold. He puts useful phone inference "many years out" (50:22) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- Intelligence per joule (15:50): a Stanford Hazy Research group tracks task accuracy divided by energy (they call it intelligence per watt; Cheema says "per joule" is the right term). The slide shows accuracy per joule rising 18.0x from April 2024 to August 2025, 5.9x from hardware and 3.1x from models, over state-of-the-art model-hardware pairs from Llama 3 8B on a Quadro RTX 6000 to gpt-oss-120B on an Apple M4 Max ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-18-58.jpg]]

- Consumer memory (16:46): 128 GB at 614 GB/s on an M5 Max MacBook (slide); the demo Mac Studios have 512 GB, an option Apple has since dropped (256 GB remains) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

### Cost of a frontier open model at home

- GLM 5.1 (released the day before) is "probably the frontier model now for for open source": about 1T parameters, about 1.5 TB at native precision. On four 512 GB Mac Studios that is "like $40,000 of hardware" at "something like 20 tokens per second", against about 50 tok/s people are used to in the cloud (20:17–21:59) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- He would not yet tell friends to spend $5,000 unless they want to experiment, but within two years expects boxes you buy "and you never have to pay for a token again", only electricity (24:07–24:55) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

### Local and cloud will bifurcate

- Each use case follows an S-curve with "massive diminishing returns" past a threshold of intelligence: dictation (Wispr Flow) needs low latency and little intelligence, as do summarization, to-do lists and email summaries; curing diseases needs the biggest models. So most consumer work runs locally and the rest needs "billions of dollars of compute" (26:35–29:45) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[Small Language Models]].
- Specialized chips (34:09): from general-purpose GPUs through Cerebras and Groq to Taalas (hardware built for one model); with the frontier moving every 3 months "by the time you built the chip, it's useless", but if use cases plateau, 20 specialized models on a few specialized chips could replace one monolithic API model ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

### Heterogeneous hardware: prefill on one box, decode on another

- Audience point (38:20): Macs fit big models but are slow, an RTX 5090 is fast but holds 32 GB. Cheema agrees: the 5090 has about 1.5-2 TB/s (GDDR7), a 512 GB Mac Studio has more than 10x the memory but about 800 GB/s and about 10x less compute; "you want both" (39:25) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- The Spark (an ASUS build, about $4,000) has more compute, so it runs prefill; the Mac has more bandwidth, so it runs decode. Finer splits of the model across devices are "actually the most cost-effective thing to do"; EXO is working on plugging an RTX directly into a Mac for "like a 3x speedup" on large models (41:47–43:34). He compares it with NVIDIA pairing Groq chips with GPUs and Cerebras with AWS Trainium (44:04) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[Prefill-Decode Disaggregation]].
- Dense versus MoE (45:19): a dense model (Gemma 4 dense) wants a small, fast memory, so it suits the RTX; a Mac's high memory-to-bandwidth ratio suits sparse MoEs ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- Demo numbers (01:29:24, 01:41:28): the MacBook has 546 GB/s, the Spark 273 GB/s and four times the compute, a 12x difference in compute-to-bandwidth ratio. The KV cache is streamed from Spark to MacBook over 10 Gb Ethernet and must overlap with compute, or the phases run sequentially. A paper-summary prompt took about 7 s to first token on the MacBook alone (7,201 ms on screen, gpt-oss-20b) and 4.8 s split across both; Cheema calls it "around 2x" end to end on a larger prompt. No speedup for short prompts ("If you're just saying hello, it does no speed up") (self-reported live demo) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-43-34.jpg]]

### Batching is not the cloud's permanent advantage

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-05-24.jpg]]

- With millions of users the cloud batches requests and climbs the utilization curve; "if your unit economics are 100 times better in the cloud than local, well then local is always going to be super expensive" (53:00–54:20) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[Inference Economics]].
- Three reasons a single local user still batches (slide 58:40) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]):
  1. Multi-agent: one request fans out to several collaborating agents (Grok 4.20 runs four or more), so batch size might be 8, where a Mac gets good utilization (54:36).
  2. Search-based test-time scaling: best-of-N with a trained verifier, beam search, lookahead search; he cites Hugging Face research where a 1B model with more test-time compute matches bigger models (55:44).
  3. Personalized weights through continual learning (test-time training): each user's weights differ, "now there's no such thing as context anymore", and this "would completely break cloud unit economics because now you can't batch"; if the whole model changes, local gets "like 10x better ... relative to cloud" (57:26–59:12). See [[Continual Learning]].

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-58-40.jpg]]

- Utilization of his own cluster "is pretty low at the moment"; he still uses Opus and Grok a lot. He expects it to rise with an always-on personal agent that runs 24/7 because tokens are free (59:37–01:02:12) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- Renting spare capacity (01:00:34–01:07:19): only interesting at scale (a million EXO clusters, "a gigawatt of compute"); inference distributes easily in a data-parallel way since each home cluster already holds the model. Today's projects are "at the wrong level of abstraction": rent the use case, not the hardware, for example a cheap API for tasks done within 24 hours that can be retried. Renting hardware for profit alone, like home crypto mining, will not pay ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

### The EXO app and cluster

- One app per device, running in the background; devices discover each other and form a mesh, and EXO picks how to split the model for the hardware it sees. Each device exposes the same HTTP API and dashboard; EXO uses [[Tailscale]] for remote access rather than bundling it (47:23–51:10) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[EXO Labs]].
- RDMA over Thunderbolt 5 (01:09:06): latency between Macs fell from about 300 µs to single-digit microseconds. Tensor parallelism needs two synchronizations per layer, so about 120 per token for a 60-layer model (Kimi, DeepSeek): about 40 ms of communication per token at 300 µs, under 1 ms with RDMA, which is what makes clustering faster than one device rather than only bigger. Enabling RDMA needs booting the Mac into recovery mode; M3 Ultra, M4 Pro/Max and M5 Pro/Max have Thunderbolt 5 ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- Demo (01:11:18): GLM 5.1 at 4-bit (almost 400 GB; about 112 GB per Mac) runs tensor-parallel with MLX RDMA across four Mac Studios at 100% utilization on all of them; Qwen3.5-35B-A3B (4-bit) on two of them showed 80.5 tok/s and 504 ms TTFT on screen. New models must be converted to MLX: GLM 5.1 needed only a weight conversion because GLM 5's architecture was already supported, while Gemma 4, whose KV cache works "very different[ly] to like any other model", took real work (01:13:21) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-17-06.jpg]]

- Event sourcing (01:21:23): each node writes an append-only log, logs are merged, and a joining node replays the cluster's history; this gives consistency when devices come and go so in-flight requests are not lost. EXO keeps a live view of the physical topology to place the model (01:23:43) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). Compare [[Agents as Distributed Systems]].
- Model weights are a pain point: downloads can be a terabyte, and each node needs pretty much the whole model so that a dead node does not orphan its share; models from llama.cpp or other apps must be migrated by hand for now (01:26:15–01:27:16) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

### Benchmarks and the noise problem

- The best sources today are Reddit and Twitter, "and everyone says different things"; AI tools tell citizen scientists they made a breakthrough. "If you like quantize a model to one bit, then you're better off just using a smaller model and not quantizing it"; claims like "Kimi on a MacBook" often hide 1-bit quantization or pruning from eight active experts to two (01:32:21–01:33:52) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]). See [[Quantization]].
- EXO plans a public site with thousands of benchmarks (models, quantizations, pruning) pairing speed (tok/s, prefill time) with quality and intelligence per joule, so you pick a budget (say $10,000) and see the Pareto frontier: GLM 5.1 at about 20 tok/s or Gemma at about 100 tok/s (01:34:24) ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).
- On [[Andrej Karpathy]]'s autoresearch loop used to tune models to a laptop (01:36:54): "a really powerful tool" but without the scientific method (hypothesis, experiment, iterate) "it's a slot machine", and it can silently hurt model quality. Running models from disk is "just too slow": do expert prediction and prefetching, "but do it with normal memory" ([[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]).

## Entities

- [[Alex Cheema]]: EXO Labs; speaker.
- [[EXO Labs]]: the local-inference app and cluster demoed.
- [[NVIDIA]]: the Spark used for prefill; Groq deal as an example of data-center co-design.
- [[Andrej Karpathy]]: "not your weights, not your brain"; autoresearch.
- Plain text (single mentions): Sara Hooker ("The Hardware Lottery"), Hazy Research (Stanford, intelligence per watt), Taalas, Cerebras, Groq, AWS Trainium, Tailscale, Wispr Flow, Hugging Face.

## Concepts

- [[Local Inference]]: the topic; decode-bound hardware, bifurcation, batching.
- [[Prefill-Decode Disaggregation]]: the Spark plus MacBook demo, the first measured (live, self-reported) gain in the wiki.
- [[Inference Economics]]: batching as the cloud's advantage and three ways it erodes.
- [[KV Cache]]: streamed between devices; Gemma 4's unusual KV layout.
- [[Self-Hosted Inference]]: hub.
- [[Quantization]], [[GPU Kernels]], [[Continual Learning]], [[Small Language Models]], [[Open-Weight Models]], [[Harness Engineering]], [[Prompt Caching]].

## Notable Quotes

- "Not your weights, not your brain." (Cheema quoting Karpathy, 02:31)
- "Inference is mostly about memory." (10:35)
- "There's still ... a 100x in terms of like price to performance in there." (22:05)
- "If you like quantize a model to one bit, then you're better off just using a smaller model and not quantizing it." (01:33:20)
- "What you should be renting out is the use case." (01:05:24)

## Transcript Corrections

- 02:01, 47:23, 48:02, 50:22, 01:23:43 "Exa", "Exodus", "Exhale", "Axle", "XO" → "EXO" (title, demo screen, [[EXO Labs]])
- 03:01, 52:11 "Open Claw" → "OpenClaw" (VOCABULARY.md)
- 03:30 "Cloud" → "Claude" (context: an API provider next to Gemini and ChatGPT)
- 06:58 "Sarah Hooker" → "Sara Hooker" (paper on the 08:56 frame; author of "The Hardware Lottery")
- 07:40, 08:33 "quant 3.5" → "Qwen 3.5" (description, VOCABULARY.md)
- 09:50 "closed code" → "Claude Code"; "open code" → "OpenCode" (context, VOCABULARY.md)
- 11:28 "contacts" → "context"; "auto aggressive" → "autoregressive"; "code code" → "Claude Code" (context)
- 15:21 "hazy research" → "Hazy Research" (context: Stanford group behind ThunderKittens)
- 20:17 "intelligence per what" → "intelligence per watt" (context, 15:50)
- 22:59, 44:04 "Grok acquisition by Nvidia", "Groq chips" → "Groq" (context: LPU chips; VOCABULARY.md)
- 26:35 "Myth Mythos" → "Mythos" (VOCABULARY.md)
- 26:35 "Gemini 4 just came out, which is like tiny" → "Gemma 4". Inference: a small open model released in April 2026 fits Gemma 4, not Gemini.
- 27:56 "Whisper Flow" → "Wispr Flow" (VOCABULARY.md)
- 34:09 "Talos" → "Taalas". Inference: the company building hardware for one specific model.
- 54:36 "Grok 420" → "Grok 4.20". Inference: xAI's multi-agent model.
- 01:09:47, 01:33:20 "Kimmy" → "Kimi" (VOCABULARY.md)
- 01:20:31, 01:22:41 "audio mate" → "RDMA" (context: Thunderbolt 5 requirement; "RDMA:ON" on the demo screen)
- 01:36:22 "Simon Woods" → "Simon Willison". Inference: context only (a blogger writing about autoresearch).
- 01:36:22 "auto research" → "autoresearch" (VOCABULARY.md)

## Open Questions

- Does prefill matter locally? Cheema argues it "doesn't actually matter that much" because harnesses get cache hits (11:28), yet his demo's main gain is offloading long prefills, and he says prefill grows "quadratically with the size of the prompt" (01:41:54). Inference: both hold if the cache absorbs the stable prefix and only fresh long inputs (a pasted paper) pay prefill.
- Harness effect: Cheema says the same model in Claude Code and OpenCode gives "completely different performance" (no numbers), siding with [[Daniel Han]]; imec found resolve rate varied little across harnesses for one open model ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]). See [[Harness Engineering#Open Questions]].
- The 100x price-performance and "$5,000 for near-frontier within 18 months" are a forecast; the 30% kernel-fusion gain and the demo speeds are self-reported.
- "I think I'm mostly so ..." and "make it like time keep [?]" (48:31) are unclear; "turnkey" fits the context but is a guess.
- The prefill device: the chapter titles call it an "Nvidia RTX Spark"; Cheema calls it "the Spark", an ASUS build at about $4,000, and its 273 GB/s matches the DGX Spark design. Inference: a DGX Spark-class machine (ASUS Ascent GX10).
- The "Hugging Face research" on 1B-model test-time search is cited without a link; the figure on screen (best-of-N, beam search, lookahead search with a process reward model) matches DeepMind's test-time compute scaling paper rather than a Hugging Face post (Inference).
