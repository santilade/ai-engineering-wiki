---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/SNAPSHOT]]", "[[raw/software-factories/factory-repo/AGENTS]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/factory-repo/templates/project.yaml]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/factory-repo/docs/dashboard-and-chat]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.14.41.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.15.46.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.16.18.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.17.09.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.18.03.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.33.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.20.08.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.02.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.34.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.22.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.23.57.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.24.33.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.19.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.26.58.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.27.56.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.28.39.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.02.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.29.36.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]"]
related: ["[[Warp]]", "[[Zach Lloyd]]", "[[Software Factory]]", "[[Factory Engineering]]", "[[Retrospective Loop]]", "[[Agent Evaluation]]", "[[Factory Benchmarks]]", "[[Agent Verification]]", "[[Spec-Driven Development]]", "[[Code Review Agents]]", "[[Agent Skills]]", "[[Agent Orchestration Patterns]]", "[[Claude Code]]", "[[Factory Project]]", "[[Run Record]]", "[[Context Engineering]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[Agent Gateway]]", "[[Harness Engineering]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-10-16 AI Kitchen Operating Model]]"]
supersedes: []
superseded_by: []
aliases: [Warp Factory, Wilson factory, wilson]
tags: [software-factories, cloud-agents, agent-evals, model-benchmarking, platform-engineering]
---
[[Warp]]'s closed-source platform for building cloud software factories: sandboxed agents defined in a repository, scored by judge agents, compared on private benchmarks, and improved by agents that open PRs against the factory definition ([[2026-11-28 Warp Cloud Software Factories Talk#Summary]]). [[Zach Lloyd]] demos it on Warp's own internal factory "wilson". Its seven-layer stack and improvement recipe are the model for the vault owner's [[Factory Project]] POC (as of 2026-11-14) ([[2026-11-14 Stage 3 Factory Design#Goal and stages]]).

## Details

### Position

- Not open source and not enterprise-only; "overkill for an individual" (a [[Claude Code]] subscription fits better), valuable at about 10+ engineers ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]]).
- Warp treats the factory as infrastructure, not a product or AI teammate: open (any model, any harness), adaptable to existing infra, defined in code, "measurement first on your own data", with "AI sovereignty" over data, compute and inference ([[2026-11-28 Warp Cloud Software Factories Talk#Factory as Infrastructure]]).
- The motive: local interactive agents are bottlenecked on a person, hard to cost-control, hard to govern and a security risk; the fix is sandboxed cloud agents in a loop of triage, spec, implement, verify, ship and monitor, with humans reviewing spec, code and product ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]).

### The stack (seven layers)

- 00 factories as code, 01 data and context, 02 compute, 03 inference, 04 improvement, 05 orchestration, 06 access; the lower layers can be Warp-hosted or customer-hosted ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
- Orchestration supports the Warp, Claude Code and Codex harnesses; inference supports bring-your-own models via Bedrock or Vertex; compute supports computer use with video and image output ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
- Access through a Factory MCP from any coding agent, Slack/Teams, Jira/Linear, GitHub/GitLab, web/mobile and an API/SDK ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).

### Factory definition in a repo

- Warp's factory lives in the repo `warpdotdev/factory-dev`: agent definitions, automations, benchmarks, runners, scorers, skills, webhooks and a `factory.yaml` (schemaVersion v1alpha1) listing target repositories and benchmark repo substitutions ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Definition in a Repo]]). See [[Factory Engineering]].
- Each agent is an `agent.md` with frontmatter (description, agentType, model, runner, mcpServers) and a prompt body; agent config is read-only in the UI and managed in GitHub ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]).
- A bot commits changes to the factory repo, for example restoring a one-pass adversarial review limit ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Definition in a Repo]]).

### Workflow and agents

