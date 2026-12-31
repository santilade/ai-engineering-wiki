---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-04-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-45-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-03-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-18-14.jpg]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]"]
related: ["[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Will Brown]]", "[[verifiers]]", "[[prime-rl]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[Agent Sandboxing]]", "[[Continual Learning]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Arcee AI]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, company, prime-intellect, post-training]
aliases: [PrimeIntellect, Prime Intellect Lab, Lab platform, Environments Hub, Prime Sandboxes, lab-cookbook, renderers, INTELLECT, Prime Agent, Vincent Weisser]
---

AI research infrastructure company that builds "the open superintelligence stack": a GPU compute marketplace, the open-source [[verifiers]] environment library and [[prime-rl]] RL trainer, an Environments Hub, and the hosted Lab platform for training, evaluation, inference and sandboxes. Its stated goal is to let companies train their own models on open weights and keep improving them on production scenarios ([[2026-07-13 Modern Post-Training Deep Dive]]).

## Details

### Stack (July 2026, self-reported)

- Compute: a global marketplace of data centers, "over 10,000 GPUs", many in clusters of hundreds or thousands ([[2026-07-13 Modern Post-Training Deep Dive]]).
- [[prime-rl]]: the asynchronous RL training framework; [[verifiers]]: environments and evals; Environments Hub: where environments are published ([[2026-07-13 Modern Post-Training Deep Dive]]).
- **Lab**: the research-workflow platform that assembles the Environments Hub, hosted training, evaluations, inference and sandboxes ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Prime sandboxes: one of the runtimes verifiers can run harnesses in ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Agent Sandboxing]].
- **renderers**: a standalone Python library, independent of the rest of the stack, that replaces Jinja chat templates with programmable per-model renderers for token-in/token-out handling ([[2026-07-13 Modern Post-Training Deep Dive]]).
- **lab-cookbook** (github.com/PrimeIntellect-ai/lab-cookbook): guides, configs and environments for building and training on Lab; an alpha in July 2026 ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Models: trains its own INTELLECT series and trains models with customers on their workflows ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Size: company under 40 people, prime-rl research team under 10, mostly in San Francisco, hiring ([[2026-07-13 Modern Post-Training Deep Dive]]).

### Hosted training on Lab

| | Multi-tenant LoRA RL | Full fine-tune |
|---|---|---|
| Status (July 2026) | shipped the month before, self-serve | rolling out "in the next couple weeks" |
| What trains | a LoRA adapter, with RL on your environment | all parameters |
| Serving | multi-tenant LoRA serving at inference (shared base weights and KV pool, hot-swapped adapters) | dedicated GPUs |
| Pricing | per token, training and inference | GPU-based |
| Algorithms | one productized environment → model path | full prime-rl config surface: OPSD, ECHO, MaxRL, mixed per-environment recipes |

Source for the table: [[2026-07-13 Modern Post-Training Deep Dive]] (slide "full finetuning").

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-45-40.jpg]]

- Both tiers share auto-scaling, "magic restarts", a dashboard and unified billing for sandboxes and judges; environments are developed on a laptop CPU and pushed as packages ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Fine-Tuning]].
- Full fine-tuning is meant for large-scale SFT and mid-training, where a LoRA adapter is not enough ([[2026-07-13 Modern Post-Training Deep Dive]]).

### Stack and pitch (November 2026, self-reported)

- The stack slide at AI Engineer New York splits **platform** (training: managed RL on your environments; evaluations: compare models and agents on your tasks; inference: serve open models and the ones you train; sandboxes; observability: metrics, rollouts, logs, checkpoints; research partnerships: environment design and model development) from **open source** ([[verifiers]], [[prime-rl]], Prime Agent "a coding and research agent", the INTELLECT series "open models and training data") ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-03-44.jpg]]

- It does "roughly ... the sorts of things that you would do inside of a big lab" so that companies can train open models on their own workflows, data and harnesses, alongside frontier models; much of its work is with organizations turning high-volume production traces into blended real-and-synthetic environments ([[2026-11-02 Your Company Should Train Its Own AI Models]]).
- Internal prototype of a nightly continual-learning loop: a dashboard with a Continual Learning section and Traces, reward per RL step with a held-out eval, and a checkpoint × suite eval matrix (M0 to M10) re-scoring each checkpoint on every suite it has seen ([[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Continual Learning]].
- A partner company ("a Paper Instruments" as heard) trained a knowledge-work model for about $300K with some of its tooling (self-reported, no benchmark shown) ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

### Panel positions (July 2026, Vincent Weisser)

- CEO and founder Vincent Weisser: the goal from the beginning was that frontier intelligence be "open and accessible, not just the models but also the full stack to train the models"; it helps [[Arcee AI]] train frontier open models and supports NVIDIA's Nemotron coalition ([[2026-08-07 Local Models Trust Control Optimization]]).
- Post-training is the focus because it is "the most economically viable way" to customize an open model; it helps companies post-train specialized agentic models from bases such as Trinity or Nemotron, including a finance customer said to beat Opus "at a fraction of the cost of Haiku" within one or two weeks (self-reported, no numbers) ([[2026-08-07 Local Models Trust Control Optimization]]).
- Works with "big AI natives" on computer-use agents trained on millions of production traces; argues "outcome maxing" over "token maxing" and predicts open models with better-than-Fable-level capability within 12 months ([[2026-08-07 Local Models Trust Control Optimization]]).

### Elsewhere in the wiki

- Runs the Prime RL Residency, credited in Gabriel Orlanski's SlopCodeBench work ([[2026-11-12 Slop Is Moving Up the Stack]]); named in passing in [[2026-04-17 State of the Claw]].
- Stefano Fiorucci's April 2026 course builds environments with [[verifiers]] and shares them on Prime Intellect's Environments Hub, which he frames as fighting environment fragmentation and keeping open models from lacking "the right playgrounds" ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).

## Relationships

- [[Will Brown]]: leads applied research.
- Open-weight models it trains with RL: GLM-5, Kimi K2.5/K2.6 ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Open-Weight Models]].

- [[Arcee AI]]: training partner ([[2026-08-07 Local Models Trust Control Optimization]]).

## Open Questions

- All scale and cost figures (10,000+ GPUs, $50K for a 1,000-step GLM-5 run) are self-reported; no customer results are given ([[2026-07-13 Modern Post-Training Deep Dive]]). The November keynote adds a partner's $300K model, also without a benchmark or base model ([[2026-11-02 Your Company Should Train Its Own AI Models]]).
