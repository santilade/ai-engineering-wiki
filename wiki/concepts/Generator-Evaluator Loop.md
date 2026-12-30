---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-36-12.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]"]
related: ["[[2026-05-18 Build Agents That Run for Hours]]", "[[Ash Prabaker]]", "[[Anthropic]]", "[[Long-Running Agents]]", "[[Multi-Agent Systems]]", "[[LLM-as-Judge]]", "[[Agent Verification]]", "[[Taste]]", "[[AI Slop]]", "[[Harness Engineering]]", "[[Ralph Loop]]", "[[Definition of Done]]", "[[Factory Missions]]", "[[Claude Code]]", "[[Error Analysis]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Agentic Control Loops]]"]
supersedes: []
superseded_by: []
tags: [software-factories, long-running-agents, harness-engineering, multi-agent, evaluation]
aliases: [Planner-Generator-Evaluator, Planner Generator Evaluator, Adversarial Evaluator, GAN-Style Harness, Generator-Critic Loop, Sprint Contracts, Sprint Contract]
---

A harness pattern in which one agent builds and a separate agent, with its own context window and a skeptical system prompt, grades the result by using it and sends a critique back, so adversarial pressure replaces self-review. [[Anthropic]]'s version adds a planner that writes a high-level spec, and for a time a "sprint contract" that generator and evaluator negotiate before each chunk of work ([[2026-05-18 Build Agents That Run for Hours]]).

## Explanation

### Why split the roles

- Models are poor judges of their own output: a half-built feature "looks done", a button has no back end. "Self-evaluation is a trap" ([[2026-05-18 Build Agents That Run for Hours]]).
- The idea comes from GANs: generator and discriminator under adversarial pressure. The evaluator is still an LLM biased toward LLM output, but "tuning a standalone evaluator to be skeptical is tractable. Making a generator self-critical is not" ([[2026-05-18 Build Agents That Run for Hours]]). See [[LLM-as-Judge]].
- Out of the box Claude is "a really, really bad general QA agent", with sycophancy and generosity bias; making it harsh took a lot of prompt tuning from read traces ([[2026-05-18 Build Agents That Run for Hours]]).
- The evaluator judges the output, not the generator's trace: sharing the trace muddied the two "model streams", because the generator easily convinces itself something works ([[2026-05-18 Build Agents That Run for Hours]]).

### The roles in Anthropic's harness (as presented in May 2026)

- **Planner**: turns a one-line prompt into a deliberately high-level product spec in sprints, without granular technical detail, so early errors do not cascade; "a very simple PM, IC and QA org structure" with one context window per role ([[2026-05-18 Build Agents That Run for Hours]]).
- **Generator**: builds the app ([[2026-05-18 Build Agents That Run for Hours]]).
- **Evaluator**: opens the live app with Playwright, clicks around, scores against a rubric and writes findings. For front ends the rubric is design quality, originality, craft and functionality, weighted toward the first two and calibrated with few-shot reference sites ([[2026-05-18 Build Agents That Run for Hours]]). See [[Taste]] and [[Agent Verification]].
- **Sprint contract**: before code, generator and evaluator agree through files on disk what "done" means for the chunk and how to test it; the evaluator then grades against the contract, not the spec. The retro game maker had 27 criteria: vague criteria give vague critiques ([[2026-05-18 Build Agents That Run for Hours]]). See [[Definition of Done]].
- All coordination goes through files (`spec.md`, `app/` plus git, `findings.md`): "Three agents, zero shared context" ([[2026-05-18 Build Agents That Run for Hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-36-12.jpg]]

### Simplified as models improve

- With Opus 4.6 (February 2026) Anthropic removed context resets, sprint decomposition, the per-sprint eval loop and (per the slide) sprint contracts: the generator does one continuous 2+ hour build and the evaluator runs 2 to 3 passes at the end; runs cost about half as much. "It was right for 4.5, the frontier moved" ([[2026-05-18 Build Agents That Run for Hours]]).

## Examples

- Retro game maker, same prompt and model: a solo agent in about 20 minutes produced an app whose play mode did nothing on arrow keys; the harness (about $200, 6 hours) produced a working game with a debug HUD for the evaluator and an in-app AI level assistant the planner invented. The evaluator caught a rectangle fill bound to the wrong event, an AND that should be an OR, and a FastAPI route-order bug returning 422 ([[2026-05-18 Build Agents That Run for Hours]]).
- Front-end loop for a Dutch art museum site: 5 to 15 rounds, up to about 4 hours; when one criterion stays low the harness throws the design out and starts again, where a [[Ralph Loop]] keeps patching ([[2026-05-18 Build Agents That Run for Hours]]).
- A DAW built in about 4 hours with the simplified harness ([[2026-05-18 Build Agents That Run for Hours]]).
- The pattern chains: a multi-step workflow (synthetic data generator, integrator, ...) where each builder gets its own critic ([[2026-05-18 Build Agents That Run for Hours]]).

## Related Ideas

- [[Multi-Agent Systems]]: Luke Alvoeiro's "creator-verifier" strategy and Cognition's clean-context verifier describe the same split ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]; [[2026-11-30 Orchestration Engineering Research]]). Prabaker calls it "a subset of that teams approach" ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Factory Missions]]: its validation contract and validators that did not write the code play the role of the sprint contract and the evaluator (Inference) ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- [[Ralph Loop]]: Prabaker says contracts are what Ralph lacked: a fixed `plan.md` with "nobody on the other side ... arguing" ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Error Analysis]]: the evaluator was tuned by reading traces by hand ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Claude Code]]: custom sub-agents with a harsh system prompt, Playwright MCP and skills for rubrics are the do-it-yourself parts ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Agentic Control Loops]]: [[Kyle Mistele]] (July 2026) separates the sensor that measures the codebase from the actuator agent that changes it, and prefers deterministic sensors and controllers ("I don't think you should ever send an agent to do deterministic code's job") ([[2026-07-25 Loop Engineering from First Principles]]). Inference: the sensor plays the evaluator across runs, while a human reviews each PR.

## Open Questions

- Are sprint contracts still part of the pattern? The speech calls them "the key innovation"; the simplified-harness slide lists them as removed on Opus 4.6 ([[2026-05-18 Build Agents That Run for Hours]]).
- Same model as judge: the evaluator here is Claude grading Claude; others want a verifier from a different model family ([[LLM-as-Judge#Open Questions]]).
- Evidence is Anthropic's own demos (greenfield web apps on React, Postgres and Node); the speakers say brownfield use needs custom rubrics and more control ([[2026-05-18 Build Agents That Run for Hours]]).
