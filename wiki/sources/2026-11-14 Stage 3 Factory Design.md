---
type: source
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Software Factory]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Warp]]", "[[Open WebUI]]", "[[LiteLLM]]", "[[Honcho]]", "[[Agent Loop]]", "[[Loop Contracts]]", "[[Run Record]]", "[[Retrospective Loop]]", "[[Factory Benchmarks]]", "[[Agent Verification]]", "[[Project Readiness]]", "[[Sampled Review]]", "[[Pathfinder]]", "[[Gardening Loops]]", "[[Code Review Agents]]", "[[Spec-Driven Development]]", "[[Agent Evaluation]]", "[[Agent Gateway]]", "[[Factory Engineering]]", "[[Harness Engineering]]", "[[Hermes]]", "[[Inner Loop and Outer Loop]]", "[[OpenCode]]", "[[Progressive Autonomy]]", "[[ai-code-review]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[Skill Libraries Compared]]", "[[One-Way and Two-Way Doors]]", "[[Constraint-Driven Development]]", "[[Grilling]]", "[[Context Engineering]]", "[[Agent Orchestration Patterns]]", "[[Skill Evals]]", "[[Deterministic Agent Guardrails]]", "[[Ubiquitous Language]]", "[[Encode Lessons in Structure]]", "[[Warp Factories]]", "[[Matt Pocock Skills]]", "[[Pydantic AI]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Confirmed Past Session Conclusions#Fixed Worker Pool With Job Slots]]", "[[2026-11-28 Confirmed Past Session Conclusions#Own React Chat Not Open WebUI]]", "[[2026-11-28 Confirmed Past Session Conclusions#Bug Intake Flow]]", "[[2026-11-22 Factory Project Docs Snapshot#Architecture]]", "[[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]"]
tags: [software-factories, poc, factory-architecture, agent-orchestration, agent-verification, self-improvement]
---
The vault owner's own draft design (from a design discussion on 2026-11-14) for "Stage 3" of their [[Software Factory]] proof of concept (the [[Factory Project]] POC). Its choices are POC proposals as of 2026-11-14, not final decisions: agent loops move from a laptop to a cloud platform, every run is recorded and scored, the factory proposes its own improvements, and a person reviews only a risk-based sample of merge requests ([[raw/software-factories/stage-3-factory-design]]).

## Summary

The document records what the POC design had settled for now, preferred and left open as of 2026-11-14; it is a draft design for a POC, not a work plan ([[raw/software-factories/stage-3-factory-design]]). It maps the factory onto the seven-layer stack from the [[Warp]] Factories talk and adds two layers (Policy, Verification), then specifies each layer: access, factory-as-code monorepo, data and context, compute, inference, orchestration, improvement, policy and verification ([[raw/software-factories/stage-3-factory-design#The seven layers]]). It ends with 13 open decisions and a "to check" list ([[raw/software-factories/stage-3-factory-design#13. Open decisions]]).

## Key Points

Each point below is a factory POC proposal as of 2026-11-14. None is final.

### Goal and stages

- Stage 2 (today) is an experiment: loops run on a laptop and a person reviews each MR. Stage 3 (target): loops run in a cloud factory and a person reviews a sample of MRs, with the sample set by the risk tier ([[raw/software-factories/stage-3-factory-design#1. Goal]]).
- Stage 3 is a new design and need not keep Stage 2's local shape ([[raw/software-factories/stage-3-factory-design#1. Goal]]).
- Proposed order of work: (1) cloud runner with run record and review of each MR; (2) scorers, benchmarks, retrospective loop; (3) sampled review ([[raw/software-factories/stage-3-factory-design#1. Goal]]).
- The improvement model comes from the [[Warp]] Factories talk: log everything, score runs, find pain points, propose a fix as an MR, prove it with a benchmark of real past work ([[raw/software-factories/stage-3-factory-design#1. Goal]]).

### Vocabulary

- Loop: one workflow (plan, implement, verify); the unit a team runs, tests and improves alone. Agent: model + harness + skills + tools; a loop holds one or more agents and decides how they cooperate ([[raw/software-factories/stage-3-factory-design#2. Concepts]]).
- Contract: shape of one result kind (plan, spec, ticket, branch, MR, verification report). Envelope: same small label on every result, read by the dispatcher. Work item: one ID from idea to merge, the Jira key. Run: one execution of one loop. Run record: config, input, trace, outcome. Tenant: a team ([[raw/software-factories/stage-3-factory-design#2. Concepts]]).
- "Extend only": a project can add facts, knowledge, checks, skills in named slots and benchmark tasks, and can make rules stricter. It cannot remove a step, loosen a rule, or change stage sequence, gates, agent contract or guard block/ask rules ([[raw/software-factories/stage-3-factory-design#Extend only]]).

### Architecture and layers

- One platform, many clients. Loops run only in the cloud; a laptop is a client ([[raw/software-factories/stage-3-factory-design#3. Architecture]]).
- Platform parts: Gateway (one MCP server hosting all connectors: Jira, GitLab, Confluence, Grafana; holds identity, secrets, policy, log), Loop API, Dispatcher, Runner, Store, Improvement engines, Skill registry, Model proxy ([[LiteLLM]] in front of self-hosted models) ([[raw/software-factories/stage-3-factory-design#3. Architecture]]).
- Clients: [[Open WebUI]], the local harness, Jira, GitLab, the dashboard ([[raw/software-factories/stage-3-factory-design#3. Architecture]]).
- The model proxy sees every model call and the gateway sees every connector call; together they give policy and most of the trace for any harness ([[raw/software-factories/stage-3-factory-design#3. Architecture]]).
- Layers: 00 Factories as code, 01 Data and context, 02 Compute, 03 Inference, 04 Improvement, 05 Orchestration, 06 Access, plus added Policy and Verification. All are "defined" except Compute (defined as an interface) and Policy (partly defined; risk tiers and sample rates open) ([[raw/software-factories/stage-3-factory-design#The seven layers]]).

### People and access (layer 06)

- Roles: factory engineer (all teams, loops, benchmarks), team lead (one team's stats, logs, usage, config, secrets), developer (plan, ask, start loops, take tickets by hand), PM (plan, ask, mark tickets for the factory). A loop owner is the factory engineer who approves MRs to that loop ([[raw/software-factories/stage-3-factory-design#Roles]]).
> [!warning] Superseded (2026-11-17): see [[2026-11-28 Confirmed Past Session Conclusions#Own React Chat Not Open WebUI]]. The factory POC chat is its own React chat in the dashboard, not Open WebUI extended by functions. The two lines below keep the 2026-11-14 proposal.
- Ecosystem: Jira is the cockpit, the factory is the workers, GitLab is where people review, merge and deploy, Open WebUI and the local harness are where plans are made ([[raw/software-factories/stage-3-factory-design#The ecosystem]]).
- The weak point is the input: specs and tickets must be good. Planning loops (pathfinder, to-spec, create-tickets) handle this; planning is the only part that needs a person while it works ([[raw/software-factories/stage-3-factory-design#The ecosystem]]).
- The platform, not the client, checks permissions. Open WebUI holds no factory state and is extended by functions only, without changing the fork's source. Free chat: person picks the model; a loop: loop config picks it ([[raw/software-factories/stage-3-factory-design#The ecosystem]]).
- Local work: the laptop runs no loops and no guard. `kitchen login` connects the local agent to the gateway. Work "by hand" is pushed and then goes through the same cloud steps as agent work; the cloud re-checks every push. Free local work is logged only on `/log-session` ([[raw/software-factories/stage-3-factory-design#Local work]]).
- Multi-tenancy: SSO everywhere, teams from SSO groups; people call the gateway as themselves, cloud agents as the project bot. Team limits are in tokens and parallel runs; because models are self-hosted, the limit is GPU capacity, not money ([[raw/software-factories/stage-3-factory-design#Multi-tenancy]]).

### Factory as code (layer 00)

> [!warning] Superseded in part (2026-11-17): see [[2026-11-28 Confirmed Past Session Conclusions#Own React Chat Not Open WebUI]]. The `chat/` folder of Open WebUI functions is replaced by the factory POC's own React chat.
- One monorepo (`factory/`): `factory.yaml` (loops, routes, runners, model mapping), `contracts/`, `lib/` (skills, connectors, guard, tools), `loops/<loop>/` (loop.yaml, workflow, agents, skills, scorers, bench, experiments, tests, OWNERS), `platform/` (gateway, api, runner, dispatcher, store, improve), `dashboard/`, `chat/` (Open WebUI functions), `cli/` (kitchen: login, take, check, init), `templates/` ([[raw/software-factories/stage-3-factory-design#5. Factory as code (layer 00)]]).
- Imports go one way: lib, loops, platform, dashboard. A loop never imports another loop. One deployable system with strong module borders, not microservices; platform and loops deploy separately ([[raw/software-factories/stage-3-factory-design#5. Factory as code (layer 00)]]).
> [!warning] Superseded in part (2026-11-22): see [[2026-11-22 Factory Project Docs Snapshot#Architecture]]. As of 2026-11-22 where shared parts live is still open decision 3, with "owned by the loop first" as the recommendation; the first build follows it.
- Shared parts: a skill stays in its loop until a second loop uses it unchanged, then moves to `lib/`. Near-identical skills: small differences become an overlay naming the base skill and its hash ([[raw/software-factories/stage-3-factory-design#5. Factory as code (layer 00)]]).

### Data and context (layer 01)

- Secrets in Pleasant; the dashboard is a write-only form; changes logged without values; agents never see connector secrets because the gateway attaches them ([[raw/software-factories/stage-3-factory-design#Secrets]]).
- Main rule: everything that changes how an agent works on a project lives in git, so a run record names one commit and a benchmark can repeat the run ([[raw/software-factories/stage-3-factory-design#Knowledge and memory]]).
- Knowledge homes: factory knowledge in the factory repo; project knowledge (`KITCHEN.md`, glossary, architecture, decisions) in the project repo; outside knowledge read live through the gateway; lessons as store proposals then MRs; personal memory in [[Honcho]] ([[raw/software-factories/stage-3-factory-design#Knowledge and memory]]).
- Honcho holds only person-related memory, is private to the person, and is not read by loops that run without a person; a run record notes any use of personal memory ([[raw/software-factories/stage-3-factory-design#Knowledge and memory]]).
- Loop memory (undecided idea): per-loop-per-project memory, possibly filled by a wrapper loop that extracts lessons from run records. Open issues: conflict with the git rule (run record must name memory version), benchmark leakage (no or frozen memory), expiry, and prompt injection from bug-report text ([[raw/software-factories/stage-3-factory-design#Loop memory (idea, not decided)]]).

### Compute (layer 02)

- Three environments: Test (VM, sandbox repos or mocks), Staging (Kubernetes, replay of real past runs), Prod (Kubernetes, real projects). Code moves up; data moves down as prod runs become staging benchmark tasks ([[raw/software-factories/stage-3-factory-design#Environments]]).
- In staging the gateway is in replay mode. New loop versions go to prod first as a canary. Before prod volume, the factory runs on its own repo and one pilot team ([[raw/software-factories/stage-3-factory-design#Environments]]).
- One run = one fresh, stateless, non-root sandbox with CPU/memory/time limits; its network reaches only the gateway, model proxy and package registry ([[raw/software-factories/stage-3-factory-design#The sandbox]]).
- Runner contract: commands start/status/stop/resume; states queued, preparing, running, waiting for a person, done, failed, cancelled, timed out. A run waiting on a person checkpoints and stops its sandbox. Infra failures retry; agent failures do not and report to the ticket ([[raw/software-factories/stage-3-factory-design#The runner contract]]).
- Benchmark tasks come from prod runs: "Data moves down: prod runs become benchmark tasks for staging" ([[raw/software-factories/stage-3-factory-design#Environments]]).

### Inference (layer 03)

> [!warning] Superseded in part (2026-11-22): see [[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]. In the factory POC build each piece names its exact model, with no purposes and no default.
- All calls go through LiteLLM to self-hosted models. Loop configs name models by purpose (`large`, `fast`); one file maps purpose to model, and each loop's benchmark decides the mapping ([[raw/software-factories/stage-3-factory-design#8. Inference (layer 03)]]).
- The run record keeps full model name, version and quantization, and notes fallbacks; fallback is off for benchmark runs. Each run gets its own short-lived key carrying the team ([[raw/software-factories/stage-3-factory-design#8. Inference (layer 03)]]).
- A scorer uses a different model than the author; a person labels a sample to check the judge. Verification can use about 70% of tokens (as reported by teams that work this way), which GPU planning must include ([[raw/software-factories/stage-3-factory-design#8. Inference (layer 03)]]).
- Each loop sets its harness behind a common adapter. First two: OpenCode (coding harness) and [[Pydantic AI]] (agent framework; its adapter supplies the skills) ([[raw/software-factories/stage-3-factory-design#Harness]]).

### Orchestration (layer 05)

- A loop never calls another loop. It writes a contract result and sends an event; the dispatcher routes per `factory.yaml` ([[raw/software-factories/stage-3-factory-design#9. Orchestration (layer 05)]]).
- Example chain: to-spec (plan to spec), create-tickets (spec to tickets), implement (ticket to branch), to-mr (branch to MR), verify (spec and MR to verification report). The list is not final ([[raw/software-factories/stage-3-factory-design#9. Orchestration (layer 05)]]).
> [!warning] Superseded (2026-11-22): see [[2026-11-28 Confirmed Past Session Conclusions#Bug Intake Flow]]. The factory POC bug intake goes triage, diagnose, decide, then an MR or the feature flow, and the reported Jira issue is the work item.
- Planned bug intake loop: groups related reports, tries to reproduce, emits one root-cause ticket or a reasoned rejection; a Grafana alert can start it, closing the loop from monitoring back to work ([[raw/software-factories/stage-3-factory-design#9. Orchestration (layer 05)]]).
- Planned gardening loops: schedule-started scans (for example for banned patterns) that list findings but do not fix them; low risk, so first candidates for sampled review ([[raw/software-factories/stage-3-factory-design#9. Orchestration (layer 05)]]).
- [[Pathfinder]] is a hybrid chat/loop planner for efforts too big for one session: a map of question nodes stored in the factory. Grilling nodes are answered only by the person in a live session; research and prototype nodes run as factory runs (prototypes on throwaway branches). Writes are versioned; when no node is open the map becomes the plan result. Format comes from the kitchen pathfinder (`map.md`, `plan map --json` version 3) ([[raw/software-factories/stage-3-factory-design#Pathfinder: a hybrid loop]]).
- The AI review bot stays in GitLab CI (usable by any team with one `include`), but counts as a factory loop: it sends findings and transcripts to the store, its findings are a contract a loop can fix, and human replies (dismissed, refuted, resolved) are outcome data. Risks: GPU load outside the factory queue, and project-replaced reviewers vs "extend only" ([[raw/software-factories/stage-3-factory-design#The review bot]]).
- Envelope fields: contract name and version, work item, producer run ID, project and commit, status (done, rejected, failed, needs a person), references with hashes. It carries references, not copies ([[raw/software-factories/stage-3-factory-design#The envelope]]).
- Rules: a loop accepts a contract, not a producer; producer and consumer both validate; gate approvals name the hash; a loop can reject input (rejections are retrospective data); manual work makes the same handover; events are idempotent; contract changes are additive or versioned, checked by CI contract tests ([[raw/software-factories/stage-3-factory-design#Rules]]).

### Improvement (layer 04)

- Run record blocks: Config, Input, Trace, Outcome. The outcome (review comments, requested changes, merged/reverted, CI) arrives later and is the most important block, because it says what "good" was ([[raw/software-factories/stage-3-factory-design#The run record]]).
- Retrospective loop: score, find (failures, low scores, rejections, human corrections), group by loop and cause, rank by frequency times wasted time and tokens, propose an MR with run links as evidence, gate by a person in the dashboard ([[raw/software-factories/stage-3-factory-design#The retrospective loop]]).
- Factory findings go to the factory repo (loop owner approves), project findings to the project repo (team approves). A lesson seen in three or more projects is promoted to a factory lesson. Factory changes need a benchmark result before merge ([[raw/software-factories/stage-3-factory-design#The retrospective loop]]).
- Fix at the highest level that works: check (lint, type, CI, test) first, then tool, then skill or document ([[raw/software-factories/stage-3-factory-design#The retrospective loop]]).
- A benchmark task is a frozen past run: repo at the pre-work commit, the input, the known result. Runs use replay mode and cannot push. An experiment is a config overlay that changes one thing ([[raw/software-factories/stage-3-factory-design#The benchmark system]]).
- One scorer serves both prod scoring and benchmark grading (no separate grader); for example, code is scored with the tests of the real merged MR, a spec by a judge against the approved one ([[raw/software-factories/stage-3-factory-design#The benchmark system]]).
- Benchmark risks and answers: chance (repeat runs), GPU load (small sets, only touched loops, low priority), leak (hide later commits), overfit (hold-out set), privacy (team-scoped), age (refresh) ([[raw/software-factories/stage-3-factory-design#The benchmark system]]).
- Dashboard metric groups: Automation (agent vs hand share, human interactions per MR), Cycle time, Usage (tokens per MR, verification and scoring share), Quality (revert rate, performance regression check). A factory can produce MRs faster than people review them; a cap on open agent MRs per team is a possible rule ([[raw/software-factories/stage-3-factory-design#Metrics]]).
- For now people watch the review wait time by hand; a limit of open agent MRs for each team is a possible later rule ([[raw/software-factories/stage-3-factory-design#Metrics]]). A benchmark run keeps its work on a local branch in the sandbox, which cannot push, and the branch is deleted with the sandbox ([[raw/software-factories/stage-3-factory-design#The benchmark system]]).

### Policy

- The design moves the guard into the gateway for local and cloud agents. Three gates: plan approval, dispatch, merge; only a person approves a plan ([[raw/software-factories/stage-3-factory-design#11. Policy]]).
- Risk tier comes from the real diff, not the plan estimate. Sample rate depends on revertability and verification evidence strength; hard-to-revert plus weak evidence always gets human review. Trust is granted per project. Tiers and rates are not defined yet ([[raw/software-factories/stage-3-factory-design#11. Policy]]).

### Verification

- Checks answer "does it build and pass tests", review answers "is the code good", verification answers "does the change do what the spec says" ([[raw/software-factories/stage-3-factory-design#12. Verification]]).
- Four levels: 1 build, lint, types; 2 tests; 3 spec check (evidence per acceptance criterion); 4 behaviour (run the app, use it, record, and search for breakage) ([[raw/software-factories/stage-3-factory-design#Levels]]).
- The verifier is not the author (clean context, different model if possible). Per-criterion report: passed, failed, not verified, unstable, not applicable, with evidence links. Acceptance criteria must be checkable. Diffs that delete tests, loosen assertions, change CI, or add suppressions get flagged. Reviewers see evidence first, code second ([[raw/software-factories/stage-3-factory-design#12. Verification]]).
- In the design, the factory fixes the levels, report contract, verifier independence and weakened-test flag; each project configures commands, type (`web-app`, `api`, `cli`, `library`), app start, test data and its `verify-<app>` skill. A project cannot skip a level ([[raw/software-factories/stage-3-factory-design#Who defines what]]).
- The verifier's benchmark is the set of past MRs that had a bug ([[raw/software-factories/stage-3-factory-design#Who defines what]]).
- [[Project Readiness]]: automating a loop on an unprepared project only produces more bad code. Effort order: code structure and APIs, fixed checks, verification, then text (rules, skills, `AGENTS.md`) last ([[raw/software-factories/stage-3-factory-design#Project readiness]]).
- A prepared project has one way to do each thing (agents copy what they see), a lint rule per known bad pattern, lint messages that explain the real fix, few comments (agents copy shortcut justifications), and a feature map for UI apps. Onboarding: assess (readiness score), prepare (gardening loops), feature work ([[raw/software-factories/stage-3-factory-design#Project readiness]]).

### Open decisions and checks

> [!warning] Superseded in part (2026-11-18): see [[2026-11-28 Confirmed Past Session Conclusions#Fixed Worker Pool With Job Slots]]. The factory POC's current runner choice is 2-3 fixed workers with 4-8 job slots, not one pod per run. The long-term runner question stays open (see Open Questions).
- Preferred options in the design (as of 2026-11-14, not final): one pod per run if infra permits; k3s for the test VM; shared parts owned by the loop first; cloud loops reach connectors through the gateway; pilot on a project with good tests and small tickets; one local harness first; plan loop reads Honcho; code index as per-project cache; risk tiers later with prod data ([[raw/software-factories/stage-3-factory-design#13. Open decisions]]).
- To check: Open WebUI license (branding must stay above 50 users, or enterprise license), SSO for API access, Docker-starting tests in pods, kitchen guard precedence, why the agent driver was removed from kitchen on 2026-11-02, GitLab MR-comment triggers ([[raw/software-factories/stage-3-factory-design#14. To check]]).
- To check: whether the GitLab edition in use can start a loop from an MR comment (a webhook for comment events and a bot user) ([[raw/software-factories/stage-3-factory-design#14. To check]]).

## Entities

- [[Factory Project]]: the factory POC monorepo this draft design specifies.
- [[Kitchen Project|Kitchen]]: the Stage 2 local POC tooling; also the name of the factory CLI and of `KITCHEN.md`.
- [[Warp]]: source of the Factories talk and its seven-layer model.
- [[Open WebUI]]: chat client, extended by functions only.
- [[LiteLLM]]: model proxy in front of self-hosted models.
- [[Honcho]]: personal memory store.

## Concepts

- [[Software Factory]]
- [[Agent Loop]]
- [[Loop Contracts]]
- [[Run Record]]
- [[Retrospective Loop]]
- [[Factory Benchmarks]]
- [[Agent Verification]]
- [[Project Readiness]]
- [[Sampled Review]]
- [[Pathfinder]]
- [[Gardening Loops]]
- [[Code Review Agents]]
- [[Spec-Driven Development]]

## Notable Quotes

- "A loop accepts a contract, not a producer." ([[raw/software-factories/stage-3-factory-design#Rules]])
- "The weak point is the input." ([[raw/software-factories/stage-3-factory-design#The ecosystem]])
- "Most proposals will be rejected. A rejection is data." ([[raw/software-factories/stage-3-factory-design#The retrospective loop]])
- "A check stops the mistake for each agent and each person, and it uses no context." ([[raw/software-factories/stage-3-factory-design#The retrospective loop]])
- "\"Not verified\" is a permitted answer." ([[raw/software-factories/stage-3-factory-design#12. Verification]])
- "Agents copy what they see, so one bad pattern spreads." ([[raw/software-factories/stage-3-factory-design#Project readiness]])

## Open Questions

- Open decision 1 preferred one Kubernetes pod per run, but the factory repository README describes a fixed group of worker pods that take runs from a queue ([[raw/software-factories/factory-repo/README]]). Inference: the POC build chose the other option, or the design is older than that choice. On 2026-11-28 the vault owner confirmed the factory POC's current choice (as of 2026-11-18): 2-3 fixed workers with 4-8 job slots, because the infra team must approve every pod ([[2026-11-28 Confirmed Past Session Conclusions#Fixed Worker Pool With Job Slots]]). The long-term question "one pod per run vs fixed worker pool" stays open: on 2026-11-21 the vault owner still listed runners and resources as unsure ([[2026-11-28 Confirmed Past Session Conclusions#Fixed Worker Pool With Job Slots]]).
- The metrics section says "three groups" but its table lists four (Automation, Cycle time, Usage, Quality) ([[raw/software-factories/stage-3-factory-design#Metrics]]).
- Risk tiers, sample rates, the final list of loops and contracts, and loop memory are undecided ([[raw/software-factories/stage-3-factory-design#13. Open decisions]]).
