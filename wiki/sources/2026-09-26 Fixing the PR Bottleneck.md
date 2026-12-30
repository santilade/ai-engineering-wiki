---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-03-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-05-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-06-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-06-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-07-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-08-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-09-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-09-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-10-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-10-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-11-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-13-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-19-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-19-36.jpg]]"]
related: ["[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Agent Instruction Files]]", "[[Software Factory]]", "[[Forward Pressure and Back Pressure]]", "[[AI Slop]]", "[[Test-Driven Development]]", "[[Reward Hacking]]", "[[Deep Modules]]", "[[Code Review Agents]]", "[[Phase Boundaries]]", "[[One-Way and Two-Way Doors]]", "[[Sampled Review]]", "[[Multimodal Code Review]]", "[[Retrospective Loop]]", "[[Encode Lessons in Structure]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-08-12 show-me Skill Post]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[Theory of Constraints]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[2026-09-11 Building Ambitious Software]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, coding-agents, agent-skills, testing, talk]
aliases: [Fixing the PR Bottleneck, Pocock AI Engineer Paris 2026, Pocock PR Bottleneck Talk]
---

A 22-minute talk by [[Matt Pocock]] (AI Hero) at AI Engineer Paris 2026, in the Coding Agents & Software Factories track (posted 26 Sep 2026 by the AI Engineer channel). Agents make opening PRs trivial, so human review becomes the bottleneck. His fix is to raise code quality before the PR reaches a person, with three "brakes" in layers: automated checks, automated review, and human review. Each brake comes with one of his skills (`improve-codebase-architecture`, `codebase-design`, `code-review`, and the new `pr` and `retro`) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). Video: https://www.youtube.com/watch?v=LlgiOCmFG_w

This is the primary source for the talk that the [[2026-10-13 Modern AI Engineering Workbook|workbook]] reported second-hand ("AI Engineer talk, reported 26 Sep 2026"). It sits between the [[2026-04-24 Full Walkthrough Workflow for AI Coding|April 2026 workshop]] and the [[2026-11-27 Matt Pocock Skills Repository|November 2026 repository snapshot]], and it dates several changes in his method (see Open Questions).

## Key Points

### The factory needs brakes

- Before AI, organizations already had "huge numbers of PRs just laying around that no one's bothered to review"; agents have made that much worse (00:06) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- A [[Software Factory|software factory]] is "primarily something where instead of the human initiating all of this work ... some of the initiation is going to be done by agents". Examples: a classifier that turns an incoming report into a fix or a reproduction, or PlanetScale query reports on slow database queries triggering another part of the factory. "All of this is not humans triggering it, it's ... deterministic code triggering it" (01:10–01:58) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). The captions skip from 01:10 to 01:58 (the description warns of bad audio in the first two minutes).
- These triggers "accelerate your software factory ... But then you need brakes". "If you just have permanent acceleration ... you're going to end up with a slop cannon": slop PRs nobody can review (01:58–02:49) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[AI Slop]] and [[Forward Pressure and Back Pressure]].
- Brakes slow things down and raise quality, so the codebase "doesn't turn into a software entropy nightmare, because code is the environment your agent operates in. And if you have bad code in your code base, that is going to beget more bad code" (02:20–02:49). The description calls this agent experience (AX), which "deserves the same rigor that developer experience (DX) got" ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- The three brakes form a layer cake: **automated checks** (deterministic linting, tests, type checking, code-quality metrics, which "all work the same every time"); **automated review** (agents look for what the tests missed and at the structure of the codebase); **human review**. The goal: "make human review faster by leaning on those first two phases" (02:49–03:45) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). [Check at the source](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=169s).
- First principle, "Stop the slop" (slide: "Higher code quality = faster human review"): better code means fewer interventions in human review (03:55; frame 00:03:54) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-03-54.jpg]]

### Automated checks are cheap, but they lie

