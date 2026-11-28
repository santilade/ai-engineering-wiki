# Stage 3 factory design

Status: draft from the design discussion of 2026-11-14. It records what is decided, what is recommended, and what is open. It is a design, not a plan of work.

## 1. Goal

Stage 2 is the state today. The loops run on a laptop, and a person reviews each MR. It is an experiment.

Stage 3 is the target. The loops run in a cloud factory. A person reviews a sample of the MRs, and the risk tier sets the sample.

Stage 3 is a new design. It does not have to keep the local shape of Stage 2.

The order of work:

1. The cloud runner, with the run record, and with a review of each MR.
2. Scorers, benchmarks and the retrospective loop.
3. Sampled review.

The model for the improvement part is the Warp Factories talk: log everything, score the runs, find the pain points, propose a fix as an MR, and prove the fix with a benchmark of real past work.

## 2. Concepts

| Term | Meaning |
| --- | --- |
| Loop | One workflow, for example plan, implement or verify. It is the unit that a team runs, tests and improves alone. |
| Agent | A model, a harness, skills and tools. A loop contains one or more agents. The loop decides how its agents work together. |
| Contract | The shape of one kind of result: plan, spec, ticket, branch, MR, verification report. |
| Envelope | The same small label on each result. The dispatcher reads it to move the work. |
| Work item | One ID for one piece of work from idea to merge. It is the Jira key. |
| Run | One execution of one loop. |
| Run record | All data about one run: config, input, trace, outcome. |
| Project config | One file in each project repo. It sets the options. |
| Option | One setting with a fixed list of values. The factory defines the options. The project sets them. |
| Tenant | A team. A project belongs to one team. |

### Extend only

A project can add data, and it can make a rule more strict. It cannot remove a step, and it cannot loosen a rule.

A project can add: facts, knowledge, checks, skills in named slots, benchmark tasks.

A project cannot change: the sequence of the stages, the gates, the agent contract, the block and ask rules of the guard.

## 3. Architecture

There is one platform and there are many clients. The loops run only in the cloud. A laptop is a client.

The platform has these parts:

| Part | Job |
| --- | --- |
| Gateway | One MCP server that hosts all connectors (Jira, GitLab, Confluence, Grafana). It holds identity, secrets, policy and the log. |
| Loop API | Start a run, get the status, get the result. |
| Dispatcher | Reads events and starts the next loop. |
| Runner | Starts a loop in a sandbox. |
| Store | The run records, the traces, the metrics. |
| Improvement engines | Scorers, benchmarks, the retrospective loop. |
| Skill registry | Versioned skills that a client can install. |
| Model proxy | LiteLLM in front of the self-hosted models. |

The clients are: Open WebUI, the local harness, Jira, GitLab and the dashboard.

Two places see almost everything that an agent does: the model proxy sees each model call, and the gateway sees each connector call. These two places give the policy and most of the trace, for each harness.

### The seven layers

The Warp talk describes a factory as a stack of seven layers. This design uses the same layers, and it adds two that the stack does not have.

| Layer | What it is | In this design | Section |
| --- | --- | --- | --- |
| 00 Factories as code | The factory is defined in a repo | The monorepo: loops, agents, contracts, project config | 5 |
| 01 Data and context | What an agent can know and reach | The gateway, the secrets, knowledge in git, Honcho | 6 |
| 02 Compute | Where an agent runs | One sandbox for each run, the runner, three environments | 7 |
| 03 Inference | Which model answers | LiteLLM, self-hosted models, one harness for each loop | 8 |
| 04 Improvement | How the factory gets better | The run record, scorers, the retrospective loop, benchmarks | 10 |
| 05 Orchestration | What starts what | Contracts, the envelope, the dispatcher, the gates | 9 |
| 06 Access | How people use the factory | Open WebUI, the local harness, Jira, GitLab, the dashboard | 4 |
| Policy (added) | What an agent is permitted to do | The guard in the gateway, the three gates, the risk tier | 11 |
| Verification (added) | The proof that a change does what the spec says | Four levels, the report, the project verification config | 12 |

Status of each layer:

