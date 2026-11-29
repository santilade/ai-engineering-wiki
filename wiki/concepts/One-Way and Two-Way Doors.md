---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-08-own-your-control-flow]]"]
related: ["[[Sampled Review]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Doubt-Driven Development]]", "[[Ubiquitous Language]]", "[[poteto]]", "[[Matt Pocock]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Kitchen Project]]", "[[Progressive Autonomy]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-25 Software Factory Deck]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, risk, autonomy, code-review]
aliases: [Door, Blast Radius, reversibility]
---
A two-way door is a change that can be merged and cheaply reverted; a one-way door cannot be undone. The sources use the split to decide how much review, approval or doubt a change needs, and poteto adds that strong verification can make a one-way door behave like a two-way one.

## Explanation

- poteto: strong verification turns one-way doors into two-way doors. Where verification is weak (medical, legal, financial) nobody has the answer yet ([[2026-10-13 Michelin Kitchen Not Software Factory#Review by sampling, doors, verifiability]]). Proofs and agent-oriented languages (Bend; Lean, TLA+) are named as a route to verifiability ([[2026-10-13 Michelin Kitchen Not Software Factory#Review by sampling, doors, verifiability]]).
- Pocock's `/pr` template requires Door and Blast Radius lines ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]), so cheap-to-revert changes get less review ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). The workbook's first week ends with a PR-body skill carrying Door, Blast Radius and Evidence ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).

### How each source uses reversibility

- **Review depth.** In the kitchen POC (as of 2026-10-16), the vault owner's MR description carries Door and Blast radius, and reversibility is one of the three risk-score axes; any axis at 3 means full review ([[2026-10-16 AI Kitchen Operating Model#Risk score]]). The Stage 3 design (2026-11-14) proposes always sending hard-to-revert changes with weak evidence to a person ([[2026-11-14 Stage 3 Factory Design#Policy]]).
- **When to ask.** pstack lets reversible work proceed without asking and pauses only for force-push to shared branches, deploys, data deletion and customer messages ([[2026-11-26 pstack Repo#poteto-mode router]]). Osmani's `/build auto` stops on irreversible steps ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]).
- **When to doubt.** Osmani's doubt-driven development counts irreversible changes as non-trivial claims that need an adversarial reviewer ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (context, doubt, build)]]).
- **When to record.** Pocock's domain-modeling writes an ADR only if a decision is hard to reverse, surprising, and a real trade-off ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- **Approvals as asks.** In the kitchen POC (as of 2026-11-28), approvals are guard asks in the person's session (`plan approve`, `plan slice done`, `git branch -D` on another branch, `mr rerequest --extra-round`), and each ask says what the command does, what it changes and whether it can be undone ([[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]).
- **Scope lane.** In ai-code-review (as of 2026-11-25 and 2026-11-26), the scope lane runs once per MR on the change shape, with the door kind of each file row, no diff and no tools, posts at most one finding above minor, and its verifier judges facts only; the vault owner keeps it because it teaches smaller MRs (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Scope Lane on the Change Shape]]).
- **Break the loop for approval.** [[12-Factor Agents]] lets low-stakes intents (fetch data) continue the loop and breaks it to wait for human approval on high-stakes ones (production deploys, creating issues) ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).

## Related Ideas

- [[Sampled Review]]: two-way doors are the first candidates for sampling.
- [[Agent Verification]]: the lever that converts one-way doors into two-way doors.
- [[Doubt-Driven Development]], [[Code Review Agents]].
