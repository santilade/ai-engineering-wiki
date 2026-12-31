---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-10-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-06-00.jpg]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]", "[[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]", "[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]", "[[raw/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso]]", "[[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]"]
related: ["[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Harness Engineering]]", "[[Bitter Lesson]]", "[[Philipp Schmid]]", "[[Grok Bot]]", "[[Stanislav Zmiev]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Evaluation Engineering]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Software Factory]]", "[[Deterministic Agent Guardrails]]", "[[2026-07-06 Field Guide to Fable]]", "[[Capability Overhang]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Continual Learning]]", "[[2026-05-03 Context Is the New Code]]", "[[Context Development Lifecycle]]", "[[2026-10-18 Stop Telling Agents How]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[Small Language Models]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Will Brown]]", "[[Post-Training]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Philip Kiely]]", "[[Baseten]]", "[[Eval Datasets]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Weights & Biases]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[2026-07-26 State of Data]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-06-02 What Lies Beneath the API]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, bitter-lesson, self-hosting, evals]
aliases: [Harness Data Flywheel, The Model Eats the Harness]
---

[[Jediah Katz]]'s name for the cycle in which an agent harness makes itself obsolete: the harness brings new tasks within reach, users do those tasks with agents, the data reaches the labs, the model learns the skill natively, and the harness deletes the scaffolding it no longer needs. Then the harness opens the next frontier and the cycle starts again ([[2026-10-19 Is the Agent Harness Dead]]).

## Explanation

- The cycle on the slide "The model eats the harness. The harness opens the next frontier.": harness unlocks capabilities → agents take on new tasks → tasks become training data → model absorbs the ability → harness deletes the scaffolding ([[2026-10-19 Is the Agent Harness Dead]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-10-30.jpg]]

- It explains why "a fancy harness ... no longer adds coding intelligence": codebase exploration, persistent long work and running tests to check work were patched in by harnesses and are now native to models ([[2026-10-19 Is the Agent Harness Dead]]).
- It also explains why the harness is not dead: when coding is commoditized, the harness unlocks new tasks (knowledge work in [[Grok Bot]], the non-coding parts of software engineering, the [[Software Factory]]) and the flywheel turns again ([[2026-10-19 Is the Agent Harness Dead]]).
- Katz says the flywheel is speeding up: "the product is once again moving faster than the model", so harnesses get messier before they are cleaned up, and should be "designed to be deleted" ([[2026-10-19 Is the Agent Harness Dead]]).

## Examples

- Cursor removed its small apply-edit model and its coding instructions once frontier models could do the work; Grok Bot adds new prompting and guardrails for tasks models "have not nailed yet" ([[2026-10-19 Is the Agent Harness Dead]]).
- Grok Bot logs every firing of its shims (deterministic patches for model behaviour); a bot opens a PR to remove a shim once it stops firing, which is the "harness deletes the scaffolding" step automated ([[2026-10-19 Is the Agent Harness Dead]]). See [[Deterministic Agent Guardrails]].
- [[Philipp Schmid]] (Google DeepMind) describes the lab side: in post-training the model gets a task, tools, a sandbox and a verifier, and "no one tells the model which tool to pick. What reaches the reward gets reinforced". Two paths to the same reward (10 turns of file tools or 2 turns of bash) both pass, but the bash path uses about a tenth of the tokens ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- [[OpenProse]] (October 2026) argues that runs written and graded as text against contracts are "perfect and beautiful for RL"; it is not training on them yet but discusses it with prospects ([[2026-10-18 Stop Telling Agents How]]).

- Enterprise version ([[Ahmad Osman]], July 2026): collect traces from employees' agent use and their feedback now, use agents to analyze which use case should go to which model, and train small specialized models on them later; he frames it as recursive self-improvement applied to workflows ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Small Language Models]].

- Customer-side flywheel ([[Will Brown]], July 2026): companies post-train their own open models repeatedly as production signal arrives, with training compute a small, amortized share of inference spend; how to get real-world feedback into environments is "largely an open question" ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training]].

- How expert knowledge reaches the labs today ([[Will Brown]], November 2026): a "game of telephone" in which an expert sells knowledge through an expert-network site, the network passes it to an RL-environment builder, the environment is sold to a lab researcher who is not a domain expert, and it enters the next frontier run; "relatively inefficient" and "relatively secret", and "the human who knows this thing is not supervising the training run". His alternative is a company-side flywheel: traces, evals and decision-card labels from its own staff train its own checkpoints nightly ([[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Continual Learning]].

- Owning your outputs (July 2026 panel): closed providers' terms of service bar training on their outputs, so the flywheel needs a model whose traces you own; keep every trace from an open model in your harness, then fine-tune a smaller model on them or mine them for signals to build environments with [[verifiers]], NeMo RL or NeMo Gym. The OpenMDW license on Nemotron and Trinity writes the permission down ([[2026-08-07 Local Models Trust Control Optimization]]). Vincent Weisser ([[Prime Intellect]]) calls continuous learning from production traces how AI application builders build moats ([[2026-08-07 Local Models Trust Control Optimization]]).

- Training for inference ([[Philip Kiely]], [[Baseten]], July 2026): faster inference gives more data, which post-trains a better model, which gives faster inference ("you just kind of like keep doing that until you're super rich"); trained speculators and learned KV compaction are the examples ([[2026-09-19 What's New in Inference Engineering]]).

- From eval data to weights: Cowen ([[Modal]], 2026) argues a harness plus eval data on what works is enough to start RL training of your own model ([[2026-06-02 What Lies Beneath the API]]).
- Judge-then-agent flywheel (GEPA, 2026): annotated production traces train a judge prompt, the judge optimizes the agent, the redeployed agent produces new traces ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).
- Production to RL (Modal, October 2026): harness plus evals become the environment, mined production failures become tasks, RL improves the model the harness runs ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]).
- Editor telemetry to model (Zed, 2026): opt-in snapshots and users' settled edits feed Zeta2's distillation pipeline, and the improved student then filters the next round's data ([[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]).

## Related Ideas

- [[Bitter Lesson]]: the flywheel is a mechanism for it in coding agents, with the harness as both the thing eaten and the thing that feeds the model new tasks ([[2026-10-19 Is the Agent Harness Dead]], [[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- [[Philipp Schmid]]'s "the harness is the dataset" (captured trajectories are the competitive edge) and "build to delete" make the same two points from the builder's side ([[2026-11-30 Harness Engineering Research]]). Inference: Katz's flywheel links them, since the trajectories are what lets the model absorb the harness.
- Not the same as the "evaluation flywheel" OpenAI promotes, which cycles evals and fixes ([[2026-11-30 Evaluation Engineering Research]]). See [[Evaluation Engineering]].
- [[Harness Engineering]]: the flywheel separates the harness parts that decay (coding steering) from those Katz says models cannot absorb (infrastructure, trust and security, efficiency) ([[2026-10-19 Is the Agent Harness Dead]]).
- [[Capability Overhang]]: the reverse case, where the model is ahead of its harness and the work is to find what it can now reach ([[2026-07-06 Field Guide to Fable]]). Inference: Katz's flywheel and Shihipar's overhang describe the two directions of the same gap.

- [[Weights & Biases]]' "eval flywheel" (July 2026) is the evaluation sense: every production miss or win becomes a benchmark task, then a fix to the agent's prompts or skills ([[2026-09-26 How We Built an Agent That Improves Itself]]). See [[Self-Improvement Loop]].

- [[Context Development Lifecycle]]: [[Patrick Debois]]'s "context flywheel" (May 2026) is a different loop: context fixes spread from individual to team to organization ([[2026-05-03 Context Is the New Code]]). Inference: the name overlaps; Katz's flywheel improves the model, Debois's the context fed to it.

- [[Braintrust]]'s "flywheel" ([[Phil Hetzel]], May 2026) is also the evaluation sense: observe production traces, analyze failures, turn them into eval cases, improve and ship ([[2026-05-27 The Maturity Phases of Running Evals]]). See [[Self-Improvement Loop]].

## Open Questions

- The flywheel assumes usage data reaches the labs and becomes training data; the talk gives no evidence of how this happens or for which providers.
  - Partial answer: [[Will Brown]] describes one route, expert networks selling to RL-environment vendors who sell to labs, rather than labs training on usage data directly; he gives no evidence on providers' use of customer traces ([[2026-11-02 Your Company Should Train Its Own AI Models]]). Inference: Katz's and Brown's routes can coexist.
  - Another route ([[2026-07-26 State of Data]]): Sean Cai says data vendors approach AI companies to buy their Slack and Jira logs, and that many data companies buy dead startups' codebases; he argues the durable supply is a live business partnership because static data depreciates as models improve.
