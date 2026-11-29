---
type: source
created: 2026-11-28
updated: 2026-11-29
confidence: medium
status: current
sources: ["[[raw/software-factories/dashboard_design.html]]"]
related: ["[[Factory Project]]", "[[Software Factory]]", "[[Run Record]]", "[[Agent Evaluation]]", "[[Factory Benchmarks]]", "[[Retrospective Loop]]", "[[Project Readiness]]", "[[Agent Loop]]", "[[Loop Contracts]]", "[[Gardening Loops]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[Factory Engineering]]", "[[Harness Engineering]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-25 Software Factory Deck]]", "[[Qwen]]"]
supersedes: []
superseded_by: ["[[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]"]
tags: [software-factories, poc, factory-dashboard, agent-observability, agent-evaluation, ui-design]
---
A clickable HTML prototype of the web dashboard for the [[Factory Project]] proof of concept (POC): eight views to observe runs, improve loops and read the factory configuration, filled with invented sample data ([[raw/software-factories/dashboard_design.html]]). It is the design reference for the dashboard that the [[2026-11-25 Software Factory Deck]] describes, and it is identical to the factory repository's `docs/reference/dashboard_design.html` ([[raw/software-factories/dashboard_design.html]]).

## Summary

The page is a single-file JavaScript app titled "Software Factory — Dashboard", branded with a Loomis logo (Loomis) ([[raw/software-factories/dashboard_design.html]]). Its sample data is "invented and generated deterministically from one seed", with the clock fixed at 2026-11-15 10:30, six active projects in three teams, self-hosted models and a harness called "forge" ([[raw/software-factories/dashboard_design.html]]). Navigation has three groups: Observe (Overview, Runs), Improve (Scores, Improvement inbox, Benchmarks) and Configure (Factory definition, Projects, Secrets and connections) ([[raw/software-factories/dashboard_design.html]]). The text on this page comes from rendering each view in a headless browser; all numbers are sample data, not measurements.

## Key Points

Each view below shows a factory POC design idea as of 2026-11-28, not a final design.

### Roles and scope

- Three roles: Factory engineer, Team lead, Developer. Developers see only Runs and Secrets and connections and start on Runs; the other views say they are "not available to developers. Ask your team lead if you need a number from this view." Engineers and leads start on Overview ([[raw/software-factories/dashboard_design.html]]).
- Global filters: team, project, loop, environment, time range (default 7 days) and actor; a search box finds runs by run ID, Jira key or project ([[raw/software-factories/dashboard_design.html]]).
- Every number and chart point can be selected to open a drawer that lists the runs behind it ([[raw/software-factories/dashboard_design.html]]).

### Overview

- Subtitle: "How automated is the work, how fast is it, and how much capacity does it use?" ([[raw/software-factories/dashboard_design.html]]).
- Automation panel: work items done by an agent (sample 95%, 19 of 20), human interactions per merge request (4.0; agent 3.8, by hand 7.0), MRs opened and merged in 7 days (20 and 13, 1 reverted), a chart of opened vs merged and the share done by an agent ([[raw/software-factories/dashboard_design.html]]).
- Cycle time panel: medians for start to MR, MR to first review, review to merge, and start to merge (sample 53m, 3h 19m, 1h 58m, 7h 01m) ([[raw/software-factories/dashboard_design.html]]).
- "What is open now": open runs and open gates by time in current state on a log scale, split by who must act: Agent is working, Waiting for a machine, Waiting for a person, Failed or stuck; gates are drawn as outlines, "a gate, not a run" ([[raw/software-factories/dashboard_design.html]]).
- Usage panel: "The models are self-hosted, so usage is capacity, not cost." Tokens per MR (1.93M), median model latency per call (1.36 s), and the share of tokens spent on scoring and benchmarks rather than real work (64% in the sample), with latency per model ([[Qwen|Qwen2.5-Coder-32B]], DeepSeek-V3, Llama-3.3-70B) ([[raw/software-factories/dashboard_design.html]]).
- Review queue: agent MRs waiting for a first human review, oldest first, flagged over or under 4 h ([[raw/software-factories/dashboard_design.html]]).
- Health: failed runs (with timeouts), rejected inputs ("Input did not pass the loop checks"), runs waiting at an approval gate, running and queued counts, and a compare table by team, project or loop (runs, success rate, median duration, tokens, steps done by agent) ([[raw/software-factories/dashboard_design.html]]).

### Runs and run detail

