---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-04-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-05-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-07-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-09-54.jpg]]"]
related: ["[[Modal]]", "[[Fine-Tuning]]", "[[Post-Training]]", "[[Self-Hosted Inference]]", "[[Inference Economics]]", "[[Agent Sandboxing]]", "[[Eval Datasets]]", "[[Harness Engineering]]", "[[Data Flywheel]]", "[[Inference Engines]]", "[[Hugging Face]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-08-20 Your Fine-Tuned Model Is Tech Debt]]", "[[Token Efficiency]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, fine-tuning, post-training, inference-economics]
aliases: [What Lies Beneath the API]
---

A 13-minute talk at AI Engineer Europe (posted 2 June 2026) by Benjamin Cowen, forward-deployed machine learning engineer at [[Modal]], subtitled on its title slide "When you should fine-tune your own model". As products mature and specialize, more companies fine-tune; he places that on a spectrum from frontier API to scratch server, with serverless fine-tuning in between, gives three signals that it is time to train, and argues that a team with an agent harness and evals already has most of what RL training needs. Vendor talk; customer results are second-hand. Video: https://www.youtube.com/watch?v=HvZXAOZ3iv8

## Key Points

### The model spectrum

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-05-02.jpg]]

- Frontier API: start fast, but no customization beyond prompting and unpredictable performance; it fails when you need performance control at scale (cost, throughput, latency, a custom metric), model differentiation, or hit rate limits. Prompt tricks such as "caveman mode" cut tokens but do not scale when a startup grows 100x; enterprise contracts with strict latency or throughput terms leave little room (01:56–02:48; slide 03:02) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]). See [[Token Efficiency]].
- Build it yourself on Kubernetes: full control, but you own the whole stack, GPU reservations and orchestration, and training scales differently from production apps, so infrastructure work lands on AI engineers or scientists (03:11–03:37; slide 03:12) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]).
- Middle ground (slide 05:02): "fine-tuning + serverless", algorithm control with infrastructure abstracted and the fast iteration of the API end (05:02–05:29) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]). See [[Fine-Tuning]].

### Companies that fine-tuned

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-04-12.jpg]]

- Cowen: "Intercom is beating their frontier API at 1/5 the cost" (the video description says one tenth); Pinterest "says orders of magnitude"; Decagon, a Modal customer, sums it up as frontier labs wanting to win on everything while you want to win at your business logic (04:13–04:44) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]). Second-hand claims, no figures shown.
- The slide quotes Clément Delangue ([[Hugging Face]]): after Pinterest, Airbnb, Notion and Cursor, Intercom shared that it finds it "better, cheaper, faster" to use and train open models itself for many tasks, and "the majority of AI workflows will be in-house based on open-source (vs API)" (slide 04:12) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]).

### When to train

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-07-06.jpg]]

- Hot take: "it's just a matter of time until your product" becomes domain-specific; a differentiated product is custom by definition (05:48) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]).
- Signals it is time (slide): evals plateau despite prompt work; you need lower latency or higher throughput; unit economics are not scaling, for example paying more for the API than customers pay you even after cutting tokens. Signals it is not: still developing core functionality, or no data collected, since "garbage in, garbage out" (06:20–07:06) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]).
- What you need (slide): an agent harness, an eval suite, AI engineers and data; not infrastructure experts or a cluster reservation. "If you've built an agent harness, then you have what you need" for a model to learn your service through RL, and the eval data on what works is training data (07:11–07:28) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]). See [[Post-Training#Agentic RL and environments]], [[Eval Datasets]].

### Small code, serverless scale

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-09-54.jpg]]

- Supervised fine-tuning "in 300 lines of Python", GRPO (RL) in 300 lines and vLLM inference in 200 lines, all in Modal's public examples repository (slides 08:34, 09:54, 10:54) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]).
- Serverless helps training too: fan out hyperparameter sweeps on demand and kill unpromising runs, "almost like a meta-evolutionary algorithm", since "every minute on your cluster isn't sacred anymore" (09:15–09:50) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]).
- RL rollouts are embarrassingly parallel; Modal's unified APIs for sandboxes and GPU containers let a customer scale "up to 50,000, 100,000 sandboxes just to do RL" in one quarter (vendor-reported) (10:24) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]). See [[Agent Sandboxing]].
- Serving after training: vLLM, SGLang, Triton Inference Server or custom Python, autoscaled to traffic (10:55–11:16) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]). See [[Inference Engines]].
- Close: not "train now", but plan for training in six months or a year by collecting data and building evals (11:42) ([[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]).

## Entities

- [[Modal]] (speaker's employer), [[Hugging Face]] (Clément Delangue's tweet). Intercom, Pinterest, Decagon, Airbnb, Notion and Cursor appear as named adopters on the slide or in speech.

## Concepts

- [[Fine-Tuning]], [[Post-Training]], [[Self-Hosted Inference]], [[Inference Economics]], [[Agent Sandboxing]], [[Eval Datasets]], [[Harness Engineering]], [[Data Flywheel]], [[Token Efficiency]], [[Inference Engines]].

## Notable Quotes

- "The frontier labs probably don't have the exact same goal as you ... They want their models to win on everything possible." (04:33)
- "If you've built an agent harness, then you have what you need." (07:16)

## Transcript Corrections

- 00:15 "Ben Cohan" → "Ben Cowen" (title slide, description)
- 04:13 "Pentress" → "Pinterest" (slide, description)
- 11:16 "SG Lang" → "SGLang" (VOCABULARY.md)

## Open Questions

- Intercom's saving: "1/5 the cost" in the talk, "one tenth" in the description, and "about $250K/month" on a Superlinked slide ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). All second-hand; no primary Intercom source is in the wiki.
