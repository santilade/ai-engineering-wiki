---
type: concept
created: 2026-11-30
updated: 2026-12-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-21-44.jpg]]"]
related: ["[[Sampled Review]]", "[[Progressive Autonomy]]", "[[Agent Verification]]", "[[Formal Verification]]", "[[Architecture Decision Records]]", "[[Doubt-Driven Development]]", "[[Human-in-the-Loop]]", "[[Agent Permissions]]", "[[Dark Factory]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[poteto]]", "[[Matt Pocock]]", "[[TLA+]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Phase Boundaries]]", "[[Software Factory]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[12-Factor Factories]]", "[[Dex Horthy]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Concurrent Delivery]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, autonomy]
aliases: [One-Way Door, Two-Way Door, Door Type, Blast Radius, Merge Danger, Reversible vs Irreversible Decisions, Risk-Based Review, Route by Risk]
---

A two-way door is a change or action that is cheap to walk back; a one-way door cannot be walked back (data loss, force-push, a message sent). Agent workflows use the door type, often with blast radius, to decide when an agent may proceed alone and how much review a change needs.

## Explanation

- [[Matt Pocock Skills|Pocock's]] `pr` skill has a Merge Danger section: "Door: one-way or two-way" plus "Blast Radius" in one word; cheap rollback means lower risk; destructive or hard-to-reverse changes are one-way ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock's ADR gate ("hard to reverse") uses the same idea ([[2026-11-27 Matt Pocock Skills Repository]]).
- In the skill-pack talk, anything irreversible gets the heaviest ceremony: full review, doubt-driven development, security hardening ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[pstack]] "Never Block on the Human": proceed, then present; reversible actions (write code, edit notes, split tasks) proceed; irreversible ones (force-push, delete production data, send external messages) need confirmation; "a wrong decision usually costs less than blocking" ([[2026-11-26 pstack Repository Snapshot]]).
- poteto-mode always pauses for force-push to shared branches, deploys, data deletion and customer messages ([[2026-11-26 pstack Repository Snapshot]]).

### Verification turns one-way doors into two-way doors

- Pocock raised medical, legal and financial software, where many PRs may be one-way doors ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[poteto]]: where work is verifiable you know before merging, so a one-way door behaves like a two-way one; where it is hard to verify, reaching autopilot is very hard and nobody has the answer ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Software engineering is verifiable in many cases but not all; mathematics in parts (proofs) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Prediction: agent-oriented languages such as Bend that marry programming with proofs (formerly separate languages like Lean or [[TLA+]]); "If the code compiles and the proof shows it is correct", why not merge ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Examples

- pstack `/figure-it-out`: one-way doors and high blast radius get more rigour; one-way-door design decisions run `/architect` ([[2026-11-26 pstack Repository Snapshot]]).
- pstack worktree cleanup: removing a clean worktree is recoverable from its branch, uncommitted work is not, so work-in-progress worktrees pause ([[2026-11-26 pstack Repository Snapshot]]).
- pstack `opening-a-pr` requires `## Blast Radius` and `## Verification` headings and prefers five narrow PRs over one large ([[2026-10-13 Modern AI Engineering Workbook]]).
- Checklist from the Michelin report: decide per area whether PRs are one-way or two-way and whether verification can convert them ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Dex Horthy]]'s "expected pain = P(you'll have to change it) × how painful the change is": no argument with the model about the colour of a button, but care with database schemas, which are hard to change later ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[12-Factor Factories]].
- [[Patrick Debois]]'s "Spend people's review where the risk is": ask "what is the worst thing that can happen?" (a blog down vs taking down the bank). Four parts: make it less likely (tests, policy checks, tests the agent can't edit), verify the outcome (boot the app; evidence linked to intent), route by risk, and make wrong cheap (feature flags, cells, canary and auto-rollback, find the culprit and revert) ([[2026-12-14 Multiplayer Software Factories]]).
  - Route by risk: "the factory routes every change; a person approves only critical": low ships (copy, docs, test-only), medium goes to a canary (an endpoint), high gets more verification (refund rows), critical waits for a person (auth, payment flows) ([[2026-12-14 Multiplayer Software Factories]]).
  - Risk can often be read from the folder touched (docs vs authentication) and from code owners; recovery is a design choice too, if the architecture can restore data or a user's state ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-21-44.jpg]]

## Related Ideas

- [[Sampled Review]]: reversibility decides whether review after merge is safe. pstack and Pocock both tie review depth to blast radius and door type because of the objection that sampling misses one catastrophic change ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Progressive Autonomy]]: autonomy grows on two-way doors first; one-way doors keep a human.
- [[Human-in-the-Loop]] and [[Agent Permissions]]: where the pause for irreversible actions is enforced.
- [[Agent Verification]] and [[Formal Verification]] are the tools that convert one-way doors.
- [[Architecture Decision Records]] record the hard-to-reverse decisions.
