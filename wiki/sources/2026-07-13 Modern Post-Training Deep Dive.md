---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-04-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-16-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-35-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-40-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-45-40.jpg]]"]
related: ["[[Will Brown]]", "[[Prime Intellect]]", "[[verifiers]]", "[[prime-rl]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Reward Hacking]]", "[[Harness Engineering]]", "[[Agent Sandboxing]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[Small Language Models]]", "[[Pretraining]]", "[[Data Flywheel]]", "[[Continual Learning]]", "[[Model Context Protocol]]", "[[Responses API]]", "[[2026-04-29 Training Frontier Small Models]]", "[[2026-05-04 Training an LLM From Scratch Locally]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[User Simulation]]", "[[Harbor]]", "[[Prefill-Decode Disaggregation]]", "[[Modal]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, post-training, reinforcement-learning, rl-environments, distillation, evaluation, fine-tuning]
aliases: [Modern Post-Training A Deep Dive, The Prime Intellect Stack, Will Brown Post-Training Talk]
---

A 47-minute workshop by [[Will Brown]] (applied research lead, [[Prime Intellect]]) at AI Engineer World's Fair (posted 13 July 2026) on what modern post-training looks like and how Prime Intellect's open-source stack implements it: environments as evals, the [[verifiers]] V1 split into taskset × harness × runtime, an interception server that lets real agent harnesses (Codex, Claude Code) run unchanged during RL, [[prime-rl]]'s asynchronous RL and its unified "post-training family" of SFT, RL and distillation algorithms, and the hosted Lab platform (multi-tenant LoRA RL now, full fine-tuning soon) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). Video: https://www.youtube.com/watch?v=V-EDrhIhHzQ

## Key Points

### Prime Intellect's stack and goal

- Goal (01:21): make large-scale open-source AI research easier and let companies train their own models, deploy them and have them improve on the scenarios they see in production, so they can take open models that are "getting quite good" and make them better on their own use cases ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- "The open superintelligence stack" (01:52–03:11), bottom to top: compute (a global marketplace of data centers, over 10,000 GPUs operated, many clusters of hundreds or thousands), the prime-rl training framework, environments built with verifiers and published on the Environments Hub, and **Lab**, the research-workflow platform that assembles the Environments Hub, hosted training, evaluations, inference and sandboxes. Prime Intellect trains its own INTELLECT model series and trains models with customers (self-reported) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Follow-along repo: `github.com/PrimeIntellect-ai/lab-cookbook`, "guides, configs, and environments for building and training on Lab", an alpha at the time (slide, 04:12) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-04-12.jpg]]

### Environments are evals, and evals open the door to post-training

- An environment is "a language for specifying what you want your model to do": the data, the scenario the agent is in, how it interacts, and how to score good and bad (05:42) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Start with evals (06:11–07:29): teams nervous about post-training can keep using frontier models; Prime Intellect's customers usually end up with systems that use both, and evals decide where to train and where to call an API model. "Environments and evals are essentially the same thing", so building evals is "good for your product hygiene" (choosing GPT vs Claude, Opus vs Sonnet vs Mythos, "min-max on intelligence versus dollars") and is already the unit of logic post-training needs ([06:37](https://www.youtube.com/watch?v=V-EDrhIhHzQ&t=397s)) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Evaluation Engineering]].
- One loop, three uses (11:14): plug a model and harness into an environment, give it a task, run a rollout, verify it. The same process serves offline evaluation, RL, and SFT data generation. Brown's view of SFT: people "upload a data set", but really they cobble together an environment, run rollouts, save and reformat them; verifiers treats SFT as rollouts in an environment "just in this case there's a teacher", and on-policy distillation as rollouts scored by a teacher's log-probs instead of a reward ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- The recipe (07:29–08:14): historically SFT then RL; on-policy distillation is now in many workflows. Where it clearly makes sense is training experts: for many different environments, train separate RL experts on the same base model, then distill those teachers into one checkpoint, which "generally ends up being more reliable" than one model trained on everything ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Flywheel, not a one-off (08:14–09:05): answer to "why post-train if frontier models will get better?": "your model should get better, too". The aim is iterative refinement where training compute is a small fraction of the inference budget, amortized, with signal from the real world; getting production feedback into environments is "largely an open question", an engineering and research problem ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Data Flywheel]], [[Continual Learning]].

### verifiers V1: taskset × harness × runtime

