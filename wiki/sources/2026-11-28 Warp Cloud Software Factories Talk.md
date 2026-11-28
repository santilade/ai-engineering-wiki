---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.14.41.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.15.46.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.16.18.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.17.09.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.18.03.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.33.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.20.08.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.02.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.34.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.22.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.57.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.24.33.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.19.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.26.58.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.27.56.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.28.39.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.02.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.36.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]"]
related: ["[[Warp]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[Software Factory]]", "[[Factory Engineering]]", "[[Retrospective Loop]]", "[[Agent Evaluation]]", "[[Factory Benchmarks]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Agent Skills]]", "[[Claude Code]]", "[[Agent Gateway]]", "[[Harness Engineering]]", "[[Progressive Autonomy]]", "[[Run Record]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cloud-agents, agent-evals, model-benchmarking, platform-engineering]
---
Talk by [[Zach Lloyd]], founder and CEO of [[Warp]], on an "infrastructure approach" to the [[Software Factory]]: sandboxed cloud agents in a loop with humans, defined in code, measured with scorers and private benchmarks, and improved by agents that open PRs against the factory definition. He demos [[Warp Factories]] on Warp's own internal factory, "wilson" ([[raw/software-factories/warp/transcript.txt]]).

## Summary

Most companies are at "interactive prompting" (engineers run [[Claude Code]] or Codex on laptops) and want "automated development". Local agents are bottlenecked on a person, hard to cost-control, hard to govern and a security risk, so the fix is to sandbox agents and move them to the cloud. The emerging product category is the "cloud software factory": a cloud loop where humans put work in and agents do triage, spec, implementation and verification. Warp's position is that the factory is infrastructure (open, adaptable, defined in code), measured on your own data, and closed into a self-improvement loop ([[raw/software-factories/warp/transcript.txt]]).

![[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.14.41.png]]

## Key Points

### Speaker and Company

- Speaker is "Zach" in the transcript; the demo UI shows the logged-in user as Zach Lloyd ([[raw/software-factories/warp/transcript.txt]], [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.15.46.png]]).
- He was a principal engineer at Google and led engineering on the Google Docs suite, scaling it to hundreds of millions (maybe over a billion) users ([[raw/software-factories/warp/transcript.txt]]).
- [[Warp]] is "in the agentic development space". Its current focus is helping companies build internal software factories with a platform called [[Warp Factories]]. It is also known for Warp Terminal, an open-source agentic terminal with about 65,000 GitHub stars and almost a million active developers ([[raw/software-factories/warp/transcript.txt]]).
- Warp Factories is not open source. It is not enterprise-only and can run a personal project, but it is "overkill for an individual"; it becomes valuable at about 10 or more engineers ([[raw/software-factories/warp/transcript.txt]]).

### From Interactive Prompting to Automated Development

- Interactive agents hit three limits: a person is the bottleneck, costs are hard to control when everyone has their own setup, and they are hard to govern ([[raw/software-factories/warp/transcript.txt]]).
- Security: a compromised local agent can take over whatever the signed-in user on the laptop can do ([[raw/software-factories/warp/transcript.txt]]).
- Governance: everyone configures their own MCPs, skills and tools, so nobody can see or audit what is going on ([[raw/software-factories/warp/transcript.txt]]).
- Fix: sandbox agents and move them to the cloud. The product category is the "cloud software factory" ([[raw/software-factories/warp/transcript.txt]]).
- Definition: every company will set up a loop in the cloud where humans put work in and agents do parts of the life cycle (triage, spec with the human, implementation, computer use verification). The business defines the rules for how humans and agents interact, then measures and improves ([[raw/software-factories/warp/transcript.txt]]).
- The loop slide: new product idea or bug reported, then Triage, Spec, Implement, Verify, Ship, Monitor, with three human touchpoints: reviewing the spec, reviewing the code, reviewing the product ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.14.41.png]]).

### Factory as Infrastructure

