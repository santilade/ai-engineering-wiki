---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-39-34.jpg]]", "[[raw/software-factories/web/factory-2-0-from-coding-agents-to-software-factories]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-10-22.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-18-48.jpg]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-31-28.jpg]]", "[[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]", "[[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]"]
related: ["[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Memory Engineering]]", "[[Self-Improvement Loop]]", "[[Agent Skills]]", "[[Offline Memory Consolidation]]", "[[Retrieval-Augmented Generation]]", "[[Context Engineering]]", "[[Ignacio Martinez]]", "[[2026-06-15 Factory 2.0]]", "[[Data Flywheel]]", "[[Harness Engineering]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[Local Inference]]", "[[Fine-Tuning]]", "[[Self-Hosted Inference]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Speculative Decoding]]", "[[Baseten]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[LangChain]]", "[[Agent Observability]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]"]
supersedes: []
superseded_by: []
tags: [software-factories, continual-learning, agent-memory, llm-agents, self-hosting, evals]
aliases: [Skill Promotion, Workflow Promotion, Parametric Memory, Non-Parametric Memory, Representational Memory]
---

Continual learning is an agent getting better over time from what it has done. Because the model's weights are frozen in almost every deployment, [[Ignacio Martinez]] splits it by where the new knowledge lives: in the weights, in learned representations, or in the context the model reads; most practical agent work happens in the last ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

## Explanation

- "How does a frozen model get better? The model's weights never change at runtime. Yet the agent improves. The trick is to choose where new knowledge lives: in the weights, in the representations, or in the context the model reads." (slide, 38:46) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- Three branches (slide "Continual learning branches three ways", 39:34) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]):
  - **Weight space, parametric memory**: knowledge in the model's parameters (fine-tuning, LoRA/PEFT, instruction tuning, RLHF). Changes the model and generalises, but risks catastrophic forgetting and is expensive.
  - **Latent space, representational memory**: knowledge in learned representations (embedding training, contrastive learning, alignment, latent memory). Changes how information is represented and improves retrieval and similarity, but adds no facts directly.
  - **Context or token space, non-parametric memory**: knowledge outside the model, injected as tokens (RAG, memory systems, in-context learning, tool outputs). No weight updates, added immediately, easy to audit, bounded by the window and by retrieval.
- Summary formula (slide, 39:40): continual learning = parametric memory (weights) + representational memory (latents) + non-parametric memory (tokens and retrieval). "Our agent lives in the third column" ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- Martinez picks the context space because it is the least expensive and "the most achievable and the most realistic way to change the model behavior over time" (39:11) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

![[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-39-34.jpg]]

### Skill promotion

- A workflow that cost hours is stored, then promoted "through a distillation process" into a better SKILL.md than the original, and the old version is retired. Skills become customized to your tone and preferences (a favourite library, a database engine with fewer bugs) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- Mechanism in the workshop's skillbox: an LLM distils the workflow into SKILL.md, the skill is SHA-256 hashed and embedded into a table with an HNSW index, and "promoting a workflow retires it from recall so the agent never sees both"; the skill appears on the next relevant turn without a redeploy ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Agent Skills]].
- Why promote into a skill rather than leave it in retrieval: skills load into the system prompt, which frontier models rank above user messages and retrieved content, so "Put durable, must-follow knowledge in skills (system layer); keep volatile data in retrieval (lower layer)" (slide, 41:02) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

## Examples

- Continual Learning Bench ([[Lance Martin]], [[Anthropic]], June 2026): an open-source benchmark; on its sequential SQL question-answering task, with memory writes between questions, a memory store raised [[Fable]] 5 from 0.555 to 0.839 and Opus 4.7 from 0.383 to 0.700 but Sonnet 4.6 only from 0.330 to 0.364. Martin reads it as models getting "natively better" at in-band memory writing, with offline dreaming to fix bad writes ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Memory Engineering]] and [[Offline Memory Consolidation]]. Inference: context-space continual learning in Martinez's terms.
- [[Factory AI|Factory]] lists "continual learning and self-improvement" as one of three requirements of a software factory, with every lifecycle stage instrumented ([[2026-06-15 Factory 2.0]]).

- Weight-space continual learning as the case for local (Ahmad Osman, July 2026): frontier labs train on "the normal distribution" of everyone's feedback, while each business needs updates from its own traces; today's agents save skills and memories to markdown until "context [length] becomes inefficient", and "the next one will be updating the weights and that needs to happen locally" ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Local Inference]] and [[Fine-Tuning]]. Inference: in Martinez's terms this argues for moving from the context branch to the weight branch.

- Weight-space loop as a product ([[Prime Intellect]], July 2026): environments double as evals, so teams retrain open models iteratively "as you are getting more signal from the real world" ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training]].

- Weight-space loop as the business case ([[Will Brown]], November 2026) ([[2026-11-02 Your Company Should Train Its Own AI Models]]):
  - What agents relearn each session: preferences, where things live, how the team works, and the biggest model re-reading full context "same task as yesterday": "paying to relearn" (slide). Rules (scripts, skills, procedures) "live in code"; patterns (preferences, friction, heuristics, trends) "live in data" and are learned.
  - "Types of learning" slide: people (decisions, reviews, what good looks like), harness (orchestrator, routing, decision model), knowledge (docs, skills, search), models (frontier, open, your checkpoints), with harness traces feeding your checkpoints.
  - "The version of continual learning that I think is like most practical for most organizations is just treating a model kind of like a code base", with evals from traces as its test cases; routing and decision models are a form "a lot of people could just plug in tomorrow".
  - Nightly loop (internal prototype): collect traces, review the proposed experiment and flagged issues, train overnight on the inference capacity agents use by day; a checkpoint × suite matrix re-scores each checkpoint on every suite it has seen. Inference: a guard against the catastrophic forgetting Martinez lists as the weight-space risk.

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-10-22.jpg]]

