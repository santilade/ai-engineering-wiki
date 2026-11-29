---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-09-compact-errors]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-10-small-focused-agents]]"]
related: ["[[Inner Loop and Outer Loop]]", "[[Loop Contracts]]", "[[Run Record]]", "[[Agent Verification]]", "[[Harness Engineering]]", "[[AI Engineering Disciplines]]", "[[Software Factory]]", "[[Retrospective Loop]]", "[[Gardening Loops]]", "[[Pathfinder]]", "[[Decision Log]]", "[[Agent Orchestration Patterns]]", "[[Progressive Autonomy]]", "[[Deterministic Agent Guardrails]]", "[[Spec-Driven Development]]", "[[Test-Driven Development]]", "[[Context Engineering]]", "[[Agent Gateway]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[Code Review Agents]]", "[[Constraint-Driven Development]]", "[[Factory Engineering]]", "[[Honcho]]", "[[Superpowers]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]", "[[Dex Horthy]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]"]
tags: [software-factories, agents, loops, automation]
aliases: [Loop Engineering, Loop, Feedback Loop, Overnight Run, Autonomous Run, Ralph Loop]
---
An agent loop is the act-observe-adjust cycle an agent repeats until a checkable exit condition holds. The sources use the word at two scales: one agent iterating against feedback (tests, types, a verifier), and a factory loop, one workflow with its own agents, contract input and output, which a team runs, tests and improves alone ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]], [[2026-11-14 Stage 3 Factory Design#Vocabulary]]).

## Explanation

### One agent: exit condition plus feedback

- Loop design is the exit condition plus what each round learns. Example "make the tests pass": edit, run tests, read errors, repeat; stop when green; give up after 5 rounds or the same error twice; each round sees only the failing output. Bad loops run forever or quit on the first failure ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- Validation feeds the loop: the failure message is the next round's context ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- poteto: verification is what makes a loop a loop; hill climbing is a loop driven by a score ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]). See [[Agent Verification]].
- Pocock: without feedback (types, browser, tests) the agent is "flying blind"; red-green-refactor is critical, and `diagnosing-bugs` refuses to theorise until a tight loop goes red on the bug ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]], [[2026-11-27 Matt Pocock Skills Repo#Skill table]]). See [[Test-Driven Development]].
- [[Dex Horthy]]'s [[12-Factor Agents]]: the naive loop (the LLM picks the next step as JSON, code runs it, the result is appended, repeat until done) spins out past 10-20 turns as the context grows. He keeps loops at 3-10, maybe 20 steps, inside deterministic code ([[2025-09-21 12-Factor Agents Repo#Agents as loops, and why the loop fails]], [[2025-09-21 12-Factor Agents Repo#The 12 factors]]).
- 12-Factor Agents feeds a formatted error back into the context so the model can self-heal, caps consecutive errors at about 3, then escalates to a person or resets the context ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).

### Unattended runs: predicate, verifier, budgets

- The workbook's rule for every unattended run: a machine-checkable exit predicate, an external verifier, budgets in turns, money and wall-clock, and a stuck detector; "a duration is not a finish condition" ([[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]], [[2026-11-26 pstack Repo#Notable Quotes]]).
- Why: runaway loops cost real money, for example Steve Kinney's nights of $858, $960 and about $6,000 ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]).
- [[pstack]]'s overnight contract: goal, a "done means" predicate, a fresh worktree, pre-granted permissions, `/loop until done`, and an escape hatch. Each iteration makes the smallest justified change, verifies on the real artifact, commits or discards, and logs one [[Decision Log|decision row]]; a plateau means pivot, and the predicate never relaxes ([[2026-11-26 pstack Repo#Overnight runs and loops]]).
- pstack's hillclimb pairs the target with a floor on attempts so a lucky early win cannot end the run ([[2026-11-26 pstack Repo#The 22 playbooks]]).
- [[Addy Osmani Agent Skills]]: `/build auto` takes one approval, then runs all tasks test-first with a commit each, stopping on failure, ambiguity or irreversible steps. The Ralph restart loop is harness behavior; it restarts only at a recorded task boundary, and a process exit is not evidence of a pass ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]. In the kitchen POC snapshot the push gate runs no local review; the MR loop has 3 review-bot rounds and 2 CI-fix rounds per MR.
- The vault owner's kitchen POC (operating model, 2026-10-16) puts budgets in code, not in skills: its Loop runner allows 3 local review rounds, 2 CI rounds, wall-clock and spend caps, and calls a run stuck after two rounds with no new diff or the same check failing twice ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).
- Pocock: for truly AFK work, a deterministic loop (his Sandcastle tool, a shell script, a CI job) is "faster, cheaper, and more reliable" than agent orchestration ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).

