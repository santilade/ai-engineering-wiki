---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-02-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-04-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-07-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-09-48.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-11-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-13-08.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-14-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-15-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-16-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-17-08.jpg]]"]
related: ["[[Self-Hosted Inference]]", "[[Inference Economics]]", "[[Open-Weight Models]]", "[[Token Efficiency]]", "[[Harness Engineering]]", "[[Model Routing]]", "[[Agent Benchmarks]]", "[[Prompt Caching]]", "[[Codex]]", "[[Claude Code]]", "[[Pi Coding Agent]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[KV Cache]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-economics, open-weight-models, agent-harness, agent-cost]
aliases: [When Running Your Own AI Models Beats Paying for APIs, Steven Latré imec Talk, imec API vs Infrastructure Study]
---

An 18-minute breakout talk by Steven Latré, head of AI at imec (the Belgian semiconductor R&D centre), at AI Engineer New York on 14 October 2026 (posted 31 October 2026). imec ran "more than a thousand" benchmark runs of long-horizon coding agents (64 SWE-Bench Pro tasks, three harnesses, open-weight models on matched GPU systems, Opus 4.8 through the API as baseline) to price the move from token-based APIs to rented or bought GPUs. Findings: hardware cost rises in steps, not with accuracy; concurrency limits big models more than accuracy does; break-even GPU utilization ranges from 89% on small systems to 15% on 8x B200; GLM-class workloads save about 25% over the API; and the harness does not move resolve rate but can halve the GPU bill ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]). Video: https://www.youtube.com/watch?v=9-Y_oS9OBLc

All figures are imec's own runs on one application (coding assistance); imec is a non-profit research lab whose talk closes by launching an industry alliance (chip providers, system integrators, model labs, infra providers). Each slide links (QR) to a blog post with details, not captured here.

## Key Points

### Stages of AI maturity

- imec's view of the path enterprises take (01:32–03:28): frontier models for everything (2024–2025), then token-based instead of subscription pricing, then [[Model Routing]] as "the first just low-hanging fruit", and as token consumption grows, "taking control of your own stack". Slide "For larger token deployments infra starts playing a role": 1 bootstrapping (cloud API, single model; "take what's available"), 2 scaling (model routing; cost control), 3 integration (leasing infra; predictability), 4 optimisation (owning infra; regulation and security). imec itself is in phase 3 ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-02-34.jpg]]

- Model routing slide: a "right fit" band of model complexity against task complexity, with "too simple" above and "too costly" below ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).
- "Suddenly the design space blows up" (03:42): with an API you choose a model for task complexity; owning the infrastructure adds model reputation ("How can I trust this model?"), harness complexity, model complexity, hardware architecture, inference engine choice, KV cache optimization, GPU availability and the CPU-to-GPU balance ([04:02](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=242s)) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-04-02.jpg]]

### Study setup

- Question (05:00): for the same agentic task performance, what does it cost to move from token-based API pricing to total cost of ownership, and how should hardware, inference engine and harness be configured ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]])?
- Long-horizon tasks chosen deliberately: they are "the first pivot point where taking a hold of your AI stack is really relevant"; for very interactive use "the economics might not be the same" (05:28) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).
- Grid (slide, 07:14): 64 SWE-Bench Pro long-horizon coding tasks; harnesses [[Codex]], [[Pi Coding Agent|Pi]] and [[Claude Code]]; models Opus 4.8 (API), Qwen 3.6–3.8, DeepSeek V4, GLM 5.2–5.3 and Kimi K3; hardware 1x H200, 4x H200, 8x B200 and 8x B300 ("increasing hardware complexity"); measured resolve rate, latency and cost ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]). See [[Agent Benchmarks]].

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-07-14.jpg]]

### Accuracy and hardware cost are not linear

Slide "Different models, different hardware costs – but it's not linear" (resolve rate, % of coding tasks solved) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]):

| Model | Hardware | Resolve rate |
|---|---|---|
| Qwen3.6-35B | 1x H200 | 35.4% |
| DeepSeek-V4-Flash | 4x H200 | 39.1% |
| GLM-5.2 | 8x B200 | 62.5% |
| Opus 4.8 | API | 62.5% |
| Kimi-K3 | 8x B300 | 86.4% |

