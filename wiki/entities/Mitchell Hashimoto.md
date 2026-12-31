---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]"]
related: ["[[Harness Engineering]]", "[[Encode Lessons in Structure]]", "[[Agent Instruction Files]]", "[[Agent Verification]]", "[[Claude Code]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Feedback Loops]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[Taste]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, people]
aliases: [mitchellh, Hashimoto]
---

Mitchell Hashimoto is a software engineer (Ghostty) whose post "My AI Adoption Journey" (2026-02-05) describes six steps of adopting coding agents and uses the name "harness engineering" for fixing each agent mistake so it never happens again ([[2026-02-05 My AI Adoption Journey]]).

## Details

- Six steps: drop the chatbot; reproduce your own work with an agent; start end-of-day agents; outsource the slam dunks; engineer the harness; always have an agent running ([[2026-02-05 My AI Adoption Journey]]).
- Defines harness engineering as: whenever an agent makes a mistake, take the time to engineer a solution so the agent never makes that mistake again. Two forms: better implicit prompting (AGENTS.md) and programmed tools (scripts), usually paired ([[2026-02-05 My AI Adoption Journey]]).
- In Ghostty, each AGENTS.md line answers one bad agent behavior, and the lines almost completely resolved those behaviors ([[2026-02-05 My AI Adoption Journey]]).
- Lessons from redoing past commits with an agent: split sessions into clear tasks; separate planning from execution for vague requests; give the agent a way to verify its work ([[2026-02-05 My AI Adoption Journey]]).
- Practice: runs one agent, not many; a background agent about 10-20% of a working day; no all-night loops; turns off agent notifications so the human controls context switches ([[2026-02-05 My AI Adoption Journey]]).
- Was unsure "harness engineering" is an industry-accepted term; has no financial stake in AI companies; worries about skill formation in junior engineers ([[2026-02-05 My AI Adoption Journey]]).

- Defined taste in a tweet (26 Jun 2026) that [[Addy Osmani]] showed at World's Fair: "the ability to consistently make high-quality qualitative judgments where no objective metric exists"; taste is "hard to create, but its result is very easy to copy" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Taste]].
- His post on what he would do if he ran GitHub (serve agentic users first, evolve for inference at scale) is cited by Madison Faulkner (NEA) as support for replacing CI/CD for agents (May 2026) ([[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]).

## Relationships

- Early user of the name [[Harness Engineering]]; the post is a primary source for [[Encode Lessons in Structure]], [[Agent Instruction Files]] and [[Agent Verification]] ([[2026-02-05 My AI Adoption Journey]]).
- Used [[Claude Code]] when reproducing past work ([[2026-02-05 My AI Adoption Journey]]).
- See also: [[Steve Yegge]].

## Open Questions

- The workbook credits Ryan Lopopolo of OpenAI (2026-02-11) with coining "harness engineering", but this post (2026-02-05) uses the term six days earlier ([[2026-10-13 Modern AI Engineering Workbook]], [[2026-02-05 My AI Adoption Journey]]).
