---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-07-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-13-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-11-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-16-12.jpg]]"]
related: ["[[Kyle Mistele]]", "[[HumanLayer]]", "[[Dex Horthy]]", "[[Agentic Control Loops]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Geoffrey Huntley]]", "[[Peter Steinberger]]", "[[Claude Code]]", "[[OpenCode]]", "[[Matt Pocock]]", "[[Human-in-the-Loop]]", "[[Inner Loop and Outer Loop]]", "[[Context Engineering]]", "[[Doom Loop]]", "[[Generator-Evaluator Loop]]", "[[Guides and Sensors]]", "[[Gardening Loops]]", "[[Ratchet]]", "[[Deterministic Agent Guardrails]]", "[[Agent Skills]]", "[[AI Slop]]", "[[Forward Pressure and Back Pressure]]", "[[2026-04-17 State of the Claw]]", "[[OpenClaw]]", "[[2026-10-18 Stop Telling Agents How]]", "[[Agent-Driven Code Migrations]]"]
supersedes: []
superseded_by: []
tags: [software-factories, loop-engineering, agent-loops, coding-agents, code-review]
aliases: [Loop Engineering from First Principles, Kyle Mistele Control Loops Talk]
---

An 18-minute talk by [[Kyle Mistele]], co-founder of [[HumanLayer]], at AI Engineer World's Fair (posted 25 July 2026; [video](https://www.youtube.com/watch?v=xIt_mTQp6mY)). His claim: loops that pipe a prompt to an agent produce 40,000-line PRs nobody reads, so build loops from control theory instead. A sensor measures the codebase against a set point, a controller picks one small change, an actuator agent makes it, and the loop opens one small PR a day that a person still reads. The worked example is HumanLayer's incremental migration of its oRPC procedures to Effect, run as a scheduled GitHub Actions workflow ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]). See [[Agentic Control Loops]].

## Key Points

### The problem: loops for teams and critical systems

- "We're all building loops", but much of the talk around them is "hype driven": pipe a prompt to an agent in a loop, add verifiers and "six different code review agents", and you still ship "40,000 line PRs that just nobody wants to read" (00:34) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- Not a jab at [[Geoffrey Huntley]]: the [[Ralph Loop]] is "a sharp tool" that works well if you are not on a team and not on critical systems. Most people are on teams with real customers, regulatory obligations and SLAs, so he wants "loops for the real world" (01:22) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]). The slide is Huntley's "Ralph Wiggum as a 'software engineer'" post with its Prompt → Agent → `while (true)` diagram.
- The loop discourse he quotes (slides): [[Peter Steinberger]]'s 28 Apr 2026 tweet that Codex runs on each commit landed in OpenClaw, reviews it, opens a fix PR, then a review agent and fixer iterate "up to 5 loops"; Boris Cherny ([[Claude Code]]): "I don't prompt Claude anymore. I write loops — and the loops do the work. My job is to write loops."; Steinberger's 7 Jun reply "Don't worry it'll take 3 months until it's there. We'll be talking about fleets that design your loops then."; and the DevGuild "Write-Only Code Summit", whose thesis is that code is produced faster than anyone can read it, so don't read it (02:02–03:14) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- He sums up that position on a slide: "Build loops / Spend as many tokens as possible / Don't read the code"; "a lot of smart people at Frontier Labs think that this is the future" (03:14) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- "It's not clear how well this works yet": the Claude Code terminal flicker took 6 months to fix while the [[OpenCode]] team wrote a renderer "in a fraction of that time"; OpenClaw "notoriously has stability issues" (slide: an "Install Confidence 0–10" score history for openclaw/openclaw swinging from 7.6 down to 0.5 and back up to 10.0); and the approach is "really expensive if you don't work at a Frontier Lab and have an unlimited token budget" (03:26–03:44) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- Citing [[Matt Pocock]] (slide: "Bad code is the most expensive it's ever been"): bad code is more expensive in the age of agents than ever (03:50) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- His alternative (slide): "Build Loops / Read the Code / Preserve Human Ownership / Maintain + Improve Code Quality / Solve Hard Problems in Complex Codebases"; "we can design loops to make it easier to read the code because the loops are making the code better", and build the software factory incrementally (04:10) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-04-32.jpg]]