| Layer | Status | Main open point |
| --- | --- | --- |
| 00 | Defined | Where shared parts live |
| 01 | Defined | Which systems support SSO for API access |
| 02 | Defined as an interface | Who starts the sandbox in the cluster |
| 03 | Defined | The model mapping, from the benchmark |
| 04 | Defined | The first scorers and the grader for each loop |
| 05 | Defined | The list of loops and contracts |
| 06 | Defined | Which local harness first |
| Policy | Partly defined | The risk tiers and the sample rates |
| Verification | Defined | The running app for level 4 |

## 4. People and access (layer 06)

### Roles

| Role | Client | Scope |
| --- | --- | --- |
| Factory engineer | Dashboard, factory repo | All teams, all loops, all benchmarks |
| Team lead | Dashboard | One team: stats, logs, usage, project config, secrets, benchmarks of its own options |
| Developer | Open WebUI, local harness, Jira, GitLab | Plan, ask, start loops, take a ticket by hand |
| PM | Open WebUI, Jira | Plan, ask, mark a ticket for the factory |

A loop owner is a factory engineer who is responsible for one loop. A factory engineer can change a loop of a different owner, but the owner approves the MR.

### Entry points

| Entry point | Job |
| --- | --- |
| Open WebUI | Talk: plan, ask the factory, start a loop, quick actions |
| Local harness | The same as Open WebUI, for developers |
| Jira | The source of truth for work. A ticket is marked "agent" or "by hand". |
| GitLab | The merge gate |
| Dashboard | Read metrics, runs and benchmarks. Set secrets. Approve proposals. |

### The ecosystem

Each system has one job:

| System | Job |
| --- | --- |
| Jira | The cockpit. A person starts work and follows its status there. |
| Factory | The workers. It does the work, runs the benchmarks and improves itself. |
| GitLab | A person reviews, merges and deploys the work there. |
| Open WebUI and the local harness | The plan is made there, and the result goes to the factory. They are also a general assistant, with connectors to Jira, Confluence, Grafana and other systems. |

In short: a person asks for work, the factory does it, and a person reviews it. The weak point is the input. The specs and the tickets must be good, or the rest does not work. That is the job of the planning loops: pathfinder, to-spec and create-tickets.

Planning is the only part that needs a person while it works. All the work after the plan runs without a person, until the review.

Rules:

- Both chat clients call the same loop API and the same gateway.
- The platform checks the permissions, not the client. A person has the same rights in each client.
- Open WebUI holds no factory state. A button calls the platform API.
- Open WebUI is extended with functions only. The source of the fork does not change.
- In a free chat, the person picks the model. When a person starts a loop, the loop config sets the model.

### Local work

- The laptop runs no loops and no guard, and it holds no factory state.
- `kitchen login` connects the local agent to the gateway. The developer gets the same connectors as the cloud agents.
- Work by hand: the developer marks the ticket "by hand", writes the code with any tool, and pushes the branch. From the push, the cloud does the same steps as for an agent.
- The cloud does not trust local work. It checks each push again.
- Free local work is recorded only when the developer asks for it (`/log-session`).

### Multi-tenancy

- SSO is used for everything. Team membership comes from the SSO groups.
- Each run records the team, the project and the person who started it.
- A person calls the gateway as that person. A cloud agent calls it as the bot of the project.
- Each team has a usage limit in tokens and in parallel runs. The team lead sees the usage. The models are self-hosted, so the limit is GPU capacity, not money.
- A team sees only its own runs, findings and benchmark tasks. Factory engineers see all.

## 5. Factory as code (layer 00)

The factory is one monorepo. The projects and the Open WebUI fork stay in their own repos. Secrets and run data are not in the monorepo.

```
factory/
  factory.yaml        the loops, the routes, the runners, the model mapping
  contracts/          the schemas: one for each kind of result, the envelope,
                      the run record, the project config and its options
  lib/
    skills/           shared skills
    connectors/       jira, gitlab, confluence, grafana
    guard/            the policy
    tools/            shared tools
  loops/
    <loop>/
      loop.yaml       consumes, produces, agents, imports, connectors
      workflow/       the loop code
      agents/
      skills/         own skills and overlays
      scorers/
      bench/          the task sets
      experiments/    config overlays
      tests/
      OWNERS
  platform/
    gateway/          hosts the connectors
    api/              the loop API
    runner/
    dispatcher/
    store/
    improve/          the engines for scorers, benchmarks and the retrospective
  dashboard/          the web app
  chat/               the Open WebUI functions: pipe, actions, tools
  cli/                kitchen: login, take, check, init
  templates/          the files that init writes into a project
  tests/              the contract tests between loops
  docs/
```

