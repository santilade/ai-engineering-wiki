---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-01-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-03-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-03-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-05-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-06-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-08-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-12-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-13-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-15-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-15-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-17-32.jpg]]"]
related: ["[[Zach Lloyd]]", "[[Warp]]", "[[Warp Factories]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Software Factory]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Factory Metrics]]", "[[Evaluation Engineering]]", "[[Model Routing]]", "[[Orchestration Engineering]]", "[[Assistance vs Automation]]", "[[Agent Sandboxing]]", "[[Product Engineer]]", "[[Gardening Loops]]", "[[Pi Coding Agent]]", "[[Michelin Kitchen]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, cloud-agents, agent-evaluation, benchmarks, self-improvement]
aliases: [Engineer Your Coding Agents Like Any Other System, Zach Lloyd Code Summit Talk]
---

An 18-minute talk by [[Zach Lloyd]], founder and CEO of [[Warp]], at AI Engineer Code Summit (November 2026; posted 20 Nov 2026; on-screen title "Software Engineering Is Becoming Factory Engineering"). He defines a software factory as "a code-defined, closed-loop system for continuously measuring and improving cloud coding agents", lays out the factories stack, and demos [[Warp Factories]] ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). Video: https://www.youtube.com/watch?v=0LeT996Hz3E

## Overlap with earlier Lloyd talks

This is mostly a shorter keynote version of the material in [[2026-11-09 How to Build a Software Factory That Improves Itself]]. Both have the same stack slide, the same WarpBench 0.1 run (dated 2 Sep 2026) and the same kinds of dashboard views. The other talk is not from the same week: it was given at AI Engineer New York on 14 Oct 2026 and its dashboards cover 8–14 Oct, a month before this one's 6–12 Nov (correction of 2027-01-01, from that talk's video frames). The transcripts differ, this one has no Q&A, and the main demo factory is a different one: "eng-factory-slim" here, "wilson" there. The on-screen title repeats the YouTube title of the September World's Fair talk ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]), but the content is the November material. Shared points are left on the existing pages. This page records only what is new:

- the explicit definition and the list of what a factory is not;
- the "Prompt / Manage / Engineer your agents" framing and the factory engineer toolbelt;
- the "How we improved our own factory" recipe;
- a second factory's `factory.yaml` with network policy and blueprint stages;
- a second set of dashboard, scorer and self-improvement numbers.

## Key Points

### Why local agents do not scale

- Most developers and platform teams still run their own coding agents locally, sometimes several at once, in a terminal or an agentic development environment (00:57). A show of hands at the event suggested that more people were building or using internal software factories than mainly prompting interactively (02:57) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).
- Slide "Software factories are coming." gives three reasons ([01:52](https://www.youtube.com/watch?v=0LeT996Hz3E&t=112s), slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Assistance vs Automation]].
  1. "Automation increases throughput": interactive prompting is capped by human throughput, and "you cannot automate if every agent needs to be interactively prompted".
  2. "Centralization for measuring and improving quality and cost": when everyone picks their own setup, models and skills, nobody can tell whether the agents are used efficiently.
  3. "Security and governance in the cloud".

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-01-52.jpg]]

### Definition: what a factory is and is not