- Checks cost only CPU cycles, not tokens or human effort; the tokens spent fixing a bug a test caught are "pretty well spent". So you can "layer on loads and loads" of checks, and most teams use too few or use them without imagination (04:11–04:38) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- "But, checks can lie. Does a green CI mean that the code is ready for merge? No, it does not." Automated review and human review are "lie detectors" for the checks (04:38–05:05) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Test-Driven Development]].
- **Tautological tests** reassert the implementation. "Opus 5 got addicted to these. I don't quite understand why." The example: `export const X_POST_CHARACTER_LIMIT = 280;` tested by expecting the constant to be 280, "real code ... that I found my agents doing" (05:05–05:54; frame 00:05:54) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- They are **structure-sensitive**, slide: "A test that knows too much about the internal workings of the system": you cannot change or even rename the constant without a test failing (06:04; frame 00:06:04) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- A worse example: a test for "pitch detail page section order" that does not render anything; it reads the route file `_app.pitches.$pitchId.tsx` as text with `fs.readFileSync` and expects the index of `title="Videos"` to be greater than the index of `>Content Plan<`. Changing how the source looks breaks it (06:29–07:11; frame 00:06:34) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- **Tests that cannot fail**, familiar to anyone who has "abused mocking": `useAudioBoost` uses the DOM's AudioContext API, and the test stubs it with `vi.stubGlobal("AudioContext", ...)` and fake methods. AudioContext has complicated error modes, so the tests can never hit them and the errors show up in production (07:11–07:55; frame 00:07:28) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- These are written in good faith: "the AI isn't trying to write bad tests here. It's just taking our instructions and writing tests that are too tied into the structure instead of actually executing code". The question becomes how to make checks harder to cheat, which raises the quality bar (07:55–08:25) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Reward Hacking]] for the bad-faith version.

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-05-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-06-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-07-28.jpg]]

### Design your way out: deep modules

- "You can actually design your way out of these bad checks." Good design means [[Deep Modules|deep modules]], "modules that hide complex behavior behind simple interfaces", John Ousterhout's idea from *A Philosophy of Software Design*. Module A has a large implementation behind a tiny interface; module B has a large interface of functions that each do little (08:25–08:52; frame 00:08:52) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- Slide: "Deeper Modules = Fewer Structure-Sensitive Tests". With more implementation hidden behind the interface, tests at the interface are better; "your job here is to force the agents to use that little interface instead of reaching into the implementation" (09:10; frame 00:09:10) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- `/improve-codebase-architecture` ("Finds opportunities to restructure your codebase into deep modules"): "the weirdest vibe coded ... the crappiest code base ... you can run this skill on it and it will make it better". It writes an HTML document of deepening opportunities with before and after diagrams (09:33–10:13; frames 00:09:40, 00:10:12) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- The report on screen (course-video-manager, 18 Sep 2026, "scoped to the Learning Goal / Beat / Course View Display Settings / Section Workbench hot spot (last ~40 commits)", legend module, seam, leak, deep module): "Give Course View Display Settings a predicate module instead of three inline copies", rated STRONG. Before: three components (`section-card.tsx`, `sortable-lesson-item.tsx`, `course-view-components.tsx`) each re-derive visibility, marked as leaks. After: all three call `visibility-predicates.ts` (`canShowDependencySpine()`, `canShowLessonTypeIcon()`, `canShowLessonTypeFilter()`) (frame 00:10:12) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- The candidate's write-up: Problem, "the same compound visibility expression is hand-rolled at three call sites with no shared name, and none of them is unit tested"; Solution, pure functions over `ResolvedVisibility`; Locality ("the gating rule lives in one module, testable without mounting three components"); Leverage ("one interface, three call sites"); and the deletion test (frame 00:10:28) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- A shared vocabulary: structuring advice comes in "20 different approaches and they're all going to be called DDD", so his `codebase-design` skill defines locality, leverage and seam ("I was using seams before they were cool"). Locality is how well the code that changes together sits together; leverage is the value a caller gets from calling a simple interface of a deep module. "Both of those are very good in code bases and good for agents, too" (10:13–10:56) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-09-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-10-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-10-28.jpg]]

