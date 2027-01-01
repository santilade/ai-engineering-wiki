---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-18-00.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]", "[[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]", "[[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]", "[[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]", "[[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]"]
related: ["[[Architecture Decision Records]]", "[[pstack]]", "[[poteto]]", "[[Progressive Autonomy]]", "[[Code Review Agents]]", "[[Harness Engineering]]", "[[Context Graphs]]", "[[Agent Verification]]", "[[Matt Pocock Skills]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[12-Factor Factories]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Concurrent Delivery]]", "[[Patrick Debois]]", "[[2026-07-06 Field Guide to Fable]]", "[[Finding Your Unknowns]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[Memory Engineering]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[Thariq Shihipar]]", "[[Agent Skills]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]", "[[2026-12-04 Fighting Slop Aviator]]", "[[2026-11-09 What Your Coding Agent Can't See in the Code]]", "[[2026-06-26 A Genius With Amnesia]]", "[[2026-08-09 Velocity Sickness]]"]
supersedes: []
superseded_by: []
tags: [software-factories, auditability, coding-agents, enterprise]
aliases: [decision trail, show-me-your-work, decisions.tsv, Team Ledger, Decision Ledger, Team's Ledger]
---

An append-only log of the decisions an agent makes during a run, each with its reason and a pointer to evidence, so a human can audit unattended work afterward ([[2026-11-26 pstack Repository Snapshot]]). OpenAI's harness team also checks execution plans with decision logs into the repo ([[2026-02-11 OpenAI Harness Engineering]]). [[Patrick Debois]] proposes a team-wide version for multiplayer factories, the team's ledger, which every agent reads at start ([[2026-12-14 Multiplayer Software Factories]]).

## Explanation

- [[pstack]]'s `/show-me-your-work` writes one TSV with columns `ts`, `phase`, `decision`, `why`, `evidence`, `result`; one row per decision point and one per loop iteration ([[2026-11-26 pstack Repository Snapshot]]).
- The `evidence` column holds a pointer (a SHA, PR, `file:line` or artifact path), never prose ([[2026-11-26 pstack Repository Snapshot]]).
- Append-only: a wrong call gets a superseding row, not an edit; an end-of-run audit checks each row against the transcript and adds missing forks or pivots ([[2026-11-26 pstack Repository Snapshot]]).
- Local by default (`decisions.tsv` or `.audit/<task-slug>.tsv`); it is committed only when a reviewer needs the trail to trust the result ([[2026-11-26 pstack Repository Snapshot]]).
- Before hand-back, a model from another vendor reads the trail and the transcript; the reply ends with an "Attention" section that names the reviewer model ([[2026-11-26 pstack Repository Snapshot]]).

### The team's ledger

[[Patrick Debois]] proposes a team-wide form for multiplayer factories: "Every decision goes into the team's ledger" ([[2026-12-14 Multiplayer Software Factories]]).

- Each entry is one line, appended, with a type: `did` (BIL-142: CSV writer + tests), `decided` (refund VAT: origin country (Ana)), `blocked` (Stripe sandbox key missing), `next` (BIL-142: refund rows) ([[2026-12-14 Multiplayer Software Factories]]).
- "Record the answer now: one line, never edited, read by every agent at start. Promoting it to a skill comes later, only if it recurs." ([[2026-12-14 Multiplayer Software Factories]]). See [[Agent Skills]].
- Why not skills or tickets: personal lessons in markdown files and skills are not enough when many people steer the work, it "needs to be more global"; storing decisions with the ticket "feels like the wrong way to me", because tickets are not built for search. He compares it to "your git commit and the log", but for decisions ([[2026-12-14 Multiplayer Software Factories]]).
- It closes the "decide" step of [[Concurrent Delivery]]: the owner decides, "and the ledger remembers" ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-18-00.jpg]]

## Examples

- pstack's Hillclimb playbook logs one row per attempt in `decision.tsv`, with hypothesis, before, after, delta, tests and verdict ([[2026-11-26 pstack Repository Snapshot]]).
- OpenAI's Codex team checks in execution plans with progress and decision logs as part of repository knowledge ([[2026-02-11 OpenAI Harness Engineering]]).
- Implementation notes ([[Thariq Shihipar]], July 2026): "Keep an implementation-notes.md file. If you hit an edge case that forces you to deviate from the plan, pick the conservative option, log it under 'Deviations,' and keep going." The log shows where and why a run left the plan ([[2026-07-06 Field Guide to Fable]]). See [[Finding Your Unknowns]].
- [[WorkOS]]'s TARS (July 2026) creates a decision log with each project at `/kickoff` and posts each logged decision to the project's Slack channel (for example deferring key rotation and migration out of scope for v1), linked from the Notion project home ([[2026-09-27 No That's Not a Software Factory]]).
- The merge record for agent-written changes (Gautam Korlam, Oct 2026): author agent with plan and session linked, the prompting engineer, the exact tested revision, a saved test report, each finding's resolution, a human approver who neither wrote nor prompted it, named overrides with reasons, and proof that the landed revision is the tested one; CI logs expire, so "a pipeline status is state. An audit reads records" ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-18-10.jpg]]
- Decisions as the review surface (Aviator, Nov 2026): decisions come from building with the agent, from agents arguing, and from failed verification; reviewers skim settled ones, settle what agents could not and reopen others; decisions outlive the PR, are reviewed weekly per feature and fed back to agents as tribal knowledge ([[2026-12-04 Fighting Slop Aviator]]).

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-16-16.jpg]]
- [[Linear]] (October 2026): review comments and rejected approaches stay on issues and PRs and are surfaced to the review agent later, e.g. a PR re-adding iconography that had been dropped a year earlier and rejected several times; the distill stage records "rejected approach and why" and "decision recorded with the change" ([[2026-11-09 What Your Coding Agent Can't See in the Code]]).
- Agent traces as the decision record (Nx Polygraph, June 2026): instead of a written log, full session traces are kept and an agent is asked about past decisions by resuming the session ([[2026-06-26 A Genius With Amnesia]]).
- Ref's framing (Matt Dailey): agree the key decisions up front in a shared doc, which then serves as the durable decision log, instead of having "some LLM summarizing" sessions afterwards and "maybe picking the wrong things" ([[2026-08-09 Velocity Sickness]]).

## Related Ideas

- [[Architecture Decision Records]]: a decision log is a per-run trail of every decision point for auditing one piece of agent work ([[2026-11-26 pstack Repository Snapshot]]); an ADR is a curated, permanent record of a few hard-to-reverse design choices ([[2026-11-27 Matt Pocock Skills Repository]]). [[poteto]]'s pstack uses the log form; [[Matt Pocock Skills]] uses ADRs.
- [[Progressive Autonomy]]: an auditable trail is what lets a human trust work done without watching it. Inference: the log is the evidence that supports moving work up the autonomy ladder.
- [[Code Review Agents]]: the cross-vendor review of the trail before hand-back is a review agent applied to the decisions, not only the diff ([[2026-11-26 pstack Repository Snapshot]]).
- [[Context Graphs]]: Foundation Capital argues agents should record decision traces "at decision time, as a first-class record" in systems of record for decisions ([[2026-11-30 Ontology Engineering Research]]). Inference: Debois's team ledger is a small version of that idea, scoped to one team's running work.

## Open Questions

- Scope differs: pstack's log is per run and local by default ([[2026-11-26 pstack Repository Snapshot]]); Debois's ledger is team-wide and read by every agent at start ([[2026-12-14 Multiplayer Software Factories]]). No source says how a team ledger stays small enough to read at every start.
- Debois's own example lands decisions on the ticket (BIL-142's Decisions field) while he argues the ticket is the wrong home; the talk does not say how ticket and ledger sync ([[2026-12-14 Multiplayer Software Factories]]).
- Tension with [[Steve Yegge]] (November 2026): in his factory, agents write every ruling into "this append only record and nobody ever cleans it up", which turns into a garbage dump he must have another model slash ([[2026-11-24 Escape from Trash Mountain]]). pstack's append-only log is audited at the end of each run ([[2026-11-26 pstack Repository Snapshot]]). Inference: an append-only log read as live instructions may be what goes wrong, not the log itself.
