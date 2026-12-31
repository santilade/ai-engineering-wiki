---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]", "[[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]"]
related: ["[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[Addy Osmani Agent Skills]]", "[[Spec-Driven Development]]", "[[Ubiquitous Language]]", "[[Architecture Decision Records]]", "[[Wayfinding]]", "[[Issue Triage]]", "[[Constraint-Driven Development]]", "[[Agent Skills]]", "[[Phase Boundaries]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[Prototyping]]", "[[Spec Frameworks Compared]]", "[[Skill Libraries Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Human-in-the-Loop]]", "[[Claude Code]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-07-06 Field Guide to Fable]]", "[[Finding Your Unknowns]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[Leading Words]]", "[[2026-10-18 Stop Telling Agents How]]", "[[Research Plan Implement]]", "[[Thariq Shihipar]]", "[[Compound Engineering]]", "[[2026-08-20 The Era of Compound Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, alignment]
aliases: [grill-me, grill me, grill-with-docs, interview-me, design tree, design concept, grill session]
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

### Pocock's grill-me in the April 2026 workshop

- The skill text then: "Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the decision tree resolving dependencies one by one. For each question provide your recommended answer. Ask the questions one at a time" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Why: plan mode "would really eagerly try to produce a plan". What he wanted is Frederick P. Brooks's "design concept" (*The Design of Design*), the idea shared by everyone building something together: "I didn't need a plan, I needed to be on the same wavelength as the AI" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- "This is virtually how I start every piece of work with AI": clear context, `/grill-me` plus the brief; the agent explores the codebase in a subagent first ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Sessions can reach 40, 80 or 100 questions, an hour of chat; the conversation itself becomes "an asset of the design concept" and feeds the PRD without clearing context. A meeting transcript with a domain expert can be fed in to grill the assumptions you missed ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Who is in the room: for product questions you, the domain expert and the AI; for implementation questions you, a fellow developer and the AI; for crucial decisions many people, "like a kind of mob programming with AI" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Planning has to stay human-in-the-loop; "someone just said okay, Ralph loop this. But ... I can't loop over this" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Human-in-the-Loop]].
- Tune the skill if it asks too much (add stop points); he avoids [[Claude Code]]'s AskUserQuestion UI because it is "broken in a ton of different ways" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

### Pocock's grill-me in the April 2026 talk

The short talk the day before the workshop covers the same ground; only the differences are listed here ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).

- Spoken text: "Walk down each branch of the design tree ... resolving dependencies between decisions one by one", with the design tree credited to Frederick P. Brooks too. The skill text on screen in the workshop says "decision tree" ([[2026-04-23 Software Fundamentals Matter More Than Ever]], [[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- The design concept "is not an asset, it's not something you can put in a markdown file, it is the invisible sort of theory of what you're building"; grilling "turns the AI into a kind of adversary" until you share it ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- 40, 60 and up to 100 questions; the repository holding the skill had "like 13,000 stars or something" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Output: a PRD, or for a small change issues straight away for the AFK agent ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Against [[Claude Code]]'s plan mode, which "is extremely eager to create an asset" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).

### Grilling as a separate skill for legwork (June 2026 talk)

- Plan mode has two steps, ask clarifying questions and create a plan; in "every single implementation of plan mode I've tried" the questions get too little legwork, because the agent sees the plan as its goal and "eagerly creates the plan" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Pocock's fix is to make the questioning phase its own skill, `grill-with-docs`, and run `to-prd` after it: "we have step one and step two, but the agent only sees one step at a time". Hiding the future steps increases legwork on the current one ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). The later `writing-for-agents` reference calls this splitting "by sequence" ([[2026-11-27 Matt Pocock Skills Repository]]).
- "Grill" is also one of the [[Leading Words]] he and poteto name ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-15-00.jpg]]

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
- [[Thariq Shihipar]] (July 2026) asks Claude to interview him once the direction is set, with context on his stage, for example "prioritize questions that would change the architecture", as one way of [[Finding Your Unknowns]]. He built Claude Code's AskUserQuestion tool: Opus 4 "could call it", Opus 4.5 "could interview you" ("ask me 40 questions about the spec"), and Opus 4.8 and [[Fable]] "could build the interview" as an HTML report with the questions embedded ([[2026-07-06 Field Guide to Fable]]). Matt Pocock (April 2026) finds the same tool's UI "broken in a ton of different ways" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- OpenProse's "auto Pocock" program chains grill me, TDD and Pocock's other skills in one Markdown contract ([[2026-10-18 Stop Telling Agents How]]).
- Kieran Klaassen's `/ce-brainstorm` (June 2026) is tuned to ask "just the right amount of questions": "it's very easy to get 30 questions and feel 'wow, I did so much' … other libraries might over-question" ([[2026-08-20 The Era of Compound Engineering]]).

## Related Ideas

- [[Spec-Driven Development]]: grilling produces the decisions that `to-spec` then records without a new interview ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Ubiquitous Language]]: grill-with-docs writes the glossary during the interview ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Phase Boundaries]]: grilling, spec and tickets stay in one unbroken context window ([[2026-11-27 Matt Pocock Skills Repository]]).
- Two styles differ: Pocock asks the whole frontier of a round at once, numbered ([[2026-11-27 Matt Pocock Skills Repository]]); interview-me flags three or more questions in one message as a red flag ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- [[Stanislav Zmiev]] calls requirements gathering the only part of [[Spec-Driven Development]] still useful on frontier models and recommends `/grill-with-docs` for it ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Open Questions

- One question per message or a numbered round? agent-skills' comparison calls Pocock's grilling "the reference implementation" and interview-me "close in spirit", and describes grilling as "one question at a time" ([[2026-11-23 Addy Osmani Agent Skills Repo]]); the 2026-11-27 Pocock snapshot asks every frontier question in one numbered round ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: the comparison may describe an earlier version of the skill. The April 2026 workshop supports this: its grill-me text says "Ask the questions one at a time" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Why no native question tool? The repository says pickers push toward multiple-choice questions ([[2026-11-27 Matt Pocock Skills Repository]]); in the workshop Pocock says the AskUserQuestion UI is broken ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). Different reasons, same choice.
- "Design tree" or "decision tree"? Pocock says "design tree" in the 23 Apr 2026 talk ([[2026-04-23 Software Fundamentals Matter More Than Ever]]), the workshop's on-screen skill text the next day says "decision tree" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]), and the November 2026 skill maps the subject "as a design tree" ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: the spoken version is a paraphrase; the alias "design tree" on this page is the later wording.
