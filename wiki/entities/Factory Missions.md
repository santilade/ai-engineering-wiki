---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/web/factory-2-0-from-coding-agents-to-software-factories]]", "[[raw/software-factories/web/factory-inside-the-software-factory]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]"]
related: ["[[Factory AI]]", "[[Tereza Tížková]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[2026-07-18 Inside the Software Factory]]", "[[Long-Running Agents]]", "[[Multi-Agent Systems]]", "[[Agent Verification]]", "[[Definition of Done]]", "[[Loop Engineering]]", "[[Progressive Autonomy]]", "[[Validation Engineering]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Luke Alvoeiro]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Case Harness]]", "[[Generator-Evaluator Loop]]", "[[Computer Use]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Alexander Embiricos]]", "[[Agent Skills]]", "[[Bitter Lesson]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[Software Factory]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]"]
supersedes: []
superseded_by: []
tags: [software-factories, long-running-agents, multi-agent, product]
aliases: [Missions, Factory Mission, Mission Control, validation contract]
---

Missions is [[Factory AI|Factory]]'s product for long-running, multi-agent work: an orchestrator plans the work and writes a validation contract, worker agents build it, and validators who did not write the code check it, in a loop that can run for hours, days or weeks ([[2026-09-27 What It Actually Takes to Build a Software Factory]]; [[2026-06-15 Factory 2.0]]). Its May 2026 presentation adds structured handoffs, serial execution of features, a chosen model per role and orchestration logic kept in prompts and skills ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). Vendor descriptions only; no independent measurement is in the wiki.

## Details

### Place in Factory's product line

- The top step of Factory's autonomy spectrum (Droid agents or skills → Automations → Droid Computers → Missions): "multi-agent autonomous execution of complex tasks over hours or days, with work split into parallel tracks" ([[2026-06-15 Factory 2.0]]). See [[Progressive Autonomy]].
- For work with several features: a plan, milestones and validation, started with `/missions`; agree features, milestones and acceptance criteria before execution, and check each milestone's integrated result. The documentation's prerequisite: "Your codebase needs an automated, scriptable way to exercise the app the way a user would" ([[2026-07-18 Inside the Software Factory]]).
- Timeline slide (Sep 2026): "long-running Factory Missions" sit with persistent environments and Claude Code at the start of the software-factory era ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

### Architecture (as presented in Sep 2026)

- The orchestrator turns a goal into milestones and then commit-size features, and writes the conditions for done ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Workers "work in a sequence. So they don't work in a swarm or parallel." Each hands its result to the next, which gives a fresh context, "kind of fresh head"; each worker may run parallel subagents for small tasks such as web research ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). See [[Multi-Agent Systems]].
- The **validation contract** is written by the orchestrator "before any code". Two validators judge against it ([[2026-09-27 What It Actually Takes to Build a Software Factory]]):
  - Scrutiny validator: a fresh reviewer that reads the code and trajectory (tests, typecheck, lint, code review); "sees the code, but didn't write it".
  - User-testing validator: "the true black box: never reads the source"; drives the running app with computer use and checks behavior against the contract (dummy dashboard vs functioning dashboard).
- Validators flag anything that should come back as new fix features; milestones are re-validated; the loop repeats "until quality bar is met". A mission is "loops in the loop" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). See [[Agent Verification]] and [[Definition of Done]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-13-50.jpg]]

### Architecture (as presented in May 2026)

[[Luke Alvoeiro]], who leads Factory's core agent harness, gave the earlier and more detailed account at AI Engineer Europe ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]):

- Missions composes four of five multi-agent strategies: delegation (orchestrator spawns workers and research agents), creator-verifier (implementation and validation always in separate agents), broadcast (validation contract and shared state every agent reads) and negotiation (orchestrator reviews handoffs and accepts or rescopes). Direct peer-to-peer communication is left out ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). See [[Multi-Agent Systems]].
- The validation contract can hold hundreds of assertions; each feature gets one or more, and the features together must cover all of them ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Validators run after each milestone. The scrutiny validator spawns a code-review agent per completed feature; the user-testing validator drives the live app like a QA engineer. "Neither validator has seen the code before ... validation is adversarial by design" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Structured handoffs: each worker reports what was implemented, what was left undone, commands run with exit codes, issues found, and whether it followed the orchestrator's procedures; errors are caught at milestone boundaries and corrective features scoped ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Serial execution: one worker or validator at a time, each worker inheriting the codebase through git; parallelism only for read-only work (codebase exploration, API research, documentation reads, validation reviews). "Slower on paper. But for multi-day runs, correctness compounds" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Shared-state files on the slide: `features.json`, `handoffs.jsonl`, `validation-contract.md`, Agent Skills and "+7 more files" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- A model per role ("Droid whispering"): planning wants slow careful reasoning, implementation code fluency and fast tool use, validation strict instruction following, ideally from a different provider to avoid training-data bias. The structure is said to let missions succeed "even using open-weight models" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). See [[Model Routing]].
- Orchestration logic lives in about 700 lines of prompts and skills, not a state machine; worker behavior comes from skills the orchestrator writes per mission; a thin deterministic layer only triggers validation and blocks progress while handoff issues are open. "Missions ensure discipline. The models provide intelligence" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). See [[Bitter Lesson]].
- **Mission Control** is the dashboard for multi-day runs: percent complete, budget spent, the active worker, handoff summaries, validator findings and course changes ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-16-36.jpg]]