### Control loops

- Control theory drives a dynamic system (your codebase) toward a desired end state: a sensor measures the current state, the set point is the desired state, the difference is the measured error; a controller turns the error into a control signal for an incremental change; an actuator applies it while the system undergoes disturbances; then you measure again (04:43) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- Everyday control loops: a thermostat, Kubernetes autoscaling, infrastructure as code (Terraform: desired state, current state, iterative change), and, approximately, Postgres autovacuum and React's virtual DOM (05:28–05:49) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- When to use one: a system you want to change, a problem you can measure, and a way to get feedback on each change. Slide "Why Use Control Loops?": drive incremental change amid disturbances, maintain system stability, incremental and low-risk, feedback-driven and steerable; they avoid "over steering" the system (06:02) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- A control loop is "the opposite of what I'm going to call a blind Ralph loop", the kind that yields a PR like his slide's "Migrate test runner to Vitest" (+17,073 −19,195) (06:28) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- But not all Ralph loops are blind: "The best Ralphs are actually applying control theory", and Huntley would say Ralph "is a teaching device and I think some of us read it a little too literally". The other problem with Ralph: it is "not incremental ... It's just a bash loop" (slide: overlapping Control Loops and Ralph Loops circles) (06:39–07:00) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

### Agentic control loops

- Define a set point (the desired end state of the codebase for some property) and a sensor. Sensors can be deterministic (ESLint rules, ast-grep, packwerk), non-deterministic (an agent, a skill and natural-language rules) or a pipeline of both (slide: "eslint rules / react-doctor / agent + skill / ast-grep / rg / packwerk"); the actuator is the agent, its output is commits, and other ongoing work is the disturbance (07:06) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-07-36.jpg]]

- With agents the components blur: React Doctor is "a hybrid sensor and controller" that lists the problems in your React code and also the top three to fix and how; a controller and actuator can be "a single agent" choosing and applying a change in one context window (07:36–08:06) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- The controller matters most: without a well-tuned one "we might make too large of a change all at once, or we might make the wrong change entirely. And if you put that in a loop, you're in trouble pretty quickly." (slide: "The Controller decides what to change - and how much to change at once") (08:14) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- Uses beyond cleanup: keep an API compliant with someone else's OpenAPI spec, keep an MCP server compliant with the current MCP spec, mirror a project from Python to TypeScript, maintain a fork of Next.js against upstream. The key questions: can we measure it, apply changes incrementally, and get feedback on their quality? (08:35–09:00) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

### Worked example: migrating oRPC to Effect

- Step 0, the end state: HumanLayer is incrementally migrating its oRPC API to Effect, adopted first for "race-prone code" (slide: `apiBase.procedure.handler(async () => ...)` vs `apiBase.procedure.effect(function*(){...})`) (09:16) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- The sensor: grep or ripgrep would do, but ast-grep is "a great tool to have in your toolbox for building loops": language-agnostic and out of band from the TypeScript config or ESLint rules, which Claude disables with inline comments. A rule `orpc-unmigrated-procedure` (severity warning) matches `$BASE.handler($_)`; more rules with include and exclude paths can be layered on, for any language in a multilingual monorepo (09:50–10:22) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- The scan's JSON output is filtered with jq to four fields (ruleId, file, message, severity) and sorted deterministically (10:30, slide) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- "Stop the bleeding" first: run a full scan once on main, sort the violations, commit the result, and on every PR fail on new (file, rule) findings against that snapshot (slide: a `no-regressions` GitHub Actions job against `main-findings.tsv`). Teammates "shipping Claude's [slop]" are the disturbance; this is "kind of like ... a disturbance dampener" (10:40–11:18) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]). See [[Ratchet]].
- The controller: simplest is to pick the first violation with bash and jq; cleverer is ast-grep picking the smallest unmigrated procedure "to reduce the risk"; an agent can decide (slide "Agentic Controller": agent + skill, "Follow these rules to pick a procedure to migrate"), "I don't think you should ever send an agent to do deterministic code's job, but you certainly can" (11:20–11:44) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- Data-driven controller: the migration exists to improve error handling and instrumentation, so the controller can read telemetry (slide: fetch Sentry traces and errors by procedure; pick the one with the most errors or worst performance) and send the actuator the procedure plus a sample of trace data, so the agent "can actually make the code better instead of just doing a one-to-one migration" (11:52) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-11-52.jpg]]

