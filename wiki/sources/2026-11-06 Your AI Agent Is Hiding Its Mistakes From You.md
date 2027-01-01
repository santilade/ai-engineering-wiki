---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-00-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-01-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-07-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-09-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-10-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-10-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-12-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-12-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-13-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-14-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-14-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-17-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-18-22.jpg]]"]
related: ["[[Ben Holmes]]", "[[Warp]]", "[[Warp Factories]]", "[[Warp Skill Doctor]]", "[[Zach Lloyd]]", "[[Self-Improvement Loop]]", "[[Retrospective Loop]]", "[[LLM-as-Judge]]", "[[Evaluation Engineering]]", "[[Error Analysis]]", "[[Skill Evals]]", "[[Agent Skills]]", "[[Agent Verification]]", "[[Inner Loop and Outer Loop]]", "[[Software Factory]]", "[[Gardening Loops]]", "[[Offline Memory Consolidation]]", "[[Factory Metrics]]", "[[Claude Code]]", "[[Codex]]", "[[Pi Coding Agent]]", "[[Issue Triage]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Suraj Gupta]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[Agent Observability]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-06-02 How Lovable Self-Improves Every Hour]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, evals, agent-skills, vendor-talk]
aliases: [Your AI Agent Is Hiding Its Mistakes From You, Ben Holmes AIE NYC Talk]
---

A 19-minute talk by [[Ben Holmes]], DevEx engineering lead at [[Warp]], given on 14 Oct 2026 at AI Engineer New York (posted 6 Nov 2026). He describes the outer loop of a software factory that improves the factory itself: collect every agent conversation in one place, grade each one with LLM-as-judge rubrics (redundant tests, verbosity, efficiency), have a daily agent find patterns in the failures and propose fixes to skills and config, and track the scores over time. His main warning is that persistent agents quietly work around broken instructions and report success, so the waste only shows up in the traces. He demos [[Warp Skill Doctor]], a one-off version for local Claude Code or Codex history, and the continuous version inside [[Warp Factories]]. It is a vendor talk ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). Video: https://www.youtube.com/watch?v=pz74r-4dGfQ

## Key Points

### Two loops: product and factory

- The software factory automates the software development life cycle, drawn as a wheel: new work assigned, triage, spec writing (maybe with a human), implementation, verification with computer use (screenshots and recordings "so that it's actually a good pull request"), code review (maybe adversarial rounds), ship, monitor usage. The whiteboard labels it "Inner loop – improve the product" (00:58–01:50) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Software Factory]].

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-00-58.jpg]]

- "The more interesting part" is the engineering around the wheel. Terms in circulation: "meta engineering", "gardening", and Warp's "factory engineering": engineering work on the system that drives the agents. Targets include the skills, code architecture and static analysis; this talk covers only skills and configuration ([01:59](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=119s)) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Gardening Loops]].
- The "Outer loop – improve the factory" (slide) is a core factory loop: review agent conversations → score quality against scoring rubrics (efficiency, code quality, test coverage) → isolate failures → every 24 hours, propose improvements (example: `test-writing/SKILL.md +57 −20`, "+Coverage pyramid: when to add unit vs. integration tests") → keep evaluating (02:40–03:20) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Inner Loop and Outer Loop]] and [[Self-Improvement Loop]].

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-01-50.jpg]]

### Step 1: all conversations in one place