- Slide "What a software factory is not:" lists "A loose set of automations", "A collection of AI teammates", "A shared skills and mcp setup" and "A personal agent swarm". "These are all useful primitives, but they're not the end state" ([03:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=192s), slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).
- Slide "What is a software factory?": "A code-defined, closed-loop system for continuously measuring and improving cloud coding agents" ([03:38](https://www.youtube.com/watch?v=0LeT996Hz3E&t=218s), slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Software Factory]]. He unpacks it into three parts:
  - **Code-defined** ("Factories as code: The way a factory engineer defines and improves a factory"): encode the whole factory in a declarative language: which agents run, how they are triggered, the workflow from triage to spec, which MCPs are available and where agents run, "in a Terraform style declarative ... set of code files" (04:02) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Factory as Code]].
  - **Closed loop**: the usual SDLC loop (the same "cloud software factory" slide as the earlier talks), where "the more that your agents run, the more efficient you can make this loop" (04:42) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).
  - **Measurable**: slide "Measurement > Vibes" with the WarpBench chart (gpt-5.6-sol (high) marked "Benchmark Winner", average cost $6.13, correctness 95%). "If you're just going on vibes ... you can't be confident that you're actually getting the best highest quality outputs ... at the best cost" ([05:17](https://www.youtube.com/watch?v=0LeT996Hz3E&t=317s), slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-03-08.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-03-38.jpg]]

### Engineer your agents: the mindset and the toolbelt

- The main takeaway is a slide that crosses out "Prompt your agents." and "Manage your agents." and keeps "Engineer your agents." Coding agents are "a new engineering primitive": the problem is "how do you engineer a system around them to use them most effectively?" "To me, it's not about like growing a garden or following a recipe. We're all engineers" ([05:42](https://www.youtube.com/watch?v=0LeT996Hz3E&t=342s)–06:36, slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). Inference: this pushes back on gardening and kitchen metaphors for agent work such as [[Gardening Loops]] and [[Michelin Kitchen]], though he names no one.
- Slide "The factory engineering mindset:" lists "1. Measure everything yourself based on your own data" and "2. Continually improve" (06:36, slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).
- Slide "The factory engineer toolbelt:" lists Blueprints, Automations, Evals, Self-improvement, Benchmarks and A/B tests. Debuggers, profilers and Chrome DevTools "separated the best engineers from the okay engineers" when software was built by hand. In factory engineering, the new tools of the trade are evals, self-improvement loops that work, benchmarks and A/B testing your factory ([06:44](https://www.youtube.com/watch?v=0LeT996Hz3E&t=404s)–07:42, slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).
- Slide "Product engineering and factory engineering.": product engineering is "Building the product", and engineers still own whether it solves a real user problem. Factory engineering is "Improving the factory that builds the product", which "every engineer really is going to need to learn" (07:46, slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Product Engineer]].

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-05-42.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-06-44.jpg]]

### The factories stack, layer by layer

The slide is the same seven-layer "Factories Stack" as in [[2026-11-09 How to Build a Software Factory That Improves Itself#The factories stack]]. What is new is the reason he gives for each layer ([08:22](https://www.youtube.com/watch?v=0LeT996Hz3E&t=502s)–10:42) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]):

- **Factories-as-code**: you can branch off the definition and test other factory configurations, and you can roll back. "Crucially", it opens the way to self-improvement, where coding agents suggest changes to how the factory works.
- **Data and context**: record "everything that those agents are producing": conversations, artifacts, videos, screenshots. This is "the raw material" for improving the factory.
- **Compute**: sandboxing increases security and makes the factory more repeatable. It should probably be multi-platform. See [[Agent Sandboxing]].
- **Inference**: models are "a degree of freedom to test", so the factory should support several models. It should also support several harnesses ([[Claude Code]], [[Codex]], [[Pi Coding Agent|Pi]], Warp) or your own harness "that has some of your organizational context baked in".
- **Orchestration** moves work through the factory: "In some ways, the least interesting part, but you need that." See [[Orchestration Engineering]].
- **Access**: "all API and MCP first", so that other coding agents can use the factory too, and it meets the work in Slack, Linear, Jira and GitHub.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-08-22.jpg]]

### Demo: a second factory as code

- The demo factory "eng-factory-slim" lives in `warpdotdev/factory-dev` next to other factory folders (blueprint-factory-slim, design-system, experimental, frank, mobile-factory, router-factory-slim, saga-factory). Its folders are agents, automations, benchmarks, runners, scorers, self-improvement, skills, stages and `factory.yaml` ([11:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=672s), frame) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Factory as Code]].
- Its `factory.yaml` (316 lines) has these fields (11:12, frame) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]):
  - `schemaVersion: v1alpha2` (wilson's file in the other talk is `v1alpha1`);
  - description "Production software-development operations with a facilitator foreman and persistent lifecycle workers";
  - `credentialStrategy: CREATOR`;
  - a `networkPolicy` that extends `warp/package-registries@^1` and `github/actions@^1`, with an `allowedHosts` list where each host has a comment saying why it is allowed (OpenAI tokenizer vocabularies, Vercel, Loom, Terraform registry, Grafana and others).
  - The latest commit is by `warp-agent-staging[bot]`: "Restore creator PRs with mandatory bot approval (#1338)".
- The same file holds the blueprint (11:22, frame) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Orchestration Engineering]].
  - `worker: foreman` starts work in a `research` stage when the request is "a bounded informational question ("can we do X?", "do we support Y?", "how does Z work?")", or in a `work` stage when it "asks for a change, names a work item or PR, or needs tracking, reproduction, or scoping. Default."
  - Each stage names a worker, typed inputs and outputs, a prompt file (for example `stages/research.md`) and conditional transitions, for example research → end "when outcome is answered; deliver the cited answer to the user and close out".
- The Blueprint view ("Orchestrated by foreman") shows 9 stages (New task, research, work with triage, design-exploration, spec, implement and review, End), 28 transitions, and a "1 requires human review" notice (14:36, frame) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-22.jpg]]

### Demo: a live view of every agent and the dashboards

