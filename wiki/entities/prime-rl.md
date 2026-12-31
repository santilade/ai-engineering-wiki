---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-35-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-14.jpg]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]"]
related: ["[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[Will Brown]]", "[[verifiers]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Prefill-Decode Disaggregation]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, tool, prime-intellect, reinforcement-learning, post-training]
aliases: [Prime RL, PrimeRL, prime rl]
---

[[Prime Intellect]]'s open-source, full-stack training framework for asynchronous reinforcement learning, which also runs SFT and distillation recipes; it consumes [[verifiers]] environments and is the engine behind Prime Intellect's hosted Lab training ([[2026-07-13 Modern Post-Training Deep Dive]]).

## Details

### Architecture

- An orchestrator runs environments against the inference server, batches finished rollouts and sends them to the trainer; inference and trainer are separate servers on separate GPUs, and the policy is updated in flight the moment an optimizer step finishes; rollouts older than `max_off_policy_steps` are dropped (slide) ([[2026-07-13 Modern Post-Training Deep Dive]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-35-54.jpg]]

- Typical off-policy distance: about 16 steps on average ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Trainer: TorchTitan-based (chosen over Megatron for hackability), FSDP + expert parallel + context parallel. Inference: wide expert parallelism across nodes, disaggregated prefill, FP8, KV offloading; router replay metadata and multimodal artifacts offloaded to object storage ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Loss: DPPO for stability; stable to thousands of steps, pushing toward 10,000 ([[2026-07-13 Modern Post-Training Deep Dive]]).

### Scale (self-reported, July 2026)

- GLM-5: one step on 28 nodes in under 5 minutes for long-horizon coding at 131K context, so 1,000 steps in 3 days for about $50K at rental prices; also tuned for Kimi K2.5/K2.6 ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Open-Weight Models#GLM]].

### Algorithms and losses

- Loss (takes the gradient) and algorithm (prepares data, assigns advantages) are separate classes chosen from a registry, per environment if needed. Supported: SFT, off-policy distillation, rejection-sampling SFT, GRPO, ECHO, on-policy distillation (OPD), on-policy self-distillation (OPSD), DAgger, MaxRL ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training#The post-training family]].
- prime-rl hosts one trainable model, the policy; every other actor (teacher, reference) is a frozen model named on the algorithm that uses it. One run can mix algorithms per environment (slide `configs/algorithms`) ([[2026-07-13 Modern Post-Training Deep Dive]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-14.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-00.jpg]]
- SFT from environment data (April 2026): a tic-tac-toe SFT warm-up of LFM2-2.6B on 200 filtered gpt-5-mini games ran in minutes on one RTX PRO 6000 96 GB ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).

## Relationships

- [[verifiers]]: environment side; prime-rl is the training side ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Maintained by a research team of under 10 at [[Prime Intellect]] ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Listed in November 2026 as "async RL training at scale" in the open-source half of the stack; the hosted platform's managed RL and nightly continual-learning prototype sit on top ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

- Cited by Lucas Atkins ([[Arcee AI]]) with vLLM and SGLang as open implementations that let anyone read the code running an open model (July 2026) ([[2026-08-07 Local Models Trust Control Optimization]]).
- Compare Modal's async recipe on Miles and SGLang (masked importance sampling, score centering, top-p mask replay), which gives no staleness bound ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]).
