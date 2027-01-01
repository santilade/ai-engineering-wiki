---
type: entity
created: 2026-12-06
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]", "[[raw/software-factories/web/no-ai-slop-manifesto]]"]
related: ["[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[AI Slop]]", "[[Human-in-the-Loop]]", "[[Sampled Review]]", "[[Code Review Agents]]", "[[SlopCodeBench]]", "[[12-Factor Factories]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[Deterministic Agent Guardrails]]", "[[poteto]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[Encode Lessons in Structure]]", "[[Philip Kiely]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-slop, human-oversight, code-review]
aliases: [Slop Manifesto, Anti Slop Manifesto, No AI Slop Manifesto, No AI Slop]
---

The Anti-Slop Manifesto is a statement of values and resolutions on work with AI, announced by [[Dex Horthy]] in the talk "12-factor factories and the war on slop" and published at slopmanifesto.com under the title "No AI Slop: A Manifesto" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]; [[2026-12-06 No AI Slop Manifesto]]). The Values, Beliefs and Resolutions sections below follow the spoken reading in the talk; "Published text" gives the differences.

## Details

### Values

- Outcomes over outputs ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Understanding over speed.
- Our own thinking over the model's first draft.
- Better work over easier work.
- Improving the system over dispatching outputs.

### Beliefs

- AI is the most useful tool most people have worked with, but a swarm of agents can produce more work in a day than a person can review in a career ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Slop is "when we put less effort into producing something than we ask their consumer on the other end to spend understanding it". Use of AI does not make something slop; passing on AI output with no one responsible for its quality does.
- AI cannot replace human judgment; it amplifies judgment or the lack of it.
- Slop is asymmetric: production cost approaches zero, review cost stays about constant.
- Slop spreads when people work around problems, comes from tools that add and do not subtract, and comes from pressure on people.
- Slop compounds: the next agent reads and copies what sits in the knowledge base, chat and code, and a team loses the will to fight it.

### Resolutions

- Treat human time and attention as valuable, and build systems for efficient elicitation of human intent and efficient human understanding ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Do your own thinking with a model: explore resources, code and prior art before work starts.
- Own the intent, the taste and the consequences of what ships.
- Say when an agent wrote something, and check that it is good before you send it.
- When someone sends slop, push back kindly and ask them to review it first.
- Keep reviewing a subset of outputs, chosen by the stakes. Agent reviewers, linters and verifiers are useful but not sufficient.
- Measure what shipped, who uses it and how it helps, not lines of code, PRs merged or parallel agents.
- Unreviewed output is not always bad: one-shot prompts and vibe coding have their place. Slop is bad when it undermines the outcome.
- "None of us has this figured out"; each person must calibrate.

### Published text

- Official title: "No AI Slop: A Manifesto", "written by the speakers and attendees of AIE Code Summit 2026". It has 5 values, 9 beliefs, 12 resolutions and 1 closing statement, and takes the Agile Manifesto (2001) as its model ([[2026-12-06 No AI Slop Manifesto]]).
- Wording differs from the spoken reading above: value 1 is "Outcomes over output"; value 5 is "Improving the system over patching the output"; a swarm of agents produces more than a person can review "in our lifetime"; slop is "when we put less effort into producing something than we ask the consumer to spend understanding it"; before sending agent-written work "we check the parts that matter" ([[2026-12-06 No AI Slop Manifesto]]).
- Resolutions that the spoken reading left out: "AI should make our work better, not just easier"; and "When a mistake shows up twice, we scale ourselves and our team by improving the system and its guardrails. Anything a linter, type checker, or automated check can catch, we let it catch" ([[2026-12-06 No AI Slop Manifesto]]). See [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]].
- The list of weak measures also has "tokens spent". The reason to keep reviewing: "if we don't, we just get the same output as everyone else" ([[2026-12-06 No AI Slop Manifesto]]).
- Signing is by a comment on a GitHub gist of [[Dex Horthy]]; 1068 signatures at fetch time (2026-12-06) ([[2026-12-06 No AI Slop Manifesto]]).

## Relationships

- [[Dex Horthy]]: announced it; written with speakers and attendees of the same conference, with thanks to swyx and "Philipp"; signers named in the talk come from ZoomInfo and OpenAI ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[AI Slop]]: gives the wiki's definition by effort asymmetry.
- [[Sampled Review]] and [[Human-in-the-Loop]]: its position on review.

## Open Questions

- The transcript garbles part of the list of signers ("I think AI") ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Resolved: the published text is now in `raw/`; the garbled "Philipp" is [[Philip Kiely]], first in the list of special thanks, which also names Lauren Tan ([[poteto]]) ([[2026-12-06 No AI Slop Manifesto]]).
- Tension: Factory's linters post makes "lint green" the definition of done; the manifesto says linters are "useful but not sufficient" ([[2025-09-05 Using Linters to Direct Agents]]; [[2026-12-06 No AI Slop Manifesto]]).
