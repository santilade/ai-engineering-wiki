---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]"]
related: ["[[Geoffrey Huntley]]", "[[Loop Engineering]]", "[[Long-Running Agents]]", "[[Inner Loop and Outer Loop]]", "[[Agent Verification]]", "[[Spec-Driven Development]]", "[[Agent Instruction Files]]", "[[Encode Lessons in Structure]]", "[[Multi-Agent Systems]]", "[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[Matt Pocock Skills]]", "[[Doom Loop]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-02-05 My AI Adoption Journey]]", "[[Matt Pocock]]", "[[Context Compaction]]", "[[Prompt Engineering]]", "[[Feedback Loops]]", "[[Spec Frameworks Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Forward Pressure and Back Pressure]]", "[[Dex Horthy]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[Tracer Bullets]]", "[[Test-Driven Development]]", "[[Human-in-the-Loop]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Charlie Holtz]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Kyle Mistele]]", "[[Agentic Control Loops]]", "[[Agent Sandboxing]]", "[[2026-10-19 The Model Swap Workshop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, loop-engineering, agent-loop, coding-agents]
aliases: [Ralph Wiggum Loop, Ralph Wiggum Technique, Ralph Wiggum, Ralph]
---

The Ralph loop is [[Geoffrey Huntley]]'s technique of running a coding agent again and again on the same prompt, in fresh sessions, until the work is done; state lives in files and git, not in the context window. In its purest form it is a Bash loop ([[2025-07-14 Ralph Wiggum as a Software Engineer]]). By 2026 it was a packaged outer-loop feature with a stop condition ([[2026-11-30 Loop Engineering Research]]).

## Explanation

### Huntley's original (2025)

- Purest form: `while :; do cat PROMPT.md | claude-code ; done`; it works with any tool that does not cap tool calls and usage ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Monolithic: one repo, one process, one task per loop; the model picks the most important thing to implement ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- The same context every loop: the plan (`fix_plan.md`) and the specs, written one per file after a long conversation with the agent about requirements ([[Spec-Driven Development]]) ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- `AGENT.md` ([[Agent Instruction Files]]) is the heart of the loop: how to build and run the project, updated by Ralph with learnings; commit, push and tag when tests pass ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- A planning-mode loop regenerates `fix_plan.md`, then the loop returns to building mode ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Backpressure ([[Agent Verification]]): type systems, tests, static analysers and security scanners reject invalid output; "the wheel has got to turn fast"; only one subagent runs build and tests ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- "Deterministically bad in an undeterministic world": defects are fixed by adding "signs" to the prompt, tuned "like a guitar" ([[Encode Lessons in Structure]]) ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Scope: greenfield only, about 90% completion, senior engineers still needed; Huntley would not use it in an existing codebase ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Huntley demoed Ralph on 19 Jun 2025 and posted about it in July 2025 ([[2026-10-13 Modern AI Engineering Workbook]]).

### Packaged form (2026)

- The "Ralph Wiggum" technique is an Anthropic-verified [[Claude Code]] plugin with about 196,500 installs ([[2026-11-30 Loop Engineering Research]]).
- A Stop hook blocks exit and re-feeds the prompt; the loop ends on a completion phrase (`--completion-promise "DONE"`) or `--max-iterations`; commands `/ralph-loop` and `/cancel-ralph` ([[2026-11-30 Loop Engineering Research]]).
- One code analysis (DeepWiki) reports the default `--max-iterations` as 0 (unlimited) ([[2026-11-30 Loop Engineering Research]]).
- [[Anthropic]]'s Andrew Wilson (May 2026): the plugin runs inside one Claude Code session and relies on compaction instead of fresh windows (max iterations, a safe word, a stop hook), so "some people say ... that's not a real Ralph Loop". He dates Huntley's release to July 2025, with wide uptake around December 2025, and says the original has phases: planning breaks the prompt into features, then each iteration takes one task in a fresh window ([[2026-05-18 Build Agents That Run for Hours]]).
- Fresh-restart loops like Ralph keep state in files and git between iterations, in contrast to one long compacted context (Codex, Claude Agent SDK) ([[2026-11-30 Loop Engineering Research]]).

## Examples

- Huntley used Ralph to build CURSED, a programming language absent from training data ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- OpenAI calls [[Codex]]'s loop of self-review and agent review, iterated until the agent reviewers are satisfied, "effectively a Ralph Wiggum Loop" ([[2026-02-11 OpenAI Harness Engineering]]).
- Practitioner caps: 5-10 iterations for small tasks, 30-50 for larger, inside a Docker sandbox ([[Matt Pocock Skills]]); cost about $10.42/hour on Sonnet 4.5 ([[2026-10-13 Modern AI Engineering Workbook]]).
- Addy Osmani's skills allow Ralph loops only at recorded task boundaries: "A process exit is not evidence that a task passed" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Matt Pocock]]'s version (April 2026): a multi-phase plan "is a loop", so phase N replaces phases one to four, but "Ralph works okay, but I prefer a little bit more structure": the loop runs over a Kanban board of [[Tracer Bullets|tracer-bullet]] issues, not a free-form PRD ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
  - `once.sh` cats every issue file, the last five commits and the prompt into Claude Code with `--permission-mode acceptEdits`; running it once, again and again, is the human-in-the-loop way to tune the prompt before going AFK in a Docker sandbox ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
  - The prompt: work on AFK issues only, not HITL; review recent commits; pick the next task in the order critical bugfixes, development infrastructure, tracer bullets for new features, polish and quick wins, refactors; explore, "Use /tdd to complete the task", run `npm run test` and `npm run typecheck` before committing; the commit message carries key decisions, files changed and notes for the next iteration; stop with `<promise>NO MORE TASKS</promise>` ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
  - Its parallel successor is [[Sandcastle]] (planner, implementers in worktrees, reviewer, merger) ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Factory's [[Tereza Tížková]] (Sep 2026) names the Ralph loop as the known form of agent loops and says the question is not the loop but how to define done ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- [[Charlie Holtz]] (June 2026) uses Ralph loops as his example of a trend not to over-invest in: if they work for everyone, the labs will build them into the default harness ([[2026-09-27 Orchestras Not Factories]]). Inference: the Anthropic-verified Ralph plugin above is one such default.
- [[Kyle Mistele]] ([[HumanLayer]], July 2026) contrasts a "blind Ralph loop" with control loops: Ralph "works very well if you're not building on a team" and not on critical systems, but it is "not incremental ... It's just a bash loop", and the result is PRs like his slide's +17,073 −19,195 test-runner migration. "The best Ralphs are actually applying control theory", and he says Huntley would agree Ralph "is a teaching device and ... some of us read it a little too literally" ([[2026-07-25 Loop Engineering from First Principles]]). See [[Agentic Control Loops]].

- Suggested as a fix when a model stops early: Mistral Large 3 searched flights and hotels and quit its travel-agent task, and Pamela Fox points to Huntley's Ralph loop to force agents on (June 2026) ([[2026-10-19 The Model Swap Workshop]]).

## Related Ideas

- [[Long-Running Agents]] is Anthropic's name for the same problem (work across many context windows). It stresses a structured hand-off (initializer agent, feature list, progress file, start-of-session routine); Ralph stresses a simple, fixed loop kept honest by backpressure and prompt "signs". Inference: both depend on state in files and git, not on the context window.
- [[Loop Engineering]] and [[Inner Loop and Outer Loop]]: Ralph is the standard example of an outer loop ([[2026-11-30 Loop Engineering Research]]).
- [[Doom Loop]]: an uncapped Ralph loop can repeat a failure all night; Huntley says to "expect to wake up to a broken codebase" ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- [[Generator-Evaluator Loop]]: [[Ash Prabaker]] (Anthropic, May 2026) says sprint contracts are "the key innovation that the Ralph loop never really had": Ralph has a fixed `plan.md`, but "nobody on the other side is necessarily arguing" with it. A Ralph loop "keeps trying to patch the same thing", where the evaluator-driven harness throws a design out and restarts; bugs that pass unit tests "might get through CI in a Ralph loop" ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Forward Pressure and Back Pressure]]: [[Dex Horthy]] uses Huntley's word for a whole factory and adds forward pressure, the thing that starts work ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- See also: [[Agent Sandboxing]].

