---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/web/anthropic-prompting-best-practices]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-12-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-10-42.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]", "[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-36-12.jpg]]"]
related: ["[[Ralph Loop]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Memory Engineering]]", "[[Context Compaction]]", "[[Agent Verification]]", "[[Durable Execution]]", "[[METR Time Horizon]]", "[[Inner Loop and Outer Loop]]", "[[Multi-Agent Systems]]", "[[Claude Agent SDK]]", "[[Anthropic]]", "[[Codex]]", "[[Cursor]]", "[[Claude Code]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[pstack]]", "[[Geoffrey Huntley]]", "[[Spec-Driven Development]]", "[[Progressive Autonomy]]", "[[Tracer Bullets]]", "[[Definition of Done]]", "[[Wayfinding]]", "[[2026-06-15 Factory 2.0]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[Frontier Development]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Factory Missions]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[Abhishek Bhardwaj]]", "[[Sandbox Persistence]]", "[[2026-07-13 From Fork to Fleet]]", "[[OpenAI]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]", "[[Ash Prabaker]]"]
supersedes: []
superseded_by: []
tags: [software-factories, long-running-agents, loop-engineering, harness-engineering]
aliases: [Long-Horizon Agents, Multi-Context-Window Agents, Initializer Agent]
---

Long-running agents work on one goal across many context windows or sessions, over hours or days. Because each new session starts with no memory, they need external state (progress files, feature lists, git) and a routine to pick the work up again ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).

## Explanation

### The problem

- Consistent progress across context windows is an open problem: "Imagine a software project staffed by engineers working in shifts, where each new engineer arrives with no memory of what happened on the previous shift." ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- [[Context Compaction]] alone is not enough: Opus 4.5 looping across windows with only "build a clone of claude.ai" fell short of a production-quality app ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Failure modes: the agent tries to one-shot the app and runs out of context mid-feature; or a later agent sees progress and declares the job done ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Larger windows still face context pollution; Anthropic's three long-horizon techniques are compaction, structured note-taking and sub-agents, chosen by task (compaction for long back-and-forth, notes for iterative development with milestones, multi-agent for parallel research) ([[2025-09-29 Effective Context Engineering for AI Agents]]).

### Anthropic's two-part harness

- An initializer agent sets up `init.sh`, a `claude-progress.txt` log, an initial git commit and a JSON feature list (over 200 features for the claude.ai clone, all failing; coding agents may change only the `passes` field) ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- A coding agent then does one feature per session, commits, and leaves a clean state; it starts each session with `pwd`, git log, the progress file, the feature list, `init.sh` and an end-to-end smoke test ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- The initializer and the coding agent differ only in the initial user prompt ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- JSON was chosen for the feature list because the model is less likely to wrongly overwrite it than Markdown ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).

### Anthropic's 2026 harness: planner, generator, evaluator

- [[Ash Prabaker]] and Andrew Wilson (Anthropic Applied AI, May 2026) name three reasons long runs fail: context (amnesia between sessions, [[Context Rot]], context anxiety), planning (one-shotting, half-built features) and judgment ("models are really bad at judging their own output") ([[2026-05-18 Build Agents That Run for Hours]]).
- Their answer to judgment is the [[Generator-Evaluator Loop]]: a planner writes a high-level spec, a generator builds, and a separate evaluator uses the app through Playwright and grades it against a rubric, all coordinated through files on disk ([[2026-05-18 Build Agents That Run for Hours]]).
- With Opus 4.6 they dropped context resets and one-feature-per-session sprints from the November 2025 design: the generator runs "one continuous session and compaction", a 2+ hour build, and the evaluator runs at the end. "It was right for 4.5, the frontier moved" ([[2026-05-18 Build Agents That Run for Hours]]).
- For later work on the same app, prompt the harness to leave breadcrumbs: a timestamped JSON log of what was tried, found and fixed, plus live high-level docs of the file structure, enough for "Claude Code and a human to come in and start iterating" ([[2026-05-18 Build Agents That Run for Hours]]).

![[raw/assets/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours/00-36-12.jpg]]

### Documentation advice

