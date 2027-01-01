---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-09-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-12-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-15-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-17-08.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-16-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-35-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-40-14.jpg]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-19-28.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/02-07-44.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-14-16.jpg]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]", "[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-06-14.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]", "[[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]", "[[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]", "[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]", "[[raw/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]", "[[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]", "[[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]", "[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]", "[[raw/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par]]", "[[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]"]
related: ["[[2026-04-29 Training Frontier Small Models]]", "[[Fine-Tuning]]", "[[Small Language Models]]", "[[Liquid AI]]", "[[Maxime Labonne]]", "[[Doom Loop]]", "[[LLM-as-Judge]]", "[[Reward Hacking]]", "[[OpenClaw]]", "[[Open-Weight Models]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Pretraining]]", "[[Angelos Perivolaropoulos]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Will Brown]]", "[[Prime Intellect]]", "[[verifiers]]", "[[prime-rl]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Harness Engineering]]", "[[Data Flywheel]]", "[[Self-Hosted Inference]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[Unsloth]]", "[[GPU Kernels]]", "[[Andrej Karpathy]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Arcee AI]]", "[[Speculative Decoding]]", "[[2026-07-26 State of Data]]", "[[Verifier's Law]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]", "[[User Simulation]]", "[[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]", "[[Human Evaluation]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[Universal Verifier]]", "[[Harbor]]", "[[2026-09-16 Where RL Will Take Search]]", "[[Agentic Search]]", "[[Retrieval Engineering]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Prefill-Decode Disaggregation]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[AI21 Labs]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-06-02 What Lies Beneath the API]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-06-02 Task Fidelity Scaling Laws]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[Lakshya Agrawal]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]", "[[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]", "[[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]", "[[2026-07-24 Everything Is a Rollout]]", "[[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]", "[[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]", "[[Modal]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, post-training, reinforcement-learning, rl-environments, distillation, retrieval, enterprise]
aliases: [RLHF, RLVR, Reinforcement Learning, RL for LLMs, Preference Optimization, DPO, GRPO, Preference Alignment, Agentic RL, Agentic Reinforcement Learning, Asynchronous RL, Async RL, RL Environments, On-Policy Distillation, OPD, Self-Distillation, OPSD, Knowledge Distillation, Rejection Sampling Fine-Tuning, RFT]
---

Everything done to a pre-trained model before release: supervised fine-tuning (SFT), preference alignment (DPO and relatives) and reinforcement learning (RLHF, RL with verifiable rewards, agentic RL in environments). This page is the pipeline view; [[Fine-Tuning]] is the practical adaptation of an existing model to one task ([[2026-04-29 Training Frontier Small Models]]). [[Prime Intellect]]'s view adds that SFT, RL and distillation are corners of one space, all run as rollouts in environments that double as evals ([[2026-07-13 Modern Post-Training Deep Dive]]).

## Pipeline stages

| Stage | What it buys (Liquid AI, small models) |
|---|---|
| Pre- and mid-training | 28T tokens for LFM2.5 |
| SFT | narrow, task-specific is better |
| Preference alignment | general improvements beyond benchmarks; on-policy, length-normalized DPO |
| RL | "extremely efficient even at very small scale"; narrow, so use many environments and tasks |

Source: [[2026-04-29 Training Frontier Small Models]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-09-18.jpg]]

- [[Will Brown]] ([[Prime Intellect]], July 2026): the frontier recipe has historically been SFT then RL, with on-policy distillation now in many workflows; for a model that must be good at many different environments, train separate RL experts on one base model and distill them into one checkpoint, which "generally ends up being more reliable". The result ships as full weights or a LoRA adapter and is served at scale ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Post-training as a loop, not a stage: the answer to "why post-train if frontier models will get better?" is "your model should get better, too"; training compute should be a small, amortized fraction of the inference budget, refreshed by real-world signal, though getting production feedback into environments is "largely an open question" ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Data Flywheel]] and [[Continual Learning]].
- Start from evals: environments and evals are "essentially the same thing", so a team's evals for choosing between API models are already the unit post-training needs; most of Prime Intellect's customers end up using both trained models and frontier APIs ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Evaluation Engineering]].
- The stack, as drawn by Parth Asawa (July 2026): data-mix curation, pre-training, continued pre-training, mid-training, SFT, RLHF, RL with several teacher models and multi-teacher on-policy distillation; he argues continual learning added after this frozen checkpoint inherits a stack never designed for it ([[2026-08-12 Beyond Static Intelligence Evaluating Continual Learning]]).

## The post-training family

Prime Intellect's [[prime-rl]] treats every recipe as two dials: whether the student samples its own rollouts (A, on-policy) and whether it matches a teacher's distribution (Λ, distillation). The advantage generalizes: SFT is negative log-likelihood with advantage 1, on-policy distillation uses the teacher's log-probs, RL uses reward minus a baseline (usually the group mean). Loss and data-preparing "algorithm" are separate classes, so infrastructure does not change when the loss does ([[2026-07-13 Modern Post-Training Deep Dive]]):

| Method | A | Λ | Teacher | Note |
|---|---|---|---|---|
| SFT, max-likelihood | 0 | 1 | the label | teacher is the data |
| Off-policy distill (SFT) | 0 | 1 | a strong model | standard knowledge distillation |
| SFT-RS / RFT | 0 | 1 | reward-filtered data | SFT on rollouts that passed |
| RL / GRPO | 1 | 0 | none | on-policy, sequence-level reward |
| ECHO | 1 | 0 | the environment | reward on model tokens, cross-entropy on environment tokens |
| On-policy distill (OPD) | 1 | 1 | a same-family model | needs tokenizer + recipe match |
| Self-distill (OPSD) | 1 | 1 | self + a demo | differs from OPD only in the hint |
| DAgger | 1 | 1 | an expert policy | Ross et al. 2010 |

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-40-14.jpg]]