### Automated review: keep standards out of the implementer

- "Most people get this wrong ... don't put coding standards in your implementer agent." In one context window the implementer must explore, change files and keep budget for debugging against the automated checks; adding coding standards makes it "perform worse". "Implementation is overloaded. That's the mental model" (11:30–12:23; frame 00:11:30) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Phase Boundaries]].
- His `code-review` skill receives a diff, reads a coding-standards file in the repo that you write and customize, checks the code against it, and runs in a subagent with its own context window and budget. It explores a little for wider context, but does no implementation and no debugging: "while implementation is overloaded, review is actually underloaded", so "you can pile in a bunch of coding standards" (12:31–13:28; frame 00:13:28) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Code Review Agents]]. [Check at the source](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=751s).
- Two-part process: implement ("make it work"), then code review ("make it good", impose the standards). "For ... the retro developers among us, this is essentially a red-green-refactor approach": one context window for red-green, another for refactor (13:29–14:00) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Test-Driven Development]].
- So standards do not go in global scope or AGENTS.md, where "they sort of drown out your implementer. It may read them, it may not". They go in `CODING_STANDARDS.md`, read only by the review agent (14:00) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Agent Instruction Files]].
- "Don't outsource automated review. Build your own." Many teams use third-party reviewers (Cursor Bugbot, CodeRabbit). His attempts at a generic review skill were either too general (false positives irrelevant to your case) or too specific ("find all the TypeScript stuff", useless to Rust teams). Build coding standards over time and share them across the team; docs "sitting around that no one reads" belong here (14:26–15:20) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- "The reviewer should commit." A reviewer that only comments on the PR "is providing more work for the human reviewer", who must read verbose comments and decide on each. A reviewer that makes the fixes hands the human "a really nice artifact"; it comments only when it has questions (15:20–16:07) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- "Stop trying to one-shot good code. Stop trying to make the implementer agent the only thing ... I'm going to force it to be amazing" (15:59–16:19) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-11-30.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-13-28.jpg]]

### Human review: the `pr` skill

- A new `pr` skill, "currently in progress, but I'll be releasing it soon", builds "a human-friendly PR". He had not "quite figured out what the state of the art is", so the skill steals "all the best ideas that everyone's got" (16:19–17:14) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- Principle 1, "some reviews are more important than others". Classify the PR with the AWS terms [[One-Way and Two-Way Doors|one-way or two-way door]]: most PRs are two-way doors you can merge and pull back, "the glorious benefit of being a software engineer as opposed to a civil engineer". But a simple change that "accidentally blasts out an email to 60,000 people", expensive migrations or data loss are one-way doors: "Review the hell out of that PR" (17:14–18:10) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). [Check at the source](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1034s).
- Add blast radius: "What can go wrong? And if things do go wrong, how bad is it?" Every PR ends with a merge-danger summary; for a two-way door with a localized blast radius, "I don't need to pay that much attention ... I'm just going to sort of review it a little" (18:10–18:36) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Sampled Review]].
- Principle 2, understand what the PR does. The best device he found is pseudocode, with thanks to the `show-me` skill "from the [HumanLayer] skills repo by [Dex Horthy]", which "dispenses with most text and shows things to you in images and diagrams": Mermaid and UML sequence diagrams, and simple views like a CLI command list where the new `clip restore <id>` and two new flags stand out (18:40–19:32; frame 00:19:22) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Multimodal Code Review]] and [[2026-08-12 show-me Skill Post]].
- The example summary: "Clip was the one noun with a soft-delete and no way back"; every sibling noun either had no archive round trip or exposed an `--archived` list view without restore; the PR adds `clip list --video <id> [--archived]`, `clip get [--archived]` and `clip restore <id>` ("NEW: undo delete, idempotent") (frame 00:19:22) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- Slide: "Make understanding the 'why' as fast as possible" (19:36; frame 00:19:36) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-19-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-19-36.jpg]]

