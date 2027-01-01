---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Matt Pocock]]", "[[poteto]]", "[[Anthropic]]", "[[Agent Verification]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Anti-Rationalization Tables]]", "[[Progressive Disclosure]]", "[[Context Engineering]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Answerability]]", "[[Taste]]", "[[Cognitive Debt]]", "[[Human-in-the-Loop]]", "[[Inner Loop and Outer Loop]]", "[[Loop Engineering]]", "[[Mitchell Hashimoto]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Sonar]]", "[[Claude Code]]", "[[Dex Horthy]]", "[[Agent Readiness]]", "[[Dark Factory]]", "[[Long-Running Agents]]", "[[Product Engineer]]", "[[Software Factory]]", "[[Theory of Constraints]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, person]
aliases: [addyosmani, Addy]
---

Software engineer who created the open-source agent-skills pack ([[Addy Osmani Agent Skills]]), a set of engineering workflow skills for AI coding agents ([[2026-11-23 Addy Osmani Agent Skills Repo]]). A secondary talk describes them as a long-time Google engineer who recently moved to [[Anthropic]] ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]); his July 2026 World's Fair closing keynote is credited to Anthropic, and argues that the engineer's lasting job is [[Answerability]] for agent work ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). By October 2026 he is a Member of Technical Staff at Anthropic, working on the Claude Code developer experience ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).

## Details

- Owner of the GitHub repository `addyosmani/agent-skills`; the listed collaborators are Federico Bartoli and Joan León; the pack is MIT-licensed ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The `CONSTRAINTS.md` example in the constraint-driven-development skill names "@addy" as reviewer and exception owner ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Wrote an article on the pack's eleven core philosophies (process not prose, anti-rationalization, verification not optional, the person is the orchestrator, measure the skills, and others) ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- The pack draws on Google's engineering culture: *Software Engineering at Google* and Google's eng-practices guide (Hyrum's Law, the Beyonce Rule, Chesterton's Fence, trunk-based development, code as liability) ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- A talk describes Osmani as one of the most respected engineers at Google "for well over a decade", author of *Learning JavaScript Design Patterns*, and lead of Chrome developer experience and web performance work (Lighthouse, Core Web Vitals) ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- The same talk says Osmani "recently just moved to Anthropic", that the repo has about 100,000 stars, and calls the pack "basically Google's engineering book" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Quoted on why agents need browser access: without Chrome DevTools MCP, agents were "programming with a blindfold on" ([[2026-10-13 Modern AI Engineering Workbook]]).

### World's Fair closing keynote (July 2026)

- The video title reads "Addy Osmani, Anthropic"; the stream's lower third reads "Former Director of Google Cloud AI/Gemini" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- Thesis: "The engineer of the future will choose what is worth doing, then own the evidence, understanding and verdict for work increasingly automated by agents"; close: "Build the factories, keep the lights on, own the verdict" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Answerability]].
- Frameworks introduced: alpha and decay ("the half life of an edge is a release; the half life of a signature is a career"), see [[Taste]]; three risks (cognitive debt, cognitive surrender, orchestration tax), see [[Cognitive Debt]] and [[Human-in-the-Loop]]; the seven-rung agency ladder (Flag to Discern); the loop boundary (agents own the capability inner loop, engineers the accountability outer loop), see [[Inner Loop and Outer Loop]]; "Explain it or don't ship it" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- His loop-engineering slide cites his own post at addyosmani.com/blog/loop-engineering (not in raw/) ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Loop Engineering]].

### Sonar leadership session (October 2026)

- At AI Engineer New York (14 Oct 2026) the title slide lists him as "Member of Technical Staff, Anthropic", in a conversation with Manish Kapur of [[Sonar]]; Kapur says Osmani was at Google about 14 years. Osmani says he is responsible for the developer experience of building with Claude Code ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- His definition, quoted from his July 2026 article "Software Factories, Light and Dark" (not in raw/): "A software factory is harnessing loops at scale." A lights-on factory keeps a person's judgment and taste in the loop; in a dark factory the person moves to intent and handles only exceptions. "The more that the agents are able to generate verification and give you confidence, the more that you can get to that place where you go dark"; by the end of 2027 he expects "light factories with some dark corners" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). See [[Dark Factory]].
- He describes Anthropic's review workflow for its 30,000 changes a day: Claude's first-pass review tries the change like a real user, hooks run on edits, taste is codified in `CLAUDE.md` and `AGENTS.md`, and people check the agent's verification evidence ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). See [[Code Review Agents]], [[Agent Verification]].
- He favors labeling agent-written PRs, while the person who started the run stays "on the hook" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). See [[Answerability]].

- [[Dex Horthy]] opens his World's Fair keynote (July 2026) with Osmani's post "Loop Engineering" ("replacing yourself as the person who prompts the agent") as the narrative he argues against, and quotes him verbatim on vibe coding: "A developer vibe coding a side project a dozen people will ever run, and a team keeping a 10-year-old enterprise system alive for another quarter share almost no constraints worth naming" (01:02, 07:30) ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]).

## Relationships

- Author of [[Addy Osmani Agent Skills]], which the talk compares with [[Matt Pocock Skills]] and [[pstack]] by [[poteto]] ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- The verification quote ties Osmani to [[Agent Verification]] practice ([[2026-10-13 Modern AI Engineering Workbook]]).
- See also: [[Claude Code]], [[Dex Horthy]], [[Agent Readiness]], [[Long-Running Agents]], [[Product Engineer]], [[Software Factory]], [[Theory of Constraints]].

## Open Questions

- The move to Anthropic, the ~100,000 stars and the Google career details come from one secondary, auto-transcribed talk only; the primary repo snapshot does not state them ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). The July 2026 keynote's title now supports the Anthropic affiliation, and its lower third ("Former Director of Google Cloud AI/Gemini") the Google career; the exact Google role differs from the "Chrome developer experience" description in the secondary talk, and both may be true at different times ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). The October 2026 session's slide ("Member of Technical Staff, Anthropic") and Kapur's "recently joined Anthropic" after about 14 years at Google now confirm the move first-hand ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- Lights off? In July 2026 his factory slide said "lights off fails here" and kept a human verdict before production ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]); in October 2026 he treats light and dark as a spectrum teams move along as agents generate more verification, and expects "light factories with some dark corners" by the end of 2027 ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). Both kept. Inference: he may reject a fully dark factory while accepting dark parts.
