---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-02-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-04-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-09-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-10-16.jpg]]"]
related: ["[[David Abitbol]]", "[[Revolut]]", "[[Together AI]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Prompt Caching]]", "[[Model Routing]]", "[[Model Gateway]]", "[[Token Efficiency]]", "[[Factory Metrics]]", "[[Theory of Constraints]]", "[[Agent Sandboxing]]", "[[Human-in-the-Loop]]", "[[Prompt Injection]]", "[[Gemini]]", "[[Claude Code]]", "[[Codex]]", "[[OpenCode]]", "[[Responses API]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Speculative Decoding]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[Long Context]]", "[[MiniMax]]", "[[Agent Observability]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[NVIDIA]]", "[[Inference Economics]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[Prefill-Decode Disaggregation]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-10-28 Stop Guessing Your vLLM Config]]", "[[AI Sovereignty]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[Inference Engines]]", "[[KV Cache]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, inference, cost, enterprise]
aliases: [How Revolut Cut AI Coding Costs 90% With Self-Hosted Open Models, Shipping Like a Startup Regulated Like a Bank, David Abitbol Revolut Talk]
---

A 12-minute talk by [[David Abitbol]] ([[Revolut]], "Ops & Infrastructure Leader" on the lower third, "AI operations" in his own words) at AI Engineer New York (October 2026; posted 29 October 2026), slide title "Shipping like a startup, regulated like a bank: inside Revolut's internal coding tools". Revolut moved its ~2,000 engineers from budget-capped frontier coding tools to GLM served on 56 dedicated B200 GPUs through [[Together AI]], at a reported $0.30 per million tokens and a tenth of the former bill; tuning (not more GPUs) cut time to first token from 14.26 s to 1.68 s; a sandbox, data residency and logs keep it acceptable to an EU bank regulator ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]). Video: https://www.youtube.com/watch?v=Ok6QdZHCcI8

All numbers are self-reported by Revolut; the slides carry the Together AI logo, so the talk is also a showcase for the vendor that runs the GPUs.

## Key Points

### AI adoption and lead time (2,000 engineers)

- Chart "FIG 2.3 | Lead time engineering task completion (sample_size = 2031)" (01:26): green line lead time in days (an engineer picks up a feature until it is merged and ready to deploy), blue line coding time in hours, both as 3-period moving averages, January 2025 to August 2026. Three marked events: "Gemini web chatbot" (January 2025, the first time people could use private data in AI), "Claude/Codex (with spend limit)" (January 2026) and "Open source GLM self hosted" (April 2026) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).
- Spoken readings (02:21–03:11): [[Gemini]] brought about 10% better lead time and 20% better coding time (no more Stack Overflow and documentation hunting); Claude Code (tried from February 2025, rolled out at scale with spend limits) had "not so much impact at the time"; self-hosted GLM 5.1 (April 2026) brought "60% improvement in coding time, 70% improvement in lead time" ([03:11](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=191s)) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]). The slide says "60% lead time improvement"; see Open Questions.
- Why self-host (02:45): Revolut was "highly skeptical about the cost of AI"; engineers spent $1,000 to $10,000 a month "with not so much ROI", so frontier tools launched with strict budget limits. The goal became "unlimited tokens to engineers so they can use AI guilt-free for a fraction of the cost" ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).
- Where they landed (slide): "Opensource as priority: predictable invoice (no bill shock)"; "Frontier as exception: some tasks gpt/claude do best". Codex and Claude Code with the latest frontier models (and Gemini) stay in use, but as the exception (04:00) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-02-42.jpg]]

### Coding isn't the bottleneck

- Lead time improved more than coding time, so "the bottleneck for engineering is not necessarily coding": with unlimited tokens engineers also use AI to dig through the inbox, Jira and Confluence, and "no longer have to save your tokens for end of the quarter or the most difficult task" ([03:33](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=213s)) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]). See [[Theory of Constraints]], [[Token Efficiency]].
- Flat billing: "we don't have any bill shock at the end of the month" (03:59) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).

### What it takes: metrics that matter

Slide "Metrics that matter for happy engineers" (04:34) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]):

| Metric | Value | Note |
|---|---|---|
| Engineers served | 2,000 | GLM 5.3 on 56 x B200s with Together; "token guilt free" |
| Time to first token (TTFT) | < 3 s | "after 5s Slack messages begin to increase" (empirical) |
| Tokens per second | > 200 | interactivity target |
| Cost | $0.30 per M tokens in/out | "cache is free"; 1/10th of the cost |

- GLM 5.3 is "a big model", about 800 billion parameters (04:34) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]). See [[Open-Weight Models]].
- Throughput matters less than TTFT: 200 tokens per second is enough because "we no longer look at the stream of thinking tokens, people run tasks in parallel and check in when the task is done". After 5 p.m., when the GPUs are idle, an engineer gets about 800 TPS ([04:44](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=284s)) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).
- Blended token cost $0.30 per million; "our invoice is 1/10 of what we were spending on Anthropic and OpenAI" ([05:17](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=317s)) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-04-34.jpg]]

