---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-07-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-08-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-14-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-16-20.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]"]
related: ["[[2026-07-25 Loop Engineering from First Principles]]", "[[Kyle Mistele]]", "[[HumanLayer]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Guides and Sensors]]", "[[Ratchet]]", "[[Deterministic Agent Guardrails]]", "[[Agent Skills]]", "[[Human-in-the-Loop]]", "[[Inner Loop and Outer Loop]]", "[[Gardening Loops]]", "[[Context Engineering]]", "[[Doom Loop]]", "[[Generator-Evaluator Loop]]", "[[Forward Pressure and Back Pressure]]", "[[2026-05-03 Context Is the New Code]]", "[[Patrick Debois]]", "[[Context Development Lifecycle]]", "[[2026-10-18 Stop Telling Agents How]]", "[[Agent-Driven Code Migrations]]"]
supersedes: []
superseded_by: []
tags: [software-factories, loop-engineering, agent-loops, coding-agents]
aliases: [Agentic Control Loop, Control Loops, Control Loop, Control Theory Loops, Sensor Controller Actuator, Golden Patterns, Golden Pattern, Feedback File, Disturbance Dampener]
---

An agentic control loop is a coding loop designed on the control-theory model: a sensor measures the codebase against a desired end state (set point), a controller decides what to change and how much at once, and an agent acts as the actuator that applies one small change, after which the loop measures again. [[Kyle Mistele]] ([[HumanLayer]], July 2026) presents it as the alternative to the "blind" [[Ralph Loop]]: each iteration yields a small PR a person can read ([[2026-07-25 Loop Engineering from First Principles]]).

## Explanation

### The parts

- Set point: the desired end state of the codebase for one property (for example "every procedure uses Effect") ([[2026-07-25 Loop Engineering from First Principles]]).
- Sensor: deterministic (ESLint rules, ast-grep, ripgrep, packwerk), non-deterministic (an agent with a skill and natural-language rules) or a pipeline of both; its output is the list of violations, the measured error ([[2026-07-25 Loop Engineering from First Principles]]).
- Controller: turns the error into a control signal, "what to change - and how much to change at once". Without a well-tuned one the loop makes too large a change or the wrong one, "and if you put that in a loop, you're in trouble pretty quickly" ([[2026-07-25 Loop Engineering from First Principles]]).
- Actuator: "just an agent plus a skill"; it commits changes to the system ([[2026-07-25 Loop Engineering from First Principles]]).
- Disturbances: other ongoing work, for example teammates shipping new code with the old pattern ([[2026-07-25 Loop Engineering from First Principles]]).
- With agents the parts can merge: React Doctor is a sensor and controller in one; one agent can choose and apply a change in the same context window ([[2026-07-25 Loop Engineering from First Principles]]).

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-07-36.jpg]]

### When it fits

- Three questions: can you measure the property, apply changes incrementally, and get feedback on their quality? ([[2026-07-25 Loop Engineering from First Principles]]).
- Benefits listed on his slide: incremental change amid disturbances, system stability, low risk, and feedback-driven, steerable runs. Non-coding control loops he names: thermostats, Kubernetes autoscaling, infrastructure as code, Postgres autovacuum, React's virtual DOM ([[2026-07-25 Loop Engineering from First Principles]]).

### Practical additions (HumanLayer's version)

- Disturbance dampener: before the loop starts, commit a full sensor scan of main and fail any PR that adds new (file, rule) findings, so people and their agents cannot undo the loop's work ([[2026-07-25 Loop Engineering from First Principles]]). Inference: this is a [[Ratchet]] of the exception-list kind.
- Deterministic controller first: pick the first or smallest violation with jq or ast-grep; "I don't think you should ever send an agent to do deterministic code's job" ([[2026-07-25 Loop Engineering from First Principles]]).
- Data-driven controller: rank candidates by telemetry (most errors, worst performance, missing instrumentation) and pass that data with the control signal so the agent improves the code rather than translating it one-to-one ([[2026-07-25 Loop Engineering from First Principles]]).
- Golden patterns: idiomatic examples written by hand before the loop runs, because agents "are just pattern replicators"; the skill also carries a final-answer template that becomes the PR description ([[2026-07-25 Loop Engineering from First Principles]]).
- Run in CI: one workflow is one iteration (sense, control, actuate, open a PR), scheduled daily; CI already has code, secrets and scheduling ([[2026-07-25 Loop Engineering from First Principles]]).
- Feedback file and `/iterate`: a versioned markdown file loaded into every run; a `/iterate` PR comment re-runs the agent with the PR's diff and comments and has it update the file, so steering is low friction and revertible ([[2026-07-25 Loop Engineering from First Principles]]).
- Flow control: a run exits if the loop's labelled PR is still open, so at most one PR per loop waits for review ([[2026-07-25 Loop Engineering from First Principles]]).

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-14-58.jpg]]

