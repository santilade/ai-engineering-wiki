---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-01-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-01-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-02-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-04-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-04-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-06-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-08-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-10-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-13-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-13-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-14-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-15-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-15-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-16-36.jpg]]"]
related: ["[[Luke Alvoeiro]]", "[[Factory AI]]", "[[Factory Missions]]", "[[Agentic AI Foundation]]", "[[Agent Instruction Files]]", "[[Multi-Agent Systems]]", "[[Agent Verification]]", "[[Validation Engineering]]", "[[Definition of Done]]", "[[Long-Running Agents]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[Bitter Lesson]]", "[[Agent Skills]]", "[[Theory of Constraints]]", "[[Agent Readiness]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Computer Use]]", "[[Tereza Tížková]]", "[[2026-11-07 Frontier Coding Results at 70 Percent Lower Cost]]", "[[goose]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, multi-agent, long-running-agents, vendor-talk]
aliases: [The Multi-Agent Architecture That Actually Ships, Luke Alvoeiro AI Engineer Europe Talk]
---

An 18-minute talk by [[Luke Alvoeiro]], who leads the core agent harness at [[Factory AI|Factory]], at AI Engineer Europe (posted 6 May 2026). He proposes a taxonomy of five multi-agent strategies (delegation, creator-verifier, direct communication, negotiation, broadcast) and presents [[Factory Missions|Missions]] as a composition of four of them: an orchestrator, workers and validators bound by a validation contract and structured handoffs, run serially, with a chosen model per role and orchestration logic kept in prompts and skills so the system improves with each model release. Video: https://www.youtube.com/watch?v=ow1we5PzK-o. All numbers are Factory's own.

## Key Points

### The bottleneck is human attention

- Title slide: "Assembling agent teams that solve problems 15x harder than single agents can" (in speech: "orders of magnitude harder") (01:00, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- Claim: "the bottleneck in software engineering nowadays is not intelligence. It's now limited by human attention." An engineer with a backlog of 50 features drives only a few forward per day because every task and every commit needs their attention; today's models are "smart enough to figure out all 50" (01:00–01:36, slide "The bottleneck is no longer intelligence") ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Theory of Constraints]].
- Goal: a human decides what to build and a system works out how, for hours or days, and "you come back to finished work" (01:36) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-01-10.jpg]]

### Five multi-agent strategies

The field is "a bit of a mess", with each framework using its own terms, so he proposes a simple taxonomy (01:50–03:54, slide "Five multi-agent strategies") ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Multi-Agent Systems]].

| Strategy | Slide definition | Speech |
| --- | --- | --- |
| Delegation | One agent spawns another for a subtask. The simplest multi-agent pattern. | What most people implement first; subagents in coding tools are the common example. |
| Creator-Verifier | One agent builds, a different agent checks. Separation of concerns removes sunk-cost bias. | The implementer "wants that code to work"; a fresh agent with fresh context is more likely to find issues, which is why humans do code review. |
| Direct Communication | Agents talking peer-to-peer without a coordinator. Hard to get right: state fragments. | Like agents DMing each other; no single source of truth. |
| Negotiation | Two agents coordinate over shared resources. Best when there's a possible win-win. | Same API, same part of the codebase; need not be adversarial; best with "net positive sum trading". |
| Broadcast | One agent sends status updates and shared context to many. Critical for coherence. | "Less flashy" but critical over long-running tasks. |

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-02-08.jpg]]

### Missions: three roles

- Slide: "Missions — a system that combines delegation, creator-verifier, broadcast, and negotiation into a single workflow". Flow: describe a software goal → scope it through conversation → approve the plan → Missions handles execution, for hours or days (04:04–04:16, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Factory Missions]].
- A mission "is not a single agent session. It's an ecosystem of agents that communicate through structured handoffs and shared state" (04:16) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-04-10.jpg]]

- **Orchestrator** (planning): a sounding board that asks strategic questions and checks for unclear requirements, then produces a plan of features, milestones and a **validation contract** that "defines what done ... means before any coding is done" (04:36–05:02) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- **Workers** (implementation): each feature goes to a worker with clean context, "no accumulated baggage, no degraded attention"; it reads its spec, implements, and commits via git, so the next worker inherits "a clean slate and a working code base" (05:02) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- **Validators** (verification): beyond lint, type check, tests and code review, Missions validates behavior: "does this work end to end?" That is what lets missions run for days "without drifting" (05:34) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- Slide "Three-role architecture": orchestrator "plans features, milestones, and the validation contract"; workers "fresh context per feature. Implement, commit via git, hand off"; validators "adversarial verification. Have never seen the code before". Key takeaway box: "The validation contract defines what 'done' means before any code is written" (04:36, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-04-36.jpg]]

