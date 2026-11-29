---
type: source
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/factory-repo/SNAPSHOT]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/AGENTS]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/factory-repo/templates/project.yaml]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/factory-repo/docs/dashboard-and-chat]]"]
related: ["[[Factory Project]]", "[[Software Factory]]", "[[Agent Loop]]", "[[Spec-Driven Development]]", "[[Context Engineering]]", "[[Code Review Agents]]", "[[Agent Skills]]", "[[Warp]]", "[[Run Record]]", "[[Retrospective Loop]]", "[[Factory Benchmarks]]", "[[Project Readiness]]", "[[Agent Verification]]", "[[Agent Gateway]]", "[[Agent Evaluation]]", "[[Factory Engineering]]", "[[Gardening Loops]]", "[[Harness Engineering]]", "[[Honcho]]", "[[LiteLLM]]", "[[Loop Contracts]]", "[[Open WebUI]]", "[[OpenCode]]", "[[Pathfinder]]", "[[Progressive Autonomy]]", "[[ai-code-review]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[Decision Log]]", "[[Grilling]]", "[[Agent Orchestration Patterns]]", "[[Encode Lessons in Structure]]", "[[Warp Factories]]", "[[Hermes]]", "[[TypeSafe AI]]", "[[Kitchen Project]]", "[[Qwen]]", "[[Pydantic AI]]"]
supersedes: ["[[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]", "[[Factory Benchmarks#What benchmarks decide]]", "[[LiteLLM#Details]]", "[[Open WebUI#Details]]", "[[2026-11-28 Factory Dashboard Design#Work items]]", "[[2026-11-14 Stage 3 Factory Design#Factory as code (layer 00)]]", "[[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]"]
superseded_by: ["[[2026-11-22 Factory Project Docs Snapshot#Chat tools and approvals]]"]
tags: [software-factories, poc, agent-loops, orchestration, agent-benchmarks, kubernetes]
---
Docs snapshot of the vault owner's own [[Factory Project]] repository at commit fb24c34 (2026-11-22). The factory is a proof of concept (POC), and its choices are POC choices as of that date, not final decisions: a [[Software Factory]] POC where agent loops run in Kubernetes from a queue, each run keeps a full record, and the factory scores runs, runs benchmarks and proposes its own improvements ([[raw/software-factories/factory-repo/SNAPSHOT]], [[raw/software-factories/factory-repo/README]]).

## Summary

The repository has two layers of documents. `docs/design.md` is the "Stage 3" target design: a cloud factory with sampled human review, organized on the seven layers of the [[Warp]] Factories talk plus Policy and Verification. `docs/build-spec.md` is the first POC version actually built: four chained loops (`plan`, `to-spec`, `create-tickets`, `to-mr`), an `assess-project` readiness loop, a queue-based Kubernetes runner, an MCP gateway with a guard, scorers, benchmarks, a retrospective engine, an improvement inbox, a React dashboard and a chat, all against fake Jira, GitLab and models. Where the two differ, the build spec wins for the first version ([[raw/software-factories/factory-repo/docs/build-spec]]). The snapshot copies docs only; code, contracts and `.env` are not copied, and the working tree had uncommitted dashboard changes ([[raw/software-factories/factory-repo/SNAPSHOT]]).

## Key Points

Each point below records the factory POC's design target or build as of 2026-11-22. None is a final decision.

### Goal and stages