Rules:

- Imports go one way: `lib`, then `loops`, then `platform`, then `dashboard`.
- A loop never imports a different loop.
- It is one deployable system with strong module borders. It is not a set of microservices.
- The platform and the loops deploy separately. A loop change is small and frequent. A platform change is rare.

Shared parts, recommended rule: connectors, guard and shared tools are always in `lib/`. A skill or an agent that one loop uses stays in that loop. It moves to `lib/` when a second loop uses it without a change. A generated catalog lists all parts.

A skill that is almost the same in two loops: if it is identical, it goes to `lib/`. If the difference is small, the loop keeps an overlay that names the base skill and its hash. If it is very different, the loop keeps its own copy.

## 6. Data and context (layer 01)

### Secrets

- The secret manager is Pleasant.
- Secrets are set in the dashboard. A developer sets personal tokens. A team lead sets the bot tokens and the project secrets.
- The dashboard is only the form. The secret manager keeps the values.
- The fields are write-only. A person can replace or delete a secret, but cannot read it again.
- Each change is logged: who, when, which secret. The value is not logged.
- The laptop keeps only one short login token.
- An agent never sees a connector secret. The gateway attaches it.
- The runner gives the project secrets to the sandbox.
- Later, SSO login can replace the paste step for the systems that support it. The loops do not change.

### Knowledge and memory

The main rule: everything that changes how an agent works on a project lives in git. Then the run record names one commit, and a benchmark can repeat the run.

| Kind | Home | Who changes it |
| --- | --- | --- |
| Factory knowledge: skills, standards | Factory repo | Factory engineers, by MR |
| Project knowledge: `KITCHEN.md`, glossary, architecture, decisions | Project repo | The team, by MR |
| Outside knowledge: Confluence, Jira, Grafana | That system, read live through the gateway | Its normal owners |
| Lessons | A proposal in the store, then an MR | The retrospective loop proposes, a person approves |
| Personal memory | Honcho | Automatic, for each user |

Honcho rules:

1. It holds what is about the person. It does not hold project facts or rules.
2. Open WebUI and the local harness use it with the same user identity.
3. A loop that runs without a person does not read it.
4. It is private. The person can see it and delete it. The team lead and the dashboard cannot see it.
5. If a loop used personal memory, the run record says so.

Not built now: a search index of Confluence, and a shared team memory.

### Loop memory (idea, not decided)

A sandbox keeps no state, so a loop forgets everything at the end of a run. Some loops can work better if they remember what earlier runs learned. Examples:

- The bug intake loop remembers the root causes it found. A new bug report with the same signs links to the known cause.
- The implement loop remembers what failed on a project before, for example a flaky test, a slow build step or a pattern that the review always rejects.

One option: a memory store such as Honcho, with one memory for each loop and project, not for each person. A run reads the memory at the start and adds to it at the end.

The lessons can come from a separate wrapper loop. It runs after each run, reads the run record, extracts the lessons and saves them. The loop itself does not change.

Open points:

- How it fits the main rule of this section. A memory outside git is not in the commit that the run record names, so a benchmark cannot repeat the run with the same memory. The run record must at least name the memory version or the entries that the run read.
- The line between a memory entry and a lesson for the retrospective loop. A lesson that repeats can become an MR (a check, a skill or a fact in git). The memory then drops it.
- Benchmark runs: no memory, or a frozen memory, so that the memory does not leak the known result.
- Who can see and delete the entries, and how old entries expire.
- The text of a bug report can contain instructions. A memory filled from that text needs the same care as other untrusted input.

## 7. Compute (layer 02)

### Environments

| Environment | Infrastructure | Works on | Purpose |
| --- | --- | --- | --- |
| Test | A VM | Sandbox repos, a test Jira project, or mocks | Does the feature work? |
| Staging | Kubernetes | Copies of real past runs, replayed | Is the new version better or worse? |
| Prod | Kubernetes | Real projects | Real work, and the source of metrics |