- The actuator "is just an agent plus a skill" ("bring your CLI coding agent of choice"). Spend a lot of time on the skill, iterated over time. HumanLayer first writes golden patterns by hand: "idiomatic handwritten examples for the agent to follow because they're just pattern replicators and otherwise you're getting what's in the docs or what the agent knows from the internet" (12:35) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- The skill (resolution instructions, final answer template) and control signal go into the agent; its final message, shaped by the template, becomes the PR description; commit, push and PR creation are deterministic (13:00, slide) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

### Wiring it into CI

- Run the loop in GitHub Actions, GitLab or CircleCI, which already have your code, your secrets and "great dispatch and scheduling primitives ... We don't need a new cluster for this." One workflow runs one iteration (sense, control, actuate, open a PR) on a schedule (slide: cron "weekdays at 6am pacific"; checkout and install, create a branch, run the sensor, evaluate results with the controller, run agent + skill via `npx @humanlayer/cli@latest codelayer --prompt`, commit, push, create PR). "Every morning we walk into the office to a small incremental PR that's low risk." (13:18–13:46) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]). The slide that follows lists daily "Effect Migration" PRs from 06/23 to 06/27 labelled `agent-effect-migration`, most merged.

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-13-38.jpg]]

- At first "it was actually really frustrating and we turned [the] loop off": every fix meant checking out the branch and editing the skill and the code by hand. The fix puts "a human on the loop in a really low friction way to re-steer it" (13:51) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- A feedback file: a markdown file tracked in version control, loaded deterministically into the actuator's context on every run after the controller. Each loop's PRs carry a label so a workflow responds only to its own PRs; a `/iterate` comment trigger loads the PR context (diff, comments, review comments, description) with the skill and tells the agent to fix the code and also update the feedback file. Because the file is versioned "you can see how you've changed it over time, you can revert it" (14:13–14:58) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

### Flow control and scaling

- When the team was away (a customer site, travel, "6 days working on slides"), loop PRs stacked up, duplicated work and conflicted: "the loops work is important, but it's not that important" (14:58–15:26) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- Flow control ("Limiting in-progress work"): before checkout, the workflow checks for an open PR with the loop's label and exits if there is one, because "No human reviewed the last output, so there's no reason to stack up even more work". At most one open PR per loop: "No stacking, no duplication, hopefully no conflicts." (15:44–16:12) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-16-12.jpg]]