- Old verifiers had one loop owned by the environment (multi-turn or tool environment) into which you plugged tools; good for moving from single-turn to multi-turn, but the team kept re-adding patterns for CLI agents and MCP. Some things (tools, skills, system prompts) can belong to either the task or the harness, which took about six months of design iterations (09:33–10:42) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- V1 (12:46, slide 16:04): "a rollout composes three swappable pieces, each loaded by id — any taskset runs under any harness in any runtime", producing "one typed Trace". On main and as a dev release, stable PyPI release "coming soon" ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]):

| Piece | Role | Options on the slide |
|---|---|---|
| Taskset | data + scoring, agent-agnostic; "the back end of the server or some state you're interacting with" | HF datasets, Harbor, NeMo Gym, OpenEnv, your own |
| Harness | the driver program | default (system prompt + tools in a loop, the old way), RLM (recursive language models), Codex, mini-SWE-agent, your own; also Claude Code, OpenCode, LangChain, DSPy (spoken) |
| Runtime | where it runs | subprocess, Docker, Prime sandbox, Modal/Daytona/E2B, your own |

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-16-04.jpg]]

- Harnesses and tasksets declare properties they support or require, checked when they click together; the runtime is "just a place where the harness can run its code", with `uv` scripts used to contain dependencies (14:48–15:44) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Agent Sandboxing]].
- API style (16:05–17:00): a task is a row of a dataset (load from Hugging Face or anywhere); decorators; the old `Rubric` class is gone; heavy use of Pydantic so configs (TOML, overridable from the CLI) type-check at validation time. Examples: agentic code search, Wordle, document search with judges, Harbor-based terminal benchmarks ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).

### Rewards, metrics and group rewards

- Rewards and metrics are functions over the rollout record that return numbers; rewards drive RL progress, metrics (tool-call counts, error counts) are logged for dashboards (17:00) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Group rewards stay first-class (17:46): many RL frameworks assume rollouts are independent, which makes pairwise judging, ranking or "a bonus to the shortest correct answer" hard ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Length control (18:51–20:11): "models will love to think and think and think if you let them"; open models often have very long chains of thought that grow "out of control if you don't counteract it". You cannot know the right token budget per problem (it changes per problem and as the model improves), so use the variance of the group: among the correct samples, give a bonus to the most concise one, alongside the correctness reward. Juggling several objectives is "one of the hard challenges" of reward design ([18:51](https://www.youtube.com/watch?v=V-EDrhIhHzQ&t=1131s)) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Reward Hacking]].

### Tools, user simulators and the interception server

- Tools and user simulators run as MCP servers next to the runtime; a user simulator is an MCP server the model sees as a user, not a tool, backed by a script or an LLM with its own context. Benchmarks found simulated users useful for realistic multi-turn settings; grading can also run as a `uv` script (20:25–21:52) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Model Context Protocol]].
- Interception server (22:00): to train with real harnesses without retrofitting them, each rollout gets a fake base URL (OpenAI- or Anthropic-compatible); every request is intercepted, log-probs and temperature are set, and it is forwarded to the RL inference server. "The harness doesn't know that it's doing RL", so the same code moves between training and deployment ([22:00](https://www.youtube.com/watch?v=V-EDrhIhHzQ&t=1320s)) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Harness Engineering]].
- Eval CLI with hot swap (22:57): pick a taskset, then RLMs or Codex, locally, in Docker or in sandboxes, to answer "what's the best harness for this model?" and "does this harness generalize across tasks?"; prototype on a MacBook, then go to the cloud ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Eval vs train clients (28:22–29:18): training needs log-probs and temperature control, which some APIs refuse (OpenAI reasoning models hide the reasoning trace, so no log-probs); those models are eval-only. The interception server still supports "dialects" (OpenAI Chat Completions, Responses, Anthropic) as translation layers ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).

### Trace graphs, tokenization and renderers

- Trace graph (24:13): a new data structure supporting sub-agents and parallel branches while keeping the linear token sequences RL needs. Harnesses work in messages (text), but re-tokenizing text is not guaranteed to reproduce the sampled tokens ("tokenization ... is many to one"), which causes "very subtle numerical problems, especially late in large scale training runs" ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- **renderers** (25:35): a standalone Python library (no other Prime dependency, any inference engine) that replaces Jinja chat templates with programmable renderers per popular model, for token-in/token-out concatenation. Chat-template bugs (an extra newline stripped) force you off-policy through trainer/inference mismatch or create a branch in token space that is not one in message space. The abstraction was "pioneered by OpenAI's harmony" with gpt-oss and used in Thinking Machines' Tinker cookbook ([25:59](https://www.youtube.com/watch?v=V-EDrhIhHzQ&t=1559s)) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Brown says this explains "why OpenAI Responses decided to be stateful": large-scale agentic rollouts need the logical text and the tokens kept as dual streams ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Responses API]].

### prime-rl: asynchronous RL at scale

- prime-rl is async "from the ground up" (29:20): an orchestrator runs the environments against the inference server, packages rollouts into batches and sends them to the trainer; inference and trainer are separate servers that "don't share GPUs". Separation lets environments, inference replicas and sandboxes scale independently and keeps environments usable as evals ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Why async (29:47, 33:37): coding-agent rollouts take 30 seconds to 3 hours; synchronous RL always waits for the slowest. Brown disagrees with those who keep synchronous training. Rollouts join the first batch that accepts them even if sampled by an older policy; Prime Intellect typically runs about 16 steps off-policy on average, which also hides sandbox boot, weight sync and slow judge grading (slide: "1000s of concurrent rollouts", "long-tail: some take hours", "drop rollouts older than max_off_policy_steps") ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-35-54.jpg]]

