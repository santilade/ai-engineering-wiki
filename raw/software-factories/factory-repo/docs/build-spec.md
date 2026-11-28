# Build spec: first version

This file says what the first version builds and how the parts connect. `docs/design.md` is the design. Where the two differ, this file wins for the first version.

## 1. Scope

In scope:

- The cloud runner: loop API, dispatcher, a fixed group of workers that takes the runs from a queue, gateway, PostgreSQL store, full run record.
- Four loops in the chain: `plan`, `to-spec`, `create-tickets`, `to-mr`.
- The `assess-project` loop. A person starts it for a project. It scores how ready the project is for the factory and proposes changes. It runs no command of the project.
- Improvement: scorers, the benchmark system, the retrospective engine, the improvement inbox.
- The dashboard, with ten tabs, and the chat.
- A local test environment on `kind`.

Not in scope (each is recorded in `docs/todo.md`):

- Logins, SSO, teams. Each user is a factory engineer. Each run records team `default` and a person name from the `X-Factory-Person` header (default `engineer`). The columns exist, so multi-tenancy can be added later.
- The loops `implement`, `verify`, bug intake, gardening. Their routes are in `factory.yaml` with `enabled: false`.
- Real Jira, GitLab and models. The first version uses fakes for all three. The real systems connect later behind the same interfaces.
- Pleasant, Honcho, Open WebUI functions, the OpenCode harness, sampled review, risk tiers, canary.

## 2. Stack

- Python 3.12, `uv`, `src/` layout, one package `factory` and one package `factory_fakes`.
- FastAPI, uvicorn, pydantic 2, psycopg 3 (async pool), PyYAML, httpx, the official `kubernetes` client, the `mcp` SDK, `pydantic-ai-slim[openai,mcp]`.
- PostgreSQL 16. Plain SQL migrations, applied in order by a small migration runner. No ORM.
- The traces stay in PostgreSQL in this version.
- The dashboard is React and TypeScript, built with Vite: `react`, `react-dom`, `react-router-dom` (a hash router) and `@tanstack/react-query`. The charts are SVG components; there is no chart library. The styles are plain CSS. The build is `dashboard/dist/`, and the API serves it. Nothing loads from outside: no CDN, local fonts. The look comes from `docs/reference/dashboard_design.html`. Node 26 builds it.
- Platform code is async.

## 3. Repository layout

```
factory.yaml            loops, routes, gates, runner limits, models of the chat and the retro
src/factory/
  contracts/            pydantic models and the exported JSON schemas
  lib/
    connectors/         jira, gitlab, confluence, grafana: one interface and one HTTP client each
    guard/              rules.py: the policy as pure functions
    harness/            the adapter interface, the Pydantic AI adapter
    tools/              the gateway client for loops, git helpers
    skills/             shared skills
    tickets/            the Jira ticket templates (templates/*.md) and their renderer
  loops/
    plan/ to_spec/ create_tickets/ to_mr/
      loop.yaml  workflow.py  agents/  skills/  scorers/  bench/  experiments/  tests/  OWNERS
  platform/
    store/              pool, migrations, one repository module for each table group
    api/                the FastAPI app and its routers
    dispatcher/
    runner/             the interface and the pool runner: the queue of the workers
    worker/             `factory worker`: claims a job, clones, runs the sandbox, reports
    sandbox/            the entry point that the worker runs for each job
    gateway/            the MCP server
    improve/            scoring, benchmarks, retrospective
    secrets/            the secret store interface and the Kubernetes Secret store
  cli/                  the `factory` program
src/factory_fakes/      fake Jira, fake GitLab (REST and git over HTTP), fake Confluence, fake Grafana, fake model server
dashboard/              the dashboard: Vite, React, TypeScript
  src/                  api/ (client, data hooks, contract types), components/, shell/, views/
  public/               config.js, favicon.svg: copied to the build as they are
  dev/                  local.sh and seed.py: a local stack for dashboard work, not served
  dist/                 the build; not in git
deploy/                 Dockerfiles, kind config, Kubernetes manifests
templates/              the files that `factory init` writes into a project
tests/                  unit/ integration/ contract/ e2e/
docs/
```

Import rule, enforced by import-linter: `contracts`, then `lib`, then `loops`, then `platform`, then `cli`. A loop never imports a different loop. `factory_fakes` imports only `factory.contracts`.

## 4. Processes and namespaces

Namespace `factory`:

| Deployment | Command | Job |
| --- | --- | --- |
| `postgres` | | The store |
| `platform` | `factory serve platform` | The API, the dashboard files, and three background tasks: scheduler, dispatcher, improvement |
| `gateway` | `factory serve gateway` | The MCP server with the connectors and the guard |
| `fake-jira`, `fake-gitlab`, `fake-confluence`, `fake-grafana`, `fake-model` | `python -m factory_fakes.<name>` | The outside world |

Namespace `factory-runs`: the Deployment `worker`, `factory worker` with the sandbox image, one replica for each parallel run. A worker takes one job at a time from the queue in PostgreSQL, through the ingest port. No account has rights in `factory-runs`: the platform starts no pods, Jobs or Secrets. A NetworkPolicy lets a pod there reach only DNS, the gateway, the model proxy, the ingest port of the platform and git over HTTP. It never reaches the person API, which has its own port.

Two images: `factory-platform` (platform, gateway, fakes) and `factory-sandbox` (loops and harness). They can share one Dockerfile with two targets.

## 5. The life of a run

1. `POST /api/runs` makes a run in state `queued`. The body names the loop, the project, the work item and the input envelope.
2. The scheduler takes queued runs in order: a run that a person waits for goes first, then background runs, then benchmark runs. It respects the limit of parallel runs. It calls `runner.start(run_spec)`, which queues a job. The state is `preparing`.
3. A worker claims the job and clones the repo at the commit into a new empty folder. It starts the sandbox entry point as a subprocess. The sandbox entry point gets the run spec from the API with its run token, and the state is `running`.
4. The sandbox loads the loop and checks the input envelope against the contract that the loop expects. A bad input gives a `rejected` result.
5. The workflow runs. It uses the harness adapter for each agent, and the gateway client for each connector call. The sandbox sends each trace event to the API during the run.
6. The workflow returns a result envelope. The sandbox validates it, then posts it. The state is `done`. The API writes one event, `result.produced`.
7. If the workflow needs a person, the sandbox posts a question and a checkpoint, and the sandbox ends. The state is `waiting_for_person`. `POST /api/runs/{id}/answer` queues a new job that resumes from the checkpoint.
8. The dispatcher reads the events. For each event it finds the routes in `factory.yaml` that match the contract and the status. A route with a gate makes a gate row and waits. An approval names the hash of the envelope. A route without a gate, or an approved gate, makes the next run. The key (event, route) is unique, so the same event twice does not make a second run.
9. A job that fails before the sandbox reports, or whose worker is lost or stops, is an infrastructure failure, and the scheduler tries again, three times at most. A failure that the sandbox reports is an agent failure, and there is no retry. A job that passes its time limit is `timed_out`. `POST /api/runs/{id}/stop` tells the worker to kill the sandbox, and the state is `cancelled`.

The states are: `queued`, `preparing`, `running`, `waiting_for_person`, `done`, `failed`, `cancelled`, `timed_out`.

The run token is a random secret for one run. The sandbox uses it for the API ingest endpoint, the gateway and the model proxy. The token carries the mode of the run: `normal` or `benchmark`.

## 6. The chain in the first version

| Loop | Expects | Produces | Then |
| --- | --- | --- | --- |
| `plan` | `request` | `plan` | Gate `plan-approval`, then `to-spec` |
| `to-spec` | `plan` | `spec` | `create-tickets` |
| `create-tickets` | `spec` | `tickets` | Gate `dispatch`, then `implement` (off) |
| `to-mr` | `branch` | `mr` | `verify` (off) |
| `assess-project` | `assessment-request` | `assessment` | Nothing. A person starts it with the Assess button or `POST /api/projects/{id}/assess` |

