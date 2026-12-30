---
type: concept
created: 2026-12-04
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]"]
related: ["[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Stanislav Zmiev]]", "[[Doing the Right Task]]", "[[Diego Almeida]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 Graph Engineering Research]]", "[[Graph Engineering]]", "[[Software Factory]]", "[[Harness Engineering]]", "[[Spec-Driven Development]]", "[[Loop Engineering]]", "[[Prompt Engineering]]", "[[2026-12-06 Why Software Factories Fail]]", "[[Thariq Shihipar]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Data Flywheel]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Pi Coding Agent]]", "[[2026-07-06 Field Guide to Fable]]", "[[Capability Overhang]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Factory Missions]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Nick Nisi]]", "[[Case Harness]]"]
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
- [[Thariq Shihipar]] ([[Anthropic]]) rewrites his agent code about every six months, because he has "baked in some assumptions" that capabilities overtake: "we can write code 10 times faster. You should throw out code 10 times faster as well". Asked whether a custom semantic index for a huge codebase will be obsolete within months: "Generally yes" ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Jediah Katz]]: the [[Data Flywheel]] is how the model "eats" the coding harness: harness tricks become usage data, the labs train on it, and the harness deletes the scaffolding; Cursor dropped its apply-edit model and coding instructions this way ([[2026-10-19 Is the Agent Harness Dead]]).
- [[Armin Ronacher]] (November 2026): "Most prompting ideas were replaced by better models"; very few harness tricks of the last year and a half are still necessary, and a Pi autoresearch plugin that drove an agent toward a goal became unnecessary with frontier models, while the [[Pi Coding Agent]]'s core tools stayed the same ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Factory Missions]] (May 2026) is designed against the lesson: "almost all of the orchestration logic is defined in prompts and skills" (about 700 lines of text) instead of a hard-coded state machine, with only a thin deterministic layer for bookkeeping (triggering validation, blocking progress on unresolved handoff issues). "When a better model drops, the system just gets smarter. No code changes needed" ([[Luke Alvoeiro]], [[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- [[Nick Nisi]]: the docs-generated skills were 95% noise because "the model already knew how to code"; 553 lines of gotchas beat 10,739 lines of guides ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

## Related Ideas

- [[Doing the Right Task]] extends the lesson: data over compute, and "the bitterest lesson is doing the right task" ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- [[Graph Engineering]]: the counterpoint is that structure also cuts tokens, latency and prompt-injection paths, which a smarter model does not remove ([[2026-11-30 Graph Engineering Research]]).
- [[Capability Overhang]]: [[Thariq Shihipar]] says models are "grown, not designed" and get smarter "in spiky ways", and Claude Code cut 80% of its system prompt for the newest class ([[2026-07-06 Field Guide to Fable]]).

## Open Questions

- Scope: Zmiev limits the argument to frontier models and says the workflows stay valid for local models such as Qwen ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Whether safety structure (sandboxes, permissions, injection limits) also decays with model capability is not addressed by that post; the graph-engineering notes argue it does not ([[2026-11-30 Graph Engineering Research]]).
- Katz accepts the lesson for coding steering but not for the harness as a whole: new frontiers (Grok Bot's knowledge work) need new prompting and guardrails, and infrastructure, trust and efficiency are "not going anywhere" ([[2026-10-19 Is the Agent Harness Dead]]). Zmiev counts harness engineering as killed by Opus 5.5 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Both claims are kept; which parts of a harness decay is the open point.
- Logic in prompts or in code? [[Factory Missions]] keeps orchestration in prompts and skills rather than a hard-coded state machine so it improves with each model ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]); [[Nick Nisi]] moved [[Case Harness|Case]] from a skill to a TypeScript state machine because the skill version forgot and skipped steps (([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]])). Both keep some deterministic gates.