### The validation loop

- The failure pattern: an agent builds a feature, writes tests, they pass with full coverage, but the tests "were sort of shaped by the code not by what the code was attempting to actually do". Slide: "Tests written after implementation don't catch bugs. They confirm decisions." Validation like that makes a system drift (06:06, slide "The validation loop") ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Agent Verification]].
- The validation contract is written in the planning phase, before any code, and defines correctness independently of the implementation. For a complex project it can hold hundreds of assertions; each feature is assigned one or more assertions, and the features together must cover every assertion (06:34, slide "Validation Contract") ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Definition of Done]].
- After each milestone two validators run (06:57) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]):
  - **Scrutiny validator**: test suite, type checking, lints, and dedicated code-review agents spawned for each completed feature in the milestone.
  - **User-testing validator**: acts like a QA engineer; starts the application, drives it through computer use "or something similar", fills forms, checks pages render, clicks buttons, and checks that flows work end to end. It takes much longer, and "most of the missions wall clock time is actually spent here waiting for this like real world execution to occur instead of generating tokens" (07:23).
- "Neither validator has seen the code before. They're not invested in the implementation and so validation is adversarial by design" (07:59) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-06-56.jpg]]

### Structured handoffs

- A worker does not just say "done". It fills a structured handoff: what was implemented, what was left undone, commands run and their exit codes, issues discovered, and whether it followed the procedures the orchestrator set for it (08:09–08:35, slide "Structured handoffs: how agents stay coherent over days, not just minutes") ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- This is how the system "self-heals": errors are caught at milestone boundaries, corrective work is scoped, and the mission pulls itself back on track "not by hoping that agents remember what happened but by forcing them to write it down" (08:35–08:58) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- The slide's diagram is a "continuous learning" cycle: new task → execute → observe → learn → encode skill (08:58, slide; not discussed in speech) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Agent Skills]].
- The longest mission ran 16 days, "much longer than a full sprint", and Factory believes missions can run for 30; "that's only possible because of the structure" (08:58) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Long-Running Agents]].

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-08-58.jpg]]

### Why serial beats parallel (mostly)

- Ten parallel agents promise ten times the throughput, but "we tried that and it doesn't really work" for software work: agents conflict and step on each other's changes, duplicate work, and make inconsistent architectural decisions; coordination overhead eats the speed gains while burning tokens (09:17–09:44, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- Missions runs features serially: only one worker or validator at a time. Slide: "Features execute one at a time. Each worker inherits the full codebase from the last through git." Parallelism is kept for read-only work "that can't conflict: codebase exploration, API research, documentation reads, and validation reviews" (09:44–10:06, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Multi-Agent Systems]].
- "Serial execution with targeted internal parallelization": slower on paper, but the error rate "drops dramatically", and on multi-day runs "correctness compounds" (10:06–10:26, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-10-26.jpg]]

### Mission Control

- A chat interface does not fit work that lasts days. Mission Control is a dedicated view showing how much of the project is complete, how much of the starting budget has been spent, what the active worker is doing, its handoff summary, what the validator found and how the mission will change course. It lets you run missions asynchronously, either as a project manager overseeing implementation or not watching at all (10:30–11:22) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

### The right model in each role ("Droid whispering")

- Slide "No single model is best at planning, implementation, and validation": planning wants "slow, careful reasoning. Strategic questions, constraint analysis"; implementation "code fluency and creativity. Fast generation, tool use"; validation "strict instruction following. Different provider avoids training-data bias" (11:22–12:17, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Model Routing]].
- "Droid whispering" (Factory's internal name) is the new skill this requires: mentally model how different LLMs interact, where they fail, and how failures compound over a multi-day run, then choose deliberately which model sits in which seat. The engineer who built the Missions prototype (Theo) set the defaults, but users are encouraged to customize them (11:47) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- Slide box: "Model-agnostic architecture = compounding advantage as models specialize. You're only as strong as your weakest link. If locked into one model family, you're constrained by that family's weakest capability" (12:26, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- It also works the other way: the structure (validation contracts, milestone checkpoints) compensates for models below the frontier, so missions run "very very successfully even using open-weight models" (12:41–12:53) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-13-02.jpg]]

### A real mission: building a Slack clone

Slide "Breaking down a real mission — Building a clone of Slack" (13:06–13:58, slide; figures from the slide, speech rounds them) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]):

