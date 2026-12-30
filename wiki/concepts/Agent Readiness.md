---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/web/factory-2-0-from-coding-agents-to-software-factories]]", "[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-14-18.jpg]]"]
related: ["[[Factory AI]]", "[[Tereza Tížková]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[Progressive Autonomy]]", "[[Factory Metrics]]", "[[Deterministic Agent Guardrails]]", "[[AI Slop]]", "[[Software Factory]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-09-30 The State of AI in Software Development]]", "[[DX]]", "[[Justin Reock]]"]
supersedes: []
superseded_by: []
tags: [software-factories, codebase-quality, adoption]
aliases: [Agent-Readiness, Agent Readiness Framework, Codebase Readiness, Platform AI Readiness, AI Readiness, Agent Experience]
---

Agent readiness is how well a codebase is set up for agents to work in it: reproducible environment, tests, linters, documentation and similar hygiene. [[Factory AI|Factory]] measures it as a product ("Agent Readiness") and argues that it predicts whether AI adoption makes a team more productive or degrades its code ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

## Explanation

- Factory's claim: there is "nice correlation" between the state of a codebase and how well a team adopts AI; it calls the check "a hygiene check of your codebase", everything "you would do also to keep [the] codebase clean" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- The eight areas, under "We codified the 'reading between the lines' context for agents": style and validation, build system, testing, documentation, dev environment, observability, security, task discovery ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- The product scores a repository by level over time and by pass rate per category, with checks such as naming consistency, cyclomatic complexity, large-file, dead-code and duplicate-code detection, code modularization enforcement and technical-debt tracking; larger customers run all checks, then follow recommended actions ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Why it matters, in Factory's framing: AI adoption is "a bit of power law"; with an unstructured codebase a software factory "can actually make you end up worse", and AI mess compounds. Slide figures (attributed to Stanford ASE 2026, GitClear and DX): a 12x leader-laggard gap over three years, structured AI coding practices cutting AI-driven quality degradation by 3x, and a 30x productivity gap ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Readiness is one of three inputs to choosing an autonomy level, with the human guidance a process needs and the sensitivity of its data ([[2026-06-15 Factory 2.0]]). See [[Progressive Autonomy]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-18-18.jpg]]

## Examples

- Factory's lint guidance (2025) is an earlier piece of the same idea: lint categories for agents and "lint green" as the definition of done; the ESLint plugin README links to a post titled "Agent Readiness" ([[2025-09-05 Using Linters to Direct Agents]]). See [[Deterministic Agent Guardrails]].
- Factory's Missions talk (May 2026) lists "agent readiness" among what customers build with missions: modernizing codebases "so that agents are more productive in them"; a mission is said to leave E2E tests, unit tests, skills, setup.yaml and AGENTS.md behind ([[Factory Missions]]; [[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).

- [[DX]]'s "platform AI readiness" ([[Justin Reock]], World's Fair 2026): "In 2024 we gave everybody a coding assistant. In 2025 we started building agents. Now, we're realizing that our infrastructure wasn't ready." Readiness is clear, accurate, well-structured documentation, data structures with straightforward relations, manageable modular code, reliable local CI and non-flaky test suites; "we used to just call this good developer experience", and "what's good for humans is also good for agents". Measuring it predicts how efficiently tokens are spent and context supplied ([[2026-09-30 The State of AI in Software Development]]).
- DX's "agent experience": qualitative feedback from the agents themselves on where they struggled with human steering, provided context and feedback cycles. The demo dashboard scores agent experience 3.8/5 and ranks friction areas: output drifted from the original goal (41.1K sessions), unhelpful steering throughout the session (29.7K), poor upfront requirements or context (25.4K) ([[2026-09-30 The State of AI in Software Development]]). Inference: these friction areas are about the human's guidance more than the codebase, so they measure team readiness as well as code readiness.

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-14-18.jpg]]

## Related Ideas

- [[Software Factory]] prerequisites in other sources make the same argument without the name: poteto's "fix the codebase" and strong verification before a factory, pstack's preconditions for autonomous loops, and Armin Ronacher's workshop before the factory ([[2026-11-30 poteto Talk Turning Slop Into Gold]]; [[2026-11-26 pstack Repository Snapshot]]; [[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[AI Slop]]: the degradation that an unready codebase invites.
- [[Factory Metrics]]: the leader-laggard gaps are adoption metrics, not factory throughput.

## Open Questions

- The correlation between readiness and outcome is asserted, not shown; no data links Factory's scores to productivity ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Which of the 12x, 3x and 30x figures comes from which of the three cited sources is not clear from the slide.