- Mixed recipes: one run can train the same policy with GRPO on one environment and OPD on another; every actor other than the policy is a frozen reference ([[2026-07-13 Modern Post-Training Deep Dive]]).

## Supervised fine-tuning

- Small models are sensitive to cold-start SFT data: put samples similar to each RL task into the SFT mixture; when a task does not train in RL, add cold-start data at SFT and retry ([[2026-04-29 Training Frontier Small Models]]).
- SFT barely moves failure modes such as doom loops (15.74% to 14.98%) ([[2026-04-29 Training Frontier Small Models]]).
- SFT as an environment: Brown argues that teams who "upload a data set" are really cobbling together an environment, running rollouts, saving and reformatting them; [[verifiers]] runs SFT data generation as rollouts in an environment "just in this case there's a teacher" (a model, or a replayed dataset). Rejection-sampling SFT (SFT-RS, RFT) trains on rollouts that passed the reward ([[2026-07-13 Modern Post-Training Deep Dive]]).

- Verifier-filtered SFT data (Microsoft Research and Browserbase, July 2026): holding the number of trajectories fixed (3k or 9k), keeping only those a better verifier passes trains a clearly better web agent than filtering with a baseline verifier; the speakers call it "the ultimate experimental proof" that the [[Universal Verifier]] works, and "building verifiers is as important as building the models themselves" ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). No numbers were shown.

## Preference alignment

- On-policy preference data (Liquid AI): ~1M prompts, five temperature-sampled rollouts plus one greedy rollout from the policy, an LLM jury scores them, best = chosen, worst = rejected, then heuristic filtering. This took the doom-loop ratio from 14.98% to 4.32% ([[2026-04-29 Training Frontier Small Models]]). See [[LLM-as-Judge]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-12-56.jpg]]

## Reinforcement learning

- RLVR: an answer with no extractable final answer earns no reward, which already penalizes loops; Liquid adds a small n-gram repetition penalty and temperature sampling; doom loops fell to 0.36% ([[2026-04-29 Training Frontier Small Models]]). See [[Doom Loop#In model output]].

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-15-26.jpg]]

### Reward design

- Rewards and metrics are functions over the rollout record: rewards drive learning, metrics (tool calls, errors) are only logged ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Group rewards: score a rollout against its siblings (pairwise judging, ranking); many RL frameworks make this hard by treating rollouts as independent ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Length: "models will love to think and think and think if you let them", and open models' chains of thought grow "out of control if you don't counteract it". The right token budget is unknowable per problem and shifts as the model improves, so use group variance: among correct samples, give a bonus to the most concise, next to the correctness reward ([[2026-07-13 Modern Post-Training Deep Dive]]). Inference: like Liquid AI's n-gram penalty above, a shaping term against a degenerate behaviour.

