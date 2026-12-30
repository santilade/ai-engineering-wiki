---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]"]
related: ["[[Prompt Engineering]]", "[[Evaluation Engineering]]", "[[Codex]]", "[[OpenAI]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-05-03 Context Is the New Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Prompt Optimization, GEPA]
---

Using an algorithm or a model to search for and rewrite prompts against a metric, instead of writing them by hand. GEPA is the main research example, and vendors ship prompt optimizers for model migrations ([[2026-11-30 Prompt Engineering Research]]).

## Explanation

- GEPA (Agrawal et al., July 2025, ICLR 2026 oral, arXiv 2507.19457) reflects in natural language on agent traces and rewrites the prompts ([[2026-11-30 Prompt Engineering Research]]).
- Reported results: GEPA beat GRPO reinforcement learning by 6% on average (up to 20%) across six tasks with up to 35x fewer rollouts, and beat the MIPROv2 optimizer by over 10% (for example +12% on AIME-2025). Version 1 of the paper said +10% on four tasks. The code is open source ([[2026-11-30 Prompt Engineering Research]]).
- The results are on benchmark tasks with clear metrics ([[2026-11-30 Prompt Engineering Research]]).

## Examples

- [[OpenAI]] offers a Prompt Optimizer in the Playground for migrating and improving prompts; [[Codex]] can migrate a project's prompts to a new model with an `$openai-docs migrate this project to gpt-5.5` command ([[2026-11-30 Prompt Engineering Research]]).
- Metaprompting is a manual form: ask the model for "minimal edits/additions" that fix one bad behaviour ([[2026-11-30 Prompt Engineering Research]]).

- Skill optimization ([[Tessl]], May 2026): `tessl skill review --optimize ./arduinoskill` rewrites a skill from eval feedback, from a 33% to a 96% "skill quality score" in 3 automated iterations (adding concrete best practices, code examples and evals); [[Patrick Debois]] frames it as a Code Action that runs "fix this context" ([[2026-05-03 Context Is the New Code]]). The score is Tessl's own metric.

## Related Ideas

- [[Prompt Engineering]]: optimization automates the edit step of the write-test-edit cycle ([[2026-11-30 Prompt Engineering Research]]).
- [[Evaluation Engineering]]: the notes infer that an optimizer needs an eval set, so it depends on evaluation engineering ([[2026-11-30 Prompt Engineering Research]]).

## Open Questions

- Do GEPA-style gains carry over to open-ended agent tasks without a clear metric? The research notes report results only on benchmark tasks with clear metrics ([[2026-11-30 Prompt Engineering Research]]).
