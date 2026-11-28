# Out of scope for the first version

Each item is recorded here so that it is not lost. Build spec section 1 lists them.

## Access and tenants

- Logins and SSO. Each user is a factory engineer now.
- Teams. Each run records team `default`. The `teams` table and the team columns exist.
- The person comes from the `X-Factory-Person` header. The default is `engineer`. A later login replaces the header.
- Team usage limits in tokens and in parallel runs. The runner has one global limit now.

## Loops

- `implement`. Its route from `tickets` is in `factory.yaml` with `enabled: false`.
- `verify` and the `verification_report` contract. Its route from `mr` is in `factory.yaml` with `enabled: false`.
- Bug intake, with a Grafana alert as a trigger. The `bug` ticket template and its renderer are built; no loop makes bug tickets until the bug intake loop exists.
- Gardening loops, and the `findings` contract.
- Routes for rejected results back to the earlier loop or to a person.
- "The app starts" needs the commands of the project; the `assess-project` loop shows it as "not measured". "Lint passes" and "tests pass" come from the GitLab pipeline: only GitLab CI is read (a GitHub workflow or another CI gives "not measured"), and a job whose script comes from a remote template is not mapped.
- A readiness from results: the merge outcomes of the runs of a project, beside the readiness from its files.
- Assess runs count in the totals of the overview, and an assess run shows as work item `<Jira project key>-0` on the page of that key. Keep them apart when the overview counts work.
- The read-only rule of `assess-project` in import-linter forbids `subprocess`, `shutil` and the git helpers. It cannot forbid the process calls of `os` and `asyncio`, so the runtime test that makes each of them fail is the real check.
- Prompt injection in `assess-project`: the repo text goes into a marked data block with a line that says it is data, and the output fields have length limits. The tests use the fake model, so they show the shape of the prompt, not that a real model ignores an order in the data. Test it with a real model and a hostile repo.
- A project proposal has no plan step: its text is the plan, so the `planner` agent and its questions do not run. The suggestion of an assess proposal is the goal of the plan, without a separate "what is wrong" part.
- A failed proposal spec or issue waits for a person: the platform does not retry Jira by itself. A Jira error that passes (a timeout) needs the Retry button too.
- An approved assess proposal stays approved, also after its Jira issue is done, because the platform does not follow the state of proposal issues. When the check still fails after the fix, a later run only adds its run ID.
- The verification check of `assess-project` sees that a command is set, not that it is right: `lint: x` counts.
- The signals of `assess-project` are heuristics: comment counts come from real comments (`tokenize` for Python, a scanner that knows string literals for the others; a regex literal or a template with nested quotes in JavaScript can confuse it), and competing libraries come from a fixed list of jobs for Python and JavaScript, as runtime dependencies that code outside the tests imports. The sessions must read before they judge; the signals only point.
- `AgentSettings.max_tokens_field` (`max_completion_tokens` or `max_tokens`) is not verified against LiteLLM with DeepSeek. Check which field the proxy passes on before a real assess run.
- The quote check of `assess-project` takes whole lines of at least 12 characters and 2 words, within 3 lines. A common line (`return result`) can still pass, so a quote shows where, not that the judgment is right.
- The 80 % context check of the harness uses an estimate of 4 characters per token, or the input tokens of the last answer. A model with another tokenizer can still reach the budget before the finishing step.
- The suggestions of the measured checks (`advice.py`) are fixed text for Python and JavaScript/TypeScript. They name the first project root of each stack only, and do not read a JavaScript eslint config.
- The tests of the judge sessions use the fake model. Run `assess-project` with a real model on a few repos and compare the scores with a person before the scores steer work.

## Outside systems