- Evolving rubrics as rewards: the DR Tulu paper's slide (shown by Cameron Wolfe, October 2026) scores a deep-research policy with weighted rubric items, S(x, y) = (1/W) Σ w<sub>k</sub> JUDGE(r<sub>k</sub>, y), where search-guided rubrics are generated during training and "co-evolve with the policy" next to closed-book baseline rubrics ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]). The paper itself is not ingested.
- **Binary beat rubric in an ablation** ([[Snorkel AI]] with Berkeley's rLLM, June 2026, validation data, self-reported): for a Qwen3-4B table-QA agent, binary correctness (gpt-5-nano judging against a reference) reached 66.3% pass@1, binary plus an expert multi-table rubric 61.6%, and partial credit for table access (0.2 × access + 0.8 × correctness) 54.0%. "Despite an investment in reward design, partial reward variants underperformed the simplest possible reward" ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).

### Outcome versus process rewards

From [[Daniel Han]]'s RL primer (July 2026) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]):

- RL "can only work if the probability of a good answer is more than zero", so it needs good pretraining, an SFT warm-up and the right output format first; far out-of-distribution tasks do not train.
- "Patience is all you need" (or luck): reward stays at zero for a long time before it jumps. [[Andrej Karpathy]] (Dwarkesh Podcast) calls RL "sucking supervision bits through a straw"; Han: "reinforcement learning is terrible, but everything else is even worse".
- Outcome rewards assign the same score to every line of a trace, so wrong intermediate steps in a right answer get rewarded; process supervision scores each line (+30, 0, −100) and works well but does not scale with human labelers; labs will use LLM judges for it, with the same self-verification risk as LLM-verified benchmarks. See [[Reward Hacking#Reward hacking in RL training]] and [[LLM-as-Judge]].

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/02-07-44.jpg]]

- Anti-hack guards: GLM 5.2 monitors every tool call during RL with a rule filter plus an LLM judge and returns dummy results for hacks while the rollout continues ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Numerics: Han lists FP8 RL among the software gains that now matter more than hardware ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[GPU Kernels]].

- Process and outcome from one verifier: the [[Universal Verifier]] returns a rubric-based process score with partial credit and a boolean outcome; an agent blocked by a CAPTCHA or a stock-out gets full process credit but a failed outcome, and the two disagree only there. The SFT filter above used the process score ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).

- The same split outside training (Basis, November 2026): for production agents, outcome evals give "a few cases, one score at the end", while behavior specs judged on every run say "which step, which behavior"; Troyanovsky calls written-down opinions "a reward function, one level up", used to improve the harness rather than the weights ([[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]).

### Asynchronous RL

- Agentic rollouts have a long tail (30 seconds to 3 hours for coding agents), so synchronous RL waits on the slowest; [[prime-rl]] separates inference and trainer, updates the policy in flight and accepts rollouts sampled by older policies, typically about 16 steps off-policy on average, which also hides sandbox boot, weight sync and slow judges ([[2026-07-13 Modern Post-Training Deep Dive]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-35-54.jpg]]

- Scale and cost (self-reported, July 2026): a GLM-5 step on 28 nodes in under 5 minutes at 131K context for long-horizon coding, a 1,000-step run in 3 days for about $50K at rental prices; DPPO loss stable to thousands of steps ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Open-Weight Models#GLM]].
- The RL inference side reuses serving optimizations (wide expert parallelism, disaggregated prefill, FP8, KV offloading); routing replay for MoE models requires storing per-layer routing metadata per rollout ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Self-Hosted Inference]].
- **Reflection as an alternative to RL when rollouts are scarce** ([[Lakshya Agrawal]], September 2026): RLVR compresses each rollout to one score; GEPA reads the whole trace and edits the prompt, and he reports one reflection round on three examples beating 25,000 GRPO rollouts on Qwen3-8B. His fast-slow learning (FST) co-optimizes weights and prompts ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]). See [[Automatic Prompt Optimization#GEPA and optimize_anything]].
- **A stability recipe for async agent RL** ([[Modal]], Jason Mancuso, October 2026, self-reported): GRPO plus masked importance sampling (token-wise correction for staleness and trainer/sampler mismatch), score centering (removes drift that accumulates in the weights) and top-p sampling with mask replay (the trainer reuses the sampler's top-p mask, which also makes the score-centering correction exact). Ablated on Qwen3.6-35B MoE against SWE-bench Pro; it held while rollouts ran on six GPU types and BF16 or FP8 with up to 4-5x more mismatch than a homogeneous B200 run ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]).
- **Sparse deltas disaggregate RL**: the weight change per step is 100x to 1,000x sparse, so compressed deltas cut trainer-to-sampler traffic about 1,000x and samplers can sit in other clouds than the trainer; agent RL needs about two inference GPUs per training GPU, so moving them out of the cluster matters ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]).

## Agentic RL and environments

- Liquid's next step: a GRPO-style loop (group of rollouts, group-computed advantages, reference model) over Terminal, Search, [[OpenClaw]] and recursive-language-model environments, so small models learn to use tools reliably ([[2026-04-29 Training Frontier Small Models]]). Inference: "Group Computation" is GRPO's group-relative advantage.

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-17-08.jpg]]