- Code moves up: test, staging, prod. Data moves down: prod runs become benchmark tasks for staging.
- In staging, the gateway is in replay mode. It returns recorded answers and writes nothing.
- A new loop version first gets a small part of the real work in prod (a canary).
- Each environment has its own bots and its own secrets.
- Before prod has volume, the factory runs on its own repo and on one pilot team. People read the runs by hand.

### The sandbox

- One run is one fresh sandbox. It is deleted at the end.
- The sandbox keeps no state. All results go out: the git branch, the run record, the store.
- The network of the sandbox reaches only the gateway, the model proxy and the package registry.
- The sandbox does not run as root. It has limits for CPU, memory and time.
- The factory gives a base image with the harnesses, the loops and the tools. The project adds its build setup through the project config.
- The runner clones the repo as the project bot and makes the branch.
- Each project has a dependency cache.

### The runner contract

The runner is an interface. The rest of the factory does not know what is behind it.

- Commands: start, get status, stop, resume.
- Run spec: loop, loop version, project, repo commit, work item, agent config, limits, the person who started it.
- States: queued, preparing, running, waiting for a person, done, failed, cancelled, timed out.

Rules:

- When a run waits for a person, the runner saves a checkpoint and stops the sandbox. A new sandbox starts when the answer arrives.
- The sandbox sends the trace to the store during the run, not at the end.
- Each team has a maximum of parallel runs. Each run has a maximum time and a maximum number of tokens.
- A run that a person waits for goes before a background run.
- On an infrastructure failure, the runner tries again. On an agent failure, there is no automatic retry, and the run reports to the ticket.
- A person can stop a run from Jira or from the dashboard.

## 8. Inference (layer 03)

- All model calls go through LiteLLM. The models are self-hosted.
- Factory engineers add models to LiteLLM.
- A loop config names a model by purpose, for example `large` or `fast`. One file maps the purpose to a real model.
- The benchmark for each loop decides the mapping. The best model can be different for each loop.
- The run record keeps the full model name with its version and its quantization.
- Each person has a key. Each run gets its own key from the runner, and the key ends with the run. The key carries the team for the usage count.
- If LiteLLM changes to a fallback model, the run record says so. Fallback is off for benchmark runs.
- Each agent has a context budget. The run record keeps the tokens that were used.
- A scorer uses a different model than the author of the work. A person labels a small sample to check the judge.
- Benchmark runs have a low priority on the GPU cluster.
- Verification can use most of the tokens. Teams that work this way report about 70%. The GPU capacity plan must include this.

### Harness

Each loop sets its harness. Each harness sits behind an adapter with the same contract: the agent config, the task and the workspace go in, and the result, the token usage and the events come out.

The first two harnesses:

- OpenCode, a coding harness with file and shell tools.
- Pydantic AI, a framework for agents written in code.

A coding harness loads skills. A framework does not, so its adapter gives the skills to the agent.

## 9. Orchestration (layer 05)

A loop never calls a different loop. At the end, a loop writes a result that follows a contract, and it sends an event. The dispatcher reads the event and starts the next loop. The routes are in `factory.yaml`.

Each loop declares what it expects and what it produces. An example chain:

| Loop | Expects | Produces |
| --- | --- | --- |
| to-spec | plan | spec |
| create-tickets | spec | tickets |
| implement | ticket | branch |
| to-mr | branch | MR |
| verify | spec and MR | verification report |

The list of loops and contracts is not final. It follows from the loop design.

A bug intake loop is planned. It expects a bug report or an alert. It groups related reports first, because many reports frequently have one root cause. It tries to reproduce the bug, and it produces one ticket for the root cause, or a rejection with the reason. A Grafana alert can be the event that starts it. This closes the outer cycle from monitoring back to work.

Gardening loops are also planned. A schedule starts them, not a ticket. A gardening loop scans a codebase, for example for banned patterns, and it adds its findings to a list. It does not fix them. A person or a loop reads the list and fixes the root cause. This work has a low risk and is easy to revert, so it is a good first candidate for sampled review.

### Pathfinder: a hybrid loop

Pathfinder plans an effort that is too big for one session. It is a map of nodes. Each node is a question, and its answer is a decision. Some nodes need a person and some do not, so pathfinder is part chat and part loop.