- An orchestrator agent, "Foreman", routes work to triage, spec, implementation and code review agents; wilson also has a design agent that builds competing Figma mocks ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]).
- Foreman's prompt: reach the goal at the lowest cost; each stage costs more; an unwanted PR is the most expensive mistake; ask before moving to a costlier stage ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]).
- The spec agent "writes and drives approval of specifications"; the code-review agent routes findings to rework or human resolution ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]). See [[Spec-Driven Development]] and [[Code Review Agents]].
- Work enters from Slack, Linear and GitHub ([[2026-11-28 Warp Cloud Software Factories Talk#Demo of Wilson, Warp's Internal Factory]]).

### Measurement and self-improvement

- UI sections: Dashboard (Productivity, Spending, Scorers), Agents, Automations, Scorers, Self-improvement, Benchmarks, Factory definition, Runs, MCPs and apps, Secrets, Integrations; a run's menu can score it or add it to a benchmark ([[2026-11-28 Warp Cloud Software Factories Talk#Demo of Wilson, Warp's Internal Factory]]).
- Scores are LLM-as-a-judge agents that grade every run, for example for redundant tests in the final diff, at about $0.15-0.43 per scoring run; human grading is not built yet ([[2026-11-28 Warp Cloud Software Factories Talk#Scores (Online Evals)]]). See [[Agent Evaluation]].
- Private benchmarks replay past runs across models for a cost-vs-quality graph and a routing strategy; WarpBench 0.1 has 29 implementation tasks from real runs ([[2026-11-28 Warp Cloud Software Factories Talk#Private Benchmarks and Model Routing]]). See [[Factory Benchmarks]].
- Self-improvement agents aggregate failures and propose factory-definition PRs; one fix made implementation agents read matching repository skills after 37 failed runs; 13 of 51 proposals (25%) were approved in the demo ([[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]). See [[Retrospective Loop]] and [[Agent Skills]].
- Wilson's 7-day numbers: 16.6 human interactions per PR, 13h kickoff to merge, 310 PRs opened and 175 merged, 1,857 runs, $17.63 per PR with inference the largest share ([[2026-11-28 Warp Cloud Software Factories Talk#Demo of Wilson, Warp's Internal Factory]]).

### How the factory POC adopts it

| Aspect | Warp Factories | [[Factory Project]] POC (choice as of the cited source's date) |
| --- | --- | --- |
| Layers | Seven layers ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]) | Same seven, plus Policy and Verification ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]) |
| Improvement | Score runs, aggregate failures, PR to factory definition ([[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]) | "Log everything, score runs, find pain points, propose a fix as an MR, prove it with a benchmark of real past work", credited to the Warp talk ([[2026-11-22 Factory Project Docs Snapshot#Goal and stages]]) |
| Routing work | Foreman orchestrator agent ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]) | A loop never calls another loop; a dispatcher routes contract results per `factory.yaml` ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]) |
| Models | Bring-your-own via Bedrock or Vertex; benchmarks pick models ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]) | Self-hosted models behind LiteLLM; benchmarks decide the purpose-to-model mapping ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]) |
| Proposals | 25% approved in the demo | "Most proposals will be rejected. A rejection is data." ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]) |
| Definition | Read-only in UI, managed in GitHub | Read-only in the dashboard, every change an MR by the loop owner ([[2026-11-28 Factory Dashboard Design#Factory definition]]) |

Inference: the factory POC's deterministic dispatcher (Stage 3 design, 2026-11-14) is a deliberate departure from Warp's orchestrator agent, in line with the kitchen POC's rule (2026-10-16) that code does what it can and models get only judgement ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).

## Relationships

- Product of [[Warp]], presented by [[Zach Lloyd]].
- Example of [[Software Factory]]; source of the [[Factory Engineering]] idea ([[2026-11-28 Warp Cloud Software Factories Talk#Two Kinds of Engineering]]).
- Model for the [[Factory Project]] POC design.
- Supports [[Claude Code]] as a harness ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
- Recommends [[Spec-Driven Development]] and computer-use [[Agent Verification]] against PR pile-up ([[2026-11-28 Warp Cloud Software Factories Talk#Q&A]]).

## Open Questions

- All demo numbers are vendor-reported, from Warp's staging environment, and not independently verified ([[2026-11-28 Warp Cloud Software Factories Talk#Open Questions]]).
- The talk has no date or event name; model names differ between speech and screen ([[2026-11-28 Warp Cloud Software Factories Talk#Open Questions]]).