- Vertical agents (Vincent Weisser, [[Prime Intellect]], July 2026): specialize, post-train, deploy to the domain's users and "continuously learn from production traces", as with computer-use agents trained on millions of production traces ([[2026-08-07 Local Models Trust Control Optimization]]).

- Continuous speculator retraining ([[Baseten]], July 2026): the speculative-decoding drafter, not the target model, is retrained continuously on live prompts and responses, lifting token acceptance by "20% to even 2x"; it needs storage, compute, data permission and a new speculator when the target changes ([[2026-09-19 What's New in Inference Engineering]]). See [[Speculative Decoding#Continuous speculator retraining]]. Inference: a production case of learning from traffic that improves speed rather than quality.

- Three axes fed by traces ([[Vivek Trivedy]], [[LangChain]], July 2026): slide "CL is integrating the information that agents produce through action back into the agentic system". The agent's traces feed training data ("good & bad trajectories become SFT / RL data"), harness updates ("learning skills, adding tools, updating prompts") and memory ("learning to store & organize experiences for contextual retrieval"), under the caption "Scaling Sleep Time Compute & Dreaming". "Every Continual Learning Company Is an Observability Company" ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). See [[Agent Observability]] and [[Offline Memory Consolidation]]. Inference: in Martinez's terms, training data is the weight branch and harness updates and memory are both context space; Trivedy has no representational branch.

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-18-48.jpg]]

- Three levers for closing the eval loop ([[Lyft]], July 2026): model learning (update weights: SFT on good trajectories, RL on preference data or a soft verifiable signal), context learning (what the agent sees: retrieved documents, stored memories, user preferences, tool outputs) and harness learning ("everything around the model": prompts, tool schemas, control flow, routing, retries). So far Lyft's error analysis fed prompts, the knowledge base and context management; post-training is next ([[2026-07-19 Build Evals That Actually Matter]]). Inference: the same three places as [[Vivek Trivedy]]'s training data, harness and memory axes ([[2026-08-12 Improving Agents Is a Data Mining Problem]]) and close to Martinez's weights and context split, without his latent space.

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-31-28.jpg]]

- Living fixtures as the record of what failed (Fuad Ali, [[Arize AI]], October 2026): failure traces added to a regression dataset that keeps growing, likened to learning to ride a bike until the failure modes are "ingrained"; human judgment, eval scores and trace evidence kept "in the same place feeding that context for the next run" ([[2026-10-26 Agents That Self-Improve While You Sleep]]). Inference: this is improvement in context and code space, with no weight updates.

- Evals on production traces as the fuel (Aparna Dhinakaran, [[Arize AI]], July 2026): they show what works and catch failures, "the type of data you need to fuel your continual learning loops" ([[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]).
- CL-Bench, November 2026 version ([[Lance Martin]]): stateless → with memory store: Opus 5.5 0.655 → 0.838, Sonnet 5.5 0.644 → 0.833, Opus 5 0.564 → 0.828, Opus 4.7 0.383 → 0.700, Sonnet 5 0.306 → 0.610, Sonnet 4.6 0.330 → 0.364; stronger models "know intrinsically when to write to memory" ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-10-56.jpg]]

## Related Ideas

- [[Memory Engineering]]: the non-parametric branch is what that page covers; the survey "Memory in the Age of AI Agents" also counts parametric and latent forms, which Anthropic excludes ([[2026-11-30 Memory Engineering Research]]).
- [[Self-Improvement Loop]]: loops that edit skills or prompts from scored failures are context-space continual learning. Inference.
- [[Offline Memory Consolidation]]: a scheduled pass that promotes or fixes memories is the same idea applied to notes rather than skills. Inference.
- [[Data Flywheel]]: the weight-space branch at lab scale, where agent usage becomes training data ([[2026-10-19 Is the Agent Harness Dead]]).

## Open Questions

- Which branch first? Martinez stays in context space as cheapest and most achievable ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]); Brown (a training vendor) argues skills and AGENTS.md lines accumulate and need constant refactoring and that patterns belong in the weights, though "you kind of need to earn it" and training comes last on his adoption path ([[2026-11-02 Your Company Should Train Its Own AI Models]]). Both put context first; they differ on whether the weight branch is practical for most organizations now.

- Martinez's three-branch taxonomy is from one vendor talk; whether representational memory (embedding training) belongs under "learning" for an agent, rather than retrieval engineering, is not argued ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

- A third answer on order: [[Vivek Trivedy]] (a vendor that also sells fine-tuning) puts harness engineering first because it gives feedback "in maybe 2 minutes", fine-tunes only "to sort of like break through that ceiling" once prompt tweaks stop paying, then returns to harness engineering; many teams never need the fine-tuning step ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). This agrees with Martinez and Brown on context first; his trigger for the weight branch is a saturated harness, not Brown's patterns-versus-rules test ([[2026-11-02 Your Company Should Train Its Own AI Models]]).
- The June CL-Bench slide showed Fable 5 at 0.555 → 0.839 ([[2026-07-22 Claude for Long-Horizon Tasks]]); the November slide has no Fable bar and shows Opus 5 at 0.564 → 0.828 ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]). Re-run or relabel is not stated.