- Three tiers: models up to a few hundred billion parameters (Qwen, DeepSeek) at 35–40%; GLM "really at Opus level"; Kimi K3 "really crushing it", though Latré suspects some tasks may be in its training set (08:12) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).
- The step function (08:44): DeepSeek is about as accurate as Qwen but 4x more expensive in GPU rental; GLM costs 2.7x DeepSeek; Kimi K3 adds about 20 points over GLM for only 1.15x the rental. "There's definitely not a linear curve to be found here. So often it's just a stepwise function", where a slightly better or worse model changes the hardware tier ([09:30](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=570s)) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-09-48.jpg]]

### Concurrency matters more than accuracy

- With an API you know token latency and throughput; on your own infrastructure you must ask "how many users can I reliably put on the same machine without the system completely deteriorating" ([10:22](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=622s)). Systems are mostly memory-bound: GPU memory must hold the model's parameters and every user's KV cache, which grows with each concurrent user ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]). See [[Prompt Caching#Serving-side KV cache for agents]].
- Slide "How many users can fit?" (comfortable concurrency, speed compared to Claude Code) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]):

| Model (system) | Comfortable concurrency | Speed vs Claude Code |
|---|---|---|
| Qwen3.6 (DGX Spark) | 1 | 3x slower |
| Qwen3.6 (H200) | 48 | 2x slower |
| DeepSeek-V4-Flash | 48 | 2x slower |
| GLM-5.2 | 8 | 3x slower |
| Kimi K3 | 4 | 3x slower |

- "Concurrency is actually probably even more important than accuracy ... accuracy gives you the kind of baseline": even on its optimal hardware, Kimi K3 serves about four concurrent long-horizon coding users, still three times slower than the API baseline ([11:50](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=710s)) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-11-50.jpg]]

### API vs rent vs buy

Slide "Sweet spot between API / rent / buy" (per 64-task run; total cost of ownership) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]):

| System (model, hardware, wall time) | API cost | Buy cost | Buy (30% usage) | Rented cost |
|---|---|---|---|---|
| Qwen3.6 (1x H200, 28 min) | $57.67* | $0.43 | $1.43 | $1.62 |
| DeepSeek-V4-Flash (4x H200, 31 min) | $2.13 | $1.90 | $6.33 | $7.19 |
| GLM-5.2 (8x B200, 101 min) | $92 | $13.84 | $46.12 | $71.23 |
| Anthropic API (Opus 4.8) | $98 | / | / | / |

- Break-even utilization: on lower-tier systems (4x H200) the GPUs must be busy 89% of the time to beat the API, "just completely infeasible"; on bigger systems (8x B200) 15% is enough, "really realistic" (13:38). The slide labels the 8x B200 box "Lower hardware systems"; Latré corrects it aloud to higher ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).
- GLM-class applications are "the sweet spot or the threshold" where moving to infrastructure pays: about 25% cost saving compared to the API for coding assistance ([14:05](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=845s)) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]). Inference: on the slide, rented GLM ($71.23) is about 27% below Opus API ($98), and bought GLM at 30% usage ($46.12) about 53% below; the 25% matches renting. The asterisk on Qwen's $57.67 API cost is not explained. See [[Inference Economics]].
- Other reasons to switch (control, regulation) exist; the study prices only TCO (13:08) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-13-08.jpg]]

### Harnesses: same resolve rate, different bill

- Resolve rate barely moves across harnesses (slide, 64 tasks): Qwen3.8-27B on 1x H200 at 48% (Codex), 52% (Claude Code), 44% (Pi); GLM-5.3-Flash on 4x H200 at 52%, 50%, 50%. "At the first glance, you could say, well, the harness actually doesn't have an impact whatsoever" ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-14-44.jpg]]

- Token consumption differs (output tokens per 64-task sweep): Qwen3.8-27B (1x H200, $4.54/hr) 3.33M with Codex, 3.72M with Claude Code, 3.72M with Pi; GLM-5.3-Flash (4x H200, $18.16/hr) 2.1M with Codex against 3.97M and 3.79M ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-15-16.jpg]]

