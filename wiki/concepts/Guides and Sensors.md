---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]"]
related: ["[[Birgitta Böckeler]]", "[[Harness Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Validation Engineering]]", "[[Encode Lessons in Structure]]", "[[LLM-as-Judge]]", "[[Code Review Agents]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering]
aliases: [Steering Harness, Feedforward and Feedback Controls, Computational and Inferential Controls, Harnessability]
---

Guides and sensors is [[Birgitta Böckeler]]'s model of the steering harness ("Harness engineering for coding agent users", martinfowler.com, 2026-04-02). Guides steer the agent before it acts; sensors check its output after it acts. Each control is either computational (deterministic) or inferential (model-based) ([[2026-11-30 Harness Engineering Research]]).

## Explanation

- Guides (feedforward) steer before the agent acts: conventions, instructions, codemods ([[2026-11-30 Harness Engineering Research]]).
- Sensors (feedback) observe after the agent acts: linters, tests, AI review ([[2026-11-30 Harness Engineering Research]]).
- Both are needed: feedback alone repeats mistakes; feedforward alone never checks itself ([[2026-11-30 Harness Engineering Research]]).
- Computational controls (tests, linters, type checkers) are fast, deterministic and cheap enough to run on every change. Inferential controls (AI review, [[LLM-as-Judge]]) add judgement but are slow, costly and non-deterministic ([[2026-11-30 Harness Engineering Research]]).
- Harnessability: strong typing and clear module boundaries make a codebase easier to harness; legacy systems often need a harness most where it is hardest to build ([[2026-11-30 Harness Engineering Research]]).
- Böckeler separates the agent's built-in harness from the outer harness that users build for their own codebase; guides and sensors describe the outer one ([[2026-11-30 Harness Engineering Research]]).

## Examples

- Guide: an AGENTS.md convention or a codemod. Sensor: a lint rule or a test run after each edit ([[2026-11-30 Harness Engineering Research]]).
- LangChain's harness changes include a pre-completion checklist, a self-verification loop and loop detection ([[2026-11-30 Harness Engineering Research]]). Inference: the checklist works as a guide; the verification loop and loop detection work as sensors.
- [[Tejas Kumar]]'s demo harness: a deterministic `verifySuccessfulUpvote` reads the agent's tool-call trace after each attempt and fails the run when the agent claims an upvote it never made; a retry loop runs it up to `maxAttempts` times ([[2026-05-17 Harnesses in AI a Deep Dive]]). Inference: this is a computational sensor; the harness-injected message "Authentication completed by harness ... Navigate back to" works as a guide fed back into the loop.

## Related Ideas

- [[Harness Engineering]]: guides and sensors are the steering meaning; sandbox and permissions are the safety meaning ([[2026-11-30 Harness Engineering Research]]).
- [[Validation Engineering]]: sensors are validation checks wired into the harness ([[2026-11-30 Harness Engineering Research]]).
- [[Deterministic Agent Guardrails]] are computational guides and sensors; [[Code Review Agents]] are inferential sensors. Inference: this mapping is not stated in the source.
- Inference: [[Encode Lessons in Structure]] is the habit that turns a repeated sensor finding into a new guide or a new computational sensor.

## Open Questions

- Sensors that never fire are ambiguous: silence can mean good code or weak detection. There is no "harness coverage" metric yet ([[2026-11-30 Harness Engineering Research]]).