- Treat the factory as infrastructure, "not as like a product or an AI teammate", with three properties: open, adaptable, defined in code ([[raw/software-factories/warp/transcript.txt]]).
- Open: support any model (open-weight or frontier) and any harness, because the best models and harnesses keep changing ([[raw/software-factories/warp/transcript.txt]]).
- Adaptable: work with existing infrastructure ([[raw/software-factories/warp/transcript.txt]]).
- Defined in code: a strict, version-controlled definition of workflows, skills, MCPs and where agents run. This lets you test factory versions and lets coding agents update the factory ([[raw/software-factories/warp/transcript.txt]]).
- AI sovereignty: own all data in and out, run agents on your own infrastructure and compute, bring your own inference, keep "any model, any harness" optionality. Most larger enterprise customers want this ([[raw/software-factories/warp/transcript.txt]]).
- Be "measurement first on your own data" rather than trusting Twitter opinion or public benchmarks such as SWE-bench ("sweet bench") or Terminal-Bench: score runs, feed scores to agents that improve the factory, and build your own benchmarks from real tasks ([[raw/software-factories/warp/transcript.txt]]).

### Two Kinds of Engineering

- Product engineers still build features and fix bugs, but they do it by putting work into the factory ([[raw/software-factories/warp/transcript.txt]]).
- [[Factory Engineering]]: the platform team or general engineers improve the factory itself: skills, context, model mix. This "system that actually builds the software" becomes more important ([[raw/software-factories/warp/transcript.txt]]).

### Demo of Wilson, Warp's Internal Factory

- The manager view has Productivity, Spending and Scorers tabs: how automated the factory is, DORA-style cycle time, spend ([[raw/software-factories/warp/transcript.txt]]).
- Productivity tab (last 7 days): 16.6 human interactions per PR; median cycle time kickoff to merge 13h, kickoff to PR 40m, PR to first human review 2h, first human review to merge 22m; 310 PRs opened, 175 merged; 1,857 runs (797 top-level) split by agent type Foreman, Code, Review, Triage, Spec, Custom ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.15.46.png]]).
- Spending tab: cost per PR $17.63 (about $5,466 total for 310 PRs), split into compute, platform and inference, with inference the largest line; spend by source ($5,251 across 11 sources) includes Slack, Scorer, Warp Web, Factory MCP, Scheduled, Linear, GitHub, Self-improvement, with Slack the largest ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.16.18.png]]).
- Every engineer's and every automation's runs, artifacts and full agent conversations are visible and stored. "What your coding agents are doing is the raw material" for improving the factory ([[raw/software-factories/warp/transcript.txt]]).
- Work enters through tools engineers already use: Slack, the task tracker (Linear at Warp; Jira works too) and GitHub PR comments, all landing in one central, recorded place ([[raw/software-factories/warp/transcript.txt]]). The runs list tags each run with its source (Slack, GitHub, Linear, Warp Web, Orchestration) and artifacts such as videos and images ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.17.09.png]]).
- A run detail shows the implementation agent running Go tests, golangci-lint, go vet, go build and go fmt, and disclosing a validation step it could not run in the PR, next to a timeline of which agents ran when ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.18.03.png]]).
- Run menu actions include Score run, Add to benchmark, and debug views (task trace, ambient agent debugger, MAA debugger) ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.27.56.png]]).

### Factory Workflow and Agents

- Default workflow: work comes in, an orchestrator agent decides whether it goes next to triage, spec, implementation or code review. The details "need to be very very flexible" ([[raw/software-factories/warp/transcript.txt]]).
- Each step is an agent definition: secrets, MCPs, prompt, model ([[raw/software-factories/warp/transcript.txt]]).
- Wilson's agents: Foreman ("Orchestrates the factory workflow and dispatches each gated step"), code-review ("Reviews factory pull requests and routes findings to rework or human resolution"), implementation ("Implements, validates, and updates code changes"), spec ("Writes and drives approval of specifications"), triage ("Triages requests and establishes task state"), design (interviews the user for the user story, then builds several competing Figma mock variants) ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]], [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.33.png]]).
- The Foreman's resources: MCPs Linear and Slack (Warp managed), Figma, Grafana, Sentry and a staging debugger; several secrets; harness Warp; model gpt-6.1-sol (high); Warp-hosted; runner "foreman" ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.20.08.png]]).
- The Foreman prompt (agent.md) says: you delegate to subagents; reach the user's goal at the lowest cost; stages get more expensive as work moves forward (message, issue, spec, implementation); an unrequested or wrongly shaped PR is "the most expensive mistake the factory makes"; when unsure whether to move to a more expensive stage, ask. Work can enter at any stage (new item, PR review, comments to address, CI failure, merge notification, reply) ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]).