- Runs lists "every execution of a loop, live and past"; work done by hand appears as a record without tokens. Columns: run, loop, project, work item, state, started by, model, harness, duration, tokens, scores, actions (Stop, Add to set) ([[raw/software-factories/dashboard_design.html]]).
- Run states: Queued, Preparing, Running, Waiting for a person, Done, Failed, Cancelled, Timed out. Purpose filter: real work, benchmark runs, all ([[raw/software-factories/dashboard_design.html]]).
- "Started by" can be a person, a route from another loop (for example "Route from Create tickets", "Sent back by Verify"), a schedule, a connector, an automatic retry or an experiment ([[raw/software-factories/dashboard_design.html]]).
- Run detail shows the work item, MR, branch and commit, duration in the sandbox, tokens plus scoring tokens, model latency, and trace step counts; tabs are Trace, Configuration and input, Output, Outcome (marked "not arrived" until it does) and Scores, matching the four parts of a [[Run Record]] ([[raw/software-factories/dashboard_design.html]]).
- The trace lists each message (by agent role, such as implementer or test-writer), tool call (`read_file`, `edit_file`, `run_tests`, `run_lint`, `shell`, `search_code` in the sandbox) and connector call (`jira.get_issue`, `gitlab.create_branch`, `gitlab.push`), with tokens and duration per step ([[raw/software-factories/dashboard_design.html]]).
- A run waiting for a person says the answer or approval happens on the Jira ticket, not in the dashboard ([[raw/software-factories/dashboard_design.html]]).

### Work items