- On your own GPUs wall time is the bill: GLM-5.3-Flash GPU cost per 64-task sweep was $22.8 with Codex against $45 with Claude Code and Pi; "same model, three harnesses — the wrong pairing doubles GPU cost" (15:16–16:14). With an API only, the difference may not matter as much ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]). See [[Token Efficiency]], [[Harness Engineering]].

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-16-14.jpg]]

### What is next

- Conclusions slide: "If you manage it carefully, 25%+ savings are doable"; the API-to-infra decision is "far from linear"; harnesses, models, applications and infra have a complex relationship; it is a constantly moving target ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).
- Not yet studied: an enterprise mix of many applications (which "complicates things even further"), [[Quantization]], and [[Speculative Decoding]] (applied but not configured in detail) (16:59). imec is turning its benchmarking pipeline into a public benchmarking dataset (17:08) ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-17-08.jpg]]

## Entities

- Steven Latré (imec; no page yet, one talk): speaker.
- imec: Belgian non-profit semiconductor R&D centre, "the most advanced R&D clean room in the world"; its AI department connects AI workloads to infrastructure (no page yet).
- [[Codex]], [[Claude Code]], [[Pi Coding Agent]]: the three harnesses compared.
- Models: Opus 4.8, Qwen 3.6/3.8, DeepSeek V4 Flash, GLM 5.2 and 5.3 Flash, Kimi K3 (see [[Open-Weight Models]]).

## Concepts

- [[Self-Hosted Inference]], [[Inference Economics]], [[Open-Weight Models]], [[Token Efficiency]], [[Harness Engineering]], [[Model Routing]], [[Agent Benchmarks]], [[Prompt Caching]] (KV cache), [[Quantization]], [[Speculative Decoding]].

## Notable Quotes

- "There's definitely not a linear curve to be found here. So often it's just a stepwise function." (09:30)
- "Concurrency is actually probably even more important than accuracy." (11:50)
- "Although the harnesses actually gave you ... a similar level of application performance, the GPU bill you would in the end have would be half of the other harnesses." (15:48)

## Transcript Corrections

- 01:32 "Agilent flows" → "agentic flows" (context)
- 04:02 "KB cache" → "KV cache" (slide, VOCABULARY.md)
- 04:02 "as I am going forward" → "as imec going forward" (context; Inference)
- 04:38 "Agente AI" → "agentic AI" (context)
- 05:50 "SWE-bench tasks" → "SWE-Bench Pro tasks" (slide)
- 05:50 "Codex by and and Cloud Code" → "Codex, Pi and Claude Code" (slide)
- 07:39 "Quen", "Deep Seek" → "Qwen", "DeepSeek" (slide, VOCABULARY.md)
- 07:39 "30 to 5 to 40%" → "35 to 40%" (slide: 35.4%, 39.1%)
- 08:12, 08:44 "Kimik 3" → "Kimi K3" (slide)
- 11:50 "Cloud Code" → "Claude Code" (slide, VOCABULARY.md)
- 14:05 "24 5% of cost saving" → "25% cost saving" (slide)

## Open Questions

- Conflict with Revolut on the size of the saving: imec finds about 25% for GLM-class coding over the Opus API ([[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]); Revolut reports an invoice at 1/10 of its frontier spend with GLM on 56 B200s (self-reported) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). Utilization (Revolut's ~2,000 engineers keep GPUs busy), pricing deals and what each counts as cost may explain the gap; neither shows its full model.
- Kimi K3 at 86.4% may be inflated by training-set contamination, by Latré's own hedge; no decontaminated check is shown.
- The harness comparison uses different models (Qwen3.8-27B, GLM-5.3-Flash) from the accuracy and TCO slides (Qwen3.6-35B, GLM-5.2); why Codex uses half the tokens with GLM-5.3-Flash but not with Qwen is not explained.
- Which inference engine and settings imec used is not said in the talk (possibly in the blog posts).
- How "comfortable concurrency" is defined (latency threshold, context length) is not stated.