## Examples

- HumanLayer's oRPC-to-Effect migration: an ast-grep rule finds unmigrated `.handler(...)` procedures, a controller picks one, HumanLayer's `codelayer` CLI (run with an Anthropic API key) migrates it with a skill, and a weekday 6am workflow opens one PR (late June 2026: one "Effect Migration" PR a day, labelled `agent-effect-migration`). About 150 procedures at one a day would take 6 months, so the speed-ups are more frequent runs, more procedures per run (each in its own context window), or one PR per teammate ([[2026-07-25 Loop Engineering from First Principles]]).
- Other targets he lists: OpenAPI compliance, MCP spec compliance, a Python-to-TypeScript mirror, a fork kept in step with upstream ([[2026-07-25 Loop Engineering from First Principles]]).
- The skill: `npx skills add humanlayer/skills --skill design-control-loop` ([[2026-07-25 Loop Engineering from First Principles]]).

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-16-20.jpg]]

## Related Ideas

- [[Loop Engineering]]: the wiki's own deck uses the thermostat as its loop analogy ([[2026-11-03 AI Engineering Disciplines Deck]]); Mistele builds the whole design on it, at the level of PRs rather than turns ([[2026-07-25 Loop Engineering from First Principles]]).
- [[Guides and Sensors]]: Inference: his sensor is Böckeler's sensor; golden patterns and the feedback file are guides.
- [[Gardening Loops]]: a control loop is a gardening loop with an explicit set point and a work-in-progress limit.
- [[Inner Loop and Outer Loop]]: Inference: the whole control loop is an outer loop; the actuator agent's own run is the inner loop.
- [[Generator-Evaluator Loop]]: Inference: the sensor plays the evaluator's role across runs, but deterministically and outside the agent.
- [[Forward Pressure and Back Pressure]]: Inference: the schedule is forward pressure; the sensor, the CI gate and the one-open-PR rule are back pressure.
- [[Ralph Loop]]: Mistele calls the plain Ralph loop "blind" and not incremental, while saying "the best Ralphs are actually applying control theory" ([[2026-07-25 Loop Engineering from First Principles]]).
- See also: [[Agent-Driven Code Migrations]].

## Open Questions

- Single source: the model and its practical parts come from one talk by a vendor with a skill to share; no numbers on merge rate or rework are given ([[2026-07-25 Loop Engineering from First Principles]]).
- How small is small enough? The controller picks one procedure, then three or five once trusted; there is no rule for when to raise the step size ([[2026-07-25 Loop Engineering from First Principles]]).
- One open PR per loop vs [[Uber]]'s managed loops, which cap how many diffs engineers see on Monday rather than allowing only one ([[2026-08-21 Building Blocks for Uber's Software Factory]]). Inference: both are work-in-progress limits; the right number depends on review capacity.
- Agents vs deterministic code: Mistele says never "send an agent to do deterministic code's job" ([[2026-07-25 Loop Engineering from First Principles]]), while [[Patrick Debois]] (May 2026) replaced onboarding code with a skill because it "solved a lot more problems than we could ever code" ([[2026-05-03 Context Is the New Code]]). Inference: different kinds of work (a measurable sensor vs open-ended onboarding with a user), so possibly no conflict.
- [[OpenProse]] (October 2026) runs whole workflows as prose that the agent compiles, pinning a deterministic "how" only after a good run ([[2026-10-18 Stop Telling Agents How]]); this is the opposite default from Mistele's "deterministic controller first".
