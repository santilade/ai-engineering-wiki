---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/factory-2-0-from-coding-agents-to-software-factories]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]", "[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]", "[[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]", "[[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]", "[[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]", "[[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]", "[[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]"]
related: ["[[Trust Ladder]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Michelin Kitchen]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Agent Verification]]", "[[Human-in-the-Loop]]", "[[Inner Loop and Outer Loop]]", "[[Long-Running Agents]]", "[[Decision Log]]", "[[poteto]]", "[[Matt Pocock]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Grok Bot]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Helios vs Warp Factories]]", "[[2026-06-15 Factory 2.0]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Don't Automate a Bad Loop]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Agent Readiness]]", "[[Factory Missions]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[Stephanie Jarmak]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[Kent C. Dodds]]", "[[2026-12-04 Should This Merge]]", "[[2026-07-28 AI Agents for Performance Ship Faster Pay Less]]", "[[2026-10-17 An AI Agent Got Its User Banned From Resy]]", "[[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]", "[[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, autonomy, security, enterprise]
aliases: [Start Slow, Throttled Autonomy, Earn the Trust Before the Loop]
---

Granting agents more unattended autonomy step by step, each step earned by safeguards that let the agent work without a human checking. Sources describe it as a personal climb ([[poteto]]), as throttled triggers in a factory ([[Matt Pocock]]), and as preconditions before a loop runs alone ([[pstack]]).

## Explanation

### poteto's climb

- Six rungs: 1 to 2 sharpen the knives (skills and lint from repeated interventions and transcripts); 3 give the agent hands and eyes (verification, hill climbing); 4 constrain the environment; 5 connect the outer and inner loops; 6 step away (autopilot, morning sampling) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Rungs one and two still route every result through the human; rung three, verification, is where the agent first sees its own work, and everything above compounds on it ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Each rung is earned by removing the human as "meat proxy" between the agent and reality (DevTools, Slack, the running app) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Timeline in 2026: Jan to Feb side project after burnout at Meta; March joins Cursor; April verification skill; spring to summer Dune and strict lint; summer outer and inner loops connected; then full autopilot; early October the 2,500-PR talk ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- The unlock question: "how do I get to the point where my agent can merge its own code?" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- poteto took six months to reach shipping thousands of PRs, many while asleep; [[Grok Bot]] now auto-merges its fuzzing fix PRs ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

### Pocock's throttle

- Software factory "start slow": add one automated trigger at a time, throttled (one bug report in ten, a clock once a day), with human review on every PR; open the throttle as the brakes earn trust; cap every loop at a few tries before a human ([[2026-11-27 Matt Pocock Skills Repository]]).
- The rework task labels a PR for a human after a set number of fails; fix runs never chain and always get human review ([[2026-11-27 Matt Pocock Skills Repository]]).
- In the skill-pack talk, Pocock calls Addy Osmani's `/build auto` (approve the plan once, then autonomous tasks that still use TDD, commit separately and stop on failure) "the right way to do autonomy", and describes Osmani's adoption guide as a gradual, verification-first rollout on an existing codebase ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

### pstack's preconditions

- "Earn the trust before the loop": you did the task once by hand; the agent has your tools and signals; every stage proves its work and can stop the line; repeated failures became tools or checks. "Until then, run it while you watch" ([[2026-11-26 pstack Repository Snapshot]]).
- Overnight contract: goal, finish condition, permissions, fresh worktree, `/loop until done`, escape hatch; "a duration is not a finish condition" ([[2026-11-26 pstack Repository Snapshot]]).
- Autonomous run playbook: never relax the predicate; a plateau means pivot, not stop ([[2026-11-26 pstack Repository Snapshot]]).

### Factory's spectrum

- "No organization starts with a fully autonomous software factory". Steps: skills and simple Droids, Automations, Droid Computers, Missions; the choice depends on the human guidance needed, data sensitivity and agent readiness ([[2026-06-15 Factory 2.0]]).
- Factory's measure of readiness is its [[Agent Readiness]] check (eight codebase areas); the top of the spectrum, [[Factory Missions]], ran up to 16 days in production by Sep 2026 ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

### Earned through verification

- [[Sonar]]'s takeaway (October 2026): "Autonomy is earned. Put independent, automated verification inside the loops before the factory goes dark." [[Addy Osmani]]: the more verification agents generate, "the more that you can get to that place where you go dark"; leaders should find the gap between today's testing and agents signing off on code "good enough to merge on their own" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- Labeling agent PRs as a temporary step: Manish Kapur (Sonar) would label them for the next 6 to 9 months "till we are confident enough in our factories" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- Removing review gates loop by loop ([[McKinsey]], October 2026): clients put a human review gate on every AI-led step, and "when they are confident on that loop, they take the human review back and let the loop go to the next one"; how far depends "on the confidence and the maturity of the clients". The autonomous loops covered build and test six months to a year ago and now reach product and release ([[2026-11-08 What AI Coding Leaders Do Differently]]).

- Make the next autonomy decision explicit ([[Stephanie Jarmak]], October 2026). Each proposal names the additional action, its operating scope and the human check to remove. It needs an evidence bar (representative repeated outcomes, tolerable failures and total burden) and a validated evaluator with execution controls that "accept good work, detect defects and enforce the operating boundary". The result is expand, retain review, or stop and escalate. In her software factory the agent decides lower-risk steps alone and writes such a proposal for the rest ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-15-20.jpg]]
- Robinhood's PR reviewer (Nov 2026) earns autonomy per change class: it self-approves when scripted checks pass and it is confident, but three protected classes always go to a person. It tracks misses (about 2%) and false escalations, because "a gate that escalates everything" saves no time ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]).
- [[Kent C. Dodds]] (Nov 2026): have agents do what you do with safeguards; once you always say yes, move up a level of abstraction. Three pillars earn the trust to let agents ship: good PRs, review and verification, a limited blast radius; his agents now merge low- and medium-risk PRs on green CI ([[2026-12-02 Closing the Agentic Loop]]).

![[raw/assets/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds/00-09-14.jpg]]
- Re-earned every round (Qodo, Dec 2026): merge-risk labels re-run on every review round, so a PR's eligibility for auto-approval is re-earned each time; Friedman calls the target "L4: verified, bounded autonomy: routine calls run alone, risky ones escalate" ([[2026-12-04 Should This Merge]]).
- Netflix's performance-agent spectrum (Rajat Shah, 2026): manual (hours per finding), level 1 assist (LLM reads profiler output; "start here today"), level 2 orchestrate (a fixed workflow with tool integrations, tests, canary, catalog and a weekly schedule), and level 3 free planning, which needs much more evaluation, sandboxing and prompt-injection guardrails. Even at level 2, confidence only earns a PR, never a production push ([[2026-07-28 AI Agents for Performance Ship Faster Pay Less]]).
- Onboard agents like developers (Michael Davis, JPMorgan Chase, October 2026): the more successful enterprises give no full commit access on day one and add capability as the agent matures, judging safety by its environment as well as what it attests ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]). See [[Agent Permissions]].

- Trust like a co-worker (Mitchell Troyanovsky, Basis, November 2026): review depth follows the blast radius of a change and the perceived competence of its author, for agents as for people; an opinionated agent starts narrow (reading a bank statement), and as evidence builds the firm moves from line-by-line review to a glance and up to the cash rec and the month-end close, trusting agent work "the way they trust their people's" (slide) ([[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]).

![[raw/assets/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t/00-17-14.jpg]]

- The exposure ladder (Accenture, AI Engineer Europe 2026): shadow mode (runs beside the human process on live data, prod or pre-prod, without affecting outcomes; compare with human decisions), advisory mode (live, recommends only; humans approve or reject), controlled autonomy (narrow, low-risk actions with limits and kill switches), then expanded autonomy; each step "is gated by evidence in outcomes", not by completing project-plan activities or pass-fail tests: "engineer for trust, not just for completion" ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]).

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-16-22.jpg]]

## Related Ideas

- [[Trust Ladder]] is about where to fix mistakes (architecture over prose); Progressive Autonomy is about when to give the agent more freedom. The Michelin report calls poteto's six-rung climb "the trust ladder", so the same phrase names both ideas in different sources ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Human-in-the-Loop]] covers the review points that are removed one by one; [[Sampled Review]] is the top rung for code review.
- [[One-Way and Two-Way Doors]] limit how far autonomy goes: irreversible actions still pause.
- [[Dark Factory]] is the end point; [[Michelin Kitchen]] maps the climb to a cook's career.
- [[Long-Running Agents]] and the overnight contract cover the mechanics of the last rung.
- Vendor default advice in the same spirit (Brendan O'Leary, [[Kilo Code]], April 2026): start with default auto-approve settings and loosen them as you learn what you can trust the models to do, which takes "lots of reps" with one tool ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Agent Permissions]].

## Open Questions

- poteto's rung order puts verification at rung 3 before constraining the environment at rung 4; the Trust Ladder puts architecture and deterministic checks before verification. The two orders answer different questions, but the sources do not reconcile them ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
