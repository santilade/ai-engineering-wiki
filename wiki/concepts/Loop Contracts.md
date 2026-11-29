---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/repos/mattpocock-skills/README]]"]
related: ["[[Agent Loop]]", "[[Software Factory]]", "[[Factory Engineering]]", "[[Run Record]]", "[[Retrospective Loop]]", "[[Spec-Driven Development]]", "[[Code Review Agents]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Matt Pocock Skills]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[Pathfinder]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, orchestration, interfaces]
aliases: [Contract, Envelope, Loop Contract, Workflow Contract]
---
In the vault owner's factory POC (Stage 3 design, 2026-11-14), loops hand work to each other only through typed results called contracts, each wrapped in a small common envelope that the dispatcher reads. A loop accepts a contract, not a producer, so agent work and human work make the same handover ([[2026-11-14 Stage 3 Factory Design#Vocabulary]], [[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).

## Explanation

- Contract: the shape of one result kind (plan, spec, ticket, branch, MR, verification report). Envelope: the same small label on every result ([[2026-11-14 Stage 3 Factory Design#Vocabulary]]).
- Envelope fields: contract name and version, work item, producer run ID, project and commit, status (`done`, `rejected`, `failed`, `needs_person`), references with hashes, a short summary and a rejection reason. It carries references, not copies ([[2026-11-22 Factory Project Docs Snapshot#Contracts and the envelope]]).
- In the factory POC (as of 2026-11-22), a loop never calls another loop: it writes a contract result and an event, and the dispatcher starts the next loop from routes in `factory.yaml` ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).

### Rules

The factory POC uses these rules (Stage 3 design 2026-11-14, docs snapshot 2026-11-22). They are POC choices, not final.

- A loop accepts a contract, not a producer; producer and consumer both validate ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- A loop may reject its input; each rejection is data for the [[Retrospective Loop]] ([[2026-11-22 Factory Project Docs Snapshot#Contracts and the envelope]]).
- Manual work makes the same handover: a `branch` result comes from a GitLab push webhook whoever pushed ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
- Gate approvals name the envelope hash, so a later edit invalidates the approval; the dispatcher's (event, route) key is unique, so a duplicate event starts no second run ([[2026-11-22 Factory Project Docs Snapshot#Run lifecycle and runner]]).
- Versioning: adding optional fields is safe; removing or changing a field needs a new version, with both working during the change, checked by CI contract tests against `main` ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-22 Factory Project Docs Snapshot#Contracts and the envelope]]).
- Each `loop.yaml` declares what the loop expects and produces, its agents, tools and steps; a contract test fails if the trace steps drift from it ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).

## Examples

- Dashboard prototype (2026-11-28): loop cards list version, canary version, what the loop expects, what it produces, agents, model, harness, skills with versions and one owner ([[2026-11-28 Factory Dashboard Design#Factory definition]]).
- In the factory POC (as of 2026-11-22), spec and Jira tickets share one four-section shape: Why, What, Acceptance criteria (each a checkbox with a `Check:` line), Out of scope ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]). See [[Spec-Driven Development]].
- The Stage 3 design (2026-11-14) treats the AI review bot's findings as a contract that a loop can fix, and human replies to them as outcome data ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]). See [[Code Review Agents]].
- Kitchen POC precursor (operating model, 2026-10-16): every workflow declares a contract in `metadata.kitchen` (trigger, runtime, write policy, buffer path, budget, exit predicate, evidence); `plan.json` is the plan contract, and `approval.json` holds its sha256, so a changed plan goes back to the gate ([[2026-10-16 AI Kitchen Operating Model#Foundations and vocabulary]], [[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]).
- Factory POC document store (as of 2026-11-22): plans, specs, research notes, PRDs and tech specs are versioned documents in the factory store, referenced from the envelope by version ID and text hash; the pathfinder map of a work item is also kept in the store, and the project repo gets no document file or branch ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]; [[2026-11-22 Factory Project Docs Snapshot#Contracts and the envelope]]; [[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]). See [[Pathfinder]].
- Factory POC schema files (as of 2026-11-22): only the newest version of a contract keeps a schema file, but old model versions stay registered (for example `plan.v1` and `spec.v1`), so stored envelopes still validate ([[2026-11-22 Factory Project Docs Snapshot#Contracts and the envelope]]). POC lesson (2026-11-21, session only): removing a field from a stored result contract broke the run list on old rows, and the contract tests did not catch it.

## Related Ideas

- Pocock's factory skill asks five questions of every task that a contract answers in part: its trigger, what it reads and writes, what it triggers next, where a human re-enters, and what stops two runs doing the same work ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).
- [[Run Record]]: the producer run ID in the envelope links a result to the full record of the run that made it.
