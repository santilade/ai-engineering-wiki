---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]", "[[raw/software-factories/warp]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-02-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-03-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-08-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-09-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-10-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-12-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-13-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-14-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-20-38.jpg]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]"]
related: ["[[Warp]]", "[[Zach Lloyd]]", "[[Warp Factories]]", "[[Software Factory]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Evaluation Engineering]]", "[[Orchestration Engineering]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[Assistance vs Automation]]", "[[Claude Code]]", "[[Insight Helios]]", "[[Codex]]", "[[Issue Triage]]", "[[Agent Sandboxing]]", "[[Agent Benchmarks]]", "[[Factory Metrics]]", "[[LLM-as-Judge]]", "[[Encode Lessons in Structure]]", "[[Spec Frameworks Compared]]", "[[Helios vs Warp Factories]]", "[[Product Engineer]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Model Routing]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Ben Holmes]]", "[[Computer Use]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[Open-Weight Models]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, cloud-agents, agent-evaluation, benchmarks, self-improvement]
aliases: [2026-11-30 Warp Factories Talk, Warp Software Factories Talk, Warp Factories Talk]
---

A 22-minute talk by [[Zach Lloyd]], founder and CEO of [[Warp]], given as an expo session at AI Engineer New York on 14 Oct 2026 (McCarthy Room, presented by Arize) and published 9 Nov 2026, on an "infrastructure approach" to software factories, with a live demo of [[Warp Factories]] running Warp's own internal factory "wilson". Core claims: companies want to move from interactive prompting on laptops to automated development in a sandboxed cloud factory; the factory should be open, adaptable and defined in code; and it must be measured on the company's own data with scorers, self-improvement loops and private benchmarks ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). Video: https://www.youtube.com/watch?v=nKjPBAw_N_0

An earlier, different talk by the same speaker (AI Engineer World's Fair 2026, posted 2026-09-27) shares the factory loop slide and the factory engineering idea but focuses on open source, the factory floor stage by stage and skill loops; it has no demo. See [[2026-09-27 Software Engineering Is Becoming Factory Engineering]].

A shorter keynote by the same speaker at AI Engineer Code Summit (posted 2026-11-20) reuses the stack slide and the same WarpBench run, but its demo dashboards cover 6–12 Nov 2026, a month after this talk, and it shows a second factory, eng-factory-slim, with no Q&A. See [[2026-11-20 Engineer Your Coding Agents Like Any Other System]].

## Summary

- Sources: the video capture (auto-captions, 26 frames) and the earlier pasted transcript with 23 screenshots. The screenshots (taken 12 Nov 2026) are of this video; two of them (the foreman prompt and the stack slide) show what no captured frame shows. "Cloud Code" in the transcript means [[Claude Code]] ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]; [[raw/software-factories/warp]]).
- Date: every frame carries "October 14, 2026, Expo Session, McCarthy Room" and the "AI Engineer New York" logo; the demo dashboard covers 8–14 Oct 2026 ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). The old page's dating ("on or before 2026-11-12", "probably the same week as the Code Summit keynote") came from the screenshot dates and is corrected here.
- The speaker introduces himself as Zach, a former principal engineer at Google who led engineering on the Google Docs suite ("hundreds of millions and I think maybe now over a billion people"); his bio slide adds "20 years of engineering"; the demo account shows "Zach Lloyd, Engineering" (00:24–00:44) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

## Key Points

### Where companies are

- Warp is a company in the agentic development space; its current focus is helping companies build internal software factories with the Warp Factories platform. It also makes Warp Terminal, an open-source agentic terminal with about 65,000 GitHub stars and almost a million active developers (00:44) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- Slide "The evolution of agentic development": chat, autocomplete, interactive prompting (today), automated development (next) (01:12). Most companies are at "interactive prompting": engineers prompt tools like Claude Code or Codex on their laptops. They want "automated development" to get the most business value at the lowest cost, governed and secure (01:12–01:39) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Assistance vs Automation]].
- Slide "More AI usage != more business value": ad hoc interactive usage with no automation, no systematic way to optimize cost and quality, no central layer for governance and control; beside it press headlines ("Is The Cult Of 'Tokenmaxxing' Just Another Fad Or The New Normal?", "The AI governance mirage: Why 72% of enterprises don't have the control and security they think they do", "Uber Burns Its 2026 AI Budget In Four Months On Claude Code") (02:20, slide) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-02-20.jpg]]