### Resist scaling, tune first

- Default settings perform badly: "if you just get GPUs and upload weights ... you're going to get terrible performance", because performance depends on the parameters you set for your workload (05:46) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).
- Slide "Resist scaling, tune first: 80% of the gain came from adjusting hyperparameters, not more GPUs" (06:10). Chart "TTFT versus load over time" (29 June to 24 August 2026; source "Together AI GET /v1/analytics/metrics, pulled 28 Aug 2026"; daily values cover weekdays 08:00 to 18:00 UTC; TTFT request-weighted) with three labelled phases ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]):

| Phase | Requests per second | TTFT |
|---|---|---|
| TP4 baseline (starting point) | 4.21 | 6.99 s |
| TP8 migration ("lower load, worse TTFT"; then a "placement + context fix") | 3.38 | 14.26 s |
| TP8 stable ("higher load, much lower TTFT") | 5.95 | 1.68 s |

- Headline: "76% higher RPS" and "88% lower TTFT" from mid-migration to stable, "same 56x B200 GPUs throughout" (slide). Spoken: "88% improvement in performance for 76% increased demand"; the speaker recalls starting in April at about 3 RPS and over 10 s TTFT and ending in August at over 7 RPS and about 1.6 s ([06:35](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=395s)) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).
- Inference: measured from the TP4 baseline instead of the mid-migration low point, the same table gives about 41% higher RPS and 76% lower TTFT; still a large gain on fixed hardware.
- "Also tuned" (slide): long context (256k to 1M) "costs KV cache, little gain"; FP4 quantization; tensor parallelism; cache hits; sticky sessions; new: prefill/decode (PD) disaggregation; "on Together AI's Dedicated Model Inference" ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]

### The parameters that matter

"There's no secret recipe, but the things to consider are the following" (07:06) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]):

- **Context length**: "long context is a scam"; you can serve 1M tokens, but 256k "is really what you need" (long context costs KV cache) ([07:06](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=426s)).
- **Quantization**: on Blackwell-generation GPUs "you don't want to run anything higher than FP4", and NVFP4 is best; the step between FP8 and FP4 is "a 40% saving in GPU footprint for zero loss in precision" (as stated; no eval shown). See [[Quantization]].
- **Tensor parallelism**: GLM fits on TP4, but then "you don't have enough KV cache", so TP8 may work better depending on workload size (07:32).
- **Cache hit rate**: coding tasks need to be above 90% cache hit (08:00). See [[Prompt Caching]].
- **More esoteric**: speculative decoding, "sequential pre-fill" [?] and PD disaggregation (08:00).

### Production setup

- Slide "Production Setup" (09:20): text models ("written description in, working code out"), vision models ("mockup in, working interface out"), harness / app ("CLI vs App") ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).
- GLM is text-only. The trade-off Revolut "would make every time": take the smarter model and handle images another way. A local router (heard as "Open Codex" [?]) sends image recognition to Gemini or Luna and keeps GLM for the main task; for a vision model "Gemini 5G Flash" [?] works well, and Revolut's UI designers use it to turn mockups into product (08:14–09:00) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]). See [[Model Routing]].
- Harness: all endpoints are an OpenAI-compatible API with the [[Responses API]], so they work in [[OpenCode]], [[Claude Code]], [[Codex]] and the Codex app ([09:00](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=540s)) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]). See [[Model Gateway]].

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-09-20.jpg]]

### For the CIO: compliance and safety

- Chinese open models: the stigma misses that you are "not using the inference dedicated endpoint that goes to China", only the weights, served on a US-based service; "for data sharing ... this is totally fine" ([09:23](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=563s)) ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]).
- Slide (10:16): "When your codebase is subject to audit (and as a regulated bank) AI is scrutinized. Coding agents are considered 'productivity use cases with humans in the loop,' and don't need the same level of regulatory audit." For compliance you need ([[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]):
  - **A sandbox** that guarantees humans in the loop, prevents rogue use (bad actors inside a large company) and protects from prompt injection ("not so much a thing now, given how smart models are, but always a thing"). In practice the harness's approval features with rules for disallowed operations, for example allow grep but not Gradle. See [[Agent Sandboxing]], [[Human-in-the-Loop]], [[Prompt Injection]].
  - **Data privacy**: zero data retention (default at inference and GPU providers) and data processing in the US, EU, UK or Israel ("data equivalency framework" on the slide).
  - **Analytics and logs**: strong OpenTelemetry "for investigations and audits", so an incident can be traced deep into the logs.

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-10-16.jpg]]

## Entities

- [[David Abitbol]]: speaker, leads AI operations at Revolut.
- [[Revolut]]: European digital bank (80M customers, 45 markets, per the speaker), the case study.
- [[Together AI]]: runs the 56 B200 dedicated deployment (slides).
- Models and tools: GLM 5.1 and 5.3 (see [[Open-Weight Models]]), [[Gemini]], [[Claude Code]], [[Codex]], [[OpenCode]], [[Responses API]]. Luna (an OpenAI model name in other sources) and NVIDIA B200 / Blackwell are mentioned in passing.