### Review the system, not only the code: `retro`

- Principle 3: teams now collaborate on the same skill and steering files, "building an environment for our agents to operate in together". "When you do a human review, you're not just reviewing the code, you're reviewing the system that creates it ... you never want to write the same comment twice" or catch the agent making the same mistake in two PRs (19:36–20:31) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Encode Lessons in Structure]].
- The mechanism is a new `retro` skill. Input: a single agent session, a PR plus its session, or "all of the PRs that we've done over the last week, all of the reviews". It "will suggest automated checks and coding standards to make the next one better": by doing human review "you're making the quality of the next human review higher" (20:36–21:03) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]). See [[Retrospective Loop]].
- It also checks navigation pointers (how easily did the agent find its information; can a pointer in AGENTS.md help?), tool economy (could tools in the session be more token-efficient; "amazing how many things this catches", since these are hard to debug from outside), and bloat (bloated steering files or skills behind bad results) (21:03–21:56) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).

### Close

- Summary: layer up automated checks and automated review, and make human review "as painless, as simple, and as kind of optional as we need it to. You really don't need to review every single two-way door. Every single one-way door you do" (21:56–22:23) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).
- The skills are at aihero.dev/skills (Inference), with version 1.3 "shipping this week" (22:23) ([[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]).

## Entities

- [[Matt Pocock]]: speaker; AI Hero.
- [[Matt Pocock Skills]]: the skills shown (`improve-codebase-architecture`, `codebase-design`, `code-review`, `pr`, `retro`), version 1.3.
- [[Dex Horthy]] and [[HumanLayer]]: the `show-me` skill behind the `pr` summary visuals.
- [[Agent Instruction Files]]: AGENTS.md, which should not hold coding standards.
- Mentioned in passing: PlanetScale (query reports as a factory trigger), Cursor Bugbot and CodeRabbit (third-party reviewers), John Ousterhout (*A Philosophy of Software Design*), AWS (one-way and two-way doors), Opus 5.

## Concepts

- [[Software Factory]], [[Forward Pressure and Back Pressure]], [[AI Slop]]: triggers accelerate, brakes keep quality; the slop cannon.
- [[Test-Driven Development]] and [[Reward Hacking]]: checks that lie (tautological, structure-sensitive, cannot fail), written in good faith.
- [[Deep Modules]]: deeper modules mean fewer structure-sensitive tests; locality, leverage, seam.
- [[Code Review Agents]] and [[Phase Boundaries]]: implementation is overloaded, review is underloaded; the reviewer commits.
- [[One-Way and Two-Way Doors]] and [[Sampled Review]]: merge danger decides how much a person reviews.
- [[Multimodal Code Review]]: pseudocode and diagrams in the PR body.
- [[Retrospective Loop]] and [[Encode Lessons in Structure]]: review the system that writes the code.

## Notable Quotes

- "If you just have permanent acceleration pushing stuff through your factory, you're going to end up with a slop cannon." (02:20)
- "Code is the environment your agent operates in. And if you have bad code in your code base, that is going to beget more bad code." (02:49)
- "Checks can lie. Does a green CI mean that the code is ready for merge? No, it does not." (04:38)
- "Don't put coding standards in your implementer agent." (11:30)
- "While implementation is overloaded, review is actually underloaded." (12:57)
- "Don't outsource automated review. Build your own." (14:59)
- "The reviewer should commit. It should make fixes." (15:40)
- "When you do a human review, you're not just reviewing the code, you're reviewing the system that creates it." (20:05)
- "You really don't need to review every single two-way door. Every single one-way door you do." (21:56)

## Transcript Corrections

- 01:58 "Planet Scale" → "PlanetScale" (context: query reports on slow database queries)
- 05:31 "X post character limits" → `X_POST_CHARACTER_LIMIT` (frame 00:05:54)
- 07:11 "use audio boost function" → `useAudioBoost` (Inference: context and frame 00:07:28, which shows `...Boost(video, boostDb)` partly hidden by the speaker)
- 07:28 "audio context API" → AudioContext API (frame 00:07:28: `vi.stubGlobal("AudioContext", ...)`)
- 08:25 "the philosophy of software design" → *A Philosophy of Software Design* (wiki page Deep Modules)
- 09:40 skill name → `/improve-codebase-architecture` (frame 00:09:40)
- 09:52 "course video manager" (on screen) → course-video-manager (frame 00:10:12)
- 14:00 "agents.md" → AGENTS.md (wiki page Agent Instruction Files)
- 14:00 "coding standards.md", 12:31 "a file ... called coding standards" → `CODING_STANDARDS.md` (Inference: the workbook and the repository snapshot use this file name)
- 14:26 "cursor bug bot" → Cursor Bugbot (wiki pages Code Review Agents, Cursor)
- 14:26 "code rabbit" → CodeRabbit (context: third-party review service)
- 18:40 "Dex Hadley" → Dex Horthy (VOCABULARY.md; wiki page; the skills repository credits Horthy for `show-me`)
- 18:40 "the human layer skills repo" → the HumanLayer skills repo (VOCABULARY.md)
- 18:40 "show me skill" → `show-me` skill (wiki page 2026-08-12 show-me Skill Post)
- 22:23 "I'm here at dot dev {slash} skills" → aihero.dev/skills (Inference: the description links aihero.dev)

## Open Questions

- Unclear at 01:10: "a classifier like Jeff [?] come in and say, 'Okay, let's turn that into a fix or turn that into a reproduction'". The captions also drop 01:10 to 01:58, so the full list of factory triggers is missing.
- Does Pocock's reviewer commit or report? Here (Sep 2026) the `code-review` skill is one subagent that reads the standards file, and "the reviewer should commit" fixes. The 2026-11-27 snapshot's `code-review` runs two parallel subagents (Standards and Spec) and reports findings side by side ([[2026-11-27 Matt Pocock Skills Repository]]). The workbook's summary of this talk says the reviewer commits fixes ([[2026-10-13 Modern AI Engineering Workbook]]). Inference: the skill changed shape between the talk and the snapshot, or the committing happens in the caller (`implement`, the factory's rework task) rather than in `code-review` itself.
- Where coding standards live, by date: April 2026, the implementer pulls them and the reviewer gets them pushed ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]); here, keep them out of the implementer and out of AGENTS.md, in `CODING_STANDARDS.md` for the reviewer only; November 2026, `retro` adds that mechanical rules become deterministic checks and `CODING_STANDARDS.md` holds only judgement calls ([[2026-11-27 Matt Pocock Skills Repository]]).
- Refactoring: April 2026 described the `tdd` skill as red-green-refactor ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]); here refactor is the review's job in a second context window, as in the November snapshot ([[2026-11-27 Matt Pocock Skills Repository]]). This dates the change to before late September 2026.
- `retro` scope: here it can review one session, a PR plus its session, or a week of PRs and reviews; the snapshot says it runs in the session it looks back on, before clearing, and lists navigation, automated checks, coding standards, global AGENTS.md, tool economy, no-ops and information access ([[2026-11-27 Matt Pocock Skills Repository]]). "Bloat" is named here but not in the snapshot's list (Inference: it may fall under no-ops).
- Release timing: `pr` was "in progress" here and `retro` "new", with v1.3 "shipping this week"; the workbook records v1.3.1 at commit 49dd158 on 9 Oct 2026 with both skills ([[2026-10-13 Modern AI Engineering Workbook]]).
- No numbers: the talk gives no measurement of how much faster human review gets with these brakes.