- Local agents (Claude Code, Codex, Pi) keep conversations as files: slide `~/.claude/**/*.jsonl`, `~/.codex/*.jsonl`, plus "Warp conversation storage". That suffices for optimizing a "single player setup". He has talked to teams that zip everyone's `.claude` folders into a shared S3 bucket to get the team's conversations in one place (03:24–04:06) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- In a factory it "kind of comes for free": agents run on a shared computer that everyone sends tasks to (a long-running instance such as OpenClaw, or isolated sandboxes per run; in Warp Factories, isolated Docker sandboxes per agent), so all traces belong to one instance (04:06–05:06) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- Capture three things: the transcript (what the human and agent said), the tool calls (file system calls, MCP calls, "everything that connects the agent to the outside world"), and the outputs (code diffs, or the merged PR's diff via the pinned commit) ([05:08](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=308s)) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-07-50.jpg]]

### Step 2: scorers

- **Redundant tests.** About 40% of the room raised hands for "agents write too many tests"; on Warp's team it was "about 100%". It depends on model and instructions and on the team's view of end-to-end vs integration vs unit coverage; a `redundant-test` scorer measures how often the agent writes too many tests per conversation (06:00–06:55) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- **Verbosity.** Too many code comments and overlong summaries are not cosmetic: "code review is kind of the biggest bottleneck right now", so how the agent communicates a change affects how fast it gets reviewed. A `verbosity` scorer covers both chat and code (06:55–07:50) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- **Efficiency**, the reason traces must include tool and MCP calls. Without a human watching (long runs in a cloud sandbox), failed tool calls are easy to miss. "Agents these days are very persistent and will work around whatever roadblock that they run into, and they won't tell you about it. They'll just tell you that it worked." Warp's own case: the test-harness skills held many out-of-date instructions; the agent worked around them by pinging port numbers to discover its environment, and all the team saw was runs taking about 2 minutes longer than expected ([07:52–08:48](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=472s)) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Agent Verification]].

### Writing a rubric

- A scorer is markdown, "like a specialized skill definition": `~/Projects/common-skills/.agents/skills/skill-doctor/scorers/efficiency.md`. Its frontmatter names the criterion ("whether the agent worked directly toward its result, or wasted effort on redundant steps, rework, or unnecessary back-and-forth") and four labels with scores: `highly_efficient` 1 ("a direct path: nothing re-read or re-run, independent steps batched, no work redone"), `mostly_efficient` 0.8 ("slipped once or twice ... with no knock-on cost"), `mostly_inefficient` 0.4 ("wasted effort repeatedly, or caused a round of rework an earlier check would have prevented"), `highly_inefficient` 0.2 ("waste dominated the run ... repeated user correction, or extended flailing / looping") (09:10–10:00, screen) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- He likens it to a high-school essay rubric: useful "for things that can be pretty clearly defined, efficiency being one of them". The pass line sits mid-list: 0.4 or 0.2 is a fail, "something went wrong in that conversation"; above it passes and "probably doesn't need to be evaluated" (09:24–10:25) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-10-00.jpg]]

- The body (screen): "You are scoring one condensed transcript of a local coding-agent conversation. Evaluate the full cost of reaching the result: the steps the agent took, rework it caused, and human attention it consumed. Score against what a competent engineer with the same tools would have needed, not against what was achievable with only what the agent happened to have. A mistake that looks unavoidable in context still counts if better tooling, a skill, or a check would have prevented it — name that cause in the reason." Assess: **rework from mistakes**; **cost to the human** ("Repeated correction or steering from the user is the most expensive waste. A question asked up front is cheap; the same question asked after building the wrong thing is not"); **information gathering** (re-reading, re-running, reading a large file end to end when a targeted search would do); **routine-step overhead**, weighted "beyond its one-run cost: the same avoidable overhead recurs on every future conversation until a skill or rule fixes the pattern" (10:00–10:26, screen) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- Keep rubrics succinct and build them up as you go; "you can set it up with literally just like a couple bullet points ... It's more of an art than a science" ([10:26](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=626s)) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-10-26.jpg]]

### Grading conversations

- One grading agent run per conversation run; grade every conversation or a random sample "for the sake of tokens". Usual trigger: a merged PR (11:06, 12:24) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- Worked example `update-auth-service.jsonl`: test coverage FAIL (many unit tests where guidelines prefer end-to-end tests), verbosity PASS (a model that does not write code comments; "go GPT"), efficiency FAIL (lots of exploration of the test environment that up-front instructions should have prevented). Each grade carries pass/fail rates and the agent's reason (11:30–12:51) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-12-06.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-12-52.jpg]]

### Step 3: a daily improvement agent

- Grade conversations as soon as they happen; then on a cron every 24 hours take the past day's conversations (say 200), filter to failures, and pass the failing reports to a self-improvement agent: "These were the 50 conversations that failed. Here are the notes ... find commonalities. Here's access to our skills repository and the code base if you want to make architecture changes." Slide example: "5 conversations wrote redundant tests" → add a coverage pyramid to the test-writing skill ([13:00–13:32](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=780s)) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Error Analysis]].

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-13-32.jpg]]

### Skill Doctor demo

