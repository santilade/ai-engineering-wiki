---
type: synthesis
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/insight-helios]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]"]
related: ["[[Insight Helios]]", "[[Warp Factories]]", "[[Warp]]", "[[Software Factory]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Orca]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[StrongDM]]", "[[poteto]]", "[[Grok Bot]]", "[[pstack]]", "[[Benny]]", "[[Progressive Autonomy]]", "[[Dark Factory]]", "[[Factory Metrics]]", "[[Sampled Review]]", "[[Assistance vs Automation]]", "[[Agent Sandboxing]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[LLM-as-Judge]]", "[[Encode Lessons in Structure]]", "[[Orchestration Engineering]]", "[[Factory Benchmarks]]", "[[Ontology Engineering]]", "[[Cursor]]", "[[2026-11-23 Insight Helios Demo]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-14 All Code Is Slop Except Mine]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-15 Where Is All the Automation]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cloud-agents, spec-driven-development, agent-verification]
aliases: [Helios vs Warp, Factory Spectrum]
---

[[Insight Helios]] and [[Warp Factories]] are two ends of the [[Software Factory|software factories]] in this wiki: Helios is a human-led document and planning factory where coding stays AI-assisted on the developer's laptop, and Warp Factories runs agents in cloud sandboxes from a factory defined in code, scores every run and proposes its own improvements. The other factories do not sit on one line between them: on human review, [[StrongDM]] and parts of [[poteto]]'s setup go further than Warp, and on documents, Helios goes further than all of them.

## Question

How do Insight Helios and Warp Factories differ, and where do [[Orca]], [[Stripe Minions]], [[Spotify Honk]], [[StrongDM]] and poteto's setup ([[Grok Bot]] and [[pstack]]) sit between them? The comparison uses eight dimensions: where agents run, who starts work, human gates, documents and specs, orchestration and roles, verification and scoring, security and governance arguments, and maturity and published numbers.

## Evidence quality

- Helios evidence is second-hand: intake notes from a demo on 2026-11-23, five screenshots and two short follow-up answers. The notes mark each point as told, seen or inferred, and no Insight document or published number backs them ([[2026-11-23 Insight Helios Demo]]).
- Warp evidence is a [[Warp]] vendor talk with a live demo of Warp's own internal factory "wilson" on a staging host; the numbers are not independent ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). An earlier Lloyd talk without a demo gives the same loop and the stage-by-stage design but no numbers ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Orca and pstack evidence is a markdown snapshot of each repository, without source code or helper scripts ([[2026-11-30 Orca Repo]]; [[2026-11-26 pstack Repository Snapshot]]).
- Stripe and StrongDM facts are relayed by the workbook through third parties; the primary posts were not opened ([[2026-10-13 Modern AI Engineering Workbook]]). Spotify facts come from the workbook and the validation research ([[2026-11-30 Validation Engineering Research]]).
- poteto and Grok Bot facts come from poteto's own talks, so the numbers are self-reported ([[2026-11-14 All Code Is Slop Except Mine]]; [[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Analysis

### The two ends

| Dimension | Insight Helios | Warp Factories |
| --- | --- | --- |
| Where agents run | Document agents in a web app on Azure Container Apps (UAT); coding is done "manually", AI-assisted, on the developer's laptop ([[2026-11-23 Insight Helios Demo]]) | Sandboxed cloud agents (Docker image, Kubernetes, any remote environment), Warp-hosted or customer-hosted ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Who starts work | People deposit research in the Library and write the documents with agents; a developer takes a ticket into VS Code ([[2026-11-23 Insight Helios Demo]]) | Engineers put work in through Slack, Linear or GitHub PR comments; scheduled automations and webhooks also start runs; the foreman routes it ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Human gates | The person writes each section with the agent; a document change cannot merge until conflicts and contradictions are solved; Library inputs are "deposited before each gate" ([[2026-11-23 Insight Helios Demo]]) | Three human touchpoints: review of spec, code and product; the foreman asks before a costlier stage; 16.6 human interactions per PR in 7 days ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Documents and specs | One Product Brief, PRD and Architecture Document per project, from fixed templates, "git-like", checked for contradictions, with [[Ontology Engineering]] of unknown mechanism ([[2026-11-23 Insight Helios Demo]]) | A spec agent "writes and drives approval of specifications"; the speaker recommends [[Spec-Driven Development]] against PR pile-up; the factory itself is code, see [[Factory as Code]] ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Orchestration and roles | Nine named role agents with an orchestrator (Amdaris), shown on a Figma prototype; which ones run in the app is unknown ([[2026-11-23 Insight Helios Demo]]) | A foreman dispatches gated steps to triage, spec, implementation, code-review and design agents; each agent definition names MCPs, secrets, prompt, harness, model, host and runner ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Verification and scoring | Document checks: status list, focused review, completeness check, "challenge" of a section; QA Center holds test cases and test runs. No scoring of agent runs is described ([[2026-11-23 Insight Helios Demo]]) | Implementation runs report their checks; LLM-as-judge scorers grade every run; private benchmarks replay past runs; a self-improvement loop turns scorer failures into PRs to the factory ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Security and governance arguments | None recorded in the notes; governance shows as document gates and human-sourced evidence ([[2026-11-23 Insight Helios Demo]]) | Local agents bottleneck on people, are hard to cost-control, can act as the signed-in user if compromised, and cannot be audited; so sandbox them in the cloud, store every run, and offer "AI sovereignty" (own data, compute, inference) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Maturity and numbers | Prototype, internal only, in use on Insight projects; no numbers ([[2026-11-23 Insight Helios Demo#Status as of 2026-11-30]]) | Commercial, not open source, best for teams of about 10 or more engineers; wilson: 310 PRs opened, 175 merged, median kickoff to merge 13h, $17.63 per PR over 7 days ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |

- The core difference is what each system automates. Helios automates the work around code (product, design, delivery, release, QA) and treats coding as no longer the bottleneck ([[2026-11-23 Insight Helios Demo]]). Warp automates the coding loop itself (Triage, Spec, Implement, Verify, Ship, Monitor) and treats the factory as infrastructure, "not as like a product or an AI teammate" ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- In the terms of [[Assistance vs Automation]], Helios keeps coding on the assistance side and Warp argues for the move to "automated development" ([[2026-11-23 Insight Helios Demo]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Inference: both are spec-first, but at different scales. Helios writes one large set of project documents that people own; Warp writes one spec per work item, inside a run that the foreman can stop for a human.

### Where the others sit

| Factory | Where agents run | Who starts work | Human gate before merge | Documents and specs | Verification and scoring |
| --- | --- | --- | --- | --- | --- |
| [[Orca]] | Local desktop by default; also SSH, a remote Orca server, or a cloud VM per worktree on machines the user controls ([[2026-11-30 Orca Repo]]) | A person in the IDE; bots answer from Slack, Linear or GitHub and run on triggers ([[2026-11-30 Orca Repo]]) | People read diffs and send batched line comments back to the agent ([[2026-11-30 Orca Repo]]) | None prescribed; leaves `CLAUDE.md` and `AGENTS.md` to the agent ([[2026-11-30 Orca Repo]]) | Race three agents on one prompt and keep the winner; its own repo gates on `pnpm check:changed` and proof by running ([[2026-11-30 Orca Repo]]) |
| [[Stripe Minions]] | Not stated in the wiki | A create-minion emoji reaction on a Slack message ([[2026-10-13 Modern AI Engineering Workbook]]) | Every PR human-reviewed ([[2026-10-13 Modern AI Engineering Workbook]]) | Blueprints split a task into deterministic routines or agent loops ([[2026-10-13 Modern AI Engineering Workbook]]) | Lint under 5 seconds; at most two CI rounds ([[2026-10-13 Modern AI Engineering Workbook]]) |
| [[Spotify Honk]] | A background agent; its runtime is separate from a verification runtime that wraps CI ([[2026-11-30 Validation Engineering Research]]) | Fleet-wide migrations; the trigger is not described ([[2026-10-13 Modern AI Engineering Workbook]]) | Standard review of every PR; review is the bottleneck ([[2026-10-13 Modern AI Engineering Workbook]]) | Not described | Deterministic verifiers in a stop hook before any PR opens; an LLM judge last, later removed as "too rigid" ([[2026-11-30 Validation Engineering Research]]) |
| [[StrongDM]] | Not stated in the wiki | Specs and scenarios drive agents; defenders say humans still decide what to build ([[2026-10-13 Modern AI Engineering Workbook]]) | None: no human writes or reviews code ([[2026-10-13 Modern AI Engineering Workbook]]) | Specs and scenarios ([[2026-10-13 Modern AI Engineering Workbook]]) | Satisfaction over holdout scenarios with a 90% gate ([[2026-10-13 Modern AI Engineering Workbook]]) |
| poteto ([[Grok Bot]], [[pstack]]) | [[Cursor]] cloud agents started by Grok Bot routines; pstack also runs in local Cursor or Claude Code ([[2026-11-14 All Code Is Slop Except Mine]]; [[2026-11-26 pstack Repository Snapshot]]) | Routines subscribed to channels (bug reports, releases); [[Benny]] triages Slack reports; people use `/poteto-mode` ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-26 pstack Repository Snapshot]]) | Varies by mode: self-merge behind fresh verifiers with morning sampling; Grok Bot fuzz fixes auto-merge; Benny opens draft PRs only; Babysit never merges ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-14 All Code Is Slop Except Mine]]; [[2026-11-26 pstack Repository Snapshot]]) | "the best spec is code"; no planning skill ([[2026-11-26 pstack Repository Snapshot]]) | Verification first, most tokens spent on it; repeated corrections become lint, types and architecture checks; formal verification with TLA+ ([[2026-11-14 All Code Is Slop Except Mine]]; [[2026-11-26 pstack Repository Snapshot]]) |

