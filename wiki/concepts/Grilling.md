---
type: concept
created: 2026-11-30
updated: 2026-12-04
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]"]
related: ["[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[Addy Osmani Agent Skills]]", "[[Spec-Driven Development]]", "[[Ubiquitous Language]]", "[[Architecture Decision Records]]", "[[Wayfinding]]", "[[Issue Triage]]", "[[Constraint-Driven Development]]", "[[Agent Skills]]", "[[Phase Boundaries]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[Prototyping]]", "[[Spec Frameworks Compared]]", "[[Skill Libraries Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, alignment]
aliases: [grill-me, grill me, grill-with-docs, interview-me, design tree]
---

An interview loop in which the agent questions the user about a plan, one decision at a time and with a recommended answer for each, until both share the same understanding; only then does work start ([[2026-11-27 Matt Pocock Skills Repository]]). It is [[Matt Pocock]]'s best-known skill and the fix for misalignment ([[2026-10-13 Modern AI Engineering Workbook]]); [[Addy Osmani Agent Skills]] has a close equivalent called interview-me ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Explanation

### Pocock's grilling

- Fixes "The agent didn't do what I want"; the README quotes *The Pragmatic Programmer*: "No-one knows exactly what they want"; use it "every time you want to make a change" ([[2026-11-27 Matt Pocock Skills Repository]]).
- The subject is mapped as a design tree and worked in rounds; each round asks the whole frontier (every decision whose prerequisites are settled), numbered, each with a recommended answer; a question that depends on another open question waits for a later round ([[2026-11-27 Matt Pocock Skills Repository]]).
- Each question is worded so that "yes" accepts the recommended answer ([[2026-11-27 Matt Pocock Skills Repository]]).
- Facts are the agent's job (it dispatches a fresh-context subagent to look them up without blocking the round); decisions are the user's ([[2026-11-27 Matt Pocock Skills Repository]]).
- Done when the frontier is empty; the agent does not act until the user confirms shared understanding; thirteen questions typically land in about three rounds ([[2026-11-27 Matt Pocock Skills Repository]]).
- `grill-me` is stateless and only one line delegating to `grilling`; `grill-with-docs` is stateful and also calls domain-modeling, so the glossary and [[Architecture Decision Records|ADRs]] are written inline; use grill-with-docs whenever a repo is present ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- The word "grill" itself makes the agent interrogate you before building, drawing the precise words out of you or proposing them for confirmation ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Out of scope by design: routing grilling through a native question tool (for example AskUserQuestion), because pickers push toward multiple-choice questions; and a hard cap on questions, even after one issue reported "Codex just asked me 200 questions" ([[2026-11-27 Matt Pocock Skills Repository]]).

### agent-skills' interview-me

- Extracts "what the user actually wants instead of what they think they should want", one question at a time, until about 95% confidence; it triggers on "interview me" and "grill me" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Steps: state a hypothesis with a confidence number, ask one question with a guess attached, listen for want versus should-want, restate the intent, get an explicit yes, end the turn ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- "The user reacts faster to a wrong guess than they generate an answer from scratch"; sometimes guess in a direction the person may reject, to resist sycophancy ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Stop test: "Can I predict the user's reaction to the next three questions I would ask?" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Restate template: Outcome, User, Why now, Success, Constraint, Out of scope; "Half of misalignment is silent disagreement about what is not being built" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- "Whatever you think is best" and "Sounds good" are not a yes: "'Whatever you think' is delegation, not decision" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Red flags: three or more questions in one message ("batching, not interviewing"), a question with no hypothesis ("surveying, not committing"); "Listing options widens the search; asking narrows it" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Never used in CI or autonomous loops; there the agent reports a blocker instead ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Examples

- Grilling runs inside Pocock's triage, wayfinder and improve-codebase-architecture skills ([[2026-11-27 Matt Pocock Skills Repository]]); see [[Issue Triage]] and [[Wayfinding]].
- `to-questionnaire` inverts it: grill the user about the message to send (recipient, what is needed back), not about the subject ([[2026-11-27 Matt Pocock Skills Repository]]).
- agent-skills' constraint-driven-development reuses the one-question discipline, but every question carries a default ([[2026-11-23 Addy Osmani Agent Skills Repo]]); see [[Constraint-Driven Development]].
- The workbook puts a grilling skill plus a spec-synthesis skill (`to-spec`) with agreed test seams in week 2 of a new skills repo: "alignment before code" ([[2026-10-13 Modern AI Engineering Workbook]]).
- poteto and Pocock describe combining grill-me with Pocock's docs skill ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Related Ideas

- [[Spec-Driven Development]]: grilling produces the decisions that `to-spec` then records without a new interview ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Ubiquitous Language]]: grill-with-docs writes the glossary during the interview ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Phase Boundaries]]: grilling, spec and tickets stay in one unbroken context window ([[2026-11-27 Matt Pocock Skills Repository]]).
- Two styles differ: Pocock asks the whole frontier of a round at once, numbered ([[2026-11-27 Matt Pocock Skills Repository]]); interview-me flags three or more questions in one message as a red flag ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- [[Stanislav Zmiev]] calls requirements gathering the only part of [[Spec-Driven Development]] still useful on frontier models and recommends `/grill-with-docs` for it ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Open Questions

- One question per message or a numbered round? agent-skills' comparison calls Pocock's grilling "the reference implementation" and interview-me "close in spirit", and describes grilling as "one question at a time" ([[2026-11-23 Addy Osmani Agent Skills Repo]]); the 2026-11-27 Pocock snapshot asks every frontier question in one numbered round ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: the comparison may describe an earlier version of the skill.