## Open Questions

- Scope: Huntley would not use Ralph in an existing codebase; OpenAI describes a Ralph-style review loop inside a large, growing product repo. It is a review loop, not the whole build loop, so the tension is mild ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) ([[2026-02-11 OpenAI Harness Engineering]]).
- Stop rule: Huntley's original loop runs forever; the plugin adds a completion phrase and an iteration cap, but its default cap is reported as unlimited ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) ([[2026-11-30 Loop Engineering Research]]).
- Overnight runs: Huntley runs loops overnight, while Mitchell Hashimoto runs one agent and no all-night loops. A difference in practice, not a strict contradiction ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) ([[2026-02-05 My AI Adoption Journey]]).
- Still needed for the smart zone? Asked whether Ralph-style fresh windows keep the model in its smart zone, Anthropic's speakers (May 2026) say they moved to one compacted session on Opus 4.6 for their harness, that it is up to "your use case and your evals", and that context rot is "a temporary problem" whose harness fix they would strip at the next model release ([[2026-05-18 Build Agents That Run for Hours]]).
- Obsolete? [[Stanislav Zmiev]] says GPT-5.4 kept track of long task lists without a Ralph loop, plan mode or SDD, making all three unnecessary on frontier models ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- Technique or teaching device? Mistele reports that Huntley sees Ralph as "a teaching device" read "a little too literally" ([[2026-07-25 Loop Engineering from First Principles]]); Huntley's post presents it as a working technique for greenfield builds, with "about 90%" completion ([[2025-07-14 Ralph Wiggum as a Software Engineer]]). Mistele's claim is second-hand; both kept.
