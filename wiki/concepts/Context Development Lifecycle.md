---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-03-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-22-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-23-08.jpg]]"]
related: ["[[2026-05-03 Context Is the New Code]]", "[[Patrick Debois]]", "[[Tessl]]", "[[Context Engineering]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Evaluation Engineering]]", "[[Self-Improvement Loop]]", "[[Feedback Loops]]", "[[Data Flywheel]]", "[[Agentic Control Loops]]", "[[Gardening Loops]]", "[[2026-12-14 Multiplayer Software Factories]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, agent-skills, devops]
aliases: [CDLC, Context Development Life Cycle, Context Flywheel, Context Is the New Code, Skills Development Lifecycle]
---

The Context Development Lifecycle is [[Patrick Debois]]'s ([[Tessl]]) name for treating agent context (prompts, instruction files, skills, docs, memory) the way DevOps treats code: generate it, test it, ship it as a package, and learn from how it behaves in use. He presents it as the context-era counterpart of the software development lifecycle ([[2026-05-03 Context Is the New Code]]).

## Explanation

- Premise: "context is the new code because it's being generated", and code is also turning back into context, for example onboarding logic rewritten as a skill ([[2026-05-03 Context Is the New Code]]).
- Four steps on an infinity loop, after the DevOps loop ([[2026-05-03 Context Is the New Code]]):
  - **Generate**, "making implicit knowledge explicit": typed prompts, `AGENTS.md`-style rules, library docs (Context7, Ref, Context Hub), MCP connectors to GitHub, Slack and tickets, and specs broken into plans. See [[Context Engineering]], [[Agent Instruction Files]].
  - **Evaluate**, "TDD for context": linting against the format spec, a "Grammarly" check that the model understands the text, LLM-as-judge evals as unit tests, judges with tools as end-to-end tests, automated optimization from eval feedback, and CI with 5+ trials and error budgets. See [[Skill Evals]], [[LLM-as-Judge]].
  - **Distribute**, "context as a package": from a committed `SKILL.md` to a versioned package with dependencies and bundled evals to a registry with ratings, publisher verification and provenance; security scans and an "AI SBOM". See [[Agent Skills]].
  - **Observe**, "learn from use in the wild": agent logs (Agent Trace Spec, Entire), PR comments and production failures (Hud) as feedback on context; tracing agents; a "context filter" against injected context. See [[Self-Improvement Loop]], [[Feedback Loops]].
- Two loops (slide "Skills Development lifecycle"): the **author loop** (create, test), and the **organization loop** (create, test, distribute, observe), where other people's use of your context feeds it back ([[2026-05-03 Context Is the New Code]]).
- **Context flywheel**: context improvements spread from individual (personal knowledge) to team (shared understanding) to sets of teams (cross-functional knowledge) to organization (institutional wisdom), labelled "Amplification"; if one team fixes missing context, others reuse it ([[2026-05-03 Context Is the New Code]]).
- Cost: writing context instead of code does not save as much time as hoped, because doing it rigorously means writing the right evals ([[2026-05-03 Context Is the New Code]]).

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-03-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-23-08.jpg]]

## Examples

- Tessl's tools as shown in May 2026: `tessl skill review` (validation, 11 checks), `tessl skill review --optimize` (an Arduino skill from 33% to 96% "skill quality score" in 3 iterations), `tessl install acme/skill@1.2.0`, and the Tessl Registry ([[2026-05-03 Context Is the New Code]]).
- Six months later Debois describes the Observe step failing at scale inside Tessl's own factory: context goes stale and skills and coding standards drift, so they automate factory maintenance at commit level and in nightly or weekly loops ([[2026-12-14 Multiplayer Software Factories]]). See [[Gardening Loops]].

## Related Ideas

- [[Context Engineering]]: the CDLC wraps context engineering's "what goes in the window" in a process for versioning, testing and sharing it ([[2026-05-03 Context Is the New Code]]).
- [[Data Flywheel]]: [[Jediah Katz]]'s flywheel turns harness work into training data for models; Debois's context flywheel spreads context across an organization. Inference: same word, different loops; one improves the model, the other the inputs to it.
- [[Self-Improvement Loop]]: the Observe step (mining agent logs and PR feedback for missing context) is a self-improvement loop run by the team ([[2026-05-03 Context Is the New Code]]).

## Open Questions

- Where should code stay code? Debois turns code into a skill when the cases are too many to code ([[2026-05-03 Context Is the New Code]]); [[Kyle Mistele]] says an agent should never do "deterministic code's job" ([[2026-07-25 Loop Engineering from First Principles]]). Inference: they address different work (open-ended onboarding vs a measurable sensor), so this may be a matter of scope.
- The lifecycle comes from one vendor talk, with Tessl's own tools in most steps; no source measures whether teams that run it get better agent output.