- Stage 2 is the state the design starts from: loops run on a laptop and a person reviews each MR; it is an experiment. Stage 3 is the target: loops run in a cloud factory and a person reviews a sample of MRs, with the sample set by a risk tier ([[raw/software-factories/factory-repo/docs/design#1. Goal]]).
- Proposed order of work: (1) the cloud runner with the run record and review of each MR, (2) scorers, benchmarks and the retrospective loop, (3) sampled review ([[raw/software-factories/factory-repo/docs/design#1. Goal]]).
- The model for the improvement part is the Warp Factories talk: log everything, score runs, find pain points, propose a fix as an MR, prove the fix with a benchmark of real past work ([[raw/software-factories/factory-repo/docs/design#1. Goal]]).
- Core vocabulary: Loop (one workflow, the unit a team runs, tests and improves alone), Agent (model + harness + skills + tools), Contract (shape of one result kind), Envelope (small label on each result that the dispatcher reads), Work item (one Jira key from idea to merge), Run, Run record, Project config, Option, Tenant ([[raw/software-factories/factory-repo/docs/design#2. Concepts]]).
- "Extend only": a project can add facts, knowledge, checks, skills in named slots and benchmark tasks, and can make a rule stricter; it cannot remove a step, change stage order, gates, the agent contract or the guard's block and ask rules ([[raw/software-factories/factory-repo/docs/design#Extend only]]).

### Architecture

- One platform, many clients; loops run only in the cloud and a laptop is a client. Platform parts: Gateway (one MCP server for all connectors, holding identity, secrets, policy and log), Loop API, Dispatcher, Runner, Store, Improvement engines, Skill registry, Model proxy (LiteLLM in front of self-hosted models) ([[raw/software-factories/factory-repo/docs/design#3. Architecture]]).
- Two choke points see almost everything an agent does: the model proxy sees each model call and the gateway sees each connector call; together they give the policy and most of the trace for any harness ([[raw/software-factories/factory-repo/docs/design#3. Architecture]]).
- The seven Warp layers mapped to the design: 00 Factories as code (the monorepo), 01 Data and context (gateway, secrets, knowledge in git, Honcho), 02 Compute (one sandbox per run), 03 Inference (LiteLLM, self-hosted models), 04 Improvement (run record, scorers, retrospective, benchmarks), 05 Orchestration (contracts, envelope, dispatcher, gates), 06 Access (Open WebUI, local harness, Jira, GitLab, dashboard). The design adds two layers: Policy (guard, three gates, risk tier) and Verification (four levels) ([[raw/software-factories/factory-repo/docs/design#The seven layers]]).
- The factory is one monorepo with strong module borders, "not a set of microservices"; platform and loops deploy separately because loop changes are small and frequent and platform changes rare ([[raw/software-factories/factory-repo/docs/design#5. Factory as code (layer 00)]]).
- Shared-parts rule: connectors, guard and shared tools live in `lib/`; a skill or agent used by one loop stays in that loop and moves to `lib/` when a second loop uses it unchanged; near-identical skills use an overlay that names the base skill and its hash ([[raw/software-factories/factory-repo/docs/design#5. Factory as code (layer 00)]]).
- Built stack: Python 3.12, `uv`, FastAPI, pydantic 2, psycopg 3, the `mcp` SDK, `pydantic-ai-slim`; PostgreSQL 16 with plain SQL migrations and no ORM; traces stay in PostgreSQL; dashboard in React, TypeScript and Vite with own SVG charts and no CDN ([[raw/software-factories/factory-repo/docs/build-spec#2. Stack]]).
- Kubernetes layout: namespace `factory` holds `postgres`, `platform` (API, dashboard files, scheduler, dispatcher, improvement tasks), `gateway` and five fakes; namespace `factory-runs` holds the `worker` Deployment, one replica per parallel run. No account has rights in `factory-runs`, so the platform starts no pods, Jobs or Secrets; a NetworkPolicy lets workers reach only DNS, the gateway, the model proxy, the ingest port and git over HTTP ([[raw/software-factories/factory-repo/docs/build-spec#4. Processes and namespaces]]).
- For open decision 1 the factory POC chose (as of 2026-11-22) a fixed pool of worker pods pulling from a PostgreSQL queue rather than one pod per run; the cost is that the agent runs inside the worker pod, so any loop with a shell must first isolate it ([[raw/software-factories/factory-repo/docs/design#13. Open decisions]]).
- Import direction enforced by import-linter: `contracts`, `lib`, `loops`, `platform`, `cli`; a loop never imports another loop; fakes import only `factory.contracts` ([[raw/software-factories/factory-repo/AGENTS#Rules]]).
- Open decision 3 of the design, where shared parts live ("all in `lib/`, or owned by the loop first"), still carries only a recommendation, "Owned by the loop first", while decision 1 (the runner) is marked "Decided" ([[raw/software-factories/factory-repo/docs/design#13. Open decisions]]).
- The platform runs as one replica, so an in-process broadcaster and a replay from the database are enough for the chat stream ([[raw/software-factories/factory-repo/docs/dashboard-and-chat#Where it runs]]). With more replicas, a stop must reach the replica that runs the turn, for example with PostgreSQL `LISTEN` and `NOTIFY`; this is a todo ([[raw/software-factories/factory-repo/docs/todo#Chat]]).

### Loops and the chain

- `factory.yaml` declares six loops (`plan`, `to-spec`, `create-tickets`, `to-mr`, `assess-project`, `path-research`), five routes, two gates (`plan-approval`, `dispatch`), four sources (`work-request`, `branch-push`, `project-assessment`, `path-question`), runner limits (4 parallel runs, 3600 s, 500000 tokens, 3 infra retries) and the models of the chat and the retrospective judge ([[raw/software-factories/factory-repo/factory.yaml]]).
- The chain: `plan` (request to plan, then gate `plan-approval`), `to-spec` (plan to spec), `create-tickets` (spec to Jira tickets, then gate `dispatch` to `implement`, which is off), `to-mr` (branch to MR, then `verify`, which is off) ([[raw/software-factories/factory-repo/docs/build-spec#6. The chain in the first version]]).
- A loop never calls another loop: it writes a contract result and an event, and the dispatcher starts the next loop from routes in `factory.yaml` ([[raw/software-factories/factory-repo/docs/design#9. Orchestration (layer 05)]]).
- Plans and specs are versioned documents in the factory store, referenced by version ID and text hash; the project repo gets no file and no branch. Tickets live in Jira as children of the work item ([[raw/software-factories/factory-repo/docs/build-spec#6. The chain in the first version]]).
- A `branch` result comes from a GitLab push webhook, so a person and an agent make the same handover; GitLab is the merge gate ([[raw/software-factories/factory-repo/docs/build-spec#6. The chain in the first version]]).
- Every Jira ticket the factory creates uses a template (`proposal`, `feature`, `bug`) with exactly four sections: Why, What, Acceptance criteria, Out of scope; each criterion is a checkbox `AC<n>` with a `Check:` line. The spec document has the same four sections ([[raw/software-factories/factory-repo/docs/interfaces#Ticket templates]]).
- `path-research` starts from a person on one node of a "pathfinder map"; the chat can chart a map of up to 12 nodes and start one read-only research run per open node ([[raw/software-factories/factory-repo/factory.yaml]], [[raw/software-factories/factory-repo/docs/interfaces#Tools]]).
- The `steps` of each `loop.yaml` must equal the steps the workflow writes to the trace; a contract test reads the code and fails on drift, and the dashboard draws the flow graph from these files ([[raw/software-factories/factory-repo/docs/interfaces#The flow]]).
- The AI code review bot stays in GitLab CI, not on factory runners: any team can use it with one `include`, and it reviews agent and human MRs the same way. It counts as a factory loop that runs on CI: its findings are a contract and human replies (dismissed, refuted, resolved) are outcome data. Risk: its parallel model calls compete for GPU with factory runs ([[raw/software-factories/factory-repo/docs/design#The review bot]]).
- Planned but not built: `implement`, `verify`, a bug-intake loop (groups reports by root cause, triggered by a Grafana alert, closing the loop from monitoring back to work) and scheduled gardening loops that list findings but do not fix them ([[raw/software-factories/factory-repo/docs/design#9. Orchestration (layer 05)]], [[raw/software-factories/factory-repo/docs/todo#Loops]]).
- First-version scope: the cloud runner, the four chain loops, `assess-project`, the improvement part, the dashboard and chat, on a local `kind` cluster. Out of scope: logins, SSO and teams; the loops `implement`, `verify`, bug intake and gardening, whose routes are in `factory.yaml` with `enabled: false`; real Jira, GitLab and models ([[raw/software-factories/factory-repo/docs/build-spec#1. Scope]]).

### Run lifecycle and runner

- Run states: `queued`, `preparing`, `running`, `waiting_for_person`, `done`, `failed`, `cancelled`, `timed_out`; transitions are data in `contracts/states.py` and checked in a transaction ([[raw/software-factories/factory-repo/docs/build-spec#5. The life of a run]], [[raw/software-factories/factory-repo/docs/interfaces#4. The run and its states]]).
- The scheduler orders runs `interactive`, then `background`, then `benchmark`, oldest first, within the parallel-run limit ([[raw/software-factories/factory-repo/docs/interfaces#4. The run and its states]]).
- A worker claims the oldest pending job with `FOR UPDATE SKIP LOCKED`, clones the repo at the commit into an empty folder, and runs the sandbox as a subprocess with an environment it builds itself; Python runs with `-P` so a module in the cloned repo cannot replace a factory module ([[raw/software-factories/factory-repo/docs/interfaces#The runner, the workers and the sandbox]]).
- Failure split: a failure before the sandbox reports, or a lost worker, is an infrastructure failure retried up to three times; a failure the sandbox reports is an agent failure with no retry ([[raw/software-factories/factory-repo/docs/build-spec#5. The life of a run]]).
- Ask-a-person is a checkpoint and resume: the workflow calls `ctx.ask_person`, the sandbox posts the question with a checkpoint and ends, and the answer queues a new job that skips finished work using `checkpoint.state` ([[raw/software-factories/factory-repo/docs/interfaces#Ask a person]]).
- The dispatcher's (event, route) key is unique, so a duplicate event makes no second run; a gated route waits for a person whose approval names the envelope hash, so a later change invalidates it ([[raw/software-factories/factory-repo/docs/build-spec#5. The life of a run]]).
- Each run gets a random run token used for ingest, the gateway and the model proxy; the token carries the mode (`normal` or `benchmark`) ([[raw/software-factories/factory-repo/docs/build-spec#5. The life of a run]]).

### Contracts and the envelope

- The envelope carries contract name and version, work item, producer run ID, project and commit, status (`done`, `rejected`, `failed`, `needs_person`), references with hashes, a small summary and a rejection reason. It carries references, not copies ([[raw/software-factories/factory-repo/docs/design#The envelope]], [[raw/software-factories/factory-repo/docs/build-spec#7. Contracts]]).
- Orchestration rules: a loop accepts a contract, not a producer; producer and consumer both validate; a loop may reject its input and each rejection is retrospective data; manual work makes the same handover as an agent ([[raw/software-factories/factory-repo/docs/design#9. Orchestration (layer 05)]]).
- Contract changes may only add optional fields; removing or changing a field needs a new version, and a contract test compares each schema with its version on `main` ([[raw/software-factories/factory-repo/docs/interfaces#2. Contracts]]).
- Only the newest version of a contract has a schema file; the file of an old version can go when a newer version exists. `plan.v1`, `spec.v1` and `path-answer.v1` stay registered, so a stored v1 envelope still validates, though no loop produces them ([[raw/software-factories/factory-repo/docs/interfaces#2. Contracts]]).
- A document is one (project, work item, kind, name, mode), with kind `plan`, `spec`, `research`, `prd` or `tech-spec`. The loops write `plan`, `spec` and `research`; people and the chat write `prd`, `tech-spec` and `spec`. A reference to a document names one version ID and the hash of its text ([[raw/software-factories/factory-repo/docs/interfaces#2. Contracts]]).

### Gateway, guard and secrets

- Agents get read tools only; workflows do the writes. A gateway tool is named `<connector>_<method>` (for example `jira_get_issue`) and `loop.yaml` permits tools by name ([[raw/software-factories/factory-repo/docs/interfaces#Agents and tools]]).
- The guard blocks calls outside the run's project, writes to protected branches, writes to any branch other than `factory/<work item>`, comments outside the work item and its children, and tools matching destructive patterns. An `ask` verdict cannot wait inside a tool call, so the gateway refuses it and the loop can ask a person ([[raw/software-factories/factory-repo/docs/interfaces#Agents and tools]]).
- Gateway modes: `normal` records request and answer; `replay` (for benchmarks) returns the recorded answer and writes nothing ([[raw/software-factories/factory-repo/docs/build-spec#9. Gateway modes]]).
- Secrets: write-only fields in the dashboard, each change logged without the value; an agent never sees a connector secret because the gateway attaches it ([[raw/software-factories/factory-repo/docs/design#Secrets]]).
- Knowledge rule: everything that changes how an agent works on a project lives in git, so a run record names one commit and a benchmark can repeat the run; personal memory (Honcho) holds only facts about the person and is never read by unattended loops ([[raw/software-factories/factory-repo/docs/design#Knowledge and memory]]).
- One shared model key (`FACTORY_MODEL_API_KEY`) is an environment variable of each worker and each sandbox. The agents of the four loops have only gateway read tools, so they cannot read it; before a loop gives an agent a shell (`implement`, the OpenCode harness), the guard rules for the key must be decided ([[raw/software-factories/factory-repo/docs/todo#Improvement]]).

### Harness, models and context

- Each harness sits behind one adapter contract; planned harnesses are OpenCode (coding, file and shell tools) and [[Pydantic AI]]; only the Pydantic AI adapter is built ([[raw/software-factories/factory-repo/docs/design#Harness]], [[raw/software-factories/factory-repo/docs/todo#Outside systems]]).
- Each piece that calls a model names its own model (agent, judge scorer, chat, retro judge), with no default; `FACTORY_MODELS` overrides single pieces from the environment; the run record keeps the real model name the proxy returns ([[raw/software-factories/factory-repo/docs/interfaces#Model names]]).
- A judge scorer must use a different model than any author model of the run, else the score is recorded as `judge_is_author` ([[raw/software-factories/factory-repo/docs/interfaces#Scoring]]).
- The harness gives every agent three read-only workspace tools (`workspace_list_files`, `workspace_read_file`, `workspace_search`) with hard output caps, plus an optional tool budget that dedupes identical calls and warns as calls run out ([[raw/software-factories/factory-repo/docs/interfaces#The harness]]).
- A "finishing step": when the tool budget, request limit, a third identical call or 80% of the context budget is reached, the harness sends the history once more with no tools and takes that structured output ([[raw/software-factories/factory-repo/docs/interfaces#The harness]]).
- Chat context management: a request stays below `window` minus a reserve; at `compact_share` (0.5) of the limit the oldest exchanges are summarized; within a turn, old tool results are replaced by a placeholder; the system prompt holds only role, rules and skill list so a provider prompt cache can keep it ([[raw/software-factories/factory-repo/docs/interfaces#The agent]], [[raw/software-factories/factory-repo/factory.yaml]]).
- Verification may use most of the tokens; teams working this way report about 70%, and GPU capacity planning must include it ([[raw/software-factories/factory-repo/docs/design#8. Inference (layer 03)]]).
- `factory.yaml` names its models per piece, for example a DeepSeek-V4-Flash agentic deployment and a [[Qwen|Qwen3.8-Flash]] thinking deployment ([[raw/software-factories/factory-repo/factory.yaml]]). All model calls go through LiteLLM, and the models are self-hosted ([[raw/software-factories/factory-repo/docs/design#8. Inference (layer 03)]]).
- A person tries another model combination with a change of config or of the environment, never of code. `factory-config.v1` and `loop-config.v1` are the files with purposes; the factory reads only `factory-config.v3` and `loop-config.v2` ([[raw/software-factories/factory-repo/docs/interfaces#Model names]]). The Factory definition tab is read-only ([[raw/software-factories/factory-repo/docs/build-spec#11. Dashboard]]).

### Improvement and benchmarks

- The run record has four blocks: Config, Input, Trace, Outcome. The outcome (review comments, requested changes, merged, reverted, CI result) arrives later from webhooks and is "the most important block, because it says what good was" ([[raw/software-factories/factory-repo/docs/design#10. Improvement (layer 04)]]).
- A scorer is code, an LLM judge or a human grade; one scorer serves both prod scoring and benchmark grading, with no separate grader ([[raw/software-factories/factory-repo/docs/design#The benchmark system]]).
- Built code scorers include `plan-parts`, `spec-criteria-checkable`, `tickets-no-overlap`, `tickets-small`, `mr-description`, `mr-outcome` and `tokens-under-budget` ([[raw/software-factories/factory-repo/docs/interfaces#Scoring]]).
- A benchmark task is a frozen past run (repo commit, input envelope, recorded gateway calls, known result); a person freezes a done run from the dashboard. An experiment is a config overlay that changes exactly one thing (harness, or one agent's model, instructions, skills or context budget) ([[raw/software-factories/factory-repo/docs/build-spec#10. Improvement]], [[raw/software-factories/factory-repo/docs/interfaces#Benchmarks]]).
- Benchmark risks and answers: chance (repeat each task), GPU load (small sets, low priority), leak (agent cannot see later commits), overfit (a `holdout` set the retrospective never sees), privacy, age ([[raw/software-factories/factory-repo/docs/design#The benchmark system]]).
- Comparison: per-metric mean of repetition means and their spread; a difference within the combined spread is called chance; verdict `better`, `worse`, `within_spread` or `unknown` ([[raw/software-factories/factory-repo/docs/interfaces#Benchmarks]]).
- Retrospective pass: score, find signals (failed runs, timeouts, rejections, low scores under 0.6, rejected gates, person answers, MR corrections), group by loop, kind and cause, have a cause judge name and merge groups, rank by `runs x (1 + wasted minutes + wasted thousands of tokens)`, write findings and proposals ([[raw/software-factories/factory-repo/docs/interfaces#The retrospective]]).
- A proposal fixes at the highest level that works: first a check (lint rule, type, CI check, test), then a tool, then a skill or document, because a check stops the mistake for every agent and person and uses no context ([[raw/software-factories/factory-repo/docs/design#The retrospective loop]]).
- A project lesson seen in three or more projects is proposed as a factory lesson; most proposals are expected to be rejected, and a rejection is data ([[raw/software-factories/factory-repo/docs/design#The retrospective loop]]).
- Approving a factory proposal needs a finished linked benchmark (else `409 benchmark_required`) and opens a draft MR with the proposal as a file, not a real patch. Approving a project proposal turns its text into a plan, starts a `to-spec` run without the plan gate, and creates one Jira issue from the spec ([[raw/software-factories/factory-repo/docs/interfaces#The inbox]], [[raw/software-factories/factory-repo/docs/demo#7. Improvement]]).
- Planned metric groups: Automation (agent vs. by-hand share, human interactions per MR), Cycle time, Usage (tokens per MR, share to verification and to scoring), Quality (revert share). A factory can make MRs faster than people review them, so review wait is watched ([[raw/software-factories/factory-repo/docs/design#Metrics]]).
- For now, people watch the review wait time by hand; a limit of open agent MRs for each team is a possible later rule ([[raw/software-factories/factory-repo/docs/design#Metrics]]).
- A benchmark run keeps its work on a local branch in the sandbox; the sandbox cannot push, and the branch is deleted with the sandbox ([[raw/software-factories/factory-repo/docs/design#The benchmark system]]).
- Each team has a usage limit in tokens and in parallel runs; the models are self-hosted, so the limit is GPU capacity, not money ([[raw/software-factories/factory-repo/docs/design#Multi-tenancy]]). Whether the GitLab edition in use can start a loop from an MR comment is still to check ([[raw/software-factories/factory-repo/docs/design#14. To check]]).
- Decision models, not built: a `decide` function in `lib` answers a typed question with a confidence. Backend 1 is a Qwen 3.6 no-thinking baseline through the model proxy, backend 2 an open encoder on CPU. Each decision is compared three ways (the current agent or judge, backend 1, backend 2) against a person's labels, and real runs with real models come first, because the benchmarks come from them ([[raw/software-factories/factory-repo/docs/todo#Decision models]]).
- An approved project proposal becomes the `plan` document; one `to-spec` run writes the spec, and the platform then creates one Jira issue of type `Task` with the labels `factory-proposal`, `factory-proposal-<id12>` and `IMPROVEMENT`; without `improvement_epic` the issue has no epic. "The approval is the gate: no second gate" ([[raw/software-factories/factory-repo/docs/interfaces#The inbox]]).

### Policy, verification and project readiness

- Three gates: plan approval, dispatch, merge; only a person approves a plan. Risk tier for Stage 3 comes from the real diff; sample rate depends on how easy a change is to revert and how strong the verification evidence is; trust is given per project ([[raw/software-factories/factory-repo/docs/design#11. Policy]]).
- Verification answers "does the change do what the spec says?", separate from checks and review. Four levels: 1 build, lint, types; 2 tests; 3 spec check (each acceptance criterion has evidence); 4 behaviour (start the app, use it, record what occurs) ([[raw/software-factories/factory-repo/docs/design#Levels]]).
- Verification rules: the verifier is not the author and has a clean context; "not verified" is a permitted answer; a diff that deletes a test, loosens an assertion, changes CI config or adds a suppression gets a flag; the reviewer reads evidence first and code second ([[raw/software-factories/factory-repo/docs/design#12. Verification]]).
- The factory fixes levels, report contract and the weakened-test flag; the project configures its commands, type, how to start the app, test data and a `verify-<app>` skill ([[raw/software-factories/factory-repo/docs/design#Who defines what]], [[raw/software-factories/factory-repo/templates/project.yaml]]).
- Project readiness: automating a loop on a poorly prepared project "only produces more bad code", so preparation is half the work. Effort order: code structure, then fixed checks, then verification, then text (rules, skills, `AGENTS.md`) last ([[raw/software-factories/factory-repo/docs/design#Project readiness]]).
- A prepared project has one way to do each thing, a lint rule per known bad pattern, lint messages that say how to fix the cause, and few comments, because "agents copy what they see" ([[raw/software-factories/factory-repo/docs/design#Project readiness]]).
- `assess-project` reads the default branch and runs no project command; its result has 8 measured checks, 3 judged checks and suggestions. Judged checks use chunked reviewer sessions without tools, one synthesis session and one verifier session that tries to refute each suggestion; each suggestion is a plan (What, Why, Evidence, Steps, Size, Risks, How to check) and becomes a project proposal ([[raw/software-factories/factory-repo/docs/build-spec#6. The chain in the first version]], [[raw/software-factories/factory-repo/docs/demo#Readiness]]).
- Each project owns its verification; the factory does not ship one verification tool for all, but sets a standard: where the verification config is, how a loop starts it and the shape of the report ([[raw/software-factories/factory-repo/docs/design#Who defines what]]).
- `assess-project` is started by a person and runs no command of the project ([[raw/software-factories/factory-repo/docs/build-spec#1. Scope]]). "Lint passes" and "tests pass" come from the GitLab pipeline, and "the app starts" shows "not measured" ([[raw/software-factories/factory-repo/docs/todo#Loops]]).
- The `assess-project` quote check takes whole lines within 3 lines of the claim, so a common line can still pass: "a quote shows where, not that the judgment is right" ([[raw/software-factories/factory-repo/docs/todo#Loops]]). Code counts the numbers of Size and checks each claim of a judged suggestion, and one verifier session tries to refute each judged suggestion ([[raw/software-factories/factory-repo/docs/build-spec#6. The chain in the first version]]).

### Dashboard and chat

- Dashboard tabs: New chat, Chat history, Documents, Overview, Runs, Scores, Improvement inbox, Benchmarks, Factory definition (read-only flow graph), Projects, Secrets and connections ([[raw/software-factories/factory-repo/docs/build-spec#11. Dashboard]]).
- Documents tab: PRDs, tech specs and specs per work item, with versions, diffs, section comment threads and colleague review; the chat can draft them and the person approves each write ([[raw/software-factories/factory-repo/docs/build-spec#11. Dashboard]]).
- The chat agent runs in the platform process with Pydantic AI; a turn is a background task independent of the HTTP connection; events stream over Server-Sent Events with sequence numbers and are stored before they are sent ([[raw/software-factories/factory-repo/docs/dashboard-and-chat#Where it runs]], [[raw/software-factories/factory-repo/docs/dashboard-and-chat#The stream]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-22 Factory Project Docs Snapshot#Chat tools and approvals]]. `interfaces.md` in the same snapshot lets the chat write path maps and start research runs without an approval, and write documents after the person's approval. The rule below is the older one.
- The chat never writes factory state directly: it returns an `action` widget that shows the normal dashboard button for the person to click. Outside-system writes are off; the confirmation path stays tested ([[raw/software-factories/factory-repo/docs/dashboard-and-chat#What the chat can do]]).
- Widgets (path-map, run-timeline, score-chart, diff, table, diagram, report, action, question) each have a props schema and a plain-text fallback; chat skills are `SKILL.md` files that name their tools and widgets, checked by a contract test ([[raw/software-factories/factory-repo/docs/interfaces#Widgets]], [[raw/software-factories/factory-repo/docs/dashboard-and-chat#Widgets, skills and evidence]]).
- Each chat tool result carries evidence (run, trace step, score, file, URL) shown as links; messages are a tree so edits add branches ([[raw/software-factories/factory-repo/docs/dashboard-and-chat#The store]]).
- There is no capacity tab and no work items tab. The Runs list has a Jira key column, filters and group by Jira key, and a click on a Jira key shows all runs of that key in order ([[raw/software-factories/factory-repo/docs/build-spec#11. Dashboard]]).
- A PRD has a "Create tech spec" button, and a tech spec or a spec has "Create tickets"; each opens a new chat that discusses the step before it writes. There is no knowledge base and no conflict check yet ([[raw/software-factories/factory-repo/docs/build-spec#11. Dashboard]]).
- Memory of the chat across threads, as Hermes with Honcho does it (a rules memory of at most 600 lines, Honcho for session memory, chat skills that keep and query both), is out of scope; the memory text must go into the history, not into the system prompt ([[raw/software-factories/factory-repo/docs/todo#Outside systems]]).

### Chat tools and approvals

- Path map tools (`chart_map` with up to 12 nodes, `add_path_nodes`, `set_blockers`, `run_research`, `decide_node`) "run without an approval: a map holds questions, and a research run only reads". `decide_node` records the person's own words on a grilling node. Replacing an existing map (`start_over`) needs the person's approval, because the answers of the old map are lost ([[raw/software-factories/factory-repo/docs/interfaces#Tools]]).
- `write_document` (a PRD, tech spec or spec) answers `NeedsConfirmation`; the approved call writes the version as the person. Apart from `write_document` and the path map tools, no chat tool writes factory state ([[raw/software-factories/factory-repo/docs/interfaces#Tools]]).
- The `pathfinder` skill reads the issue and the README only: a question about the code is a research node, which a `path-research` run answers. The last model request of a turn gets no tools ([[raw/software-factories/factory-repo/docs/interfaces#Tools]]). A turn has at most 25 model requests, 50 tool calls and 600 seconds ([[raw/software-factories/factory-repo/docs/interfaces#The agent]]).

### Engineering rules

- `make check` runs dashboard lint, types, tests and build, then ruff, format check, strict mypy, import-linter, and unit, contract and integration tests; `make e2e` runs the full chain on a kind cluster, plus one benchmark and one retrospective pass ([[raw/software-factories/factory-repo/docs/build-spec#12. How we check the work]]).
- "The factory follows its own rules": the repo has its own `.factory/project.yaml` so the factory can verify itself later; the author of a part does not verify it, a different clean-context agent does ([[raw/software-factories/factory-repo/docs/build-spec#12. How we check the work]]).
- A mistake that can come back gets a check before it gets a sentence in a document; a `noqa` or `type: ignore` must name the rule and reason ([[raw/software-factories/factory-repo/docs/build-spec#12. How we check the work]], [[raw/software-factories/factory-repo/AGENTS#Rules]]).
- Documents use short sentences in simple English; comments describe current code, never history ([[raw/software-factories/factory-repo/AGENTS#Rules]]).

### Out of scope for the first version

- Logins, SSO and teams (every user is a factory engineer, person from the `X-Factory-Person` header); real Jira, GitLab and models; Pleasant, Honcho, Open WebUI functions, the OpenCode harness; sampled review, risk tiers and canary ([[raw/software-factories/factory-repo/docs/build-spec#1. Scope]], [[raw/software-factories/factory-repo/docs/todo#Access and tenants]]).
- Sandbox isolation is weak: the agent runs as a subprocess with the worker's user and pod and can read the shared model key, so a loop that gives an agent a shell needs its own user or container per job first ([[raw/software-factories/factory-repo/docs/todo#Runner and sandbox]]).
- Planned worker capacity: N slots per worker (start 4 to 8) because loops mostly wait on model calls, then local workers on a person's computer for loops that person follows ([[raw/software-factories/factory-repo/docs/todo#Worker capacity and local workers]]).
- Planned "decision models": a `decide` function that answers typed questions with a confidence, benchmarked across a large-model baseline and CPU encoders (Laya, Von; Jev is hosted), to move small decisions off the GPU nodes ([[raw/software-factories/factory-repo/docs/todo#Decision models]]).
- The `assess-project` scores were tested only with the fake model; the todo says to compare with a person on real repos before scores steer work ([[raw/software-factories/factory-repo/docs/todo#Loops]]).

## Entities

- [[Factory Project]]: the POC repository described.
- [[Warp]]: source of the Factories talk and its seven-layer model.
- Passing: LiteLLM, Pydantic AI, OpenCode, Open WebUI, Honcho, Pleasant, kind, GitLab, Jira, Confluence, Grafana, kitchen (the Stage 2 local tool, `kitchen login`).

## Concepts

- [[Software Factory]]
- [[Agent Loop]]
- [[Spec-Driven Development]]: plan, spec and tickets with checkable acceptance criteria.
- [[Context Engineering]]: context budgets, finishing step, compaction.
- [[Code Review Agents]]: the review bot that stays in GitLab CI.
- [[Agent Skills]]: loop and chat skills as `SKILL.md` files.
- [[Run Record]]
- [[Retrospective Loop]]
- [[Factory Benchmarks|Agent Benchmarks]]
- [[Project Readiness]]
- [[Agent Verification]]
- [[Agent Gateway]]

## Notable Quotes

- "A loop never calls a different loop." ([[raw/software-factories/factory-repo/docs/design#9. Orchestration (layer 05)]])
- "The envelope carries references, not copies." ([[raw/software-factories/factory-repo/docs/design#The envelope]])
- "It is the most important block, because it says what \"good\" was." ([[raw/software-factories/factory-repo/docs/design#The run record]])
- "Agents copy what they see, so one bad pattern spreads." ([[raw/software-factories/factory-repo/docs/design#Project readiness]])
- "A mistake that can come back gets a check (a lint rule, a type, a test) before it gets a sentence in a document." ([[raw/software-factories/factory-repo/docs/build-spec#12. How we check the work]])

## Open Questions

> [!warning] Superseded (2026-11-28): the vault owner confirmed that `build-spec.md` is correct. The chat includes the grill, pathfinder, write-prd, write-tech-spec and create-tickets skills. The `interfaces.md` chat section (other skills, no planning or pathfinder sessions) is out of date.
- The docs disagree on the chat. `build-spec.md` lists chat skills `grill`, `pathfinder`, `write-prd`, `write-tech-spec` and `create-tickets`, and `interfaces.md` has path map tools, but the `interfaces.md` chat section lists skills `jira-query`, `confluence-query`, `factory-report`, `diagram`, `explain-failure` and says the chat runs no planning or pathfinder sessions ([[raw/software-factories/factory-repo/docs/build-spec#11. Dashboard]], [[raw/software-factories/factory-repo/docs/interfaces#Skills]], [[raw/software-factories/factory-repo/docs/interfaces#The agent]]). Likely docs drift during the uncommitted dashboard work.

- `path-research` is in `factory.yaml` but not in the build-spec scope list or the five-loop list of the README ([[raw/software-factories/factory-repo/factory.yaml]], [[raw/software-factories/factory-repo/README]]).
- Design open items: risk tiers and sample rates, whether a replaced review-bot reviewer still counts for the merge gate, who may add an option ([[raw/software-factories/factory-repo/docs/design#13. Open decisions]]).