### Factory Definition in a Repo

- A code repo behind the UI holds the whole factory definition at any point in time: agent definitions, automations, benchmarks, where agents run, skills, webhooks ([[raw/software-factories/warp/transcript.txt]]).
- The UI marks agent configuration as "Managed in GitHub", read-only, edited in `warpdotdev/factory-dev` at `main:v1` ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]]).
- Repo layout under `v1/`: `agents/` (code-review, design, foreman, implementation, spec, triage, each with an `agent.md`), `automations/`, `benchmarks/`, `runners/`, `scorers/`, `skills/`, `webhooks/`, and `factory.yaml`. Other top-level folders include `aeo-factory`, `mobile-factory`, `design-system` and `specs` ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]).
- `factory.yaml` (schemaVersion v1alpha1, name wilson, "Autonomous software-development factory for Warp repositories") lists the target repositories (warp, warp-server, warp-terraform, common-skills and others) and `benchmarkRepoSubstitutions` that map a repo such as warp-server to a benchmark copy ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.02.png]], [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.34.png]]).
- Recent commits to the factory repo come from a bot (`warp-agent-staging[bot]`), for example "Restore Wilson's one-pass adversarial review limit": agents change the factory definition ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.00.png]]).
- The sidebar also shows a second factory, "Marketing Factory" ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.28.39.png]]).

### Scores (Online Evals)

- "Scores" are online evals: a set of agents looks at every run and uses LLM-as-a-judge to decide whether the run was good ([[raw/software-factories/warp/transcript.txt]]).
- Example scorer: redundant tests, "a common failure mode with these coding agents"; every failure is a chance to improve the system ([[raw/software-factories/warp/transcript.txt]]).
- The Redundant Tests scorer judges "whether the implementation agent's final delivered test diff includes redundant, low-signal, or trivial tests". Each scoring run costs about $0.15 to $0.43 and takes about 2 to 6 minutes; all-time scorer cost is $526.24 ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.57.png]], [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.24.33.png]]).
- Other scorers: Change Requested 97%, Slack MCP Reply 96%, Computer-Use Ask 98%, Redundant Tests 100% over the week ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.22.png]]).
- Grading is LLM-as-a-judge; human grading "makes total sense" but is not built yet. Any defined scorer can also serve as a benchmark criterion ([[raw/software-factories/warp/transcript.txt]]).

### Self-Improvement Loop

- Agents read failure modes, aggregate them, find patterns, and propose changes to the factory definition so the failure does not recur ([[raw/software-factories/warp/transcript.txt]]).
- Example: "read matching repository skills before implementing", seen to fail 37 times, fixed with a PR to the factory definition ([[raw/software-factories/warp/transcript.txt]]).
- Detail of that item: implementation runs in warp-server skipped repository skills in their skills list and so missed changelog, full-verify and visual-proof requirements, because step 3 named only AGENTS.md, WARP.md and CLAUDE.md. The fix extends step 3 to read skills whose descriptions match the code being touched ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]).
- The self-improvement inbox showed 13 of 51 proposals approved (25%), with others rejected or pending review. Examples: keep Go module files tidy, report only findings in reviews, let triage start research subagents ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.19.png]], [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]).
- Core idea: create loops where agents identify problems and then fix them ([[raw/software-factories/warp/transcript.txt]]).

### Private Benchmarks and Model Routing