- Scale and cost (31:41–33:11, self-reported): on GLM-5, one step on 28 nodes in under 5 minutes for long-horizon coding at 131K context, so a 1,000-step run takes 3 days and costs about $50K at rental prices; "people spend this much on tokens in a month sometimes". Also worked on Kimi K2.5/K2.6 ([32:10](https://www.youtube.com/watch?v=V-EDrhIhHzQ&t=1930s)) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Open-Weight Models#GLM]].
- Stability (35:04): uses the DPPO loss; "very stable up to thousands of steps", pushing toward 10,000 ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Systems (35:30–37:37): trainer with FSDP + expert parallel + context parallel on TorchTitan (chosen over Megatron because it is "really easy to hack"); inference with wide expert parallelism across nodes for big MoEs, disaggregated prefill, FP8, KV offloading. Router replay is "a really nasty systems problem": per-layer routing metadata for every rollout is a large multiple of the tokens and log-probs, so heavy artifacts (also images) go to object storage. "You can throw all the inference bells and whistles that people would do for normal serving into your RL stack." The prime-rl research team is under 10 people, the company under 40 ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]). See [[Self-Hosted Inference]].

### The post-training family: one space, two dials

- prime-rl splits the **loss** (what takes the gradient) from the **algorithm** (a class that prepares data: scoring, groups, advantages), picked by name from a registry, per environment if needed (38:02–39:26) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).
- Slide "the post-training family" (40:14): "every recipe is two dials — whether the student samples its own rollouts (A) and whether it matches a teacher (Λ); RL, SFT, and distillation are corners of one space". Advantage generalizes: SFT/NLL is advantage 1, on-policy distillation uses the teacher's log-probs, RL uses reward minus a baseline (usually the group mean) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]):

| Method | On-policy (A) | Matches teacher (Λ) | Teacher | Note |
|---|---|---|---|---|
| SFT, max-likelihood | 0 | 1 | the label | teacher is the data |
| Off-policy distill (SFT) | 0 | 1 | a strong model | standard knowledge distillation |
| SFT-RS / RFT | 0 | 1 | reward-filtered data | SFT on rollouts that passed |
| RL / GRPO | 1 | 0 | none | on-policy, sequence-level reward |
| ECHO | 1 | 0 | the environment | reward on model tokens, CE on environment tokens |
| On-policy distill (OPD) | 1 | 1 | a same-family model | needs tokenizer + recipe match |
| Self-distill (OPSD) | 1 | 1 | self + a demo | differs from OPD only in the hint |
| DAgger | 1 | 1 | an expert policy | Ross et al. 2010 |

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-40-14.jpg]]

- OPD mechanics (40:45): send the student's sequences to the teacher as prefill (ask for a one-token response) to get reference log-probs. OPSD: the teacher is the live policy with a demonstration in the system prompt as a hint; score demo-conditioned, then drop the hint (`OPSDAlgorithm`, `action_loss_type = "ref_kl"`). ECHO: GRPO plus weighted cross-entropy on environment-observation tokens (tool outputs, user turns), a form of world modeling with RL (`EchoAlgorithm(GRPOAlgorithm)`) (slide 42:00) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-00.jpg]]