- Real Jira, real GitLab and real models. The first version uses `factory_fakes`. The real systems connect later behind `JiraConnector`, `GitLabConnector` and the model proxy.
- Pleasant as the secret manager. The first version uses Kubernetes Secrets behind `SecretStore`.
- Honcho, personal memory. `RunConfigBlock.used_personal_memory` exists and is always false.
- Memory of the chat across threads, as Hermes with Honcho does it: a rules memory of at most 600 lines for the most important rules, Honcho for the memory of the sessions, and chat skills that keep and query both. The memory text must go into the history, not into the system prompt, so the prompt stays the same from turn to turn.
- Open WebUI functions.
- The OpenCode harness. `HarnessName.OPENCODE` exists; only the Pydantic AI adapter is built.
- Confluence and Grafana connectors.

## Chat

- A confirmation that is `approved` and has no result after a restart: the platform cannot know whether the call ran. Show it to the person as "result unknown" with a button to run it again.
- More than one platform replica: the stream, the activity stream and the stop of a turn use the memory of one process. With two replicas, a stop must reach the replica that runs the turn, for example with PostgreSQL `LISTEN` and `NOTIFY`.

## Policy and review

- Sampled review, risk tiers and canary releases.
- The `ask` verdict of the guard in a cloud run waits for a person. Now the gateway refuses the call and the loop can ask a person.
- A person mode of the gateway for the local harness: a person's own token, the same guard, and `ask` that waits for the person. Now the gateway serves only run tokens.
- A guard policy in `.factory/project.yaml`. `Policy.extend` and `effective_policy` exist; the gateway now adds only the default branch of the project.
- Replay order counters that survive a restart of the gateway, and more than one gateway replica.

## Improvement

- The real patch of a factory proposal. Its approval opens an MR with the proposal as a file.
- Proposals of benchmark tasks from past runs.
- Traces outside PostgreSQL.
- A schedule for the retrospective. `factory.yaml` has no field for it; a person starts a pass with `POST /api/improve/retrospective`.
- The reference of a normal run for its scorers: the approved result of the work item. Now only a benchmark run has a reference (the known result of its task).
- Jira content for the judge. The platform uses Jira only to create the issue of an approved project proposal, so the judge of `create-tickets` gets the tickets that the run sent, but only the summary of the known tickets.
- A key of its own for the judge calls of the platform at the model proxy. Now the platform sends `FACTORY_IMPROVE_MODEL_KEY`, or the shared `FACTORY_MODEL_API_KEY`, and the tokens are counted in the store, not by the proxy.
- The model key in a worker. One shared key (`FACTORY_MODEL_API_KEY`) is an environment variable of each worker and each sandbox. The agents of the four loops have only gateway read tools, so they cannot read it. Before a loop gives an agent a shell (`implement`, the OpenCode harness), decide the guard rules for the key, for example a gateway rule that refuses a write with the key value in it.
- Model fallback off for benchmark run tokens in the model proxy. The rule is written down; the fake model has no fallback.
- A frozen task of a run that asked a person: the answers are not frozen, so a benchmark run that asks is cancelled with status `needs_person`.
- A benchmark that reuses a finished baseline. Each benchmark with an experiment runs its own baseline.
- A significance test of the comparison. Now a difference within the combined spread of the repetition means is called chance.
- The retrospective reads at most the newest 1000 final runs of its window, and the cause judge merges groups only within one loop and one project. A merged group gets a new fingerprint, so a different merge in a later pass can make a second proposal.
- Outcome corrections count only for runs with an `mr` result, because the outcome block is added to each run of the work item.
- Hand-made bench task files. A task names a commit of the project repo, and the demo repo is made new by each seed, so the loops ship no task files. Tasks come from frozen runs. A task file needs a fixture repository that the seed makes with fixed commits, and its own work branch for `to-mr`.

## Decision models

A decision model answers a typed question about a text: a choice from a list, a score, or yes or no, each with a confidence. Jev is the hosted one. Laya and Von are open encoders that run on CPU. The aim is to move decisions from the GPU nodes to CPU nodes, so that the GPU nodes serve the larger models.

Nothing is built. The order:

- First, real runs with real models. The benchmarks come from them.
- A `decide` function in `lib`: a question, a context and the choices give a choice and a confidence. It is not an agent. Each use is a piece with its own `model:`, and each call is in the trace.
- Backend 1, the baseline: `Qwen3.6-35B-A3B-FP8-no-thinking` through the model proxy, with the output limited to the choices and the confidence from `logprobs`. Check that the proxy passes `logprobs` on.
- Backend 2: an open encoder (Laya or Von) as a CPU deployment in the cluster, with ONNX Runtime. Its context is about 8000 tokens, so a long input needs chunks.
- Benchmarks for each decision: frozen tasks from the real runs, with the label of a person. Compare three ways against the labels: what the factory does now (the agent or the judge on a larger model), backend 1 and backend 2. Record the accuracy, the tokens or the CPU time, and the duration of each. Check the confidence against the labels. A decision moves to the CPU backend only where the accuracy holds.
- The first decisions to try: the same ticket or proposal twice, and the cause of the retrospective. Later: the quote supports the claim (the verifier of `assess-project`), yes or no questions of the judge scorers, an injected instruction in a tool result, the result of a loop covers its input.
- Measure the decisions of one CPU core for each second before the size of the deployment is set.

## Runner and sandbox

- The agent code runs as a subprocess of the worker, with the same user and the same pod. The worker hides its memory and environment from it, kills what a job leaves, and empties its folder between jobs. A sandbox can still send signals to the worker, read the model key (it is in its own environment), use the network of the worker, and fill `/workspace` up to its limit. Before a loop gives an agent a shell (`implement`, the OpenCode harness), give the sandbox a user of its own, or a container for each job.
- The size of the worker group is fixed (`replicas` = `runner.parallel_runs`). Nothing scales it, and a change of `parallel_runs` needs a change of `deploy/k8s/worker.yaml`.
- The rows of `worker_jobs` are never deleted.
- When the platform or PostgreSQL is down for longer than `WORKER_LOST_AFTER_SECONDS`, the workers stop their sandboxes and the platform tries each running run again.
- A worker claims the oldest pending job. The order is by time, not by the priority class of the run; the scheduler orders by priority before it makes a job.
- A worker is lost after `WORKER_LOST_AFTER_SECONDS` (30) without a heartbeat, and a claimed job times out 60 seconds after `limits.max_seconds`. Both are fixed.
- A real model proxy outside the cluster: the NetworkPolicy lets the workers reach only the fake model in `factory`. A real proxy needs its own egress rule.
- NetworkPolicy on kind: kindnet in kind v0.30 enforces it. On a WSL2 kernel it lets all traffic pass until kindnet starts once more, so `make cluster-up` restarts kindnet. kindnet knows a new pod only after a moment, and traffic in the first seconds of a pod can pass. The workers are long-lived, so this matters only after a restart. The policy does not filter traffic to an address of the node: a worker can open a connection to the Kubernetes API server. It has no service account token.
- A NetworkPolicy cannot limit paths, so the limit is the port. The platform serves ingest on its own port, and a worker reaches only that port, the gateway, the model proxy and git over HTTP. The person API has no login; anything in the cluster outside `factory-runs` can still call it.
- The fakes serve their admin paths on a port that workers cannot reach. A real GitLab has no such split: give the workers (`git-token`) a project access token with only the scopes `read_repository` and `write_repository`, and keep the API token (`gitlab-token`) out of the workers. Protect the default branch, because a sandbox can push any branch that the token may push; the sandbox pushes only `factory/<work item>`, but code in the sandbox can push more.
- The push credential: no shipped loop pushes, because the plan, the spec and the research notes are in the factory store. The sandbox still pushes `factory/<work item>` when a workflow commits on it, so the workers still get `write_repository`. A read-only `git-token` is enough until a loop such as `implement` pushes code.
- The limits count one attempt. The token limit (`limits.max_tokens`) and the time limit (`limits.max_seconds`) start again at zero for each attempt: after a retry, and after the answer to a question. A run can use more than its limits in all.
- One image for the platform and the sandbox. The sandbox image has the platform, gateway and fake packages too, because `factory` is one package with one entry point. A sandbox-only image needs its own dependency group and an entry point that imports only the sandbox.
- The sandbox has no route to a package registry, and there is no dependency cache for each project.
- The runner does not make the work branch. The workflow makes it.
- The output of a sandbox goes to the log of its worker pod, mixed with the other jobs of that worker, and stays only as long as the pod log.
- The fakes keep their data in memory. A restart of a fake pod loses the demo repository and the issues; `make seed` makes them again.
- A route with `enabled: false` makes no gate and no dispatch row. The `tickets` result ends the chain until `implement` is built, and nothing records that the `dispatch` gate was skipped.

