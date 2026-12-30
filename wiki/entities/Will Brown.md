---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]"]
related: ["[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[verifiers]]", "[[prime-rl]]", "[[Post-Training]]", "[[Evaluation Engineering]]", "[[Fine-Tuning]]", "[[Reward Hacking]]", "[[Harness Engineering]]", "[[Data Flywheel]]", "[[Responses API]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, person, prime-intellect, post-training]
aliases: [willccbb, Will Brown Prime Intellect]
---

Leads applied research at [[Prime Intellect]], where he builds its open-source post-training tools, the [[verifiers]] environment library and the [[prime-rl]] trainer; spoke at AI Engineer World's Fair (posted July 2026) on modern post-training ([[2026-07-13 Modern Post-Training Deep Dive]]) and at AI Engineer New York (posted November 2026) on why companies should train their own models ([[2026-11-02 Your Company Should Train Its Own AI Models]]).

## Details

- Background (talk description): PhD in computer science from Columbia University; builds "open research infrastructure to enable every company to train, deploy, and self-improve their own frontier agentic models". Handles: x.com/willccbb, github.com/willccbb, willcb.com ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Positions in the July 2026 talk ([[2026-07-13 Modern Post-Training Deep Dive]]):
  - "Environments and evals are essentially the same thing", and "evals are the thing that opens the door to post-training"; most customers end up using both a trained model and frontier APIs. See [[Evaluation Engineering]].
  - Post-training should be a recurring flywheel, not a one-off: "your model should get better, too" as frontier models improve. See [[Post-Training]].
  - Asynchronous RL is the right default for agents; he disagrees with those who keep synchronous training, because long-tail rollouts take hours.
  - SFT, RL and distillation are corners of one space defined by two dials: who samples the rollouts and whether a teacher is matched. See [[Post-Training#The post-training family]].
  - For many environments, train RL experts on the same base and distill them into one checkpoint with on-policy distillation.

- Positions in the November 2026 keynote, "self-improving organizations" ([[2026-11-02 Your Company Should Train Its Own AI Models]]):
  - Agents relearn a company's implicit knowledge (preferences, where things live, who decides) every session at full input cost; such patterns "live in data", not rules, so they belong in the weights. See [[Continual Learning]].
  - Frontier training is a "game of telephone" (expert → expert network → RL-environment vendor → lab researcher); a company training on its own traces removes the middle steps. See [[Data Flywheel]].
  - The most practical continual learning is "treating a model kind of like a code base", with evals from traces as test cases. See [[Evaluation Engineering]].
  - Routing and decision models are the entry point (clear labels); decision cards turn human choices into training data. See [[Model Routing]], [[Human-in-the-Loop]].
  - A partner's $300K knowledge-work model is "an employee scale investment"; nightly training runs can reuse daytime inference capacity. See [[Post-Training]], [[Self-Hosted Inference]].
  - Adoption path: workflow discovery → skills → evals → routing → continual training.

## Relationships

- [[Prime Intellect]]: employer.
- [[verifiers]], [[prime-rl]]: libraries he presents and maintains with the research team.

## Open Questions

- ~~His second talk, "Your company should train its own AI models", is not yet in the wiki.~~ Ingested (2026-12-30): it was an AI Engineer New York keynote (posted 2 November 2026), not a World's Fair talk ([[2026-11-02 Your Company Should Train Its Own AI Models]]). It adds the business case but, like the July workshop, no customer before/after numbers.