### Reported runs (vendor numbers)

- Slack clone (May 2026 slide): 16.5 h total, orchestration 2.3%, implementation 60.5%, validation 37.2%; 185 agent runs (1 orchestrator, 63 workers, 27 validators, plus subagents); 778.5M tokens, of which 744.9M cache reads; 38.8k lines of code, 52.5% tests, 89.25% statement coverage. "Validation never succeeds on the first go"; follow-up features are almost always created ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- The longest mission ran 16 days; Factory believes missions can run for 30 (May 2026) ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-13-58.jpg]]


- Production missions: 14% run over 24 hours; the longest ran 16 days (slide citing factory.ai/news/missions, 2026) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). See [[Long-Running Agents]].
- One customer mission ran about 16 hours (a live-watched example shows 15h 43m); validation took about 40% of it ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- An engineer migrating codebases with Droid needed the user-testing validator because other products produced a non-interactive "dummy result" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

## Relationships

- Product of [[Factory AI]]; presented by [[Luke Alvoeiro]] (May 2026) and [[Tereza Tížková]] (Sep 2026).
- Inference: the split of a reviewer that reads code and a black-box tester that never does matches the clean-context verifier that Cognition endorses for generator-verifier loops ([[2026-11-30 Orchestration Engineering Research]]).
- Inference: the validation contract and validators that did not write the code parallel the sprint contract and separate evaluator in Anthropic's [[Generator-Evaluator Loop]]; neither source compares them.
- See also: [[Agent Skills]], [[Prompt Caching]], [[Software Factory]].

## Open Questions

- Sequence or parallel tracks? The Sep 2026 talk says workers run in sequence, not in parallel; the June 2026 announcement says work is "split into parallel tracks" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]; [[2026-06-15 Factory 2.0]]). The May 2026 talk sides with sequence ("only one worker or validator running at any given point in time") and names further parallelizing missions as an open question ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). Two Factory talks against one announcement; unresolved.
- The 14% / 16 days / 40% figures are Factory's own and come without a distribution or task mix.
- Where wall-clock time goes: Alvoeiro says most mission time is spent in user-testing validation, yet his Slack-clone slide shows implementation 60.5% and validation 37.2% ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). Tížková's 16-hour customer mission spent about 40% on validation ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). Inference: the 16.5-hour Slack clone and the 16-hour (15h 43m) customer run may or may not be the same mission; neither source says.
- Do validators see the code? Alvoeiro: "neither validator has seen the code before". Tížková's slide: the scrutiny validator "sees the code, but didn't write it" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]; [[2026-09-27 What It Actually Takes to Build a Software Factory]]). Inference: both mean the validator was not involved in writing it.
- Prompts or a state machine? [[Case Harness|Case]] ([[Nick Nisi]], same conference series, April 2026) went the other way: a skill-based version forgot and skipped steps, so its control flow moved into a TypeScript state machine with gates; "enforce with code, not prompts" ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- Chat or a dashboard? Factory says a chat interface does not fit work that lasts days and built Mission Control ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]); [[Alexander Embiricos]] ([[OpenAI]], July 2026) calls chat "underrated" and puts a chat first in the Codex app, with a collaborative UI to dig in ([[2026-07-09 The Golden Age of AI Engineering]]). Inference: Embiricos's "single entity you can ask for anything" and Mission Control's progress view may serve different moments; both kept.
- Multi-day missions meet compute limits: AWS micro-VMs cap sessions at 8 hours, so Factory snapshots and rehydrates sandboxes mid-mission; how reliably this swap works is not reported ([[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]).