### Factory loops: the unit of a software factory

- In the vault owner's factory POC (Stage 3 design, 2026-11-14) a loop is one workflow (plan, implement, verify); an agent is model + harness + skills + tools, and the loop decides how its agents cooperate ([[2026-11-14 Stage 3 Factory Design#Vocabulary]]).
- In that POC, a loop never calls another loop: it writes a contract result and an event, and the dispatcher starts the next loop from declared routes ([[Loop Contracts]]) ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- In the factory POC, each loop folder holds `loop.yaml`, workflow, agents, skills, scorers, bench, experiments, tests and OWNERS; a contract test fails if the workflow's trace steps drift from `loop.yaml` ([[2026-11-14 Stage 3 Factory Design#Factory as code (layer 00)]], [[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
- In the factory POC (as of 2026-11-22), agents get read tools only; the workflow code does the writes ([[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- In the factory POC, asking a person is checkpoint and resume: the sandbox ends, and the answer queues a new attempt that skips finished work ([[2026-11-22 Factory Project Docs Snapshot#Run lifecycle and runner]]).
- The factory POC does not retry agent failures automatically; it retries infrastructure failures up to three times ([[2026-11-14 Stage 3 Factory Design#Compute (layer 02)]], [[2026-11-22 Factory Project Docs Snapshot#Run lifecycle and runner]]).
- Factory POC loops are stateless per sandbox; loop memory across runs is undecided, because it threatens benchmark repeatability and invites injection ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]).

## Examples

- Factory POC chain (Stage 3 design, 2026-11-14): to-spec, create-tickets, implement, to-mr, verify; the first built version (2026-11-22) runs `plan`, `to-spec`, `create-tickets` and `to-mr` ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
- In the dashboard prototype (2026-11-28), routes chain loops: Verify sends work back to Implement on failure; a rejected spec returns to Write spec ([[2026-11-28 Factory Dashboard Design#Factory definition]]).
- The deck's (2026-11-25) proposed inner loop: plan, implement, verify, create MR, review, merge, deploy ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). See [[Inner Loop and Outer Loop]].
- Other loop kinds: [[Gardening Loops]], [[Retrospective Loop]], [[Pathfinder]].
- Kitchen POC MR loop (as of 2026-11-28): it opens the MR, waits for CI, fixes failed jobs and answers the review bot with `address-review` within budgets (3 review and 2 CI-fix rounds; stuck on the same failure twice, a round with no new diff or a repeated declined finding), then adds the vault owner as reviewer. A push gate (checks, branch rules, commit hygiene) runs before every push, and the MR description leads with Problem and Solution ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).

## Related Ideas

- [[Progressive Autonomy]]: pstack's "earn trust first": do it once by hand, give the agent your tools, make every stage prove its work, turn repeated failures into tools ([[2026-11-26 pstack Repo#Overnight runs and loops]]).
- [[Harness Engineering]]: what keeps the loop safe.
- [[Agent Orchestration Patterns]]: when one loop holds several agents.
- [[12-Factor Agents]]: the loop as four parts the team owns (prompt, switch statement, accumulated context, for loop).

## Open Questions

- Pocock prefers deterministic loops over agent orchestration for AFK work, while poteto runs many coordinator agents at once ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]], [[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]).