- Time: total runtime 16.5 h. Orchestration 0.38 h (2.3%), implementation 9.98 h (60.5%), validation 6.14 h (37.2%). Milestones in sequence: foundation, channels and messaging, conversations, interactions, rich features, real-time polish; the waterfall shows implementation and validation alternating inside each.
- Agent runs: 185 in total. Orchestration 1 (with 12 subagents), workers 63, validators 27 (with 82 subagents).
- Tokens: 778.5M in total. By type: input 30.3M, cache read 744.9M, output 3.4M. By role: orchestration 29.2M, implementation 485.5M, validation 263.8M.
- Code: 38.8k lines, 52.5% tests (source 18.5k lines, tests 20.4k lines); statement coverage 89.25%.
- Speech: about 60% of time and tokens go to implementation; "validation never succeeds on the first go", so follow-up features are almost always created, which shows the value of the QA loop; prompt caching is used heavily to offset the cost of long runs. See [[Prompt Caching]].
- Inference: cache reads are about 96% of all tokens on this run (744.9M of 778.5M).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-13-58.jpg]]

### What people built

- Slide "What have people built: prototypes and large features, internal tools, refactors and migrations, agent readiness", with screenshots of an apartment floor-plan energy app and an "NYC Restaurant Network" graph. In enterprises, missions are used to prototype features overnight, build internal tools, run large refactors and migrations, do ML research, and modernize codebases "so that agents are more productive in them" (14:00–14:32, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Agent Readiness]].

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-14-16.jpg]]

### Designed not to be made obsolete

- Everyone building multi-agent systems fears the next model release will make their architecture obsolete overnight (the [[Bitter Lesson]]). Missions was built to get better with every model improvement, so "almost all of the orchestration logic is defined in prompts and skills ... instead of like a hard-coded state machine" (14:34) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- How it decomposes features, handles failures and escalates is "about like 700 lines of text", and "four sentences of this can alter the execution strategy pretty dramatically". Worker behavior is driven by skills that the orchestrator defines per mission (15:04, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Agent Skills]].
- Slide "The thin deterministic layer": hardcoded only to handle bookkeeping, "triggering validation" and "blocking progress when handoff issues aren't addressed". "Missions ensure discipline. The models provide intelligence." Models work through primitives they already know, such as AGENTS.md and skills. "When a better model drops, the system just gets smarter. No code changes needed" (15:22–15:50, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]). See [[Agent Instruction Files]].

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-15-42.jpg]]

### What this unlocks

- Slide "What this unlocks": "10 → 30 concurrent workstreams with a team of 5 engineers" (in speech, "maybe with missions"); engineers focus on architecture, product decisions "and the genuinely hard problems" (15:51–16:20, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- "Leave your codebase in a better place than when you started": E2E tests, unit tests, skills, setup.yaml, AGENTS.md; this structure makes agents and humans more productive afterwards (16:20, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-15-54.jpg]]

### Missions as a composition

