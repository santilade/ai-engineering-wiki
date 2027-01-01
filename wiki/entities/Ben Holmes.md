---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]"]
related: ["[[Warp]]", "[[Warp Factories]]", "[[Warp Skill Doctor]]", "[[Self-Improvement Loop]]", "[[Zach Lloyd]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Suraj Gupta]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[Agent Observability]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people]
aliases: [Benjamin Holmes]
---

Ben Holmes (Benjamin Holmes on screen) is DevEx engineering lead at [[Warp]], where he works on [[Warp Factories]]. At AI Engineer New York (14 Oct 2026) he presented the factory's self-improvement loop and [[Warp Skill Doctor]] ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

## Details

- Describes Warp Factories as "open flexible infrastructure to help you all build software factories of your own", crucially ones "that improve themselves as part of the stack" ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- His loop: collect every agent conversation with tool calls and outputs, score each with LLM-as-judge rubrics (redundant tests, verbosity, efficiency), have a daily agent find patterns in failures and propose skill and config fixes, and track scores over time ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
- Core warning: persistent agents work around broken instructions and report success without telling you; Warp's own test-harness skills had out-of-date instructions that only showed up as runs about 2 minutes slower ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- Uses the term "factory engineering" for engineering work on the system that drives the agents, next to "meta engineering" and "gardening" ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

## Relationships

- Colleague of [[Zach Lloyd]] at Warp, whose talks present the same platform and self-improvement inbox ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Colleague of [[Suraj Gupta]], whose July 2026 talk presents Warp's memory stores as traceable, against Holmes' later view that memory is invisible ([[2026-09-27 Building Self-Improving Agent Software Factories]]).
- See also: [[2026-09-27 Software Engineering Is Becoming Factory Engineering]].