## Concepts

- [[Self-Hosted Inference]], [[Open-Weight Models]], [[Quantization]], [[Prompt Caching]] (cache hit rate, KV cache)
- [[Model Routing]], [[Model Gateway]], [[Token Efficiency]], [[Factory Metrics]], [[Theory of Constraints]]
- [[Agent Sandboxing]], [[Human-in-the-Loop]], [[Prompt Injection]]

## Notable Quotes

- "How can we provide unlimited tokens to engineers so they can use AI guilt-free for a fraction of the cost" (02:45)
- "The bottleneck for engineering is not necessarily coding." (03:33)
- "As soon as you exceed 5 second[s], my Slack inbox starts to blow up." (04:44)
- "Long context is a scam." (07:06)
- "Get the smarter model and figure out how to do image recognition another way." (08:14)

## Transcript Corrections

- 01:53, 02:21 "Cloud Code" → "Claude Code"; "Cloud and Codex" → "Claude and Codex" (VOCABULARY.md, slide "Claude/Codex")
- 02:21 "January is when we first launched Cloud Code at scale" → January 2026 (slide chart marker "Claude/Codex (with spend limit)", January '26)
- 03:11 "April 26th" → April 2026 (slide axis "April '26")
- 03:11 "GLM 51" → "GLM 5.1" (Inference: context; the slide names only GLM 5.3)
- 04:00 "the French here is the exception" → "[frontier] is the exception" (slide "Frontier as exception")
- 04:00 "CodeX code code" → "Codex [and] Claude Code"; "Jimmy and I" → "Gemini" (Inference: context)
- 04:34 "GLM 53" → "GLM 5.3" (slide)
- 06:35 "you really need to really scaling" → "you really need to [resist] scaling" (slide "Resist scaling, tune first")
- 07:06 "256 256" → "256k" (slide "Long context (256k-1M)")
- 07:06 "black wall generation" → "Blackwell generation" (context)
- 07:32 "VFP4" → "NVFP4" (Inference: context)
- 08:00 "Coding test" → "coding tasks"; "optimize spec decoding" → "speculative decoding" (context)
- 08:00 "PGD zag" → "PD disaggregation" (slide "prefill/decode (PD) disaggregation")
- 08:14 "Gnome" → "GLM" (context: "text-only model" in a GLM talk)
- 08:34 "keep Gemini for the main task" → "keep [GLM] for the main task" (Inference: context)
- 09:00 "Open Code Cloud Codex Codex app" → "OpenCode, Claude Code, Codex, Codex app" (VOCABULARY.md)
- 10:16 "if you've used Codex code" → "[Claude Code]" (Inference: context); "allow grab" → "allow grep" (Inference: context)
- 11:09 "GTP provider" → "GPU provider" (Inference: context); "open telemetry" → "OpenTelemetry"

## Open Questions

- Lead time vs coding time: the speaker says GLM brought 60% better coding time and 70% better lead time; the slide says "60% lead time improvement". Reading the chart, lead time falls from about 3.8 to 1.8 days and coding time from about 10 to 3 hours, which fits the slide better than the speech and would make coding time the larger gain, weakening the "coding isn't the bottleneck" reading. Inference from the chart; not resolved.
- Causation: the GLM period (April to August 2026) also saw newer models and harnesses; the chart shows correlation, not a controlled comparison (Inference).
- The "88%" headline is measured from the worst mid-migration point (14.26 s), not the TP4 baseline (6.99 s). "80% of the gain came from hyperparameters" with "same 56 GPUs throughout" leaves unclear what the other 20% was (placement and context fix?).
- "Self-hosted" here means dedicated GPUs rented from Together AI, not owned hardware; how much of the tuning Revolut did versus Together is not said.
- "Going from FP4 to FP8 is a 40% saving": presumably FP8 to FP4; no quality eval is shown for "zero loss".
- Unclear terms: "sequential pre-fill" [?] (maybe chunked prefill or sticky sessions, which the slide lists); "Open Codex" [?] as a local router (maybe OpenCode, which supports per-task models); "Gemini 5G Flash" [?]; whether "Luna" is OpenAI's GPT Luna model.
- $0.30 per M tokens "in/out" with free cache: how it is computed (GPU rental divided by tokens served?) is not shown.
- Warp's router found "UI tasks are really well done with GLM" ([[2026-09-27 Building Self-Improving Agent Software Factories]]), while Revolut sends vision (mockup) work away from GLM because it is text-only; compatible if Warp's UI tasks are text-to-code, but neither says.
- Conflict on long context: Olive Song ([[MiniMax]]) argues agents need a functional 1M-token context, because tool responses and multi-round interaction overflow shorter windows, and MiniMax built M3's sparse attention for it ([[2026-09-04 Why AI Agents Need Million-Token Context]]). That is the opposite of "long context is a scam" here. Inference: Revolut's claim is about serving cost (KV cache) on a dense-attention GLM for its coding workload; MiniMax's is about model capability with sparse attention. See [[Long Context#Open Questions]].