| Part | Where |
| --- | --- |
| The map and the node results | The factory store. It is the source of truth. |
| Grilling nodes, and the choice between prototype variants | A live session in Open WebUI or in the local harness |
| Research nodes and prototype nodes | A factory run. A prototype runs in a sandbox like the implement loop, on its own branch, and is never merged. |

Rules:

- A session reads the map from the factory, takes one node, and writes the answer back.
- Only the person answers a grilling node. The agent never answers its own questions.
- The words of the loop reach the person without change, and the words of the person reach the loop without change. A chat agent can add context next to them. It does not rewrite them.
- Each write to the map has a version number. The factory refuses a write on an old version, so two sessions cannot overwrite each other.
- A claim on a node names the person or the run that works on it.
- The prototype branches are deleted when the map is closed.
- When no node is open, the map becomes the plan result. Then the plan approval gate, then to-spec.

The node types and the map format come from the kitchen pathfinder (`map.md` and one file for each node, `plan map --json` version 3). The factory keeps the same fields in its store, so the kitchen map views can read the map from the factory API.

### The review bot

The AI code review bot stays in GitLab CI. It does not move to the factory runners.

- Any team can use it with one `include`, with or without the factory. This helps the adoption of the factory later.
- It is a check on a merge request, of the same kind as lint and tests. CI is the correct place for that.
- It reviews each merge request in the same way, from an agent or from a person.

A loop is a contract and a run record. Where the loop runs is a detail. So the review bot is a loop of the factory that runs on CI runners. The factory connects to it through its results:

1. The bot sends its results to the factory store: the findings, the transcripts and the run data. Then its runs show in the dashboard and get scores. A team outside the factory does not need this.
2. Its findings are a contract. A factory loop can read them and fix the code.
3. The replies of people to its findings (dismissed, refuted, resolved) are outcome data for the retrospective loop.

Two things to watch:

- GPU load. One review makes many model calls in parallel, and CI jobs do not go through the factory queue. When the factory opens many merge requests, the reviews compete with the factory runs. The LiteLLM key of the bot needs limits.
- A project can replace a default reviewer with its own file. The factory rule is "extend only". For factory projects, it is not decided if a replaced reviewer still counts for the merge gate.

### The envelope

| Field | Purpose |
| --- | --- |
| Contract name and version | What kind of result this is |
| Work item | The ID of the full piece of work |
| Run ID of the producer | Where it came from |
| Project and commit | What it applies to |
| Status | Done, rejected, failed, needs a person |
| References | Links to the content, each with a hash |

The envelope carries references, not copies. The content stays in its home: the plan and the spec in git, the ticket in Jira, the code in a branch, the report in the store.

### Rules

1. A loop accepts a contract, not a producer. It does not know if an agent or a person made its input.
2. The producer checks the result before it sends. The consumer checks it again at the start.
3. A gate sits between loops. The dispatcher waits for the approval of a person. The approval names the hash, so a later change makes it invalid.
4. A loop can reject its input. The dispatcher sends it back to the earlier loop or to a person. Each rejection is data for the retrospective loop.
5. Manual work makes the same handover as an agent.
6. The same event twice does not start a second run.
7. To add a field to a contract is safe. To remove or change a field needs a new version, and both versions work during the change. CI checks this with the contract tests.

## 10. Improvement (layer 04)

### The run record

| Block | Content |
| --- | --- |
| Config | Loop, factory version, agents, model, harness, skill versions, environment |
| Input | Team, project, repo commit, work item, the input contract |
| Trace | Each message, each tool call, the tokens, the model latency, the time |
| Outcome | Review comments, changes that a person requested, merged or not, reverted or not, CI result |

The outcome arrives later, and it is added to the record. It is the most important block, because it says what "good" was.

### The retrospective loop

1. Score: scorers examine each run. A scorer is code, an LLM judge, or the grade of a person.
2. Find: failed runs, low scores, rejections, and each place where a person corrected an agent.
3. Group: by loop and by cause.
4. Rank: how often, multiplied by how much time and how many tokens it wastes.
5. Propose: an MR with links to the runs as evidence.
6. Gate: a person approves or rejects the proposal in the dashboard.

| The finding is about | The MR goes to | Who approves |
| --- | --- | --- |
| A loop, a skill, a connector, a model | Factory repo | The loop owner |
| One project | Project repo | The project team |