- An environment is "a language for specifying what you want your model to do": data, scenario, interaction and scoring. [[verifiers]] V1 composes it from a taskset (data + scoring: HF datasets, [[Harbor]], NeMo Gym, OpenEnv), a harness (default tool loop, recursive language models, Codex, mini-SWE-agent) and a runtime (subprocess, Docker, sandboxes) ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Agent Benchmarks]] and [[Agent Sandboxing]].

![[raw/assets/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect/00-16-04.jpg]]

- Real harnesses in training: an interception server gives each rollout a fake OpenAI- or Anthropic-compatible base URL and forwards requests to the RL inference server with log-probs and temperature set, so "the harness doesn't know that it's doing RL" ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Harness Engineering]].
- User simulators: MCP servers presented to the model as a user, for multi-turn training with users in the loop ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Tokens vs messages: re-tokenizing text is not guaranteed to reproduce the sampled tokens, and chat-template quirks (a stripped newline) cause trainer/inference mismatch that forces training off-policy; Prime Intellect keeps message and token streams side by side (trace graph) and replaces Jinja chat templates with its renderers library ([[2026-07-13 Modern Post-Training Deep Dive]]).
- **Rollout vs trainer logprobs as a bug detector** ([[AI21 Labs]], July 2026): before any weight update, the inference engine's logprobs and the FSDP trainer's logprobs for the same tokens should be identical; GRPO training of Jamba showed spikes every ~12 steps, traced to a 32-bit index overflow in vLLM's Mamba kernels, not to training instability ([[2026-09-19 Two Bugs That Hid in Plain Sight]]). See [[GPU Kernels#Examples]].
- Search as an RL target (Rumpf, SID.ai, June 2026): rewards must be verifiable ("for a given question, did you find the correct documents?") and grindable (thousands of attempts per second in training); search quality rose "very predictably with compute", latency can be mixed into the reward, and the model is not told how to search, so it finds its own strategies. Result: SID-1, a specialized search model reporting frontier-level recall at 20x the speed and over 100x lower cost (vendor-reported) ([[2026-09-16 Where RL Will Take Search]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai/00-06-14.jpg]]
- **A $500 agentic RL run** ([[Snorkel AI]] and Berkeley Sky Computing Lab, June 2026, self-reported): Qwen3-4B in a ReAct loop (up to 20 steps; `get_table_names`, `get_table_info`, `sql_query`, `calculator`) over about 6,900 10-K tables in in-memory SQLite, GRPO with a binary LLM-judged reward, about 1,000 concurrent environments on eight H100s, about $420 compute plus $40 judge API. It went from 27.9% to 59.7% pass@1, above Qwen3-235B-A22B (51.4%) but below o3-mini (63.8%); training on simple single-table data beat a multi-table curriculum, since "the bottleneck was never reasoning depth, it was just tool use". The rLLM framework wraps any agent framework with a `@rllm.rollout` decorator and trains on verl or Tinker ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).
- **Task quality sets RL uplift** ([[Snorkel AI]], Kobie Crawford, AI Engineer Europe 2026, self-reported): Terminal-Bench-style tasks are accepted only if achievable, non-trivial, functionally correct and reliable; RL-training Qwen3-8B with the same compute and task count improved it about 1% on rejected tasks and about 6% on accepted ones. Accepted tasks fail with logic and edge-case errors, rejected ones with incomplete runs, environment issues and test mismatches, "noisy, unlearnable" signal ([[2026-06-02 Task Fidelity Scaling Laws]]).
- **Designing a low-noise environment** (Stefano Fiorucci, April 2026, tic-tac-toe in [[verifiers]]): controllable opponent strength (a per-example random-move probability over a minimax player, since a perfect opponent too early means no wins to learn from), a small penalty instead of instant loss for invalid moves so small models get signal, per-example and per-board seeds so GRPO's within-group reward differences come from the model, and stratified batches with a balanced mix of opponent strengths. SFT warm-up on 200 filtered teacher games fixed format; CISPO RL then took LFM2-2.6B from 11% to 97% draws against an optimal player, above its gpt-5-mini teacher (76%). Batches under 256 collapsed ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).
- Scale in lab reports (as cited by Fiorucci): DeepSeek-V3.2 synthesized over 1,800 environments and 85,000 prompts for agentic RL; MiniMax M2.1 built 100,000 coding environments from real GitHub issues ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).

