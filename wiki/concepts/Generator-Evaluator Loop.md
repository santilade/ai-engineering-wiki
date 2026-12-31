---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-36-12.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-07-48.jpg]]", "[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]", "[[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]", "[[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]"]
related: ["[[2026-05-18 Build Agents That Run for Hours]]", "[[Ash Prabaker]]", "[[Anthropic]]", "[[Long-Running Agents]]", "[[Multi-Agent Systems]]", "[[LLM-as-Judge]]", "[[Agent Verification]]", "[[Taste]]", "[[AI Slop]]", "[[Harness Engineering]]", "[[Ralph Loop]]", "[[Definition of Done]]", "[[Factory Missions]]", "[[Claude Code]]", "[[Error Analysis]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Agentic Control Loops]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[CJ Avilla]]", "[[Code Review Agents]]", "[[Context Failure Modes]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[Impeccable]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Lance Martin]]", "[[Fable]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[Uber]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[Claude Managed Agents]]", "[[Soumya Gupta]]", "[[2026-12-04 Fighting Slop Aviator]]", "[[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]"]
supersedes: []
superseded_by: []
tags: [software-factories, long-running-agents, harness-engineering, multi-agent, evaluation, evals, retrieval]
aliases: [Planner-Generator-Evaluator, Planner Generator Evaluator, Adversarial Evaluator, GAN-Style Harness, Generator-Critic Loop, Sprint Contracts, Sprint Contract, Self-Preferential Bias, Self-Preference Bias, Advisor Pattern]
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

- Build context and judge context ([[Lance Martin]], [[Anthropic]], June 2026): when one context does the work and grades it, you get "odd artifacts and confabulation", so verification goes into a separate context tuned for critical review, with a goal or rubric, in a loop until it passes; "the big idea behind this whole loops trend". The primitives are goal in [[Claude Code]] and Outcomes in [[Claude Managed Agents]]: a measurable end state, an independent grading context, and exit only on the verifier's say-so. "Instead of encoding steering [in] me as the human, you're encoding the signal into the environment." His parameter-golf run (an [[OpenAI]] ML-research benchmark) iterated exactly 20 experiments under Outcomes; a frontier model reached val_bpb about 1.16 against Opus 4.7's 1.2178 ([[2026-07-22 Claude for Long-Horizon Tasks]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-07-48.jpg]]

- Self-preferential bias ([[CJ Avilla]], [[Anthropic]], October 2026): "If you ask an agent to write a poem and then you ask the agent, 'Is that good?' It's going to say, 'Yeah'". Splitting generator from judge (he calls it the advisor pattern) uses the "generator discriminator gap"; at scale a Flow gives each adversarial reviewer its own isolated context. In Bug Hunter "no agent reviews its own finding": each candidate goes to a prover given only the claim, and "a rejection gets a fresh prover" ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Code Review Agents]].

- Two blind evaluators ([[Paul Bakaus]], [[Impeccable]], June 2026): "It grades its own homework", so the critique spawns two sub-agents blind to each other, an LLM design director and a deterministic linter with browser evidence, and the main thread synthesizes them. A single thread that sees the linter output anchors on it: 500 issues make a good page "bad", zero issues make an empty page "great". "Two blind opinions beat one confident guess" ([[2026-09-21 The Dark Arts of Skill Engineering]]).

- Image editing with a QA evaluator ([[Uber]], July 2026): a generate-prompt step and an image-editing agent produce an enhanced food photo; a multi-dimensional QA agent rejects it with reasons ("Incorrect Portion Size", "Unrealistic plating") that go back into the prompt with the original inputs; after K failed iterations the photo is not published ("take a coverage hit"). The loop is measured as pass@k, the pass rate by iteration k ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-14-10.jpg]]

- Document extraction harness ([[Reducto]], World's Fair 2026): "Harnesses let models repeatedly improve their own output": generate an extraction, evaluate it against consistency, completeness and structural correctness, refine with a targeted re-run; for line charts the agent plots its reconstructed table with a code interpreter and compares it with the original until it matches (vendor talk) ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Agents argue before a PR exists (Aviator, Nov 2026): the coding agent's goal is to hold its ground, the review agent's to find defects, ideally on different models; every disagreement and its outcome is recorded ([[2026-12-04 Fighting Slop Aviator]]).
- [[PostHog]]'s three-way split (November 2026): reviewer, validator and implementer are isolated agents and validation uses a different vendor (OpenAI reviews, Anthropic validates) ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- Outcomes in [[Claude Managed Agents]] (June 2026): a rubric of success criteria and failure cases, a separate grader agent beside the loop, and retries until the grader passes ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).

## Related Ideas

- [[Multi-Agent Systems]]: Luke Alvoeiro's "creator-verifier" strategy and Cognition's clean-context verifier describe the same split ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]; [[2026-11-30 Orchestration Engineering Research]]). Prabaker calls it "a subset of that teams approach" ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Factory Missions]]: its validation contract and validators that did not write the code play the role of the sprint contract and the evaluator (Inference) ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- [[Ralph Loop]]: Prabaker says contracts are what Ralph lacked: a fixed `plan.md` with "nobody on the other side ... arguing" ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Error Analysis]]: the evaluator was tuned by reading traces by hand ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Claude Code]]: custom sub-agents with a harsh system prompt, Playwright MCP and skills for rubrics are the do-it-yourself parts ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Agentic Control Loops]]: [[Kyle Mistele]] (July 2026) separates the sensor that measures the codebase from the actuator agent that changes it, and prefers deterministic sensors and controllers ("I don't think you should ever send an agent to do deterministic code's job") ([[2026-07-25 Loop Engineering from First Principles]]). Inference: the sensor plays the evaluator across runs, while a human reviews each PR.
- See also: [[2025-11-26 Effective Harnesses for Long-Running Agents]], [[Soumya Gupta]].

## Open Questions

- Are sprint contracts still part of the pattern? The speech calls them "the key innovation"; the simplified-harness slide lists them as removed on Opus 4.6 ([[2026-05-18 Build Agents That Run for Hours]]).
- Self-verification by strong models: [[Lance Martin]] (June 2026) says a model grading its own work in the same context confabulates and needs a separate verifier context ([[2026-07-22 Claude for Long-Horizon Tasks]]); [[Lydia Hallie]] (November 2026) says [[Fable]] "is also really good at verifying its own output" and suggests it for the orchestrating session ([[2026-11-12 Rethinking Claude Code Best Practices]]). Inference: Hallie's orchestrator judges what subagents return, which is still a separate context from the one that did the work; neither source tests same-context self-grading on Fable.
- Same model as judge: the evaluator here is Claude grading Claude; others want a verifier from a different model family ([[LLM-as-Judge#Open Questions]]).
- Evidence is Anthropic's own demos (greenfield web apps on React, Postgres and Node); the speakers say brownfield use needs custom rubrics and more control ([[2026-05-18 Build Agents That Run for Hours]]).