- Use a different prompt for the first window; track tests in `tests.json`; use setup scripts (`init.sh`); consider fresh windows over compaction because models rediscover state from the filesystem; use git as log and checkpoint; provide verification tools ([[2026-11-30 Claude Prompting Best Practices]]).
- Restart at a completed task boundary, not a token count; write scope, decisions, task status, tree state, exact verification commands and results, and open questions; "Do not infer approval from a previous conversation unless the durable artifact records it" ([[2026-11-18 Agent Skills Philosophies and Tips]]).

### How long runs got

- OpenAI's single [[Codex]] runs regularly work over six hours ([[2026-02-11 OpenAI Harness Engineering]]).
- Anthropic said Claude Sonnet 4.5 kept focus "for more than 30 hours" in internal tests; [[Cursor]] ran hundreds of agents for about a week to build a browser (over 1 million lines), with a judge agent deciding each cycle whether to continue and "the next cycle then starts fresh" ([[2026-11-30 Loop Engineering Research]]).
- [[METR Time Horizon]] tracks how long a task models can complete; TH1.1 put Claude Opus 4.5 at 320 minutes ([[2026-11-30 Loop Engineering Research]]).
- Anthropic's slide "Every release, agents run longer unattended" (May 2026): METR p50 horizon from about 1 hour (Sonnet 3.7, Feb 2025) to 4h 53m (Opus 4.5) and about 12 hours (719 min, Opus 4.6, Feb 2026); with Anthropic's harnesses, a multi-day claude.ai clone and a 6-hour retro game maker; fully featured apps typically take 3 to 5 hours ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Claude Code]] dynamic workflows save progress, so a stopped job resumes ([[2026-11-30 Graph Engineering Research]]).
- At [[Anthropic]] (November 2026), Claude Code users run "dozens of sessions at the same time, running for hours"; cloud sessions keep running with the laptop closed, which [[Lydia Hallie]] calls "definitely something you want for these longer running sessions" ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- [[Jediah Katz]] (October 2026): in a little over a year typical agent tasks went from minutes to hours to days and longer, which "can't work on one person's laptop, which might go to sleep"; he predicts that "within 6 months, 90% of agent work runs off the laptop" ([[2026-10-19 Is the Agent Harness Dead]]).
- [[Robert Brennan]] ([[OpenHands]], July 2026): "if you've ever been biking home with your laptop open cuz you didn't want [Claude Code] to shut down, this is a great reason to start moving your agents to the cloud"; agents that "run autonomously in the background for a few hours" belong on a VM or in Kubernetes ([[2026-10-12 Sandboxes Aren't Optional]]).
- [[Abhishek Bhardwaj]] ([[OpenAI]], July 2026): his own record Codex `/goal` run is about 3 days, and tasks in cloud sandboxes keep getting longer (presentations, whole repos built inside the sandbox). To survive node and cluster failures, long runs need the sandbox's disk checkpointed and restorable on another node; he expects agents to move off always-open laptops into the cloud ([[2026-07-13 From Fork to Fleet]]). See [[Sandbox Persistence]].
- [[Armin Ronacher]] (November 2026), from his own [[Pi Coding Agent]] sessions: the P90 time an agent ran in response to one of his tasks went from about two and a half minutes (Opus 4.6, December 2025) to "14 minutes and more" with the latest models, with no change to the harness; at 14 minutes and beyond, babysitting and manual restarts stop being acceptable ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Addy Osmani]]'s slide "Delegation depth is now real" (OpenAI Economic Research, 25 Jun 2026): bars of 80.6% for ">30 min human-equivalent task", 70.2% for ">1 hour" and 25.6% for ">8 hours", and ">60h agent turns per day for p99 internal daily active users by June 2026". "When tasks become hours long and parallel, the scarce resource is no longer generation. It is answerable delegation"; review "has to become a whole control system" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). The slide does not say what the percentages are shares of.

![[raw/assets/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is/00-10-42.jpg]]

- [[Factory Missions]] (Factory, Sep 2026): 14% of production missions run over 24 hours and the longest ran 16 days; one customer mission ran about 16 hours. The speaker cites predictions of agents running "a year or more" without a human, which she calls "ambitious" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- [[Factory Missions]] (Factory, May 2026): the longest mission ran 16 days, "much longer than a full sprint", and Factory believes 30 is possible, "only possible because of the structure": a validation contract, structured handoffs that force workers to write down what happened, and milestone checks where the mission corrects course. A Slack clone ran 16.5 hours over 185 agent runs ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).