> [!warning] Superseded (2026-11-22): see [[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]. The built factory POC dashboard has no Work items tab and no capacity tab; the Runs list has a Jira key column, filters and group by Jira key, and a click on a Jira key shows all runs of that key in order. The prototype below predates that choice.

- Work items form a tree: plan (the full piece of work, a Jira epic; loops plan, write spec, create tickets, verify the whole), group (tickets the factory works on together, factory-only, not in Jira) and ticket (one Jira ticket that owns one MR). Every run belongs to exactly one item ([[raw/software-factories/dashboard_design.html]]).
- Paths differ by kind of work: feature, bug and gardening use different loops ([[raw/software-factories/dashboard_design.html]]).
- The current step, who must act and the time in step are derived from each item's chain of runs, never stored, "so they stay right after a stop, a retry or a take-over" ([[raw/software-factories/dashboard_design.html]]).

### Scores

- "Scorers judge every run automatically: code checks, an AI judge, or a grade by a person" ([[Agent Evaluation]]) ([[raw/software-factories/dashboard_design.html]]).
- Sample scorers: Tests pass and Lint clean (code checks on Implement); Redundant tests and Plan not followed (AI judges on Implement); Changes requested by reviewer (code check on the MR outcome); Spec completeness (AI judge on Write spec: testable acceptance criteria and non-functional requirements); Verification evidence (AI judge on Verify: evidence for each acceptance criterion); Grade by a person ([[raw/software-factories/dashboard_design.html]]).
- An "AI judge agreement with people" panel shows the share of runs where the AI judge and the human grade agree, per judge ([[raw/software-factories/dashboard_design.html]]).

### Improvement inbox

- "The retrospective loop reads scores and failures, groups them into findings, and proposes each fix as a merge request. You decide on factory and project findings" ([[Retrospective Loop]]) ([[raw/software-factories/dashboard_design.html]]).
- Header metrics: open findings (factory vs project), tokens and run time wasted by open findings, approval rate of past findings; findings rank by frequency or tokens wasted ([[raw/software-factories/dashboard_design.html]]).
- Each finding has a target (factory or project), a cause (for example missing context, prompt, missing guardrail, flaky environment), a fix kind (skill or document, hard check such as a lint rule, tool), the proposed fix as an MR in the factory-definition or project repo, the affected runs, and optionally a benchmark result before and after the fix ([[raw/software-factories/dashboard_design.html]]).
- Sample findings: Implement skips repository skills before writing code; new tests repeat existing coverage; verification marks criteria as passed without evidence because the verifier has no tool to attach command output; a slow geocoder mock fails Verify; specs leave out non-functional requirements; a missing lint rule for a currency rounding helper; migrations without rollback; bare `nolint` comments ([[raw/software-factories/dashboard_design.html]]).

### Benchmarks

- "A benchmark replays real past runs with a different configuration. Change one thing at a time and compare quality against tokens and time" ([[Factory Benchmarks]]) ([[raw/software-factories/dashboard_design.html]]).
- Experiments name a task set and "the one thing changed": model, harness, prompt or skill version. Samples: Qwen2.5-Coder-32B vs DeepSeek-V3 on Implement, forge 2.4.1 vs 2.5.0-rc2, spec-template 3.0 vs 3.1 with an NFR section, write-tests skill 1.3 vs 1.4 ([[raw/software-factories/dashboard_design.html]]).
- Benchmark runs replay a frozen task in the test environment, are started by the experiment, and "have no later outcome"; a project can override its model after a benchmark ([[raw/software-factories/dashboard_design.html]]).

### Factory definition

- Read-only in the prototype: "The factory is defined in the repository" `platform/factory-definition`; "the dashboard never changes the factory definition. Every change is a merge request in the repository, reviewed by the loop owner" ([[raw/software-factories/dashboard_design.html]]).
- Versions deploy per environment (test, staging, prod), with a prod canary (sample: stable on 90% of work items, canary on 10%); "a work item keeps its version for all of its runs" ([[raw/software-factories/dashboard_design.html]]).
- Main route: Plan, Write spec, gate (a person approves), Create tickets, Implement, Create merge request, Verify, gate (review by a person), merge in GitLab ([[Spec-Driven Development]]) ([[raw/software-factories/dashboard_design.html]]).
- Route conditions: Implement to Create MR when tests and lint pass in the sandbox; Verify back to Implement when verification fails; a rejected spec goes back to Write spec; Bug intake to Plan when a bug is accepted and reproducible; Gardening to Create MR when a clean-up change is ready; Retrospective ends in the improvement inbox ([[raw/software-factories/dashboard_design.html]]).
- Each loop card lists version, canary version, what it expects, what it produces, agents, model, harness, skills with versions, and one owner ([[Loop Contracts]]) ([[raw/software-factories/dashboard_design.html]]).
- Sample loops: Plan (planner), Write spec (spec-writer, spec-critic; spec in Confluence), Create tickets (ticket-splitter; Jira sub-tasks with acceptance criteria), Implement (implementer, test-writer), Create merge request (mr-author), Verify (verifier; verification report on the MR), Bug intake (triager; triaged bug or rejection with reason), Gardening (gardener; weekly clean-up MRs for dependencies, dead code, flaky tests) ([[Gardening Loops]]), Retrospective (retrospector; reads 7 days of scores and failures) ([[raw/software-factories/dashboard_design.html]]).

### Projects

- "The readiness score says how well a project is prepared for agents: lint, tests and a working verification setup"; the score is the average of the three checks, each Pass, Needs work or Missing ([[Project Readiness]]) ([[raw/software-factories/dashboard_design.html]]).
- Project detail shows factory results for the project, options from a `factory.yaml` in the project repository that "change by merge request", the verification command and sandbox image with its last check, and limits (parallel runs, tokens per day) ([[raw/software-factories/dashboard_design.html]]).
- A new project can be "Onboarding, not ready" with a low score and no runs ([[raw/software-factories/dashboard_design.html]]).

### Secrets and connections

- Personal tokens for Jira, GitLab, Confluence and Grafana, with expiry warnings; "Secret values are write-only: a value can be replaced or deleted, never shown again" ([[raw/software-factories/dashboard_design.html]]).
- Personal connections are "yours alone. Team leads and factory engineers cannot see or use them outside your own runs"; there are also project secrets and a change log ([[raw/software-factories/dashboard_design.html]]).

## Entities

- [[Factory Project]]: the POC this dashboard is designed for.
- Loomis: brand on the dashboard.
- Jira, GitLab, Confluence, Grafana, Qwen2.5-Coder-32B, DeepSeek-V3, Llama-3.3-70B: passing mentions as integrations and sample models.

## Concepts

- [[Run Record]], [[Agent Evaluation]], [[Factory Benchmarks]], [[Retrospective Loop]], [[Project Readiness]], [[Loop Contracts]], [[Gardening Loops]], [[Agent Loop]], [[Spec-Driven Development]], [[Agent Verification]], [[Software Factory]].

## Open Questions

- The file states no authoring date (the sample-data clock is 2026-11-15); the page name uses the ingest date.
- All metrics, people, projects and model choices are invented sample data; they show the intended POC design, not the real state of the factory.
- The harness name "forge" and the model line-up may be placeholders; other sources in this line should confirm the real harness and models.