- Limits of interactive local agents: a person bottlenecks each agent; costs are hard to control when everyone has their own setup; a compromised local agent can act as the signed-in user; and everyone configures their own MCPs, skills and tools, so nothing can be seen or audited (02:08–02:52) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- The solution is to sandbox agents and move them to the cloud. The emerging product category is the "cloud software factory" (02:52) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

### What a cloud software factory is

- Every company will set up a loop in the cloud where humans and agents do work: humans put work in; agents do parts of the lifecycle (triage, a spec with the human, implementation, computer-use verification). The business defines the rules for how humans and agents interact, then measures and improves over time (03:08–03:54) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Software Factory]].
- Slide "A cloud software factory": a loop of Triage, Spec, Implement, Verify, Ship, Monitor, started by "New product idea or bug reported", with three human touchpoints: reviewing the spec, reviewing the code, reviewing the product (03:08, slide) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-03-08.jpg]]

- Slide "Software factories should be built on an infrastructure stack that is open, adaptable, and defined in code" (04:04). Warp's belief: treat the factory as infrastructure, "not as like a product or an AI teammate". Key properties (04:04–05:15) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]):
  - Open: any model (open-weight or frontier) and any harness, because the best ones keep changing.
  - Adaptable: works with existing infrastructure.
  - Defined in code: a strict, version-controlled definition of workflows, skills, MCPs and where they run, so versions can be tested and coding agents can update the factory. See [[Factory as Code|Factories as Code]].
- AI sovereignty: own all data in and out, run agents on your own infrastructure and compute, provide your own inference; most larger enterprises Warp works with want this (05:15–05:41) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- Be "measurement first on your own data": public benchmarks (SWE-bench, Terminal-Bench) and online opinion ("someone would say like pi is the best or someone say Grok") do not tell you what works on your workflows. Score (eval) agent runs, feed scores to agents that improve the factory, and build your own benchmarks from real tasks (06:01–06:42; slide "Measurement > Vibes: Scoring vs. Self-improvement vs. Benchmarking", 06:32) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

### Two kinds of engineering

- Slide "Two types of engineers will use your factory: Product Engineer, Factory Engineer" (07:00). Product engineers keep building features and fixing bugs, but they do it through the factory by putting work in (07:00) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Product Engineer]].
- "Factory engineering" is the second kind: the platform team or general engineers improve the factory itself by improving skills, setting context and changing the model mix (07:00–07:36) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

### Demo: Warp's internal factory "wilson"

- Dashboard (platform.staging.warp.dev) with tabs Productivity, Spending and Scorers; a second factory, "Marketing Factory", is in the sidebar. The Productivity view (last 7 days, 8–14 Oct) showed 16.6 human interactions per PR; median cycle time kickoff→merge 13h, kickoff→PR 40m, PR→first human review 2h, first human review→merge 22m; 310 PRs opened, 175 merged; 1,857 total runs (797 top-level) split by agent type Foreman, Code, Review, Triage, Spec, Custom. He calls it "a DORA metric view" (08:12–08:40) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). When he returns to it at the end, the numbers had moved to 16.7 interactions, 14h kickoff→merge, 176 merged and 1,862 runs (21:26) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-08-40.jpg]]

- Spending view: cost per PR $17.63 ($5,466.13 total for 310 PRs) broken into compute, platform and inference; spend by source $5,251.16 across 11 sources (Slack, Scorer, Warp Web, Factory MCP, Scheduled, Linear, GitHub, Self-improvement, Other) (08:46–08:52) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.16.18.png]]).
- Every run by every engineer and every automation is visible and stored, with artifacts and the full agent conversation: "this is Warp's internal software development that I'm leaking here". These traces are "the raw material" for improvement (08:59–09:40) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- Engineers put work in through tools they already use: Slack, the task tracker (Linear at Warp, could be Jira) and GitHub PR comments; all of it lands in one central place (09:54–10:08) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). The Runs list shows sources such as Slack, GitHub, Linear and Warp Web, with run states Running, Complete, Failed, Blocked, Cancelled ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.17.09.png]]).
- A run of the "Wilson Implementation Agent" reports the checks it passed (Go tests, golangci-lint, go vet, go build, go fmt, git diff --check) and discloses a validation it could not run; a timeline shows the foreman, implementation and code-review agents as parallel lanes (09:40) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-09-40.jpg]]