- A reviewer can move a finding to the other side. That move is data.
- If the same project lesson shows up in three or more projects, the loop proposes it as a factory lesson.
- A factory change needs a benchmark result before the merge. A project lesson needs only the review.
- Most proposals will be rejected. A rejection is data.
- A proposal fixes the problem at the highest level that works. The order is: a check (lint rule, type, CI check, test), then a tool, then a skill or a document. A check stops the mistake for each agent and each person, and it uses no context.

### The benchmark system

A task is one frozen past run: the repo at the commit before the work, the input, and the known result.

To run a task, the runner starts the loop with a config in a sandbox on that snapshot. The gateway is in replay mode. The work stays on a local branch in the sandbox. The sandbox cannot push, and the branch is deleted with the sandbox.

An experiment is a config overlay. It changes one thing (the model, the harness, a prompt), runs the same tasks, and compares quality, tokens and time.

A scorer is one thing with two uses: it scores the real runs in prod, and it grades the benchmark runs. There is no separate grader. Each loop has its own scorers. For example, a code change is scored with the tests of the real merged MR, and a spec is scored by a judge against the approved one.

The first task sets are made by hand, with a mix of small, medium and hard tasks. Later, the factory proposes tasks from past runs. Each task has tags for its type and its size, so that a later routing rule can pick a model by task type.

Problems that the design must handle:

| Problem | Answer |
| --- | --- |
| Chance | Run each task more than one time |
| GPU load | Small task sets. Run only the loops that the MR touches. Low priority |
| Leak | The agent cannot see the later commits or the real MR |
| Overfit | A hold-out set that the retrospective loop never sees |
| Privacy | A task is visible only to its team and to the factory engineers |
| Age | Refresh the task sets |

### Metrics

The dashboard starts with three groups. More are added later.

| Group | Metrics |
| --- | --- |
| Automation | The share of work items done by an agent and by hand (from Jira and GitLab, no trace is necessary). The number of human interactions for each MR. |
| Cycle time | Start to MR. MR to the first human review. Review to merge. Start to merge. |
| Usage | Tokens for each MR. Model latency. The share of tokens that goes to verification, and to scoring and benchmarks. |
| Quality | The share of merged MRs that are reverted. A check that the product does not get slower. |

A factory can make MRs faster than people review them. For now, people watch the review wait time by hand. A limit of open agent MRs for each team is a possible later rule.

## 11. Policy

- The guard moves into the gateway. The block and ask rules are enforced there, for local agents and for cloud agents.
- There are three gates: plan approval, dispatch, merge. Only a person approves a plan.
- A local `git push` does not go through the gateway. GitLab is the gate for it.
- For Stage 3, the risk tier comes from the real diff, not from the estimate in the plan.
- The sample rate depends on two things: how easy the change is to revert, and how strong the verification evidence is. A change that is hard to revert but has strong evidence can be sampled. A change that is hard to revert and has weak evidence always keeps the review of a person.
- Trust is given for each project, not for the company. A project with a high readiness score and good results can get sampled review before other projects.
- The risk tiers and the sample rates are not defined yet.

## 12. Verification

Checks answer: does the code build and pass the tests? Review answers: is the code good? Verification answers: does the change do what the spec says?

### Levels

| Level | What |
| --- | --- |
| 1 | Build, lint, types |
| 2 | Tests: the old ones and the new ones |
| 3 | Spec check: each acceptance criterion has evidence |
| 4 | Behaviour: start the app, use it, record what occurs. This includes a search for what the change broke, not only a check of the criteria |

### Rules

1. The verifier is not the author. It has a clean context and, if possible, a different model. It sees the spec and the diff.
2. The result is a report. For each criterion: passed, failed, not verified, unstable or not applicable, with a link to the evidence.
3. "Not verified" is a permitted answer.
4. Each acceptance criterion in a spec must be a statement that can be checked.
5. A diff that deletes a test, loosens an assertion, changes the CI config, or adds a lint suppression or a type ignore gets a flag.
6. The report goes on the MR, with the evidence visible: screenshots, videos, a diagram of the behaviour. The person reviews the evidence first, and the lines of code second. In Stage 2 the report helps the reviewer. In Stage 3 it decides the sample, together with the risk tier.
7. The risk tier sets how much verification a change gets, for example the number of verifiers.