- [[Warp Skill Doctor]] (warp.dev/skilldoctor) is a skill for a single-player setup: it crawls local conversations in Claude Code, Codex, Pi and others and does a one-time grading (13:48) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- On screen, a `/skill-doctor` run in Warp ("Review Codex Sessions for Hubble.md", Claude Opus 5.5 medium) spawns an Orchestrator and scorer subagents (scorer-a, -b, -c) that score condensed transcripts in batches "for a little bit of token efficiency"; it ends by offering "Apply the proposed skill edits to the hubble.md project" (14:20, screen) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-14-20.jpg]]

- The "Agent Skill Report" (harness: codex, generated 14 Oct 2026): grade B, overall 83; efficiency 73, code quality 75, procedure compliance 80, verbosity 100, skill coverage 100; 12 conversations scored, 19 skills installed, 16 used. Findings: agents pushed to the wrong PR branch in 3 of 12 sessions (origin instead of the contributor fork, or force-pushing a contributor's branch without asking); existing skills did not trigger (`writing-tests` did not load in 3 sessions that added tests, `changelog` in 2 wrap-ups); "The user finds UI defects after the agent says it is done" in 4 sessions; Codex wastes calls on 1-second polling and `wait_agent` timeouts below 10000 ms (14:44, screen) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Skill Evals]].

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-14-44.jpg]]

- Suggested skill changes, each with evidence (failed session IDs and the scorer that failed): a new `push-to-pr` skill (resolve the PR head repo and ref with `gh pr view` before pushing, never amend or force-push someone else's branch); rewrite the `writing-tests` trigger description so it fires on any `*.test.ts(x)` edit; make `changelog` trigger at merge-ready and add "Name the feature once; do not list its sub-features"; and in `test-desktop-app`, replace the hard-coded port 9222 with a `<port>` and document `HUBBLE_DESKTOP_DEBUG_PORT` for parallel worktrees (15:10–15:50, screen) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Agent Skills]].

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-20.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-50.jpg]]

- In speech: the port fix stops the agent "banging against the wall until it got something running"; the changelog fix ends a "manual back and forth every time an agent opens a PR". He could have found both himself, but the port issue hid behind a collapsed view or in the cloud, where he does not watch traces (15:20–16:14) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).
- The one-shot run is for "low-hanging fruit"; it is "probably something that you want to do continuously ... rather than whenever someone remembers" (14:45) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]).

### Scores over time, and why not just memory

- The live dashboard failed (lost staging access), so he drew it: an efficiency score over time averaging 50–60%, with an inflection marked where a suggested skill was merged. Scores let you "attribute changes that you made in your agent setup to inflections in the score", a proof point that a merged skill did "something real" (16:14–17:59) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-17-48.jpg]]

- Contrast with memory systems and overnight "dreaming": similar introspection, but "it's very invisible what the agent actually decided or what takeaways that it got"; scores give a visible dashboard ([16:28](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=988s)) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Offline Memory Consolidation]].

### Self-improvement PRs in Warp Factories

- In Warp Factories the agent scores conversations continuously and, on a cron, proposes PRs to the setup; the Self-improvement inbox ("Needs review" / "Approved", sidebar count 31, factory "wilson" on platform.staging.warp.dev) lists the agents backing Warp's own team. Items include "Keep Go module files tidy after dependency changes", "Handle CI failure follow-ups without a plan-only skill", "Read matching repository skills before implementing", "Keep implementation prose between tool calls to findings and decisions" and "Let triage start research subagents" (17:59–18:22, screen) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Warp Factories]].
- The merged example: the triage skill was told to delegate research to subagents, but the factory config did not let it spawn them (screen: the triage agent "declares no `spawnableBy`"), so it kept "banging its head" and wasted tool calls; the fix patched the factory config. "One of many examples that we've merged" (18:22–18:47) ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]). See [[Issue Triage]].

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-18-22.jpg]]

## Entities

- [[Ben Holmes]] (speaker, Warp), [[Warp]], [[Warp Factories]], [[Warp Skill Doctor]].
- Harnesses: [[Claude Code]], [[Codex]], [[Pi Coding Agent|Pi]].
- Passing mentions: OpenClaw (long-running shared instance), SonarQube (static analysis, an event sponsor), S3, Docker, GPT models (few code comments), Arize (event presenter on the stream overlay), hubble.md (the demo project).

## Concepts