## Distillation

- Distilling from big-vocabulary teachers leaves small students with oversized embeddings ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models#Architecture]].
- Distillation alone probably will not carry a teacher's doom-loop fix to a student, being "too close to SFT"; top-k logit distillation might help partially (speaker's opinion) ([[2026-04-29 Training Frontier Small Models]]).
- Loss: distillation into a smaller model uses a KL-divergence loss that matches the student's logits to the teacher's token distribution, not plain cross-entropy ([[2026-05-04 Training an LLM From Scratch Locally]]).
- On-policy distillation (OPD): the student samples its own rollouts, then the teacher scores them by prefill (ask for a one-token response to get reference log-probs); it needs a same-family teacher with a matching tokenizer and recipe ([[2026-07-13 Modern Post-Training Deep Dive]]).
- On-policy self-distillation (OPSD): the teacher is the live policy given a demonstration as a hint; score demo-conditioned, then drop the hint, so no extra model is needed ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Expert distillation: per-environment RL experts on one base, distilled into one checkpoint ([[2026-07-13 Modern Post-Training Deep Dive]]).

- Distillation from closed APIs (Han, July 2026): closed labs expose no logits and only summarized reasoning, so open labs keep the teacher's final answers and use GRPO/RL to regenerate a reasoning trace that reaches them; to keep the student general, call the teacher with very diverse prompts ("10 million times") so it fills gaps as pretraining does. He estimates that losing distillation would widen the open-closed gap from about four to eight months, temporarily ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Open-Weight Models#Open versus frontier]].
- Student as its own data filter (Zed, 2026): after distilling Zeta2 from a frontier teacher, the student checkpoint replaced the teacher as the cheap sampler that decides which settled user edits are predictable enough to train on ([[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]). See [[Fine-Tuning#Distillation]].
- Distilling into non-LLM models (DoorDash, 2026): LLM-graded relevance labels become the training target for embedding retrievers and multi-task rankers, so reasoning is distilled into production recommender architectures rather than into a smaller LLM ([[2026-09-25 Distill the LLM Don't Serve It Search and Personalization at DoorDash]]). See [[Fine-Tuning#Distillation]].

## Reasoning and post-training data

- Reasoning is usually taught in post-training on a pretrained base or instruct model with the same architecture; base and reasoning releases often share the base. The bottleneck is high-quality chain-of-thought data, which is why labs pay PhD-level labelers (speaker's account, ElevenLabs) ([[2026-05-04 Training an LLM From Scratch Locally]]).
- The speaker attributes most of the gap between model generations (GPT-4, 4o, 5; Gemini 3 to 3.1) to post-training data, which is "a little bit like benchmarking", close to current benchmarks (speaker's opinion) ([[2026-05-04 Training an LLM From Scratch Locally]]). Inference: that is the [[Reward Hacking]] worry at the dataset level, benchmark gains that may not carry over.
- Data supply: labeling vendors (Scale AI the largest) and in-house contractor teams, with a QA tier of senior labelers checking entry-level work; people, not LLMs, review the data, and "even some small issues ... can literally make or break your model" ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Losses: cross-entropy fits pretraining but "doesn't really work as well" for post-training, which uses other losses ([[2026-05-04 Training an LLM From Scratch Locally]]). See [[Pretraining]].

## The RL data market

A data-market view from Sean Cai (independent, July 2026), the speaker's own reading of the industry ([[2026-07-26 State of Data]]).

- The supply chain: raw data (records of real work) → traces (reasoning, decisions) → environments and rubrics (tasks + reward) → evals. "A modern RL dataset isn't labels. It's environments, verifiers, judge-model inference, and the research talent to run them."
- Fragmentation is the equilibrium: vertically integrated vendors (Mercor, Surge, Scale AI) once did every step; now specialists win each step (sourcing people, building environments, designing rewards, running evals), and labs mandate 20 to 30 vendors because quality does not scale linearly with quantity.
- State vs process data: state data is the saved output (rows in an ERP); process data is the trajectory, reasoning trace and decision sequence of how the work got done, and is what is scarce now.
- Type 1 vs type 2: type 1 is captured real workflow (commits, session replays) with minimal reward shaping; type 2 is contrived, experts manufacturing examples in an arbitrary setting. Type 2 bootstraps; type 1 "is what gets you from 20 to 80%". "Everybody sells type two and bills it as type one."
- Data depreciates as the frontier moves, so the durable supply is a partnership with a live business, not a dead startup's codebase.
- The long-horizon bar labs apply: enforced step depth, heterogeneous non-interchangeable tools, state transitions that constrain later actions, mandatory failure recovery; and "hillclimbness, not difficulty" (pass@1 = 0 but pass@32 = 30% is trainable, pass@256 = 0 is not). See [[Verifier's Law]].
- Retraining across base models: an enterprise layer should manage RL datasets so that swapping to a new open-source base reruns post-training automatically; "the moat isn't the data. It's the pipeline into real work, plus the infra to keep re-training on it."

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-14-16.jpg]]

## Why a company would post-train its own model

The business case, from [[Will Brown]]'s November 2026 keynote; the mechanics are in the sections above from his July workshop and are not repeated ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

- **What it buys**: agents stop relearning a company's implicit knowledge (preferences, where files live, who signs off) each session at full input cost; patterns that "live in data" go into the weights instead of piling up in skills and AGENTS.md.
- **When**: last on the adoption path, after workflow discovery with frontier models, skills, evals from traces and routing ("the loop runs on its own record"). Things "don't just go in the weights right away ... you kind of need to earn it".
- **Where to start**: routing and decision models, which have clear labels (did the small model match the big one? did the human approve?), and orchestration-layer models rather than every model in the stack.
- **Data**: production traces of a high-volume use case turned into "blended, real and synthetic" environments, with agents doing much of the environment building; human choices captured through decision cards as explicit labels, which he says sidesteps much [[Reward Hacking]] (no evidence given).
- **Cost**: a partner's knowledge-work model trained for about $300K, "an employee scale investment ... you could like go hire a software engineer or you could like train a model" (self-reported, no benchmark). Compare the July talk's estimate of about $50K for a 1,000-step GLM-5 RL run ([[2026-07-13 Modern Post-Training Deep Dive]]).
- **Cadence**: nightly runs on inference capacity idle at night, promoted by a human from per-suite results. See [[Continual Learning]].
- **Owning weights**: Inference: the argument assumes open weights the company controls and serves itself, since the checkpoint, its traces and the night-time GPUs are all the company's; Brown does not discuss licensing.

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-19-28.jpg]]

- Checkpoint choice for adapters (Google, May 2026): Gemma ships PT (post-pre-training, no instruction tuning) and IT checkpoints; start from PT for full fine-tuning on a large corpus so you set the personality yourself, from IT when the capability you need (function calling, for FunctionGemma) comes from instruction tuning ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[Fine-Tuning#Methods (SFT, LoRA, QLoRA)]].

- **Fit the model to your harness** (July 2026 panel, [[2026-08-07 Local Models Trust Control Optimization]]): open models such as Nemotron and Trinity are tuned to do well across many harnesses ("in Pi compared to Hermes"), but a product uses one; Chris Alexiuk ([[NVIDIA]]) calls this the "mismanaged genius", capability left on the table that prompts and skills cannot recover. Vincent Weisser ([[Prime Intellect]]): to build the next Claude Code, Cursor or Perplexity, "take the best open model and then post-train on your harness". Lucas Atkins ([[Arcee AI]]; Inference on speaker) points to labs shipping custom model versions for their own products, such as RL on o3 for Deep Research.
- **Train, deploy, keep training**: Weisser's recipe for a vertical agent is an RL environment for the use case, training, deployment to its users, then continuous learning from production traces, like "Tesla's levels towards full autonomy"; he reports a customer that specialized an open model for finance "within like a week or two" to beat Opus "at a fraction of the cost of Haiku" (vendor-reported, no numbers) ([[2026-08-07 Local Models Trust Control Optimization]]). See [[Continual Learning]].
- **Post-training is the economical layer**: Prime Intellect built its stack around RL and post-training because it is "the most economically viable way" to customize an open model ([[2026-08-07 Local Models Trust Control Optimization]]).

- An enterprise plan ([[Lyft]], July 2026): after tuning prompts and context from error analysis, Lyft plans to fine-tune the models behind specific customer-support tasks and frame "a reward modeling problem to enable reinforcement learning" from years of real user signal; its flywheel slide adds post-training (SFT on "excellent" traces, RL on preference data) fed by production evals ([[2026-07-19 Build Evals That Actually Matter]]). Lyft also fine-tuned a model to play its users in offline evals ([[User Simulation]]).

- Inference inside training: post-training adaptation generates samples from the model, so the same engine technology and concerns apply (Charles Frye, [[Modal]]) ([[2026-10-06 What Is an Inference Engine Anyway]]). See [[Inference Engines]].

- The harness is the environment (Benjamin Cowen, [[Modal]], 2026): a product team that built an agent harness and evals has what RL needs, since eval data on what works becomes reward and training data; GRPO fits in about 300 lines on serverless GPUs with rollouts fanned out to tens of thousands of sandboxes (vendor) ([[2026-06-02 What Lies Beneath the API]]). See [[Agent Sandboxing]].
- RL rather than SFT for agents (Mancuso, [[Modal]], October 2026): a recorded trace is one branch of a multi-turn tree, so a model trained on it meets unseen branches in production; RL explores branches during training. A production harness plus evals (or A/B tests) is an environment, and failures mined from production traces are the tasks ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]).
- Rollouts as the shared unit (Alex Shaw, July 2026): the same Harbor rollout feeds evals, SFT on trajectories and RL on rewards (a Tinker integration), and experts sell Harbor-format tasks to labs in what he calls "a multibillion dollar market" ([[2026-07-24 Everything Is a Rollout]]).

## Related Ideas

- [[Fine-Tuning]]: the practitioner's subset (SFT, LoRA) applied to one task; Google's FunctionGemma result (46% to over 90% after SFT on synthetic data) is the first before/after number there ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- [[Reward Hacking]]: the risk on the RL side when rewards can be gamed; Inference: the repetition penalty is a reward-shaping guard of the same kind.
- [[Pretraining]]: the stage before; produces the base model.
- [[Small Language Models]].
- [[verifiers]] and [[prime-rl]]: Prime Intellect's open-source environment library and async RL trainer ([[2026-07-13 Modern Post-Training Deep Dive]]).
- [[Evaluation Engineering]]: the same environments serve as evals.
- See also: [[2026-09-19 What's New in Inference Engineering]].

## Open Questions

- Liquid AI's talk gives no jury size, RL algorithm details or reward weights ([[2026-04-29 Training Frontier Small Models]]).
- Distillation and failure modes: [[Maxime Labonne]] doubts distillation carries a teacher's doom-loop fix to a student, being "too close to SFT" ([[2026-04-29 Training Frontier Small Models]]); [[Will Brown]] finds on-policy distillation from RL experts more reliable than training one model on everything ([[2026-07-13 Modern Post-Training Deep Dive]]). Inference: Labonne's worry fits off-policy distillation, where the student never samples; neither compares OPD with off-policy distillation on the same task.
- Losses: Perivolaropoulos says cross-entropy "doesn't really work as well" for post-training ([[2026-05-04 Training an LLM From Scratch Locally]]); Brown treats SFT's NLL as one corner of a shared loss family ([[2026-07-13 Modern Post-Training Deep Dive]]). Different framings rather than a contradiction.
- Prime Intellect's scale and cost numbers are self-reported, with no quality result for the run ([[2026-07-13 Modern Post-Training Deep Dive]]); the $300K partner model also comes without a benchmark, base model or company name that could be confirmed ([[2026-11-02 Your Company Should Train Its Own AI Models]]).
- Train or just self-host? [[Revolut]] cut costs 90% with an untrained, off-the-shelf GLM ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Brown argues training on your own traces is the next step ([[2026-11-02 Your Company Should Train Its Own AI Models]]). No source measures the marginal gain of training over a good off-the-shelf open model on a company's own work.
- Synthetic vs real data: Cai says contrived (type 2) data cannot carry models far and is often mis-sold as real (type 1) ([[2026-07-26 State of Data]]); [[Will Brown]] builds "blended, real and synthetic" environments from production traces ([[2026-11-02 Your Company Should Train Its Own AI Models]]). Both center real work; they differ on how far synthetic data goes. Neither gives a measured comparison.