- A `request` has a Jira key, a title and a text. The Jira key is the work item.
- The plan loop can ask the person questions. This uses the wait and resume path.
- The plan and the spec are documents in the factory store, one row for each version. The envelope has a `document` reference: the ID of the version and the hash of its text. The project repo gets no file and no branch.
- The tickets are in Jira, as children of the work item.
- Each Jira ticket that the factory creates uses a ticket template of its kind (`proposal`, `feature`, `bug`) from `src/factory/lib/tickets/templates/`: the sections Why, What, Acceptance criteria and Out of scope, and no other. Each criterion is a checkbox with its check. The spec document has the same four sections.
- A `branch` result comes from a push webhook of GitLab. A person and an agent make the same handover.
- The merge gate is GitLab.
- An `assess-project` run reads the default branch. Its work item is `<Jira project key>-0`. Its result has 8 measured checks (from the files), 3 judged checks, and the suggestions. For the judged checks code splits the source files into groups, and a file too large for a group into slices of lines; one reviewer session without tools gets the numbered lines of each group in its task and gives observations with file and line; code scores each check from them by a rule and reports the coverage, and a group with a bad answer is not covered; one synthesis session writes the evidence and the judged suggestions from the findings; one verifier session tries to refute each judged suggestion. Each suggestion is a plan: What to change, Why, Evidence, Steps, Size, Risks and How to check. Code counts the numbers of Size and checks each claim of a judged suggestion. The total is the weighted mean of the checks that apply. A done result sets `projects.readiness_score` and makes one project proposal for each suggestion.
- An approved project proposal is a plan of its own work item `<Jira project key>-0<n>`. It goes to `to-spec` without the `plan-approval` gate, because the approval is the decision. Its spec becomes one Jira issue, not tickets.

## 7. Contracts

All contracts are pydantic models in `factory.contracts`, each with a name and a version. `make schemas` exports them as JSON schema files to `contracts/schemas/`, and a test fails when the files are old.

- `Envelope`: contract name, contract version, work item, producer run ID, project, commit, status (`done`, `rejected`, `failed`, `needs_person`), references (kind, location, hash), a small `summary` object, a reason for a rejection.
- Results: `request`, `plan`, `spec`, `tickets`, `branch`, `mr`. Later: `verification_report`, `findings`.
- `RunSpec`, `RunRecord` (config, input, trace, outcome), `TraceEvent`, `Checkpoint`.
- `LoopConfig` (`loop.yaml`), `FactoryConfig` (`factory.yaml`), `ProjectConfig` (`.factory/project.yaml` in a project repo: type, verification commands, options).
- `Score`, `Finding`, `Proposal`, `BenchTask`, `Experiment`, `BenchResult`.

Contract tests in `tests/contract/` check that, for each enabled route, the producer contract and version match what the consumer expects, and that a new schema only adds fields to the old one.

## 8. Interfaces between the parts

Foundation defines these as Python protocols with types. The other parts build against them.

- `Harness`: `run(agent_config, task, workspace, tools, on_event) -> HarnessResult` (output, token usage, model name). Tools include the gateway tools that `loop.yaml` permits.
- `LoopContext`: the run spec, the workspace path, the input envelope, `agent(name)` to run an agent, `gateway` for connector calls, `ask_person(question)`, `emit(event)`, the checkpoint if the run resumes. A loop exposes `async def run(ctx: LoopContext) -> Envelope` in `workflow.py`.
- `Runner`: `start`, `status`, `stop`, `resume`.
- `Store`: repository functions for runs, events, gates, trace events, scores, findings, proposals, bench tasks, bench results, projects, secret change log.
- `SecretStore`: `set`, `delete`, `exists`, and `get` for platform code only.
- `Scorer`: `score(run_record, reference) -> Score`. A scorer is code, a judge, or a human grade. Each judge scorer names its own model, and a check fails when that model is the same as an author model of the run.
- Connectors: `JiraConnector`, `GitLabConnector`, and the read-only `ConfluenceConnector` and `GrafanaConnector`. The gateway exposes their functions as MCP tools, each marked as a read or a write. Each call goes through the guard, gets its secret from the secret store, and is written to the gateway log with the run ID.
- A caller in the platform without a run, such as the chat, calls the gateway service in its own process with its identity and its permitted tools. The guard allows its reads and asks a person before each write; an approved call runs once and is logged with the person. The chat has only read tools for now.

Model names: each piece names its own model, so a person can try another combination for each loop and for the chat. A piece is an agent of a loop or a judge scorer (in `loop.yaml`), the chat or the cause judge of the retrospective (in `factory.yaml`). Each piece must name its model with `model`; there is no default. The environment can set single pieces (`FACTORY_MODELS`), so the cluster uses real names and the tests use the fakes. An experiment can set the model of one agent. The dashboard shows the model of each piece and where it comes from. The run record keeps the real model name that the proxy returns.

## 9. Gateway modes

- `normal`: the call goes to the real connector. The request and the answer are recorded for the run.
- `replay`: for a benchmark run. The gateway returns the recorded answer for the same call, and it writes nothing. A call with no recorded answer gives an error that the run record shows.