- Slide "Missions are a composition" maps the strategies onto the system: **delegation**, the orchestrator spawning workers and research agents; **creator-verifier**, implementation and validation are always separate agents with separate context; **broadcast**, the validation contract and the shared state every agent references; **negotiation**, the orchestrator reviewing handoffs and deciding to accept or rescope (16:36–17:07, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- The slide's diagram (shown mid-transition) adds the shared-state files: `features.json`, `handoffs.jsonl`, `validation-contract.md`, Agent Skills, "+7 more files"; workers handle Feature `#1` … `#N` per milestone; scrutiny and user-testing validators; and "Research / Readonly Subagent" boxes (16:36, slide) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- "Strategies aren't enough. You need the connective tissue": structured handoffs, the right model in each role, and an architecture that improves with each model (17:07) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).
- Open questions he names: how to parallelize missions further so they run faster, and how to orchestrate missions themselves into more complex workflows. Call to action: open Droid, run `/missions`, "argue with the orchestrator about the scope, approve the plan, and then go do something else" (17:38) ([[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-16-36.jpg]]

## Entities

- [[Luke Alvoeiro]] (speaker), [[Factory AI]] (his company; Droid), [[Factory Missions]] (the product; Mission Control).
- [[Agentic AI Foundation]] (goose was donated to it), [[Agent Instruction Files]] (AGENTS.md as a primitive models know).
- Passing mentions: Block and goose (his earlier project), Theo (engineer who built the Missions prototype), Slack (the cloned app).

## Concepts

- [[Multi-Agent Systems]]: the five-strategy taxonomy; serial over parallel.
- [[Agent Verification]], [[Validation Engineering]]: validation contract, scrutiny and user-testing validators, adversarial by design; tests written after code confirm decisions.
- [[Definition of Done]]: the contract defines done before code.
- [[Long-Running Agents]]: 16-day mission, 30 believed possible; structured handoffs.
- [[Model Routing]]: a chosen model per role; a different provider for validation.
- [[Prompt Caching]]: cache reads dominate a 16.5-hour run.
- [[Bitter Lesson]]: logic in prompts and skills, a thin deterministic layer.
- [[Agent Skills]]: per-mission worker skills; "encode skill" in the learning loop.
- [[Theory of Constraints]]: human attention as the bottleneck.
- [[Agent Readiness]]: missions used to modernize codebases for agents.

## Notable Quotes

- "The bottleneck in software engineering nowadays is not intelligence. It's now limited by human attention." (01:00)
- "Tests written after implementation don't catch bugs. They confirm decisions." (06:06, slide and speech)
- "Neither validator has seen the code before. They're not invested in the implementation and so validation is adversarial by design." (07:59)
- "Not by hoping that agents remember what happened but by forcing them to write it down." (08:50)
- "Slower on paper. But for multi-day runs, correctness compounds." (slide, 10:26)
- "You're only as strong as your weakest link." (12:26)
- "Missions ensure discipline. The models provide intelligence." (slide, 15:42)
- "Argue with the orchestrator about the scope, approve the plan, and then go do something else." (17:38)

## Transcript Corrections

- 00:15 "Luke" → "Luke Alvoeiro" (title, description).
- 00:40 "the AI agentic AI Foundation" → "the Agentic AI Foundation" (wiki page [[Agentic AI Foundation]]).
- 00:15–00:40 "Goose" → "goose" (wiki page [[Agentic AI Foundation]] spells Block's agent in lower case).
- 02:35 "has some cost bias" → "has some sunk-cost bias" (slide "Separation of concerns removes sunk-cost bias").
- 05:02 "commits by Git" → "commits via git" (slide "Implement, commit via git, hand off").
- 11:47 "droid whispering" → "Droid whispering" (chapter title; [[Factory AI]] alias Droid).
- 15:42 "agents.md" → "AGENTS.md" (slide "Agents.md"; wiki page [[Agent Instruction Files]]).
- 12:05 "Theo" kept as heard; no slide or description gives the name or its spelling. Inference: a Factory engineer named Theo.
- 10:30–10:56 "using a mission actually, we built mission control ... read off handoff summary is that detail" and 13:06 "That's in the mission What's it?" are too garbled to quote; paraphrased only.

## Open Questions

- Sequence or parallel tracks? This talk (May 2026) says features run serially, "only one worker or validator running at any given point in time", with parallelism only for read-only work, and calls further parallelizing missions an open question. [[2026-06-15 Factory 2.0]] (June 2026) describes Missions as work "split into parallel tracks". [[2026-09-27 What It Actually Takes to Build a Software Factory]] (Sep 2026) agrees with this talk. Two Factory sources against one. See [[Factory Missions#Open Questions]].
- Where does wall-clock time go? He says most mission wall-clock time is spent in user-testing validation (07:23), but his own Slack-clone slide gives implementation 60.5% and validation 37.2% (13:58). Inference: he may have meant most of the validation time. Tereza Tížková reports validation at about 40% of a 16-hour mission ([[2026-09-27 What It Actually Takes to Build a Software Factory]]); whether that is the same run is not stated.
- "15x harder than single agents can" (title slide) is not backed by any number in the talk.
- Do validators see the code? He says "neither validator has seen the code before"; Tížková's slide says the scrutiny validator "sees the code, but didn't write it" while the user-testing validator "never reads the source" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). Inference: "seen" here means "was not involved in writing it"; the two are compatible.
- "Even using open-weight models" comes with no numbers or model names.
- "10 → 30 concurrent workstreams" is framed as "maybe"; no measurement is shown.
- Prompts or code for orchestration: [[Nick Nisi]] at the same conference rebuilt his harness as a TypeScript state machine because the skill version skipped steps ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
