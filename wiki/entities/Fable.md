---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]"]
related: ["[[Anthropic]]", "[[Claude Code]]", "[[Thariq Shihipar]]", "[[2026-07-06 Field Guide to Fable]]", "[[Capability Overhang]]", "[[Finding Your Unknowns]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Agent Benchmarks]]"]
supersedes: []
superseded_by: []
tags: [software-factories, models, anthropic]
aliases: [Claude Fable, Fable 5, Fable 5.1, Fable 5.2]
---

Fable is a family of [[Anthropic]] models, alongside the Opus line, that the wiki's 2026 sources treat as a new, more capable class: Anthropic began rolling it out in July 2026 ([[2026-07-06 Field Guide to Fable]]), and later versions Fable 5.1 and 5.2 followed ([[2026-11-12 Rethinking Claude Code Best Practices]]).

## Details

- [[Thariq Shihipar]] introduced it at the AI Engineer World's Fair on rollout day ("Fable is back") as a model "you're just going to remember", like Sonnet 3.5 new, Opus 4 and Opus 4.5; "the map is opening up", like leaving an RPG's tutorial for the open world ([[2026-07-06 Field Guide to Fable]]).
- How to work with it, per Shihipar: find what the harness can now reach ([[Capability Overhang]]); use a smaller system prompt with tool search and no examples, because examples constrain a model "more imaginative than the examples we give it"; and find your own unknowns before a run, because it "is going to traverse such a large area" ([[Finding Your Unknowns]]) ([[2026-07-06 Field Guide to Fable]]).
- With Opus 4.8 and Fable, Claude "could build the interview": an HTML report with AskUserQuestion-style questions embedded ([[2026-07-06 Field Guide to Fable]]).
- Shihipar built his 40-slide keynote deck in about four hours with it ([[2026-07-06 Field Guide to Fable]]).
- Anthropic's vendor-reported SWE-bench Pro (test settings vary by model): Fable 5 (June 2026) 80%, Fable 5.1 (September) 81%, against Opus 5 79% and Opus 5.5 90%; Fable 5.2 launched in November 2026 ([[2026-11-12 Rethinking Claude Code Best Practices]]). See [[Agent Benchmarks]].
- [[Lydia Hallie]] (November 2026) says Fable "is also really good at verifying its own output" and recommends it for the orchestrating session in Claude Code projects, "a model really good at deciding what to do and judging what comes back", with Opus 5.5 doing the work in the threads ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- In a UC Berkeley harness study shown by [[Jediah Katz]], Claude Fable 5 scored 96.7%, 96.7% and 97.8% on SWE-Bench-Lite in Pi, Codex and [[Claude Code]] ([[2026-10-19 Is the Agent Harness Dead]]).

## Relationships

- Made by [[Anthropic]]; used in [[Claude Code]] ([[2026-07-06 Field Guide to Fable]], [[2026-11-12 Rethinking Claude Code Best Practices]]).

## Open Questions

- Version mapping: Shihipar's July 2026 talk gives no version number; Hallie's slide dates Fable 5 to June 2026. Inference: the talk's model is Fable 5 ([[2026-07-06 Field Guide to Fable]], [[2026-11-12 Rethinking Claude Code Best Practices]]).
- Shihipar calls it a "Mithril class model" [?] (as heard); no source spells the class name ([[2026-07-06 Field Guide to Fable]]).