- Runs view: "a sort of Google Docs style live view of what every coding agent on Warp's team across all of our engineers are doing at all times". You can open a colleague's run and see its trigger (Slack), artifacts and full conversation in real time. The example run "Implement Opus 5.5 High Plan" lists 3 PRs and 127 screencaptures, and reports that it is not calling the PR ready to merge because GitHub shows merge status UNSTABLE ([11:56](https://www.youtube.com/watch?v=0LeT996Hz3E&t=716s)–12:24, frames) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).
- Because the data is stored centrally, you can understand how agents work "without doing any like install stuff on everybody's laptop". You can track traditional output metrics such as DORA metrics and cycle time, and automation measures such as human interactions per PR, throughput and cost: "if you don't have this data, you're kind of flying blind" ([12:34](https://www.youtube.com/watch?v=0LeT996Hz3E&t=754s)–13:16) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Factory Metrics]].
- eng-factory-slim over the last 7 days (6–12 Nov) (12:54–13:16, frames) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]):
  - 19.4 human interactions per PR;
  - median cycle time: kickoff → merge 5.8h, kickoff → PR 20m, PR → first human review 2.4h, first human review → merge 24m;
  - 342 PRs opened, 188 merged; 1,188 total runs (693 top-level), by agent type Foreman, Custom and Self-improvement;
  - cost per PR $10.68 ($3,651.68 approximate total for 342 PRs), split into compute, platform and inference;
  - spend by source $4,697.41 across 8 sources (Slack, Warp Web, Scorer, Factory MCP, GitHub, Self-improvement, API, Scheduled).

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-12-54.jpg]]

### Demo: online evals, self-improvement and benchmarks

- Online evals: as runs record their output, another agent goes back over them and scores them "on some dimension that might indicate how well they're doing". Example: a Redundant Tests eval, because "one common failure mode of coding agents is that sometimes they will write tests that are unnecessary". You then ask why the agent writes too many tests and what mechanism in the factory could change ([13:16](https://www.youtube.com/watch?v=0LeT996Hz3E&t=796s)–14:26) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Evaluation Engineering]].
- eng-factory-slim scorers over 7 days: Stage Transition Compliance 71% (5 passed, 2 failed; foreman), Self-improvement Quality 69% (29/13), Human Feedback 70% (394/169; foreman), Verbosity 67% (70/34; foreman, worker), Unnecessary Test Removal Correction 95% (20/1) and Task Compliance 90% (93/10) (13:48–14:52, frames) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).
- Self-improvement: "rather than having humans look at the outputs of these scores, you have agents look at the output". An agent looks for patterns in failed runs and proposes a fix "as a PR against your factory definition" ([15:00](https://www.youtube.com/watch?v=0LeT996Hz3E&t=900s)–15:38) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Self-Improvement Loop]].
  - The eng-factory-slim overview shows 1 of 43 changes approved (2%), with most of the bar marked rejected (15:00, frame).
  - Inbox items include "Verify supported setup before reporting environment blockers", "Check GitHub capabilities before declaring publication blocked", "Preserve behavior when replacing existing user-facing paths", "Keep aggregate tasks open until every deliverable lands" and "Describe unauthenticated reachability in security proposals" (15:00, frame).
  - Draft PR #1328 by `warp-agent-staging[bot]` edits `eng-factory-slim/skills/github/SKILL.md`. It changes "Use the `gh` CLI" to "Prefer the `gh` CLI" with an MCP fallback, and adds a section "Before reporting an access blocker": an empty token or a failed `gh auth status` "does not establish that Git push or MCP PR creation is unavailable", so probe only the unknown capabilities (15:38, frame).
- Benchmarks: "The only way to answer those questions for real is to test on your own data." Build a benchmark set from real tasks and replay them against configurations that change the model, the harness or the factory. You can also test "if I got rid of these skills, does my factory perform better or worse?" The cost/quality chart is like what SWE-bench or Terminal-Bench show when a model drops, "but it's on your own actual data" ([15:57](https://www.youtube.com/watch?v=0LeT996Hz3E&t=957s)–17:13) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). The suites and the WarpBench 0.1 run shown are the same as in [[2026-11-09 How to Build a Software Factory That Improves Itself#Private benchmarks and model routing]]. See [[Factory Benchmarks]].

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-13-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-15-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-15-38.jpg]]

### How Warp improved its own factory

- Slide "How we improved our own factory:" ([17:32](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1052s), slide) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]):
  1. Got a performance baseline.
  2. Added focused scorers for areas they suspected were suboptimal.
  3. Benchmarked different agent orchestration patterns (subagents vs. worker/foreman vs. solo agent).
  4. Benchmarked different models.
  5. Created custom model routers based on the findings.
  6. Fed the results into the factory code.
  7. Profited.
- "We have managed to use these tools to drastically improve our throughput and lower our cost ... this cost really matters to us" (17:13). No numbers are given for the improvement ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]). See [[Model Routing]] and [[Orchestration Engineering]].
- Closing: "Engineer your agents. It's a new engineering primitive." He accepts that "there's a lot of like angst around what it means to be an engineer right now". "I know we're not writing code, but I'm still using all the engineering skills that I spent my whole career learning" (17:36–18:00) ([[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]).

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-17-32.jpg]]