- Speeding up once confident: 150 RPC procedures at one a day "is going to take 6 months". Options (slide "Ready to Iterate Faster?"): increase the schedule frequency; tune the controller to select more migrations (three or five); run N iterations per workflow, each migration in a separate implementation phase with its own context window, "both cheaper and more reliable"; or run the workflow several times and give one PR to each person on the team (16:20–16:50) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).
- Summary slide: build control loops, read the code, make the code better, manage risk with incremental change, use adaptive flow control and steering. The skill installs with `npx skills add humanlayer/skills --skill design-control-loop` (16:58) ([[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]).

## Entities

- [[Kyle Mistele]] (speaker, @0xblacklight), [[HumanLayer]] (his company), [[Dex Horthy]] (HumanLayer co-founder; not named in the talk), [[Geoffrey Huntley]], [[Peter Steinberger]], [[Claude Code]], [[OpenCode]], [[Matt Pocock]].
- Passing mentions with no page: Boris Cherny, OpenClaw (covered on [[Peter Steinberger]]), DevGuild Write-Only Code Summit, ast-grep, ripgrep, packwerk, React Doctor, Effect, oRPC, Sentry, GitHub Actions, GitLab, CircleCI, Kubernetes, Terraform, Postgres, React.

## Concepts

- [[Agentic Control Loops]] (the talk's model), [[Loop Engineering]], [[Ralph Loop]], [[Human-in-the-Loop]] (human on the loop, `/iterate`), [[Inner Loop and Outer Loop]], [[Context Engineering]] (deterministic context loading), [[Ratchet]] (the disturbance dampener), [[Guides and Sensors]], [[Deterministic Agent Guardrails]], [[Agent Skills]] (actuator skill, golden patterns), [[Gardening Loops]], [[Doom Loop]], [[Generator-Evaluator Loop]], [[AI Slop]].

## Notable Quotes

- "We can design loops and still read the code. In fact, we can design loops to make it easier to read the code because the loops are making the code better." (04:10)
- "Control loops are the opposite of what I'm going to call a blind Ralph loop." (06:28)
- "I don't think you should ever send an agent to do deterministic code's job, but you certainly can." (11:38)
- "No human reviewed the last output, so there's no reason to stack up even more work for humans to review." (15:44)

## Transcript Corrections

- 01:22, 06:39 "Jeff Huntley" → "Geoffrey Huntley" (slide: Huntley's Ralph post; wiki page)
- 02:14, 03:37 "open claws", "open claw" → "OpenClaw" (slide; VOCABULARY.md)
- 02:33 "Boris Turney" → "Boris Cherny" (slide: "Boris Cherny, Creator of Claude Code"; VOCABULARY.md)
- 02:56 "a conference that was here in town last month" → DevGuild Write-Only Code Summit (slide)
- 03:26 "open code team" → "OpenCode team" (wiki page)
- 05:49 "Postgres is auto vacuum" → "Postgres autovacuum" (context)
- 07:06 "packwork" → "packwerk" (slide)
- 07:33 "agentic Oops" → "agentic [control] loops" (context; slide title "Agentic Control Loops")
- 07:36 "Aiden by React Doctor" → "Aiden Bai's React Doctor" (Inference: context; slide reads "react-doctor")
- 07:36 "React slot" → "React slop"; 10:48 "Claude's law" → "Claude's slop" (context; VOCABULARY.md "slop")
- 08:35 "HypeScript" → "TypeScript" (context)
- 08:35 "Beat-based slot fork of Next.js" → "Vite-based slop fork of Next.js" (Inference: context)
- 09:00, 09:16 "RPC API" → "oRPC API" (slide: `// oRPC`)
- 09:50 "AST grep", "rip grep" → "ast-grep", "ripgrep" (slide; VOCABULARY.md)
- 11:52 "migrating to a factor" → "migrating to Effect" (context)
- 14:24 "{slash} iterate" → "/iterate" (slide)
- 15:44 "sense actual or sense control actuate" → "sense, control, actuate" (context)
- 16:58 "restir" → "re-steer"; "we built a scale" → "we built a skill" (slide: `npx skills add humanlayer/skills --skill design-control-loop`)

## Open Questions

- Read the code or not? Mistele (July 2026) builds loops so that people keep reading the code and owning it, against Boris Cherny's "I write loops" and the Write-Only Code Summit's thesis (relayed on his slides); [[Peter Steinberger]] the same month calls watching an agent generate "a waste of time" and reviews once per PR ([[2026-07-09 The Golden Age of AI Engineering]]). Inference: Steinberger and Mistele both review the PR; they differ on PR size and on how much the loop should do per run. See [[Human-in-the-Loop#Open Questions]].
- Is loop engineering over? [[Stanislav Zmiev]] dates the end of the Ralph loop and loop engineering to GPT-5.4 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Mistele's loops are not in-task scaffolding but scheduled CI workflows with deterministic sensors, which a better model does not remove. See [[Loop Engineering#Open Questions]].
- "Loops" or pressures? His co-founder [[Dex Horthy]] later (November 2026) says to think in [[Forward Pressure and Back Pressure]] rather than "loops" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). Inference: Mistele's schedule is forward pressure and his sensor, CI gate and one-open-PR rule are back pressure, so the two framings describe the same machine.
- Ralph as "a teaching device" is Mistele's report of what Huntley would say, not Huntley's own words; Huntley's post presents Ralph as a real technique for greenfield work ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- "It'll give you about 50 keys [?] per violation" (10:30): the slide shows the jq filter down to four fields, but not how many fields ast-grep emits.
- No numbers are given for how many loop PRs were merged versus rejected, or how often `/iterate` was needed.
