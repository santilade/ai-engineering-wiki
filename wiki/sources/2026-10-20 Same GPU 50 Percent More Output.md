---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-01-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-03-24.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-04-46.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-14-14.jpg]]"]
related: ["[[SemiAnalysis]]", "[[Inference Economics]]", "[[Inference Engines]]", "[[Speculative Decoding]]", "[[Self-Hosted Inference]]", "[[Agent Sandboxing]]", "[[CoreWeave]]", "[[Runpod]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-economics, gpu-cloud]
aliases: [Same GPU 50 Percent More Output, Not All GPUs Are Deployed the Same]
---

An 18-minute talk at AI Engineer New York (posted 20 October 2026) by Oliver Kennon, research analyst at [[SemiAnalysis]], titled on its slides "Not All GPU's Are Deployed The Same". Compute is a commodity market where producers compete on cost per unit of usable work, and "a GPU falls to the level of the operator": on the same B200 the serving stack alone gives about 50% more output. He adds security to what counts as useful output, separates rental price from production cost, argues that cost position is relative to competitors, and says operator ratings (ClusterMAX) are a building block for compute grades and futures. Video: https://www.youtube.com/watch?v=3axY1wz2OvA

## Key Points

### Compute as a commodity

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-01-04.jpg]]

- In a commodity market producers compete to deliver comparable output, lined up on a cost curve; at the same selling price, the lower-cost producer keeps more and has more room when prices fall (01:05; illustrative slide) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]). See [[Inference Economics]].
- What to count, closest to delivered output first: successful tasks at the required quality (the north star, hard to standardize yet), tokens (the practical proxy for comparable workloads and quality), GPU-hours (only the compute input, "or as we view it, a cost") (01:36–02:13) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- Hardware and electricity times "software and operations" as a multiplier gives useful intelligence; the operator chooses and runs the serving software and keeps requests moving (02:31) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).

### Same B200, about 50% more output

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-03-24.jpg]]

- From SemiAnalysis's public InferenceX calculator (slide, 03:24): DeepSeek-R1-0528 at FP4 on B200, 8K input and 1K output tokens, a median target of 100 output tokens per second per user. TensorRT-LLM without MTP gives 199 output tokens per second per GPU, SGLang with MTP (multi-token prediction) 298; software, settings and concurrency (8 versus 12 requests at once) differ. "Same chip, same target interactivity, about 50% more output" ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]). See [[Inference Engines]], [[Speculative Decoding]].
- At the same hourly bill, 1.5x the acceptable output means rental spend per acceptable token falls to about two-thirds (0.67) (04:24, slide) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).

### What counts as useful intelligence

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-04-46.jpg]]

- Output counts when it meets the customer's requirements: quality, response speed, reliability, and security ("often overlooked"): information stays within agreed access boundaries, which no chip metric captures (04:46) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- SemiAnalysis's security work found multi-tenant Grafana/Prometheus monitoring where one customer could read another customer's logs and metrics ("Most Neoclouds Suck At Security", 30 August 2026; provider not named, historical finding); "the GPUs were fast ... and the service still failed horrifically" (05:15) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]). See [[Agent Sandboxing]] for isolation on the agent side.
- Operating work is ongoing: test a faster serving update on the customer's workload, check outputs still meet requirements, deploy under load with a rollback path, then maintain it; know whether that sits with the provider, your team or both (05:48–06:14) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).

### Rating operators (ClusterMAX)

- ClusterMAX 3.0 rates operating capability on managed GPU clusters (a couple of hundred, growing) across provisioning, reliability ("what happens when a machine fails"), monitoring and security, from hands-on testing, documentation and customer feedback; tiers are relative to peers, and pricing and availability count too (06:36) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- A managed-cluster rating does not cover bare metal, where more operating work sits with the customer, nor every product a provider sells; ratings do not measure token output or production cost (07:05–07:35) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).

### Rental price is not production cost

- The GPU provider rents out hours (revenue to it, an input cost to the inference producer) and pays for equipment, power, space and support; the inference producer's full cost is rent plus software, staff and services, or, if it owns GPUs, the equipment spread over its working life plus running costs (07:58–08:25) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- Cost per acceptable output = all spending to deliver the service over a period ÷ the output customers can use. Better operations cost people and money too, so the extra output has to pay for them; "one good benchmark doesn't establish it", a repeatable operating process can (08:40–09:39) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).

### Cost position is relative

- Hypothetical: your full cost per successful task falls from 10 to 8 while a competitor's falls from 12 to 6 (Inference: the captions say "6 to 12", but the point is that you start cheaper and end more expensive); "getting better does not automatically move you ahead" (10:26) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- Scarcity hides cost differences: with demand above supply, which he expects for two to three years, high-cost producers still find customers; every commodity has had supply and demand swings, so build the cost advantage "when the sun is shining", especially with leverage (11:17–12:22) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).

### Grades, benchmarks and futures

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-14-14.jpg]]

- Two offers of B200 hours can include different services and leave different jobs with the customer, so a market needs grades that define comparable compute services (12:41) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- A rental-price benchmark summarizes GPU-hour prices in a defined market; it is not production cost or intelligence delivered, and depends on advertised offers versus completed trades, service scope, contract terms and sampling (13:28) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- Chain on the slide (14:14): operator assessment informs a comparable service grade, which informs a relevant rental-price reference, a futures contract settled against it, and a hedge. A rental hedge offsets rent changes only if the reference tracks your rent; it does not fix a failed deployment, and rent is one part of the cost (14:14–15:31) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).
- Takeaway: the cheapest producer is the one that "can repeatedly meet your requirements at the lowest full cost per successfully completed task" (15:54) ([[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]).

## Entities

- [[SemiAnalysis]] (InferenceX, ClusterMAX). Oliver Kennon is named in plain text. Cloud operators compared elsewhere: [[CoreWeave]], [[Runpod]].

## Concepts

- [[Inference Economics]], [[Inference Engines]], [[Speculative Decoding]], [[Self-Hosted Inference]], [[Agent Sandboxing]].

## Notable Quotes

- "A GPU falls to the level of the operator." (00:12, 16:22)
- "One good benchmark doesn't establish it. You have to earn it every single day." (09:39)

## Transcript Corrections

- 00:12 "Oliver Cannon" → "Oliver Kennon" (slide, description)
- 03:24 "inference act public inference act calculator" → "InferenceX" calculator (slide)
- 06:36 "ClusterMax" → "ClusterMAX" (description)
- 10:26 "falls from 6 to 12" → "from 12 to 6" (Inference: context)

## Open Questions

- The B200 comparison mixes engine, MTP and concurrency (8 vs 12 requests); it shows what an operator can choose, not which single knob gives the 50%.
- Kennon's two-to-three-year shortage forecast is his own; no other source in the wiki dates it.