- Public benchmarks do not tell you how a model or harness does on your workflows. Instead, add any past run to a benchmark suite (for example front-end tasks) and replay it across model configurations ([[raw/software-factories/warp/transcript.txt]]).
- Output is a cost-versus-quality graph on your own data, used to build a model routing strategy for your code and stack ([[raw/software-factories/warp/transcript.txt]]).
- Benchmark list includes warp-bench-1.0, warp-bench-ui-1.0, mini and smoke-test variants, and per-agent "Default Model Selection" suites for Foreman, Spec, Triage and Review ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.26.58.png]]).
- WarpBench 0.1: 29 self-contained implementation-agent tasks distilled from real Wilson runs (10 easy, 9 medium, 5 hard, 5 extra-hard) across config, client UI, server logic and cross-cutting surfaces. Full runs cost up to about $1,300 ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.28.39.png]]).
- Result shown (286 of 290 runs, $2,136, 3h46m): gpt-5.6-sol (high) correctness 0.95 (highest quality), glm 5.3 flash 0.93 at $1.99 per trial (most efficient and cheapest), grok 4.6 (high, the default) 0.92, claude opus 5 (high) 0.91, gemini 3.7 flash 0.89 ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.02.png]], [[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.36.png]]). The transcript rounds this to GLM at 93% for $2 versus GPT at 95% for three times the cost ([[raw/software-factories/warp/transcript.txt]]).
- Building a benchmark set: start by hand (Warp picks small, medium and hard tasks), or ask the factory to pick interesting past sessions, since it knows all of them ([[raw/software-factories/warp/transcript.txt]]).

### The Factories Stack

![[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]

- Layers from the bottom: defined in code, data layer, sandboxed compute, flexible inference, self-improvement (scoring, benchmarks), orchestration for multi-step workflows, and access from existing tools ([[raw/software-factories/warp/transcript.txt]]).
- Slide 18 detail: 00 Factories-as-code (factory.yaml, agent and automation definitions, launch config for runners, repo config); 01 Data and context (runs and transcripts, agent memory in a vector store, artifacts, MCPs and internal knowledge, RBAC and attribution); 02 Compute (Docker or Kubernetes sandboxes, Mac/Linux/Windows runners, computer use with video and images); 03 Inference (Warp-hosted multi-model, bring your own via Bedrock or Vertex, custom self-improving model routing); 04 Improvement (metrics, scorers, benchmarks, automatic observer loop); 05 Orchestration (triage/spec/impl/review/verify, multi-agent across Warp, Claude Code and Codex, human-in-the-loop steering and handoff, trigger or cron automations); 06 Access (Factory MCP from any coding agent, Slack/Teams, Jira/Linear, GitHub/GitLab, web/mobile, API/SDK). Lower layers can be Warp-hosted or customer-hosted ([[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]).

### Q&A

- Verification: automated factories can pile up PRs. Advice: [[Spec-Driven Development]] so changes can be tested against a spec, and [[Agent Verification|Computer Use Verification]], where agents produce user-level evidence that a change works, to reduce code review load ([[raw/software-factories/warp/transcript.txt]]).
- Budgeting: measure cost per PR and the share spent on scoring and benchmarking, then extrapolate. Key takeaway: set up a closed loop you can measure and improve ([[raw/software-factories/warp/transcript.txt]]).

## Entities

- [[Zach Lloyd]]: speaker, founder and CEO of Warp.
- [[Warp]]: company; Warp Terminal and Warp Factories.
- [[Warp Factories]]: cloud software factory platform demoed.
- [[Claude Code]]: cited as a typical interactive agent; a supported harness in multi-agent orchestration.

## Concepts

- [[Software Factory]]
- [[Factory Engineering]]
- [[Factory Engineering|Factories as Code]]
- [[Retrospective Loop|Self-Improvement Loop]]
- [[Agent Evaluation|Online Evals]]
- [[Factory Benchmarks|Private Benchmarks]]
- [[Spec-Driven Development]]
- [[Agent Verification|Computer Use Verification]]
- [[Code Review Agents]]
- [[Agent Skills]]

## Notable Quotes

- "you should think of your factories as something that you define in code." ([[raw/software-factories/warp/transcript.txt]])
- "what your coding agents are doing is the raw material for improving that." ([[raw/software-factories/warp/transcript.txt]])
- "about creating these loops where agents can identify problems and then fix them." ([[raw/software-factories/warp/transcript.txt]])
- "really set up something that you can measure and improve." ([[raw/software-factories/warp/transcript.txt]])

## Open Questions

- No publication date or event name in the source; the page uses the ingest date. Screenshots were captured 2026-11-12.
- The transcript is auto-generated: "Cloud Code" is Claude Code, "sweet bench" is SWE-bench, "pie" is probably the Pi agent. Model numbers differ between speech ("GLM 53 flash", "GPT 56") and screen (glm 5.3 flash, gpt-5.6-sol); the screen values are used above.
- The demo is the vendor's own product on its own staging environment; the numbers are not independently verified.
