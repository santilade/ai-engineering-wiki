---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]"]
related: ["[[Agent Verification]]", "[[Gardening Loops]]", "[[Sampled Review]]", "[[Progressive Autonomy]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Software Factory]]", "[[Inner Loop and Outer Loop]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[poteto]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[Retrospective Loop]]", "[[Agent Evaluation]]"]
supersedes: []
superseded_by: []
tags: [software-factories, onboarding, codebase-quality]
aliases: [Readiness Score, Codebase Readiness]
---
Project readiness is how well a codebase is prepared for agents to work in it. The vault owner's factory POC (as of 2026-11-22) scores it before a project gets feature work, because automating a loop on a poorly prepared project "only produces more bad code"; preparation is half the work ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).

## Explanation

- Agents copy what they see: the codebase is one of the largest inputs to the agent, and workarounds and anti-patterns get copied as the established pattern ([[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]], [[2026-11-28 Poteto Slop Into Gold Talk#Codebase as a garden]], [[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- The factory POC's effort order (Stage 3 design 2026-11-14, docs snapshot 2026-11-22): code structure and APIs, then fixed checks, then verification, then text (rules, skills, AGENTS.md) last ([[2026-11-14 Stage 3 Factory Design#Verification]], [[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]). This is poteto's inverse pyramid ([[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]]).
- In the Stage 3 design, a prepared project has one way to do each thing, a lint rule per known bad pattern, lint messages that say how to fix the cause, few comments, and a feature map for UI apps ([[2026-11-14 Stage 3 Factory Design#Verification]]).
- The Stage 3 design's proposed onboarding steps: assess (readiness score), prepare ([[Gardening Loops]] raise the score), then feature work ([[2026-11-14 Stage 3 Factory Design#Verification]]).
- In that design, readiness feeds trust: high readiness plus good results can earn [[Sampled Review]] first, and trust is granted per project ([[2026-11-14 Stage 3 Factory Design#Policy]]).

## Examples

- Dashboard prototype (2026-11-28): the readiness score is the average of three checks (Lint, Tests, Verification setup), each Pass, Needs work or Missing; a new project can be "Onboarding, not ready". Per-project options live in a `factory.yaml` in the project repo and change by MR; each project defines a verification command and sandbox image ([[2026-11-28 Factory Dashboard Design#Projects]]).
- In the [[Factory Project]] POC (as of 2026-11-22), the `assess-project` loop is read-only: 8 measured and 3 judged checks, chunked reviewer sessions, one synthesis session and a verifier session that tries to refute each suggestion; each suggestion is a plan that becomes a project proposal ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).
- Kitchen POC onboarding (operating model, 2026-10-16): `kitchen doctor --project` runs the project's verify skill once when a person enters the "restaurant" ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
- Osmani's brownfield adoption is verification-first: read and protect (a rules file), characterization tests before any change ("No characterization tests, no refactor"), then the full lifecycle for new work. Without a rules file "the agent will infer conventions from the worst file it happens to read" ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Adoption and sessions]]).
- Environment pays: Microsoft's agent success on dotnet/runtime rose from 38.1% to 69% after instruction files, firewall rules and build commands ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]).
- Kitchen POC onboarding (as of 2026-11-28): `kitchen init` first finds what code can find (architecture map, GitLab project from the remote, push-gate checks, notes on what it cannot find), the `project-init` skill searches Jira read-only, and then one message asks the person to confirm the found answers ([[2026-11-28 Kitchen Repo Docs Snapshot#Project Onboarding]]).
- Factory POC `assess-project` (as of 2026-11-22): a person starts it, it reads the default branch and runs no project command; "lint passes" and "tests pass" come from the GitLab pipeline, and "the app starts" shows "not measured" ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).
- POC lesson (factory `assess-project`, as of 2026-11-22): a quote check shows where a judged claim points, not that the judgment is right, so the loop adds code checks of each claim and a verifier session that tries to refute each judged suggestion; the scores still need a comparison with a person on real repos before they steer work ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]; [[2026-11-22 Factory Project Docs Snapshot#Out of scope for the first version]]).
- Factory POC proposals (as of 2026-11-22): an approved `assess-project` proposal is the plan, approval is the gate, and after one `to-spec` run the platform creates one Jira Task with the labels `factory-proposal` and `IMPROVEMENT` ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]). See [[Retrospective Loop]].

## Related Ideas

- [[Agent Verification]]: a working verification setup is one of the three dashboard checks.
- [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]]: how a project raises its score.
- [[Inner Loop and Outer Loop]]: readiness is the codebase layer the inner loop stands on.

## Open Questions

- The dashboard scores readiness from three checks, while the built `assess-project` loop has 8 measured and 3 judged checks ([[2026-11-28 Factory Dashboard Design#Projects]], [[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).
- Readiness scores were tested only with a fake model and must be compared with human judgement on real repos first ([[2026-11-22 Factory Project Docs Snapshot#Out of scope for the first version]]).