#### Where agents run

- From laptop to cloud: Helios (laptop), Orca (laptop by default, remote or cloud VM optional), pstack (local or Cursor cloud agents), Grok Bot routines (Cursor cloud agents), Warp (cloud sandboxes) ([[2026-11-23 Insight Helios Demo]]; [[2026-11-30 Orca Repo]]; [[2026-11-26 pstack Repository Snapshot]]; [[2026-11-14 All Code Is Slop Except Mine]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Orca keeps remote compute on "machines and cloud accounts the user controls" and is "not a hosted VPS", which is close to Warp's sovereignty argument without a hosted platform ([[2026-11-30 Orca Repo]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]).

#### Who starts work

- Every factory except Helios lets a message, ticket or event start an agent: Stripe's Slack emoji, Orca bots, Grok Bot routines, Benny, Warp's Slack, Linear and GitHub inputs ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Orca Repo]]; [[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-26 pstack Repository Snapshot]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- In Helios people start the documents and the coding; agents guide with questions ([[2026-11-23 Insight Helios Demo]]). This matters for the definition: StrongDM's and Matt Pocock's definitions have agents and deterministic code start the work ([[2026-10-13 Modern AI Engineering Workbook]]).

#### Human gates

- From most to least human review: Helios (human writes and codes), Stripe and Spotify (every PR reviewed), Orca (person reads diffs), Warp (spec, code and product review, with live steering), poteto ([[Sampled Review|sampling]] after merge), StrongDM (no review) ([[2026-11-23 Insight Helios Demo]]; [[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Orca Repo]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]; [[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Inference: on this dimension Warp sits near Stripe and Spotify, not at the far end. The [[Dark Factory]] end belongs to StrongDM and to parts of poteto's setup.
- [[Progressive Autonomy]] describes how a team moves along this line, for example poteto's six-rung climb and pstack's preconditions before a loop runs alone ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-26 pstack Repository Snapshot]]).

#### Documents and specs

- Spec-heavy: Helios (project documents), StrongDM (specs and scenarios), Warp (per-item spec agent) ([[2026-11-23 Insight Helios Demo]]; [[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Spec-light: Stripe's blueprints describe process, not product; Orca prescribes none; pstack rejects planning ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Orca Repo]]; [[2026-11-26 pstack Repository Snapshot]]).
- Only Helios makes document consistency a merge gate ([[2026-11-23 Insight Helios Demo]]).

#### Orchestration and roles

- Helios and Warp both name role agents under one orchestrator. Helios's roles mirror a delivery team (product manager, business analyst, architect, delivery lead); Warp's mirror pipeline stages (triage, spec, implementation, review, design) ([[2026-11-23 Insight Helios Demo]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Orchestration Engineering]].
- Orca's coordinator and workers are generic, not roles, and experimental; poteto runs more than 10 coordinators and Cursor Projects that orchestrate hundreds or thousands of agents ([[2026-11-30 Orca Repo]]; [[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-14 All Code Is Slop Except Mine]]).

#### Verification and scoring

- Warp is the only one in the set that scores every run with judges, keeps private benchmarks and runs a [[Self-Improvement Loop]]; 13 of 51 improvement proposals were approved ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Factory Benchmarks]].
- poteto's setup puts the most weight on per-change proof: verifier agents that did not write the code, fuzzing the running app, formal verification, and corrections turned into deterministic checks ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-14 All Code Is Slop Except Mine]]). See [[Agent Verification]] and [[Encode Lessons in Structure]].
- Spotify shows the layered order (deterministic first, judge last) and its later removal of the judge ([[2026-11-30 Validation Engineering Research]]).
- Helios verifies documents, not code runs ([[2026-11-23 Insight Helios Demo]]).

#### Security and governance arguments

- Warp's central argument is against laptop agents: they can act as the signed-in user and nobody can audit their MCPs and skills ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Agent Sandboxing]].
- Orca, a laptop-first tool, launches agents with permission-bypass flags by default and warns that "a worktree is an isolated checkout, not a security sandbox"; it offers a cloud VM per worktree for stronger isolation ([[2026-11-30 Orca Repo]]).
- Benny shows governance as hard rules: fail closed, draft PRs only, never merge or deploy, no Slack write access for subagents ([[2026-11-26 pstack Repository Snapshot]]).
- poteto and the workbook limit dark operation to work that can be verified programmatically; medical, legal and financial domains still need humans ([[2026-10-13 Modern AI Engineering Workbook]]).
- Critics of no-review factories name circular verification, oversight atrophy and undefined liability ([[2026-10-13 Modern AI Engineering Workbook]]).
- Inference: Helios keeps the human as the governance layer for code, which avoids unattended agents but is the exact laptop model Warp calls unauditable.

#### Maturity and published numbers

| Factory | Maturity | Numbers |
| --- | --- | --- |
| Insight Helios | Internal prototype in use; Agent Hub is a Figma design ([[2026-11-23 Insight Helios Demo]]) | None |
| Warp Factories | Commercial platform; demo is Warp's own factory ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) | 310 PRs opened, 175 merged, 13h median kickoff to merge, $17.63 per PR, 7 days ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| Orca | Open source (MIT); orchestration and Cloud VM experimental or beta ([[2026-11-30 Orca Repo]]) | None |
| Stripe Minions | Production ([[2026-10-13 Modern AI Engineering Workbook]]) | 1,300+ PRs per week, relayed ([[2026-10-13 Modern AI Engineering Workbook]]) |
| Spotify Honk | Production, rewritten in March 2026 ([[2026-11-30 Validation Engineering Research]]) | 1,000 merged PRs per 10 days ([[2026-11-30 Validation Engineering Research]]) |
| StrongDM | Production charter since Feb 2026 ([[2026-10-13 Modern AI Engineering Workbook]]) | At least $1,000 per engineer per day; 90% holdout gate ([[2026-10-13 Modern AI Engineering Workbook]]) |
| poteto, Grok Bot | Production; six months of environment work ([[2026-11-14 All Code Is Slop Except Mine]]) | poteto 2,000 to 3,000 PRs a month; Grok Bot team 11,000 PRs a month, revert rate about 0.5%, self-reported ([[2026-11-14 All Code Is Slop Except Mine]]; [[2026-10-13 Modern AI Engineering Workbook]]) |

- The numbers are not comparable: Stripe, Spotify and poteto's work is mostly maintenance and migrations, and PR counts measure activity, not value ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Factory Metrics]].
- Warp is the only one that publishes cost per PR and human interactions per PR ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

## Conclusion

No single position wins; each trades one risk for another.

- Human-led, document-first (Helios): strong control over what gets built and a single source of truth for product and architecture. The cost is that coding throughput stays bound to people, there is no run-level measurement, and the evidence is thin and second-hand ([[2026-11-23 Insight Helios Demo]]).
- Cloud, measured, self-improving (Warp): central audit, cost control and data to improve the factory. The cost is platform and infrastructure investment that the vendor itself calls overkill for individuals, judges that are LLMs without human grading yet, and vendor-only numbers ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Pre-merge human review at scale (Stripe, Spotify): safer merges, but review becomes the bottleneck ([[2026-10-13 Modern AI Engineering Workbook]]).
- Verification-first self-merge (poteto) or no review (StrongDM): the highest throughput claims, but only after months of environment work, only where verification is strong, and with little independent quality data ([[2026-11-14 All Code Is Slop Except Mine]]; [[2026-10-13 Modern AI Engineering Workbook]]).
- Laptop-first tooling (Orca): cheap to start and model-agnostic, but its defaults trade safety for speed unless the user adds isolation ([[2026-11-30 Orca Repo]]).
- Inference: the dimensions are independent. A team could combine Helios-style project documents with Warp-style cloud runs, or poteto-style verification with Stripe-style review. Which mix fits depends on how verifiable the work is, how reversible a bad merge is, and how much platform work the team can afford.

## Open Questions

- Is Helios a software factory? StrongDM and Pocock define one by agents and code starting the work; Helios keeps people starting and doing the coding ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-23 Insight Helios Demo]]).
- Laptop versus cloud: Warp says local agents are a security and audit risk; Helios keeps coding on the laptop; Orca runs locally with permission bypass on by default. The Helios notes record no security argument, so the disagreement is not answered ([[2026-11-09 How to Build a Software Factory That Improves Itself]]; [[2026-11-23 Insight Helios Demo]]; [[2026-11-30 Orca Repo]]).
- Human review: StrongDM removes it, poteto samples after merge, and Warp, Stripe and Spotify keep it before merge. No self-merging team publishes an incident rate with a human baseline ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-14 All Code Is Slop Except Mine]]).
- Specs: Helios, StrongDM and Warp put specs first; poteto says "the best spec is code" ([[2026-11-23 Insight Helios Demo]]; [[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]; [[2026-11-26 pstack Repository Snapshot]]).
- LLM judges: Warp scores every run with [[LLM-as-Judge]] and has no human grading yet; Spotify's judge had no evals and was later removed as "too rigid" ([[2026-11-09 How to Build a Software Factory That Improves Itself]]; [[2026-11-30 Evaluation Engineering Research]]; [[2026-11-30 Validation Engineering Research]]).
- Where lessons land: Warp's example self-improvement fix changes a prompt step (prose), while poteto turns repeated corrections into deterministic checks ([[2026-11-09 How to Build a Software Factory That Improves Itself]]; [[2026-11-14 All Code Is Slop Except Mine]]).
- Coding agents as automation: Warp treats cloud coding agents as automation; TypeSafe AI lists coding agents under assistance ([[2026-11-09 How to Build a Software Factory That Improves Itself]]; [[2026-11-15 Where Is All the Automation]]).
- Which Helios agents run in the app, and what the VS Code integration passes to the developer, is unknown ([[2026-11-23 Insight Helios Demo]]).
