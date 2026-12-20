---
type: concept
created: 2026-12-04
updated: 2026-12-06
confidence: medium
status: current
sources: ["[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]"]
related: ["[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Stanislav Zmiev]]", "[[Doing the Right Task]]", "[[Diego Almeida]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 Graph Engineering Research]]", "[[Graph Engineering]]", "[[Software Factory]]", "[[Harness Engineering]]", "[[Spec-Driven Development]]", "[[Loop Engineering]]", "[[Prompt Engineering]]", "[[2026-12-06 Why Software Factories Fail]]"]
supersedes: []
superseded_by: []
tags: [software-factories, bitter-lesson, agents]
aliases: [The Bitter Lesson, Sutton's Bitter Lesson]
---

Richard Sutton's observation that general methods that scale with compute beat hand-encoded human knowledge. In agent engineering it is used to argue that workflows, harnesses and structure built around a model lose value as models improve ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Explanation

- Zmiev's summary: no matter what domain knowledge, harness or workflow you put above a model, a larger, smarter model outshines it; the 1997 chess program that beat Kasparov won with deep search, not encoded human chess understanding ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- Paraphrased by the TypeSafe AI talk as "compute matters more than algorithms" ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- Sutton's original essay is not ingested in this wiki.

## Examples

- Zmiev's timeline: few-shot and chain-of-thought prompting, prompt engineering, tab-complete, repo packing, plan mode, [[Spec-Driven Development]], [[Ralph Loop]] and [[Loop Engineering]], [[Software Factory|software]] and [[Dark Factory|dark factories]], and [[Harness Engineering]], each "killed" by a named model release ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- Lance Martin's 2024 research workflow: its fixed structure could not use tool calling or MCP and gave disjoint reports; his rule is to "make structure easy to remove" and re-check model assumptions as models improve ([[2026-11-30 Graph Engineering Research]]).

## Related Ideas

- [[Doing the Right Task]] extends the lesson: data over compute, and "the bitterest lesson is doing the right task" ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- [[Graph Engineering]]: the counterpoint is that structure also cuts tokens, latency and prompt-injection paths, which a smarter model does not remove ([[2026-11-30 Graph Engineering Research]]).

## Open Questions

- Scope: Zmiev limits the argument to frontier models and says the workflows stay valid for local models such as Qwen ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Whether safety structure (sandboxes, permissions, injection limits) also decays with model capability is not addressed by that post; the graph-engineering notes argue it does not ([[2026-11-30 Graph Engineering Research]]).