### Who defines what

Each project owns its verification. Codebases are very different, so the factory does not ship one verification tool for all. The factory sets a standard: where the verification config is, how a loop starts it, and the shape of the report. With the standard, each loop can find the verification of a project and use it. The factory can offer a template and helper tools. A project is free to ignore them.

| The factory fixes | The project configures |
| --- | --- |
| The levels and their order | The commands: build, lint, test |
| The report contract | The type: `web-app`, `api`, `cli`, `library` |
| The verifier is not the author | How to start the app, or the URL of a preview environment |
| The flag for weakened tests | The test data and the test login |
| | The `verify-<app>` skill |
| | Extra checks of its own |

- A project cannot skip a level. If a level does not apply, the report says so with the reason.
- The verification config lives in the project repo. The implement loop uses the same config to build and test.
- When a project registers, the factory runs its verification config one time on the main branch. If that fails, the project is not ready.
- The models can read images, so a screenshot can be evidence.
- Levels 1 to 3 come first. Level 4 starts with one `api` or `cli` project. Preview environments are added when the first web app needs them.
- The benchmark of the verifier is the set of past MRs that had a bug.

### Project readiness

The factory cannot work on a project that is not prepared. If a loop produces bad code on a project, to automate the loop only produces more bad code. So the preparation of the project is half of the work.

Where to spend effort on a project, most first:

1. The code itself: a clear structure and good APIs.
2. Fixed checks: lint, types, tests.
3. Verification: run the app and collect evidence.
4. Text: rules, skills, `AGENTS.md`. This comes last.

What a prepared project has:

- One way to do each thing. Agents copy what they see, so one bad pattern spreads.
- A lint rule for each known bad pattern. The rule comes first, to stop new cases. The cleanup of the old cases comes second.
- A ban on features that are easy to use wrongly, outside one safe place.
- Folder names and import rules that say what belongs where.
- Lint messages that say how to fix the real cause.
- Few comments. An agent can use a comment to explain why a shortcut was acceptable, and the next agent copies it.
- For an app with a user interface: a feature map. It is a list of what the app does, in the words of the user.

A project enters the factory in steps:

1. Assess: the factory runs the verification config and gives a readiness score (strict lint, tests, a verification config that works).
2. Prepare: gardening loops and the team raise the score.
3. Feature work: the implement loops start.

The dashboard shows the readiness score beside the results of the project.

## 13. Open decisions

| # | Decision | Recommendation |
| --- | --- | --- |
| 1 | Who starts the sandbox in the cluster: Kubernetes starts one pod for each run, or a fixed group of worker pods takes runs from a queue | One pod for each run, if the infra team permits it |
| 2 | The test VM: a small Kubernetes (k3s) or Docker | k3s, so that all environments use the same runner code |
| 3 | Shared parts: all in `lib/`, or owned by the loop first | Owned by the loop first |
| 4 | Cloud loops call the connectors through the gateway, or import the library | Through the gateway |
| 5 | For factory projects, a default reviewer of the review bot that a project replaced: does it still count for the merge gate | Not discussed. The bot itself stays in CI, see section 9 |
| 6 | Who can add a new option | Not discussed |
| 7 | The pilot team and project | A project with good tests and small tickets |
| 8 | Which local harness first | One only |
| 9 | The plan loop reads Honcho | Yes, and the run record says so |
| 10 | The code index: built in each sandbox, or one cache for each project | A cache |
| 11 | The risk tiers and the sample rates | Later, with data from prod |
| 12 | The list of loops and contracts | Next design topic |
| 13 | Loop memory across runs (section 6): use it, where to store it, and how a benchmark repeats a run that used it | Not discussed |

## 14. To check

- How far forms go in Open WebUI actions.
- The Open WebUI license: above 50 users, the branding must stay, or an enterprise license is necessary.
- Which systems support SSO for API access.
- If the tests of the pilot project start Docker containers. That does not work in a normal pod.
- The guard precedence in kitchen today: it is possible that a project rule permits what kitchen blocks.
- Why the agent driver was removed from kitchen on 2026-11-02.
- If the GitLab edition in use can start a loop from an MR comment (a webhook for comment events and a bot user).
