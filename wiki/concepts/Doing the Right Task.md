---
type: concept
created: 2026-11-30
updated: 2026-12-04
confidence: high
status: current
sources: ["[[raw/software-factories/jev]]"]
related: ["[[Assistance vs Automation]]", "[[Smart Software]]", "[[Diogo Almeida]]", "[[TypeSafe AI]]", "[[2026-11-15 Where Is All the Automation]]", "[[Bitter Lesson]]"]
supersedes: []
superseded_by: []
tags: [software-factories, model-training]
aliases: [Bitterest Lesson]
---

[[Diogo Almeida]]'s "bitterest lesson": the choice of training task matters more than algorithms, compute or data. Models become what they are optimised for, so reliable automation needs models trained on the right task.

## Explanation

- A pyramid, top to bottom: algorithms, compute, data, doing the right task. Sutton's [[Bitter Lesson|bitter lesson]] (compute over algorithms) is extended to data over compute, and task over all ([[2026-11-15 Where Is All the Automation]]).
- Classical reinforcement learning on games: data comes from compute (rollouts) and the task is defined by the rules. Pre-training: data is the internet and the task is next-token prediction ([[2026-11-15 Where Is All the Automation]]).
- Next-token prediction beat masked language modelling not on its own objective but on what it enabled (generating strings) ([[2026-11-15 Where Is All the Automation]]).
- RLHF example: a GPT-2-sized model with simple algorithms matched instruction following that would otherwise need roughly "GPT-7 to 9" pre-training scale ([[2026-11-15 Where Is All the Automation]]).
- "You get what you optimize for": [[TypeSafe AI]] optimises for reliable, machine-native intelligence ([[2026-11-15 Where Is All the Automation]]).

## Related Ideas

- [[Assistance vs Automation]]: RLHF trains for assistance, so current models are assistants; a different task is needed for automation ([[2026-11-15 Where Is All the Automation]]).
- [[Smart Software]]: the kind of software the right task would enable.
