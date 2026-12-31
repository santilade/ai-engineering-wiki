---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]", "[[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]"]
related: ["[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Kilo Code]]", "[[Context Compaction]]", "[[Context Engineering]]", "[[Phase Boundaries]]", "[[Spec-Driven Development]]", "[[Human-in-the-Loop]]", "[[Model Routing]]", "[[Grilling]]", "[[2026-05-27 Comprehend First Code Later]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, context-engineering, agent-workflows]
aliases: [RPI, Research-Plan-Implement, Research Plan Implement Loop, Research Plan Implement Workflow]
---

A three-phase workflow for coding agents: research the code and the problem, write an explicit plan, then implement the plan in a fresh, small context. Each phase ends in a document a human reviews, and context is reset between phases. It is associated with [[Dex Horthy]] and [[HumanLayer]] ("frequent intentional compaction", August 2025) ([[2026-11-30 Context Engineering Research]]); Brendan O'Leary of [[Kilo Code]] calls it "one of the simpler" workflows and the one he keeps coming back to ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).

## Explanation

- The problem it fixes: asking "implement this feature" makes the agent jump straight to code, which brings "wrong assumptions → wasted time → frustration" and, O'Leary says, much of the anti-AI sentiment ("put garbage in and gotten garbage out"). Horthy's line on his slide: "A bad line of research = potentially hundreds of bad lines of code" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- HumanLayer designed the workflow around context: window use kept at 40-60%, and progress written to a markdown artifact between phases. Horthy said the sequence of phases may change, but compaction at the boundaries is the point ([[2026-11-30 Context Engineering Research]]). See [[Context Compaction]].

### The phases (O'Leary's version)

- **Research**, in a read-only mode (Kilo's Ask mode "can't actually do anything. It can only chat"): how the system works today, which files are involved, which patterns to mirror, how data flows, edge cases. Output: a research document the human reads and agrees with ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- **Plan** (Architect mode): exact steps with file and function names, sometimes code snippets; how to verify after every change; what will and will not change. Output: a plan file (often in `plans/`) with step-by-step instructions, specific code changes, test commands for each step and a rollback strategy, "so clear that even a 'dumb model' couldn't screw it up", so a smaller, cheaper model can implement it ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Model Routing]].
- **Implement** (Code mode): a new session given only the plan; step by step, "no improvising"; a fresh task per major step; review each change; commit frequently in small reversible changes ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- Where the human goes: "Human review at research and planning stages is the highest leverage use of your time. By the time you're implementing, the hard thinking is done" (slide) ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-15-06.jpg]]

## Examples

- Faros's 2026 report recommends a research, plan, implement sequence for coding agents, with the rule that the plan must give a PR that can deploy alone ([[2026-12-06 Faros AI Engineering Report 2026]]).
- [[Kilo Code]] maps the three phases onto its Ask, Architect and Code modes ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- An added step (Priscila Andre de Oliveira, Sentry, May 2026): research, then **understand what you found** ("make sure I actually get it, not just read it"), then plan and implement; "the agent can research, but you need to actually understand what it found". She credits the three-phase version to Jake Nations' "Vibe Coding Our Way to Disaster" ([[2026-05-27 Comprehend First Code Later]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-14-04.jpg]]

## Related Ideas

- [[Phase Boundaries]]: the moments between phases where context is cleared, handed off or compacted. Inference: RPI is the simplest fixed sequence of such boundaries.
- [[Spec-Driven Development]]: also puts written requirements and a plan before code. Inference: RPI's research document and plan file are throwaway working artifacts per task, while spec-driven tools keep specs as durable documents.
- [[Grilling]]: Matt Pocock's interview step plays a similar role to research, but the human is questioned rather than the codebase. Inference.

## Open Questions

- Horthy's own later workflow (December 2026) has four phases with a human in the loop (product review, system architecture, program design, vertical slices) ([[2026-12-06 Why Software Factories Fail]]). Inference: an evolution of RPI, but no source links the two explicitly.
- Fresh sessions per phase vs one long session: Anthropic's speakers (May 2026) moved from fresh sessions to one continuous session with compaction ([[2026-05-18 Build Agents That Run for Hours]]). See [[Context Compaction#Open Questions]].