### Factory workflow and agent definitions

- The default factory workflow: work comes in; an orchestrator agent decides whether it goes next to triage, spec, implementation or code review. Each step is an agent definition: secrets, MCPs, prompt, model and more (10:33–11:08) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Orchestration Engineering|Agent Orchestration Patterns]].
- Agents in wilson (10:48) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.33.png]]):
  - wilson Foreman: "Orchestrates the factory workflow and dispatches each gated step."
  - code-review: "Reviews factory pull requests and routes findings to rework or human resolution."
  - implementation: "Implements, validates, and updates code changes."
  - spec: "Writes and drives approval of specifications."
  - triage: "Triages requests and establishes task state."
  - design: "Interviews the user to understand the underlying user story, then builds several competing Figma mock variants of it and..."
- The agents page says "Managed in GitHub. Configuration is read-only here. Make changes in warpdotdev/factory-dev at main:v1." (10:48) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-10-48.jpg]]

- The foreman's resources: MCPs (Linear and Slack, both Warp-managed; Figma, Grafana, Sentry, a staging debugger), named secrets, harness "Warp", model "gpt-6.1-sol (high)", host "Warp hosted", runner "foreman" (11:08) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- The foreman's `agent.md` prompt: "You are the orchestrator ("foreman") of the software factory... For the most part, you do not do all the work yourself; you delegate to subagents." Its objective is "to reach the user's goal at the lowest cost that gets there": stages get more expensive as work moves forward (a message and an issue are cheap, a spec costs a round of review, implementation is by far the most expensive); "A pull request that nobody asked for, or one that solves the problem in a shape the user would not have chosen, is the most expensive mistake the factory makes. When you are not sure whether to move to a more expensive stage, ask; do not proceed on a guess." Work can enter the procedure at any stage (new item, PR review, comments to address, CI failure, merge notification, reply to a question) ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.00.png]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]).

![[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]

- The factory repo (`factory-dev/v1/`) has folders agents (code-review, design, foreman, implementation, spec, triage), automations, benchmarks, runners, scorers, skills, webhooks, plus `factory.yaml` (11:36–11:50, 11:40 frame). `factory.yaml` declares `schemaVersion: v1alpha1`, `name: wilson`, description "Autonomous software-development factory for Warp repositories", GitHub factory config checks, a list of about 11 repositories, and `benchmarkRepoSubstitutions` that map a source repo to a benchmark copy ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.02.png]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.34.png]]). Commits to the repo are made by a bot, for example "Restore Wilson's one-pass adversarial review limit" ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.00.png]]). See [[Factory as Code|Factories as Code]].

### Scorers (online evals)

- Scorers are agents that look at every run and judge, with LLM-as-judge, whether it was good; he calls them online evals (12:01–12:45) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Evaluation Engineering|Agent Evaluation]].
- Example scorers on the dashboard (last 7 days): Change Requested 97% (87 passed, 3 failed), Slack MCP Reply 96%, Computer-Use Ask 98%, Redundant Tests 100% (27 passed) (12:12) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). The scorer list is also managed in GitHub and includes Integration MCP Loss and Status Update Nudge (21:06) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-12-12.jpg]]

- The Redundant Tests scorer checks "whether the implementation agent's final delivered test diff includes redundant, low-signal, or trivial tests — judging the test artifact, not whether a human later asked to delete it". Its all-time cost was $526.24; each scored run shows result, score (1.0, or 0.5 for "Insufficient evidence"), classification, run time and cost (about $0.15 to $0.43) (12:48–13:00) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). Redundant tests are "a common failure mode with these coding agents"; "every one of these failures is an opportunity for improving how your system works", and agents grade more efficiently than people (12:48–13:10) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

### Self-improvement loop

- Agents aggregate scorer failures, look for patterns, and propose changes to the factory definition so the failure mode does not recur; each proposal is a PR to the factory repo: "creating these loops where agents can identify problems and then fix them" (13:21–14:38) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Self-Improvement Loop]].
- The Self-improvement page showed 13 of 51 changes approved (25%), with an inbox of proposals (13:38), for example "Keep Go module files tidy after dependency changes", "Report only findings and unexamined dimensions in reviews", "Handle CI failure follow-ups without a plan-only skill", "Trust the duplicate-check helper's credibility judgment", "Keep code-review text output to the single verdict report", "Let triage start research subagents" (13:56) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-13-38.jpg]]