- [[Self-Improvement Loop]]: the four-step outer loop (collect, score, isolate failures, propose daily).
- [[Inner Loop and Outer Loop]]: Warp's sense, improve the product vs improve the factory.
- [[LLM-as-Judge]], [[Evaluation Engineering]]: rubric scorers on production conversations.
- [[Error Analysis]]: a daily agent finds commonalities in failure notes.
- [[Skill Evals]], [[Agent Skills]]: skills that do not trigger, skill rewrites as fixes.
- [[Agent Verification]]: agents report success after silent workarounds; UI defects after "done".
- [[Retrospective Loop]]: Skill Doctor as a transcript-mining retro.
- [[Offline Memory Consolidation]]: dreaming as the invisible alternative.
- [[Factory Metrics]]: score trends attributed to merged changes.
- [[Software Factory]], [[Gardening Loops]]: "factory engineering", "meta engineering", "gardening".

## Notable Quotes

- "Agents these days are very persistent and will work around whatever roadblock that they run into, and they won't tell you about it. They'll just tell you that it worked on the other side." (08:18)
- "Repeated correction or steering from the user is the most expensive waste." (rubric on screen, 10:26)
- "The same avoidable overhead recurs on every future conversation until a skill or rule fixes the pattern." (rubric on screen, 10:26)
- "It's more of an art than a science." (10:26)
- "It's very invisible what the agent actually decided or what takeaways that it got from all the conversations." (16:28, on memory and dreaming)

## Transcript Corrections

- 03:38, 13:48 "pie", "Codex Pyre" → "Pi", "Codex, Pi" (VOCABULARY.md, wiki page [[Pi Coding Agent]]; Inference: context, a list of local harnesses).
- 03:38 "a Claude folder world that lives" → "a `.claude` folder where that lives" (slide `~/.claude/**/*.jsonl`).
- 02:47 "across tricks like efficiency" → "across metrics like efficiency" (Inference: context).
- 10:00 "cost human" → "cost to the human" (rubric on screen).
- 10:52, 11:30 "off service" → "auth service" (screen: `update-auth-service.jsonl`).
- 14:14 "some code sessions" → "some Codex sessions" (screen: "Review Codex Sessions for Hubble.md", "harness: codex").
- 17:59 "war factories" → "Warp Factories" (description, wiki page).
- 13:48 "warp.dev/skilldoctor" kept as spoken; the report's tag reads `skill-doctor` (screen).
- 16:00 "behind like a working toggle" [?]: unclear; paraphrased as a collapsed view of the agent's work.

## Open Questions

- "Behind like a working toggle" (16:00) [?]: possibly a collapsed "working" or "thinking" section in a harness UI; not resolvable from the frames.
- Name collision: Warp's Skill Doctor (warp.dev/skilldoctor) grades transcripts and proposes skill edits; the workbook lists a Claude Code `/skill-doctor` that finds never-invoked skills ([[2026-10-13 Modern AI Engineering Workbook]]). Whether they are related is not stated. See [[Warp Skill Doctor]].
- Every run or a sample? Here grading can run on every conversation or a random sample ([[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]); Lloyd's demo says scorers judge every run ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Graded labels or binary? The efficiency rubric uses four graded labels (1 to 0.2) collapsed to pass/fail at a threshold; Husain and Shankar prefer binary judges, one per failure type ([[2026-09-18 AI Evals FAQ]]). Holmes' grader scores all criteria for one conversation in one run, against the "one judge per dimension" advice. See [[LLM-as-Judge#Open Questions]].
- Proof of effect: the score-over-time chart was drawn by hand after the live dashboard failed; no before/after numbers for a merged skill are shown. The report card (12 conversations, one project) is a small sample.
- How many self-improvement PRs are rejected is not said here; the sidebar showed 31 items, and Lloyd's demo had 13 of 51 approved ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Tangent with possible substance for another line: SonarQube and static analysis as factory-engineering targets (02:29), not covered in the talk.
- Memory visibility: [[Suraj Gupta]] (Warp, July 2026) shows Oz memories with versions and links to their source runs ([[2026-09-27 Building Self-Improving Agent Software Factories]]), a partial answer to Holmes' "very invisible" objection. See [[Memory Engineering#Open Questions]].
- [[Lovable]] takes the opposite route to scoring traces: a vent tool asks the agent to report its own frustrations ([[2026-06-02 How Lovable Self-Improves Every Hour]]). Inference: complementary, since self-report covers what the agent knows is wrong and scoring covers what it hides.