## Worker capacity and local workers

Two steps, in this order. Step 1 removes the queue. Step 2 puts the runs that a person follows near that person.

Step 1: more than one job in a cloud worker.

- A worker takes one job at a time, so the number of worker pods is the number of parallel runs. A loop waits for model calls most of the time, so a pod can hold more jobs.
- Give each worker N slots. Keep 2 or 3 workers, not one big worker: when a pod ends, only its jobs go back to the queue.
- Take the number of slots from the measured memory of one sandbox. Start with 4 to 8.
- The worker empties its whole folder after each job. With slots it must remove only the folder of the job that ended.
- The worker kills each process that is left below it after each job. With slots it must kill only the processes of that job, for example with a cgroup for each job.
- A pod limit covers all the jobs of the pod. One sandbox that uses too much memory ends all of them. Give each job its own memory limit.
- The sandboxes of one worker run with the same user. One job can read the folder of a different job. Use slots only for loops whose agents have no shell. A loop that runs project code keeps one job in a pod, or gets a user namespace and a cgroup for each job.
- `runner.parallel_runs` then means workers times slots, not `replicas`.

Step 2: a local worker on the computer of a person.

- For the loops that a person follows, such as a pathfinder loop or a retro loop. A run with no person, a long implement run and the iterations on a merge request stay in the cloud.
- A job gets a target (`cloud`, `local` or `any`) and an owner. `loop.yaml` sets the default target, and the person can change it at the start of a run. A worker claims only the jobs of its target, and a local worker only the jobs of its owner.
- A worker token for each person. Now one shared token (`FACTORY_WORKER_TOKEN`) lets a worker claim each job.
- The ingest port, the gateway and the model proxy are reachable only in the cluster. A local worker needs an entry with a login for the three.
- The secrets: a local run uses the git credential of the person, not the `git-token` of the project. The model key stays behind the model proxy, and the sandbox sends only its run token.
- The sandbox runs with the user of the worker. On a computer of a person that user can read the home folder. Run each local job in a container.
- The local worker is the same image and the same version as the platform. The platform refuses a claim from a different version.
- A local worker is lost when the computer sleeps. Decide what happens then: the job waits for the same computer, or it goes to a cloud worker.
- The local worker makes a fresh clone, as the cloud worker does, so that a run can be repeated. It does not use the checkout of the person.
- A VS Code extension is not needed. It can come later as a view on the local worker: start, stop, and the questions of a run.

## Harness and loops

- The OpenCode harness: `make_harness("opencode", ...)` raises `HarnessNotBuiltError`.
- A GitLab compare tool in the gateway. `to-mr` reads the diff from the workspace git now.
- Streaming. The adapter and the fake model do not stream.
- Model fallback. `ModelCall.fallback` is never set.
- The Jira Cloud search (`FACTORY_JIRA_SEARCH=jql`, `GET /rest/api/2/search/jql` with `nextPageToken`) is tested only against the fake Jira, not against a real Jira Cloud.
- The context budget check before a request is an estimate from the characters (4 for each token). Only the usage of the answer is exact.
- A comment of a benchmark run on a child issue or on a merge request is refused, because in replay the gateway does not read the facts that the guard needs.