- Worked example "Read matching repository skills before implementing" (14:44; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]):
  - Problem: implementation runs skipped repository skills in their available skills list, so missed the repo's changelog marker, full verify and visual-proof requirements; step 3 named only AGENTS.md, WARP.md and CLAUDE.md as guidance.
  - Solution: extend implementation step 3 so repository skills whose descriptions match the code or workflow being touched are read before writing.
  - Evidence: 37 failed runs ("I saw this fail 37 times", 13:56).
  - The fix is draft PR #1061 in `warpdotdev/factory-dev`, opened by `warp-agent-staging[bot]` from branch `self-improvement/implementation-read-repo-skills`, a one-line change to `v1/agents/implementation/agent.md` (14:32) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-14-32.jpg]]

### Private benchmarks and model routing

- Public benchmarks cannot tell how good a model or harness is on your workflows. Any past run can be added to a benchmark suite ("Add to benchmark" in a run's menu), for example to build a suite of front-end tasks and ask "what's the best model for me to use for front-end tasks?" (14:44–15:46) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.27.56.png]]). See [[Factory Benchmarks]].
- wilson's benchmarks include per-agent "Default Model Selection" suites (review, spec, triage, foreman) and warp-bench suites (15:58) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). WarpBench 0.1 is "Synthesized, self-contained implementation-agent tasks distilled from real Wilson factory runs": 10 easy, 9 medium, 5 hard and 5 extra-hard tasks (29) spanning config, client UI, server logic and cross-cutting surfaces ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.28.39.png]]).
- A benchmark replays real past tasks against model configurations and plots cost against quality (15:58–16:24) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). The run shown is dated 2 Sep 2026 (286 of 290 runs completed, $2,136.39, 3h 46m). Correctness: gpt-5.6-sol (high) 0.95, glm 5.3 flash 0.93 at $1.99 per trial (lowest cost, most efficient), grok 4.6 (high, the default) 0.92 in the screenshot and 0.93 in the 20:38 frame (with 28 of 29 tasks scored for grok 4.6 and glm 5.3 flash), claude opus 5 (high) 0.91, gemini 3.7 flash 0.89 ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.02.png]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.36.png]]). In the talk: the cheap model was 93% correct at about $2; the top model was 95% correct at about three times the cost (16:24) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-20-38.jpg]]

- Use the results to build a model routing strategy for your own code and stack (16:24) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Model Routing]].

### The factories stack

Slide "The Factories Stack" (slide 18; 17:15), each layer Warp-hosted or customer-hosted; he describes it bottom up: defined in code, a data layer, sandboxed compute, flexible inference, a self-improvement layer, orchestration, access from existing tools (17:15–17:48) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]; [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]):

| Layer | Contents |
| --- | --- |
| 06 Access | Factory MCP (any coding agent), comms platform (Slack, Teams), task tracker (Jira, Linear), code forge (GitHub, GitLab), any device (web, mobile), programmatic (API, SDK) |
| 05 Orchestration | Native orchestration (Triage / Spec / Impl / Review / Verify), multi-agent (Warp, Claude Code, Codex), human in the loop (live steering, handoff), automations (trigger, cron) |
| 04 Improvement | Metrics (autonomy, cost, cycle time), scorers (evaluate completed runs), benchmarks (compare models / skills per task set), self-improvement (automatic observer loop) |
| 03 Inference | Warp-hosted multi-model (frontier and open-weight), bring your own inference (Bedrock, Vertex), custom model routing (LLM routing rules, self-improving) |
| 02 Compute | Sandbox (Docker image, Kubernetes, any remote env), agent runner (Mac, Linux, Windows, configurable disk/RAM/CPU), computer use (video, image) |
| 01 Data & Context | Runs and transcripts (agent traces), agent memory (vector store), agent artifacts (PRs, reports, attachments), MCPs / internal knowledge, access control (RBAC and attribution) |
| 00 Factories-as-Code | Factory.yaml, agent definitions, automation definitions, launch config (runners), repo config |