## Entities

- [[Zach Lloyd]] (speaker), [[Warp]] (his company), [[Warp Factories]] (the platform demoed).
- Harnesses named as interchangeable: [[Claude Code]], [[Codex]], [[Pi Coding Agent|Pi]], Warp.
- Passing mentions: Google Docs, Terraform, Chrome DevTools, Slack, Linear, Jira, GitHub, SWE-bench, Terminal-Bench, DORA metrics, and the models on the benchmark chart (gpt-5.6-sol, glm 5.3 flash, grok 4.6, claude opus 5, gemini 3.7 flash).

## Concepts

- [[Software Factory]]: the "code-defined, closed-loop" definition and the "is not" list.
- [[Factory as Code]]: branch, test, roll back; the eng-factory-slim `factory.yaml`.
- [[Self-Improvement Loop]]: agents read scorer output and open PRs against the factory definition.
- [[Evaluation Engineering]]: online evals across all sessions.
- [[Factory Benchmarks]]: replays on your own data, including removing skills.
- [[Factory Metrics]]: DORA, human interactions per PR, cost per PR.
- [[Model Routing]] and [[Orchestration Engineering]]: custom routers and benchmarked orchestration patterns.
- [[Assistance vs Automation]]: prompt → manage → engineer your agents.
- [[Agent Sandboxing]]: compute layer for security and repeatability.
- [[Product Engineer]]: product engineering vs factory engineering.

## Notable Quotes

- "A code-defined, closed-loop system for continuously measuring and improving cloud coding agents." (03:38, slide)
- "You cannot automate if every agent needs to be interactively prompted." (01:52)
- "To me, it's not about like growing a garden or following a recipe. We're all engineers." (06:13)
- "The only way to answer those questions for real is to test on your own data." (16:06)

## Transcript Corrections

- 09:52 "Py" → "Pi" (VOCABULARY.md, wiki page [[Pi Coding Agent]])
- 10:58 "factories in code" → "factories as code" (slide "Factories as code", stack layer "Factories-as-Code")
- 12:06 "Opus 55 on the high plan" → "Opus 5.5 High Plan", the run's title (frame; VOCABULARY.md)
- 16:46 "Sweebench" → "SWE-bench" (VOCABULARY.md)
- 16:46 "Terminal Bench" → "Terminal-Bench" (VOCABULARY.md)
- 07:24 "AB test" → "A/B test" (slide "A/B tests")

## Open Questions

- Self-improvement approval rate: eng-factory-slim shows 1 of 43 changes approved (2%), while wilson a month earlier (8–14 Oct 2026) showed 13 of 51 (25%) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). Neither talk says why so many proposals are rejected, or whether the slim factory's rejections reflect lower proposal quality (its "Self-improvement Quality" scorer is 69%).
- "Drastically improve our throughput and lower our cost" comes with no before/after numbers. The two factories' dashboards (wilson $17.63 per PR and 13h kickoff → merge; eng-factory-slim $10.68 and 5.8h) are different factories, not a before and after. Inference: they should not be read as an improvement.
- Which orchestration pattern won the subagents vs worker/foreman vs solo agent benchmark is not shown. Inference: both demo factories use a foreman, which suggests that pattern was kept. See [[Orchestration Engineering#Open Questions]].
- The "not a garden or a recipe" line conflicts with [[poteto]]'s view that the engineer's job "has become kind of like gardening" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]) and with the [[Michelin Kitchen]] metaphor. Lloyd names no one. Recorded on [[Gardening Loops#Open Questions]].
- The definition rules out "a shared skills and mcp setup" and "a loose set of automations" as factories. [[poteto]] and [[Matt Palmer]] say "a factory is just an automation", "a trigger in a loop" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]). The disagreement is partly about the word; both sides accept automations as building blocks. See [[Software Factory#Open Questions]].
- Naming: the on-screen title "Software Engineering Is Becoming Factory Engineering" is also the YouTube title (and a wiki alias) of the September talk [[2026-09-27 Software Engineering Is Becoming Factory Engineering]]. Links that use that alias point to the September talk, not this one.