- Mixed runs (slide 42:14): "prime-rl hosts ONE trainable model: the policy. Every other actor is a frozen reference"; the `source` defaults to the policy (student) and is a teacher for SFT. One run can hold heterogeneous batches, e.g. the same `reverse-text` environment twice, one with GRPO and one with `[orchestrator.train.env.algo] type = "opd"`. Also mentioned: MaxRL ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-42-14.jpg]]

### Lab: hosted training

- Hosted prime-rl, no GPU management (42:35–45:14, slide 45:40) ([[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]):
  - **Multi-tenant LoRA RL** (shipped the month before, live): a LoRA adapter trained with RL on your environment, multi-tenant LoRA serving at inference, per-token pricing for training and inference, "one productized environment → model path". Many users share one copy of the base weights and one KV pool, hot-swapping LoRAs, as API inference already works, so no GPU reservation.
  - **Full fine-tune** (rolling out "in the next couple weeks"): full-parameter training on reserved GPUs, the whole prime-rl config surface, custom algorithms (OPSD, ECHO, MaxRL), mixed per-environment recipes in one run; needed for large-scale SFT or mid-training.
  - Shared: auto-scaling, "magic restarts", a dashboard, unified billing for sandboxes and judges; environments are developed on a laptop CPU and pushed as packages. Levels of customization: change only the reward (environment space), tune trainer knobs (loss, learning rate), or write new algorithm or loss classes.

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-45-40.jpg]]

## Entities

- [[Will Brown]]: speaker, leads applied research at Prime Intellect; PhD in computer science from Columbia (description).
- [[Prime Intellect]]: the company; Lab, Environments Hub, Prime sandboxes, INTELLECT models, lab-cookbook, renderers.
- [[verifiers]]: environment and eval library (V1: taskset × harness × runtime).
- [[prime-rl]]: asynchronous RL training framework.
- Harnesses named (passing mentions): Codex, Claude Code, OpenCode, LangChain, DSPy, mini-SWE-agent, recursive language models.
- [[Model Context Protocol]] (tools and user simulators), [[Responses API]] (stateful API argument).
- Passing mentions: swyx, Hugging Face datasets, [[Harbor]], NeMo Gym, OpenEnv, Docker, Modal, Daytona, E2B, `uv`, Pydantic, GLM-5, Kimi K2.5/K2.6, TorchTitan, Megatron, OpenAI harmony and gpt-oss, Thinking Machines Tinker, GPT, Claude Opus, Sonnet, Mythos.

## Concepts

- [[Post-Training]]: the pipeline this talk maps (environments, async RL, the post-training family, on-policy and self-distillation).
- [[Fine-Tuning]]: LoRA vs full fine-tuning on a hosted platform; SFT as an environment with a teacher.
- [[Evaluation Engineering]]: environments = evals; choose where to train vs use an API.
- [[Agent Benchmarks]]: Harbor-based terminal benchmarks as tasksets; user simulators.
- [[Reward Hacking]]: group-relative conciseness bonus and multi-objective reward design.
- [[Harness Engineering]]: running unmodified production harnesses inside RL via interception.
- [[Agent Sandboxing]]: runtimes for rollouts.
- [[Self-Hosted Inference]]: serving optimizations reused in the RL inference stack; multi-tenant LoRA serving.
- [[Open-Weight Models]]: GLM-5 and Kimi as RL targets.
- [[Data Flywheel]], [[Continual Learning]]: post-training as a recurring loop fed by production signal.

## Notable Quotes

- "Evals are the thing that opens the door to post-training." (06:37)
- "Why should I do post-training if the frontier models are going to get better? Well, your model should get better, too." (08:14)
- "Models will love to like think and think and think if you let them." (18:20)
- "The harness doesn't know that it's doing RL." (22:28)
- "Chat templates, if people have spent time debugging with them, it sucks. [Jinja] is awful." (25:35)
- "You can throw all the inference bells and whistles that people would do for normal serving into your RL stack." (35:30)

## Transcript Corrections