![[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]

- Closing slide: "The world is moving to factories. Factories should be open, adaptable, and defined in code. 1 Sandbox your agents, 2 Own your data, 3 Measurement beats vibes" (17:48) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

### Q&A

- Testing and verification: the risk is a pile-up of PRs. He recommends [[Spec-Driven Development]] (check that changes adhere to a spec) and computer-use verification (agents produce evidence from the user's point of view that the thing works), which lowers the code review burden (17:57–18:50) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]). See [[Agent Verification]].
- Budgeting verification cost: measure cost per PR and the share spent on scoring and benchmarking, then extrapolate. "Really set up something that you can measure and improve" in a closed loop (18:50–19:26) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- Benchmark curation: start by hand with a representative set of small, medium and hard tasks, or ask the factory to pick interesting past sessions, since it knows all of them (20:14–20:38) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- Correctness in benchmarks is graded by LLM-as-judge; human grading is a sensible addition Warp has not built yet. Any scorer can serve as a benchmark criterion (20:38–21:06) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- Warp Factories is not open source. It is not only for enterprise, but it is best for teams of about 10 or more engineers; for an individual it is overkill compared to a Claude Code subscription (21:26–21:42) ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).

## Entities

- [[Warp]]: the company.
- [[Zach Lloyd]]: speaker, founder and CEO of Warp.
- [[Warp Factories]]: Warp's cloud software factory platform.
- [[Claude Code]]: named as an interactive tool, as a harness the stack supports, and as the individual alternative.
- Passing mentions: Warp Terminal, Arize (session sponsor), Codex, Google Docs, Linear, Jira, Slack, GitHub, Figma, Sentry, Grafana, SWE-bench, Terminal-Bench, Bedrock, Vertex, DORA metrics, pi, Grok, Forbes, VentureBeat, Uber, and the models gpt-6.1-sol, gpt-5.6-sol, glm 5.3 flash, grok 4.6, claude opus 5, gemini 3.7 flash.

## Concepts

- [[Software Factory]]: the cloud software factory as a human-plus-agent loop.
- [[Factory as Code|Factories as Code]]: the factory definition lives in a version-controlled repo.
- [[Evaluation Engineering|Agent Evaluation]]: scorers as online evals with LLM-as-judge.
- [[Self-Improvement Loop]]: agents turn scorer failures into PRs to the factory definition.
- [[Factory Benchmarks]]: private benchmarks from real past runs; cost vs quality.
- [[Orchestration Engineering|Agent Orchestration Patterns]]: a foreman agent dispatching gated steps to stage agents.
- [[Spec-Driven Development]] and [[Agent Verification]]: the two answers to the PR pile-up.
- [[Assistance vs Automation]]: interactive prompting vs automated development.

## Notable Quotes

- "Think of this as infrastructure. So, not as like a product or an AI teammate." (04:04)
- "What your coding agents are doing is the raw material for improving that." (09:40)
- "Every one of these failures is an opportunity for improving how your system works." (13:00)
- From the foreman prompt: "A pull request that nobody asked for ... is the most expensive mistake the factory makes." ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]])

## Transcript Corrections

- 00:30 "Google Doc Suite" → "Google Docs suite" (bio slide 00:44 "lead on GDocs").
- 01:12, 21:42 "Cloud Code" → "Claude Code" (VOCABULARY.md; slide 02:20 "Claude Code").
- 02:52 "sand box" → "sandbox" (slide 17:48 "Sandbox your agents").
- 04:33 "defining code" → "defined in code" (slide 04:04).
- 06:01 "pie" → "pi" (Inference: VOCABULARY.md, the coding agent, named next to Grok); "sweet bench" → "SWE-bench", "terminal bench" → "Terminal-Bench" (VOCABULARY.md).
- 13:56 "read match more positive skills" → "read matching repository skills" (frame 14:32, PR title).
- 15:58 "Warp Factory" → "Warp Factories" (wiki page).
- 16:24 "GLM 53 flash" → "glm 5.3 flash", "GPT 56 saw" → "gpt-5.6-sol" (frame 20:38).

## Open Questions

- The foreman's configured model ("gpt-6.1-sol (high)") differs from the benchmark recommendation; the talk does not explain why ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- The demo is of Warp's own internal factory on a staging host; the talk gives no numbers from other customers ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- The Code Summit keynote's demo factory approved 1 of 43 self-improvement changes (2%) in 6–12 Nov 2026; wilson had approved 13 of 51 (25%) a month earlier, in the week of this talk ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]; [[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
- Grok 4.6 correctness: 0.92 in the screenshot of the results table, 0.93 in the frame at 20:38, where two models had 28 of 29 tasks scored; the talk does not say which view is final ([[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]).