## 10. Improvement

- Scoring: after a run is done, and again when its outcome changes, the engine runs the scorers of the loop and stores the scores. A person can add a grade in the dashboard.
- Outcome: webhooks from GitLab and Jira (merged, reverted, review comments, requested changes, CI result, ticket changes) are added to the outcome block of the runs of that work item.
- Benchmarks: a task is a frozen run (repo commit, input envelope, recorded gateway calls, the known result). A person can freeze a done run from the dashboard. An experiment is a config overlay file. A benchmark run starts each task more than one time, in mode `benchmark`, with no push credential. The same scorers grade the results. The result compares quality, tokens and time with the baseline. Tasks with the tag `holdout` are hidden from the retrospective engine.
- Retrospective: the engine scores, finds (failed runs, low scores, rejections, corrections by a person), groups by loop and cause, ranks by frequency multiplied by wasted time and tokens, and writes proposals. A proposal has a target (factory or project), a level (check, tool, skill), the text and links to the runs. A person approves, rejects or moves it in the inbox. The approval of a factory proposal opens an MR on the factory repo with the proposal as a file; to write the real patch is a later step. The approval of a project proposal makes its text a plan and starts one `to-spec` run, approved by that person. When the spec is done, the platform creates one Jira issue in the Jira project of the project: the `proposal` ticket template with the sections of the spec. `create-tickets` does not run for that spec.

## 11. Dashboard

Tabs: New chat, Chat history, Documents, Overview, Runs, Scores, Improvement inbox, Benchmarks, Factory definition, Projects, Secrets and connections.

- Overview: the four metric groups, and the age chart of open runs and open gates.
- Runs: a list with a Jira key column, filters, group by Jira key, and the quick filter "needs a person". A run page with the timeline, the agents, the results and the metadata. From there: stop, answer a question, approve a gate, freeze as a benchmark task. A click on a Jira key shows all runs of that key in order.
- Documents: the PRDs, tech specs and specs of the work items. A person creates one from a template, reads a version, sees the changes between two versions, edits the newest version, comments in threads on a section, and asks a colleague to review one version. The colleague approves or asks for changes. The chat can draft and change them; the person approves each write. The chat skills `grill`, `pathfinder`, `write-prd`, `write-tech-spec` and `create-tickets` plan with the person and save the result as documents. A PRD has the button "Create tech spec", and a tech spec or a spec has "Create tickets": each opens a new chat that discusses the step before it writes. Tickets come from a `create-tickets` run on a spec, which the person starts from the chat. There is no knowledge base and no conflict check yet.
- Factory definition is read-only. It shows the flow of the factory as a graph: the sources, the loops with their steps, the gates and the routes. A node opens to its details.
- Secrets fields are write-only. Each change is logged without the value.
- There is no capacity tab and no work items tab.
- Chat: the group "Chat" is the first group of the sidebar. It has "New chat" and "Chat history". "New chat" is the first page of the dashboard. When the person goes to a different page, an open conversation stays in the floating window, and an empty chat becomes the launcher. A thread has its own address. The chat also shows as a floating window or a small launcher on each page. `docs/dashboard-and-chat.md` has the decisions.

## 12. How we check the work

The factory follows its own rules.

- `make check` runs the dashboard checks first: `npm ci` when the lock file changed, eslint, `tsc --noEmit`, the vitest tests, the freshness check of the contract types, and the build. Then it runs ruff with a strict rule set, the format check, mypy in strict mode, import-linter, the schema freshness test, and the unit, contract and integration tests. The integration tests read the build, so a missing build fails them.
- `make e2e` makes the kind cluster, builds and loads the images, applies the manifests, and runs the chain test: a request becomes a plan, a person approves the gate, the plan becomes a spec, the spec becomes tickets, and a pushed branch becomes an MR. It also runs one benchmark and one retrospective pass.
- Unit tests have no filesystem, no network and no database. Integration tests use a real PostgreSQL in Docker on port 55432, the queue, `factory worker` with a sandbox subprocess, and the fakes.
- The repo has its own `.factory/project.yaml` with these commands, so the factory can verify itself later.
- The author of a part does not verify it. A different agent with a clean context checks each part against this spec, and reports for each requirement: passed, failed or not verified, with evidence.
- A mistake that can come back gets a check (a lint rule, a type, a test) before it gets a sentence in a document.
- Comments describe the current code, not its history. Few comments.
- Documents use short sentences in simple English.