## Examples

- Huntley's Ralph keeps the same plan and specs in every loop and only about 170k of context is usable: the more is used, the worse the outcomes ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- pstack's overnight guide sets four preconditions before any loop: you did the task once by hand; the agent has the same tools and signals; every stage proves its work; repeated failures became tools, skills or checks ([[2026-10-13 Modern AI Engineering Workbook]]).
- Without explicit prompting, Claude marked features done after unit tests or curl; browser testing through Puppeteer MCP dramatically improved results ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Codex `/goal` keeps one session working by injecting a continuation prompt with the objective until the model calls `update_goal`; server-side compaction keeps the window going for runs of "hours or days" ([[Dominik Kundel]], July 2026) ([[2026-08-10 How Codex Works]]).
- Amazon's frontier developers aim for a coding assistant to run "for up to hours at a time" without intervention, which depends on a fast local feedback loop so it can self-correct ([[Clare Liguori]], June 2026) ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Frontier Development]].

## Related Ideas

- [[Ralph Loop]] is [[Geoffrey Huntley]]'s answer to the same problem. "Long-running agents" (Anthropic) stresses the structured hand-off between sessions; "Ralph" stresses a simple fixed outer loop with backpressure. Inference: both keep state in files and git.
- [[Memory Engineering]]: the progress file and feature list are external memory ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- [[Sandbox Persistence]]: checkpointing the sandbox's disk lets a long run move to another node after a failure ([[2026-07-13 From Fork to Fleet]]).
- [[Durable Execution]] saves run state so a crash resumes instead of restarting. Inference: progress files and commits are a manual, agent-written version of the same idea.
- [[Agent Verification]]: premature "done" is the main failure, so long runs need end-to-end checks ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- [[Loop Engineering]]: long runs are outer loops; stop conditions and caps apply ([[2026-11-30 Loop Engineering Research]]).

## Open Questions

- Fresh windows or compaction? Anthropic's docs say to consider fresh windows over compaction ([[2026-11-30 Claude Prompting Best Practices]]); Codex and the Claude Agent SDK keep one compacted context; no source compares both on the same task ([[2026-11-30 Loop Engineering Research]]). Anthropic's own harness moved from fresh windows (November 2025) to one continuous compacted session on Opus 4.6, yet the same talk's takeaway is "compaction does not equal coherence" and recommends structured handoffs and clean contexts; the speakers leave the choice to "your use case and your evals" ([[2026-05-18 Build Agents That Run for Hours]]).
- `/goal` as harness or model: [[Dominik Kundel]] (July 2026) shows it as harness machinery ([[2026-08-10 How Codex Works]]); [[Jediah Katz]] (October 2026) counts it among things models absorbed ([[2026-10-19 Is the Agent Harness Dead]]).
- The "30 hours" figure for Sonnet 4.5 comes from internal tests with no independent check ([[2026-11-30 Loop Engineering Research]]). Anthropic's May 2026 slide repeats it as an anecdote ("30+ h sustained focus") ([[2026-05-18 Build Agents That Run for Hours]]).
- Opus 4.5's METR horizon: 320 minutes in the research notes ([[2026-11-30 Loop Engineering Research]]) vs 293 minutes on Anthropic's slide, marked "corrected Mar 3 '26" ([[2026-05-18 Build Agents That Run for Hours]]). See [[METR Time Horizon#Open Questions]].
- Ronacher's P90 of 14+ minutes per interactive task (November 2026) is far shorter than the "hours" and "days" for autonomous runs in other sources ([[2026-11-22 Build the Workshop Before the Software Factory]]; [[2026-10-19 Is the Agent Harness Dead]]). Inference: they measure different things (one engineer's prompts vs. cloud tasks), so the numbers are not comparable.
