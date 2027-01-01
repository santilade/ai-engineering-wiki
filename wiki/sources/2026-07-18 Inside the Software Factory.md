---
type: source
created: 2026-12-06
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/web/factory-inside-the-software-factory]]"]
related: ["[[Factory AI]]", "[[Software Factory]]", "[[Agent Verification]]", "[[Encode Lessons in Structure]]", "[[Feedback Loops]]", "[[Factory Metrics]]", "[[Agent Sandboxing]]", "[[Human-in-the-Loop]]", "[[Decision Log]]", "[[Multi-Agent Systems]]", "[[2026-06-15 Factory 2.0]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Factory Missions]]", "[[Agent Observability]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-verification, deployment, vendor-article, history]
aliases: [Inside the software factory from task to review, What Is a Software Factory Factory article]
---

Article by [[Factory AI|Factory]], dated 2026-07-18, "Inside the software factory, from task to review". It defines a software factory, follows one example task (a password-reset bug) from request to review, and states limits: what must be verified, what evidence to keep, and which parts of the product run where ([[raw/software-factories/web/factory-inside-the-software-factory]]).

## Summary

- Definition: "A software factory is a managed model for producing software with repeatable inputs, standardized tooling, measurable output, and enough retained context to reconstruct how a change was made" ([[raw/software-factories/web/factory-inside-the-software-factory]]). See [[Software Factory]].
- Factory implements "an agent-native version" with software development agents called Droids. A useful implementation connects their work to reproducible environments, tests, review, release controls and production feedback ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- "Software factory" names the concept; Factory is the company and product ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- The article is a vendor text with a worked example that is hypothetical. It says so: the acceptance conditions are "example requirements, not claims about an existing Factory application" ([[raw/software-factories/web/factory-inside-the-software-factory]]).

## Key Points

### One task through the factory

- Example: a password-reset link sometimes expires before the user opens it. "Fix password reset" leaves the intended behavior unclear. A useful request names the failing environment, the reproduction steps, the intended expiry rule and the checks that must stay green ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Five steps ([[raw/software-factories/web/factory-inside-the-software-factory]]):
  1. Write down the current behavior, intended behavior, compatibility constraints and test command.
  2. Give the Droid the scoped task and a working environment with only the required access.
  3. Review the patch and run the relevant tests against that revision, including the original failure.
  4. Keep the existing approval and release controls. Record the corrections needed before approval.
  5. "Turn a recurring mistake into a maintained instruction or enforced test before attempting more work."
- For a bounded fix, use a normal Droid session, and ask the Droid to trace the code before it edits, so that it finds the owning code and tests and does not infer the cause from a symptom ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- For work with several features (API change, client updates, email-template migration), use Missions (`/missions`): a plan, milestones and validation. Agree on features, milestones and acceptance criteria before execution. Each milestone needs a check of the integrated result, not only of the single patches ([[raw/software-factories/web/factory-inside-the-software-factory]]). See [[Multi-Agent Systems]].
- Keep the investigation, starting revision, commands and patch with the review ([[raw/software-factories/web/factory-inside-the-software-factory]]). See [[Decision Log]].

### Validate the behavior, not just the patch

- A unit test can confirm an expiry comparison while the browser still opens the wrong route. Test the path the user takes ([[raw/software-factories/web/factory-inside-the-software-factory]]). See [[Agent Verification]].
- Factory's Automated QA adds application-level checks with visual evidence: `/install-qa` configures a project-specific skill, `/qa` exercises the affected flows. The QA report can be posted as a PR comment with a pass/fail table and evidence links ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- The setup needs the real environment, roles, safe test accounts and cleanup constraints. "A generated test plan cannot supply missing access or a working application" ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Require evidence for success and failure paths, and record the revision and environment tested. Keep deterministic tests in CI so that the behavior stays covered after the session ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Prerequisite quoted from the Missions documentation: "Your codebase needs an automated, scriptable way to exercise the app the way a user would" ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- If workers cannot start the app, seed safe data or reach a dependency, repair the environment before task volume goes up. "Treat an unexercised path as unverified, even when the rest of the checks pass" ([[raw/software-factories/web/factory-inside-the-software-factory]]).

### Deployment responsibilities

- Execution placement, model inference, session storage and the control plane are separate decisions. A sandbox in the customer network does not show that every other part runs there ([[raw/software-factories/web/factory-inside-the-software-factory]]). See [[Agent Sandboxing]].
- Factory Private puts Droid sandbox execution in the customer's VPC through OpenCompute. The control plane stays Factory-hosted by default. Inference and session storage depend on the selected routes and settings. A ban on a Factory-hosted control plane needs a Custom Deployment discussion ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- The customer operates OpenCompute upgrades, monitoring, capacity and cost. Factory Private is in Private Preview at the article date ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Blackstone case study, as cited: its CTO, John Stecher, said it was critical that agents ran inside the firm's data center, under its control and observation, without a limit on its choice of models ([[raw/software-factories/web/factory-inside-the-software-factory]]).

### Evidence and limits

- Keep enough to explain a shipped change: task, starting revision, environment definition, configuration, commands, test results, patch, review decision, and the model configuration where it matters ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Audit events, telemetry and session records answer different questions. An OpenTelemetry export alone does not show that a shipped change can be reconstructed. The same prompt, run again, need not give the same patch ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Measures: compare the time to prepare a patch with the time to repair and review it. Track recurring setup failures and regressions against the tasks that caused them. "Counting completed sessions without examining their output can hide a validation bottleneck" ([[raw/software-factories/web/factory-inside-the-software-factory]]). See [[Factory Metrics]].
- Customer accounts, as cited: Chainguard describes a two-week Droid session across six repositories that built 80 packages; Groq describes Droid with Kimi K2 on Groq for work on `groq/openbench` ([[raw/software-factories/web/factory-inside-the-software-factory]]).
  - The article itself says these are "customer-reported accounts, not a controlled estimate of what another team will achieve".

### Where the term comes from

- The term predates coding agents. Robert Bemer wrote about a software factory at General Electric in the late 1960s. Hitachi opened its Software Works in 1969. Michael Cusumano's book "Japan's Software Factories" examines how Japanese firms organized software production around reusable methods and tools ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Factory's announcement ([[2026-06-15 Factory 2.0]]) extends that model into a continuous feedback loop: bug reports, conversations, customer feedback and requirements become planned changes that are built, tested, reviewed, secured and shipped; monitoring supplies the next signals ([[raw/software-factories/web/factory-inside-the-software-factory]]). See [[Feedback Loops]].
- "Producing a patch covers one part of delivery." The system around it must decide if the change fixes the reported behavior, stays compatible with callers and is safe to release ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- The "software factory pattern" in the FAQ: a request is scoped, connected to the relevant code, planned and implemented; tests, review and release controls decide if it ships; production monitoring supplies the next request ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- Factory names model independence, sovereign intelligence and continual learning as requirements. The article adds that these "do not remove the need to configure access or verify deployment boundaries" ([[raw/software-factories/web/factory-inside-the-software-factory]]).

## Entities

- [[Factory AI]]: publisher; products named are Droids, Missions and Mission Control, Automated QA, Factory Private, OpenCompute, Agent Readiness.
- Passing mentions: Blackstone and John Stecher, Chainguard, Groq, Kimi K2, Robert Bemer, General Electric, Hitachi, Michael Cusumano, Matan Grinberg, OpenTelemetry.

## Concepts

- [[Software Factory]]: definition and history of the term.
- [[Agent Verification]]: exercise the app as a user would; an unexercised path is unverified.
- [[Encode Lessons in Structure]]: a recurring mistake becomes a maintained instruction or an enforced test.
- [[Human-in-the-Loop]]: existing approval and release controls stay in place.
- [[Decision Log]]: retained records that let a change be reconstructed.
- [[Factory Metrics]]: measure correction work, not completed sessions.
- [[Agent Sandboxing]]: where execution runs is one of four separate deployment decisions.

## Notable Quotes

- "Treat an unexercised path as unverified, even when the rest of the checks pass." ([[raw/software-factories/web/factory-inside-the-software-factory]])
- "Feedback is valuable when it changes how subsequent work is done." ([[raw/software-factories/web/factory-inside-the-software-factory]])
- "Counting completed sessions without examining their output can hide a validation bottleneck." ([[raw/software-factories/web/factory-inside-the-software-factory]])

## Open Questions

- The talk [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]] quotes a Factory post on a factory mindset that standardizes the process, not only the output. This article does not contain that sentence. The nearest text is the definition ("repeatable inputs, standardized tooling, measurable output") ([[raw/software-factories/web/factory-inside-the-software-factory]]). The source of the quote is not identified.
- The article gives no results from Factory's own use, and its customer accounts are not controlled measurements ([[raw/software-factories/web/factory-inside-the-software-factory]]).
- The linked architecture guide, the Missions and QA documentation and the case studies are not in `raw/`.