- 00:12, 00:39, 01:21 "Primed and Loaded" → "Prime Intellect" (description, slide footer "PRIME INTELLECT · THE STACK")
- 00:12 "Swix" → "swyx" (VOCABULARY.md)
- 00:39, 03:11, 04:47, 29:20, 32:10, 37:37, 42:14, 42:35 "Primed RL", "Primary L", "Primer RL", "Primaril" (chapter title), "primary RL", "Prim Rels", "Primerl" → "prime-rl" (slides "training with prime-rl", "prime-rl hosts ONE trainable model")
- 02:45 "environments hub" → "Environments Hub" (description context; casing as product name)
- 03:11 "intellect model series" → "INTELLECT model series" (Inference: context, Prime Intellect's model line)
- 08:14, 42:35, 43:40, 44:12 "Lora", "Laura" → "LoRA" (slide "Multi-tenant LoRA RL"; VOCABULARY.md)
- 12:46 "VLUM" → "vLLM" (Inference: context, vLLM's V1 rewrite; VOCABULARY.md)
- 13:16 "NeMo Gym and Open Ended" → "NeMo Gym and OpenEnv" (slide "nemogym", "openenv")
- 14:14 "Cloud Code" → "Claude Code"; "Open Code" → "OpenCode" (VOCABULARY.md)
- 14:14 "Mini Sweep Agent" → "mini-SWE-agent" (slide)
- 15:44 "prim and elect AI / verifiers" → "PrimeIntellect-ai/verifiers" (slide org name "PrimeIntellect-ai")
- 17:00 "a genetic code search" → "agentic code search" (context)
- 25:35, 41:20 "renders" → "renderers" (context: the library named at 25:35)
- 25:59 "Ginger" → "Jinja" (context: chat templates are Jinja templates)
- 26:30 "OpenAI's harmony with the GPT- OSS release" → "OpenAI's harmony with the gpt-oss release" (VOCABULARY.md)
- 26:30 "thinking machines cookbooks as well for tinker" → "Thinking Machines' cookbook for Tinker" (context)
- 27:45, 28:22 "opening eye responses", "open eye models" → "OpenAI Responses", "OpenAI models" (context; wiki page Responses API)
- 31:41 "Kimi K2.5 2.6 series" → "Kimi K2.5 and K2.6" (context)
- 35:30, 35:54 "disintegrated prefill" → "disaggregated prefill" (context: serving technique)
- 35:30 "as well as kind of parallel" → "as well as context parallel" (slide "FSDP + EP + CP")
- 35:54 "wide expert YDP" → "wide expert parallelism (wide-EP)" (Inference: context)
- 35:54 "router re-place" → "router replay" (context: storing per-layer expert routing per rollout)
- 37:03 "JLM" → "GLM" (context: GLM-5 runs above; VOCABULARY.md)
- 37:03 "Torch Titan" → "TorchTitan" (slide "torchtitan-based")
- 38:02 "OP SD" → "OPSD"; "Echo paper" → "ECHO" (slide "self-distillation & ECHO")
- 38:27 "Max RL" → "MaxRL" (slide)

## Open Questions

- GLM version: "the run was on GLM-5 before the 521 [?] came out. It supports 52 [?] as well" (31:41); probably a newer GLM-5.x release (GLM 5.1 per VOCABULARY.md), but the numbers are unclear in the captions.
- "Sweet wrapper" [?] (17:00) is an example environment for agentic code search; the name is not on a kept slide.
- DPPO, ECHO, MaxRL and OPSD are named as papers but not cited on the kept slides; none is in the wiki.
- Distillation: Brown finds on-policy distillation from per-environment RL experts into one checkpoint "more reliable"; [[Maxime Labonne]] doubts that distillation carries a teacher's doom-loop fix to a student, as "too close to SFT" ([[2026-04-29 Training Frontier Small Models]]). Inference: Labonne's worry fits off-policy distillation (row "off-policy distill (sft)"), not OPD, where the student samples its own rollouts; neither speaker compares the two.
- Losses: [[Angelos Perivolaropoulos]] says cross-entropy "doesn't really work as well" for post-training, which uses other losses ([[2026-05-04 Training an LLM From Scratch Locally]]); Brown frames SFT as negative log-likelihood with advantage 1, one corner of a shared loss space. Not a contradiction, but different framings.
- Harness choice: Brown builds tooling to find "the best harness for this model"; Jediah Katz cites studies where harness choice barely moved SWE-Bench-Lite scores ([[2026-10-19 Is the Agent Harness Dead]]). Brown's point concerns training with the harness, Katz's evaluation of frontier models.
- The $50K run is a rental-price estimate by a vendor with no quality result attached; no before/after numbers for any customer are given.
- Getting real-world feedback into environments is called "largely an open question"; Brown's next talk ("Your company should train its own AI models") may say more.
  - Partly answered (November 2026): traces, agent-written evals, decision-card labels and nightly training runs on idle inference capacity, still without customer before/after numbers ([[2026-11-02 Your Company Should Train Its Own AI Models]]).
