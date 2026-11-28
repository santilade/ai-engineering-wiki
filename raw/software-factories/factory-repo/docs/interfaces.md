# Interfaces between the parts

This page tells each part where its interfaces are, who implements them, and who calls them. The code is the source of truth. This page points to it. When the code and this page differ, fix the page.

## 1. The parts

| Part | Packages | Builds |
| --- | --- | --- |
| Platform | `platform/api`, `platform/dispatcher`, the scheduler in `platform/api` | The API, the ingest endpoints, the scheduler, the dispatcher |
| Runner | `platform/runner`, `platform/sandbox`, `platform/secrets`, `deploy/` | The pool runner, the worker, the sandbox entry point, the secret store |
| Gateway | `platform/gateway`, `lib/connectors`, `lib/guard`, `lib/tools` | The MCP server, the HTTP clients, the guard rules, the gateway client |
| Loops | `loops/*`, `lib/harness`, `lib/skills` | The workflows of the five loops, the Pydantic AI adapter, the skills |
| Improvement | `platform/improve`, `loops/*/scorers`, `dashboard/` | Scoring, benchmarks, the retrospective, the dashboard |
| Fakes | `factory_fakes/*` | Fake Jira, fake GitLab with git over HTTP, fake Confluence, fake Grafana, fake model server |

Foundation owns `contracts/`, `lib/config.py`, `lib/workflow.py`, `lib/scoring.py`, `platform/store/`, `factory.yaml` and this page. To change one of them, change the code, its tests and this page in one MR.

## 2. Contracts

All contracts are in `factory.contracts`. Each one has a name and a version. `make schemas` writes them to `contracts/schemas/<name>.v<version>.json`.

| Contract | File | Notes |
| --- | --- | --- |
| `Envelope` | `contracts/envelope.py` | The label on each result. When the status is `done`, `summary` must match the result contract and the references must include its required kinds. `envelope.hash()` is the hash that a gate approval names. |
| `Reference` | `contracts/envelope.py` | `kind`, `location`, `hash`. `ReferenceKind` sets the format of `location` and `hash` for each kind. |
| Results: `Request`, `Plan`, `Spec`, `Tickets`, `Branch`, `MergeRequest` (`mr`), `AssessmentRequest` (`assessment-request`), `Assessment` (`assessment`) | `contracts/results.py` | The `summary` of an envelope. The registry (`contracts/registry.py`) maps (name, version) to the model. A judged check of `Assessment` keeps its quotes (`path`, `line`, `text` taken from the file, and `shows`: what the line proves, at most 120 characters, optional). A `Suggestion` has `check`, `title`, `change` and `why`, and the optional plan parts `evidence`, `steps`, `size` (`level`: small, medium or large, and `basis`: the numbers of code), `risks`, `how_to_check` and `verdict` (`confirmed` or `unsupported` from the verifier of a judged suggestion, else null). `Assessment.review` (`ReviewCoverage`, optional) holds the coverage of the judged review: files in scope, files reviewed, the size class, `group_tokens`, each group (files, tokens, files covered, covered, the reason) and the files left out with the reason. `LoopLimits` has the optional `max_groups` of a loop that reviews files in groups. |
| `RunSpec`, `Run`, `RunRecord`, `Checkpoint` | `contracts/run.py` | `Run.to_spec()` makes the run spec of the current attempt. |
| `TraceEvent` | `contracts/trace.py` | `data` is one of: `model_call`, `tool_call`, `loop_step`, `question`, `answer`, `log`, `error`. |
| `RunState`, transitions | `contracts/states.py` | `check_transition(current, target)` raises `InvalidTransitionError`. |
| `Outcome`, `OutcomeEvent` | `contracts/outcome.py` | `apply_outcome_event()` folds a webhook fact into the outcome block. |
| `FactoryConfig`, `LoopConfig`, `ProjectConfig` | `contracts/config.py` | Load them with `lib/config.py`. `sources` of `factory.yaml` and `steps` of `loop.yaml` describe the flow (see "The flow"). |
| `Score`, `Finding`, `Proposal`, `GatewayCall`, `BenchTask`, `Experiment`, `BenchRun`, `BenchResult` | `contracts/improve.py` | A judge score with the same model as the author is invalid. |
| `Event`, `Dispatch`, `GateRecord`, `Project`, `Team`, `SecretChange` | `contracts/records.py` | The store rows that the API shows. |
| Ingest and API bodies | `contracts/wire.py` | Section 5. |
| Webhook bodies | `contracts/webhooks.py` | The fields of GitLab and Jira webhooks that the API reads. The fakes send them. |

Helpers: `contracts/hashing.py` (`json_hash`, `model_hash`, `git_blob_hash`), `contracts/tokens.py` (run tokens), `contracts/compat.py` (the additive schema check).

Rules:

- To add an optional field is safe. To remove or change a field needs a new version. `tests/contract/test_schemas.py` compares each schema with its version on `main`. Only the newest version of a contract has a schema file: the file of an old version can go when a newer version exists.
- A result with status `done` holds only small facts in `summary`. The content stays in its home: the plan, the spec and the research notes in the factory store, the tickets in Jira, the MR in GitLab.
- A document (`contracts/documents.py`) is one (project, work item, kind, name, mode). The kind is `plan`, `spec`, `research`, `prd` or `tech-spec`. The loops write `plan`, `spec` and `research`. People and the chat write `prd`, `tech-spec` and `spec` (`EDITABLE_KINDS`). A spec that a person or the chat writes must follow the ticket template of its work item, with at least one criterion (`invalid_spec`), so the create-tickets loop can read it. The name is `main`, or the node number of a research note (`02`). Each write with a new text adds a version; the same text as the newest version gives that version again.
- A person write (`DocumentEdit`) names `base_version`: the newest version that the writer saw, or 0 for a new document. When the newest version is another one, the write is refused with `version_conflict`, so no write is lost.
- A thread (`DocumentThread`) is a comment thread on a section of a document: the heading text, or '' for the whole document. It names the version that it was opened on and stays when new versions come. A review (`DocumentReview`) asks one colleague to review one version: `requested`, then `approved` or `changes_requested`. A newer version does not change a review; the dashboard shows it as outdated.
- The reference to a document is `Reference.document(id, text_hash(text))`, kind `document`: the location is the ID of one version, the hash is the `sha256:` of its UTF-8 text.
- `plan.v2`, `spec.v2` and `path-answer.v2` need a `document` reference. `plan.v1`, `spec.v1` and `path-answer.v1` (`PlanV1`, `SpecV1`, `PathAnswerV1`) need a `git_file` and stay registered, so a stored v1 envelope still validates. No loop produces them.

## 3. Python interfaces

| Interface | Where | Implemented by | Called by |
| --- | --- | --- | --- |
| `Harness`, `AgentConfig`, `HarnessResult`, `Tool`, `EventSink` | `lib/harness/interface.py` | Loops: the Pydantic AI adapter | The sandbox, through `LoopContext.agent()` |
| `make_harness(kind: HarnessName \| str, model_proxy_url: str, api_key: str) -> Harness` | `lib/harness/__init__.py` | Loops | The sandbox. `pydantic-ai` gives `PydanticAIHarness`; `opencode` raises `HarnessNotBuiltError`; another kind raises `ValueError` |
| `PydanticAIHarness(model_proxy_url, api_key, *, max_retries=2)` | `lib/harness/pydantic_ai_adapter.py` | Loops | `make_harness`, the tests |
| `HarnessError` and subclasses `ModelCallError`, `ModelOutputError`, `ContextBudgetError`, `RequestLimitError`, `HarnessNotBuiltError` | `lib/harness/interface.py` | Loops: the harness | Workflows (`lib/loopkit/flow.run_steps` turns them into a failed envelope), the sandbox |
| `GuardedTool` (`call_guarded(arguments) -> (result, GuardDecision \| None)`), `TracedTool` (`traces_itself: bool`) | `lib/harness/interface.py` | Optional, on a `Tool` | The harness. See "The harness" |
| `HarnessJudge(harness, agent)` | `lib/harness/judge.py` | Loops | Improvement: the `Judge` given to `make_scorers` |
| `TicketKind`, `load(kind) -> Template`, `render`, `jira_description`, `problems`, `parse`, `criteria_ids`, `spec_kind` | `lib/tickets/` | Loops | `to-spec`, `create-tickets` and the inbox. See "Ticket templates" |
| `GitWorkspace`, `run_steps`, `RejectInputError`, `AgentOutputError`, `read_document`, `write_document`, `document_reference`, `CodeScorer`, `JudgeScorer` | `lib/loopkit/` | Loops | The workflows and scorers of the loops. Loops cannot import each other, so shared loop code lives here |
| `plan`, `to-spec`, `create-tickets`, `to-mr`, `assess-project`: `workflow.run(ctx)`, `scorers.make_scorers(judge, content=None)` | `loops/<loop>/` | Loops | The sandbox, improvement. Each loop has `loop.yaml`, `agents/`, `skills/`, `bench/`, `experiments/` and a README |
| `LoopContext`, `AgentRunner`, `Workflow`, `WaitingForPersonError` | `lib/workflow.py` | Runner: the sandbox | Loops: `async def run(ctx: LoopContext) -> Envelope` in `workflow.py` |
| `Gateway` | `lib/tools/gateway.py` | Gateway: the MCP client | Loops, through `ctx.gateway` |
| `JiraConnector`, `GitLabConnector` and their types | `lib/connectors/jira.py`, `lib/connectors/gitlab.py` | Gateway: the HTTP clients; the gateway client | The gateway server; loops through `ctx.gateway.jira` and `ctx.gateway.gitlab`; the improvement engine for proposal MRs |
| `ConfluenceConnector`, `GrafanaConnector` and their types | `lib/connectors/confluence.py`, `lib/connectors/grafana.py` | Gateway: the HTTP clients | The gateway server. Loops call them by tool name with `ctx.gateway.call`. Both only read |
| `ConnectorError` and subclasses | `lib/connectors/errors.py` | Each connector | Each caller of a connector |
| `GATEWAY_TOOLS` | `lib/connectors/catalog.py` | Foundation | The gateway, `loop.yaml` checks, the guard |
| `decide(request, policy) -> Decision` | `lib/guard/rules.py` | Gateway | The gateway server, before each call |
| `DEFAULT_POLICY`, `Policy.extend`, `effective_policy` | `lib/guard/rules.py` | Gateway | The gateway. A project policy can only add blocks, asks and protected branches |
| `HttpConfluenceConnector(base_url, token)`, `HttpGrafanaConnector(base_url, token)` | `lib/connectors/confluence_http.py`, `lib/connectors/grafana_http.py` | Gateway | The gateway. Confluence Server and Data Center REST API (`/rest/api/content`, `/rest/api/content/search` with CQL); a token `email:api-token` is basic auth, any other a bearer token. Grafana HTTP API (`/api/search`, `/api/dashboards/uid/{uid}`) with a bearer token. A page ID is digits only and a dashboard UID is letters, digits, `_` and `-`, so each is one plain path segment |
| `HttpJiraConnector(base_url, token, *, search="search")`, `HttpGitLabConnector(base_url, token)` | `lib/connectors/jira_http.py`, `lib/connectors/gitlab_http.py` | Gateway | The gateway. Jira REST v2; GitLab REST v4 with `PRIVATE-TOKEN`. Each key, project path, branch and file path is one encoded path segment. `search="jql"` lists children with `GET /search/jql` and `nextPageToken` (Jira Cloud); `search` uses `GET /search` with `startAt` (Jira Server and Data Center) |
| `tool_shape(name) -> ToolShape` | `lib/connectors/tooling.py` | Gateway | The gateway server and client: input schema, argument check, result JSON, error text |
| `make_gateway(url, run_token, agent=None, *, on_event=None, timeout=120.0) -> McpGateway` | `lib/tools/client.py` | Gateway | The sandbox. `McpGateway` satisfies `Gateway` |
| `GatewayService`, `create_app(service)` | `platform/gateway/` | Gateway | `factory serve gateway`, the tests |
| `DirectCaller`, `GatewayService.call_direct(caller, tool, arguments)`, `GatewayService.approve_direct(caller, call_id, *, approved_by)`, `GatewayService.direct_tools(caller)` | `platform/gateway/service.py` | Gateway | Platform code that calls the gateway in its own process without a run, such as the chat. See "The gateway" |
| `Scorer`, `Judge`, `check_judge_model` | `lib/scoring.py` | Loops: `scorers/__init__.py` exposes `make_scorers(judge, content=None) -> list[Scorer]` | Improvement |
| `ContentResolver` (`read(project, reference) -> str \| None`), `bounded`, `read_envelope`, `MAX_CONTENT_CHARS` | `lib/content.py` | Improvement: `GitLabContent` in `platform/improve/content.py` | Judge scorers: the content of the references of the reference result |
| `Runner`, `JobStatus`, `JobPhase` | `platform/runner/interface.py` | Runner: `PoolRunner` | Platform: the scheduler, the stop endpoint |
| `SecretStore`, `SecretWriter` | `platform/secrets/interface.py` | Runner: Kubernetes Secrets | The API (`SecretWriter` only), the gateway and the runner (`get`) |
| `make_runner(store, secrets) -> PoolRunner` | `platform/runner/__init__.py` | Runner | Platform: `factory serve platform`. See "The runner, the workers and the sandbox" |
| `WorkerJobRepository`, `PgWorkerJobRepository` | `platform/store/worker_jobs.py` | Runner | `PoolRunner`, the worker endpoints |
| `Worker`, `WorkerClient`, `WorkerSettings` | `platform/worker/` | Runner | `factory worker`, the tests |
| `make_secret_store(env) -> SecretStore` | `platform/secrets/__init__.py` | Runner | The platform and the gateway |
| `KubernetesSecretStore(api_client, namespace)`, `LocalSecretStore(path=None)` | `platform/secrets/kubernetes.py`, `platform/secrets/local.py` | Runner | `make_secret_store`, the tests |
| `run_sandbox(env, deps=None) -> int`, `SandboxEnv`, `SandboxDeps` | `platform/sandbox/` | Runner | `factory sandbox`, the worker (`python -P -m factory.platform.sandbox`) |
| `Store` and the repositories | `platform/store/store.py` and one module for each table group | Foundation: `PgStore` | All platform parts |
| Config loaders | `lib/config.py` | Foundation | All parts |

In-memory fakes for unit tests: `tests/fakes.py` (`FakeSecretStore`, `InMemoryJira`). Builders of valid contracts: `tests/factories.py`. Add a fake there when a second part needs it.

### The flow

The dashboard page "Factory definition" draws the flow of the factory as a graph. The graph comes only from `factory.yaml` and each `loop.yaml`, so a change of these files changes the graph.

- `routes` and `gates` of `factory.yaml` are the edges between the loops. A gated route has a gate node.
- `sources` of `factory.yaml` says where an input from outside the loops comes from. A source has `name`, `by` (`person` or `webhook`), `contract`, `description` and the optional `start`. With `start`, the source starts that loop, and the loop must expect `contract`. Without it, the source makes a result event of `contract`, and a route must take that contract. `check_chain` checks both.
- `expects` and `produces` of `loop.yaml` are the input and the output of a loop node.
- `steps` of `loop.yaml` lists the steps of the workflow in order. A step has `name`, `description`, `agent`, `tools` (workflow tools), `asks_person`, `each`, `inputs`, `outputs` and `next`. The name is the step name in the trace (`LoopStep.step`). Without `next`, the step after it follows, and the result follows the last step. `next` lists the branches: `to` is a step, or `result` for the end of the workflow, and `when` is a short condition of at most 40 characters. A step with `each` runs one time for each such thing, and the trace names each one `<name>-<id>`, for example `review-01`.
- `LoopConfig` checks that the step names are unique, that `agent` is an agent of the loop, that `tools` are in `workflow_tools`, that `next` names a step, and that only a loop with `asks_person` has a step that asks.
- `tests/contract/test_loop_steps.py` reads the code of each loop and fails when the steps that the workflow writes to the trace are not the steps of `loop.yaml`. To add, remove or rename a step, change the workflow and `loop.yaml` together.

### Ticket templates

All Jira tickets that the factory creates use a ticket template. The templates are files in `src/factory/lib/tickets/templates/`, one for each kind: `proposal.md`, `feature.md` and `bug.md`. They ship in the package, so both images have them. To change a template, change its file; no code changes.

- A template has four `## ` sections, in this order: Why, What, Acceptance criteria, Out of scope. The text under a heading says what the section holds. The same file is the guidance that the writing agent gets in its task and the skeleton of the renderer. The code maps the sections by position, so the headings come from the file. `tests/contract/test_ticket_templates.py` checks that each kind has its file with these four headings.
- `proposal`: the issue of an approved project proposal. Why is the problem and its evidence, What is the change. `feature`: the tickets of `create-tickets`. Why is the need of the user, What is the behaviour from the side of the user. `bug`: Why is the impact, What is the actual against the expected behaviour and the steps to reproduce. No loop makes bug tickets yet; a `create-tickets` ticket of kind `bug` uses it.
- `render(template, content)` writes Markdown from a `TicketContent` (`why`, `what`, `criteria` with `id`, `statement`, `check`, `out_of_scope`). A criterion is `- [ ] AC<n>: <statement>` with `  - Check: <check>` under it. An empty out of scope is `None.`. `jira_description` converts it with `markdown_to_jira`: `* [ ] AC<n>: ...` and `** Check: ...`.
- `problems(template, text, jira=False)` checks a description in Markdown or in Jira markup: the headings of the template in order and no other, no empty section, the criteria and the out of scope in their fixed forms. `parse` reads a Markdown description back into its content.
- The cut rule: a description has at most 32767 characters (`JIRA_DESCRIPTION_LIMIT`). While it is longer, the longest section is cut: Why or What at a character, the criteria or the out of scope by the last item. A cut section ends with the line `(The text is cut.)`. Each heading stays.
- A description holds the four sections only: no file list, no definition of done, no source line. The factory finds its tickets by their labels.

### Model names

Each piece that calls a model has its own model setting. A person tries another combination with a change of config or of the environment, never of code. `GET /api/factory` gives the whole combination in `models`. The dashboard page "Factory definition" shows the model of each agent in the details of its loop.

| Piece | Name | Setting |
| --- | --- | --- |
| An agent of a loop | `<loop>.agents.<agent>`, for example `plan.agents.planner` | `model` of the agent in `loop.yaml` (required) |
| A judge scorer of a loop | `<loop>.scorers.<scorer>`, for example `plan.scorers.plan-judge` | `scorers: {<scorer>: {model}}` in `loop.yaml` (required for each judge scorer) |
| The chat | `chat` | `chat: {model}` in `factory.yaml` (required) |
| The cause judge of the retrospective | `retro` | `retro: {model}` in `factory.yaml` (required) |

The assess-project judge sessions are agents of `assess-project`; its judge scorer is `assess-project.scorers.assess-judge`.

- The order (`lib/config.ModelResolver`): the piece in `FACTORY_MODELS`, then the `model` of the piece. There is no default model.
- `FACTORY_MODELS` holds `<piece>=<model>` items, separated by commas, for example `plan.agents.planner=qwen-72b-q4,chat=qwen-72b-chat`. A wrong item stops the platform at start. A name of no piece gives a warning in the log. To move all pieces to real models, name each piece.
- The source of a model (`ModelSource`): `environment` (`FACTORY_MODELS`) or `own` (the setting of the piece).
- `GET /api/factory` gives `models`: one `ResolvedModel` (`piece`, `model`, `source`) for the chat, the retro, each agent and each judge scorer of each loop. The chat tool `factory_definition` gives the same list.
- `scorers` of `loop.yaml` names each judge scorer of the loop and nothing else. `factory check-config` and `tests/contract/test_chain.py` check this. A judge scorer without a model gets the scoring problem `scorer_error`.
- `factory-config.v1` and `loop-config.v1` are the files with purposes (`models`, `purpose`). The factory reads only `factory-config.v3` and `loop-config.v2`. `factory-config.v3` has `chat_context` with `window` and `compact_share`.
- `AgentSpec` (in `run-spec`, `run`, `run-record` and `claimed-job`), the `model_call` event and the experiment overlay have a `purpose` field. The factory sets `none` in `AgentSpec` and no purpose in a `model_call` event, and it does not read the field.
- The run record keeps the model name of each agent in `config.agents`, and the real model name that the proxy returns in each `model_call` event and in `models_used`.
- A judge scorer is not run when its model is a model of the run (see "Scoring"). The check compares the model of that scorer with the models of the agents of the run and the models that the run used.

### Agents and tools

- Each agent has its own model: see "Model names". `lib/config.resolve_agents()` gives each agent its model name when the API makes a run.
- A gateway tool is named `<connector>_<method>`, for example `jira_get_issue`. The arguments are the keyword arguments of the method. The result is the JSON of the return value. `loop.yaml` permits tools by name from `GATEWAY_TOOLS`: `tools` of each agent, and `workflow_tools` for the calls that the workflow makes itself. Agents get read tools only; the workflows do the writes. An issue key argument must be a work item key (`FAC-12`).
- CI reads: `gitlab_list_pipelines(project, ref, sha=None)` returns the newest pipelines of a branch, newest first, at most 20 (`Pipeline`: `id`, `sha`, `ref`, `status`, `created_at`, `updated_at`, `web_url`); `gitlab_list_pipeline_jobs(project, pipeline_id)` returns its jobs without the retried ones (`PipelineJob`: `id`, `name`, `stage`, `status`, `allow_failure`). Both are reads, limited to the GitLab project of the run by the guard like the other GitLab reads. The token needs `read_api`; without it they give `permission_denied:`.
- Reads for a person or an agent that looks at a project:
  - `jira_search(jql, project_key=None, limit=20)` returns `JiraSearchResult` (`issues`, `more`), at most 50 issues. With `project_key` the connector sends `project = "<key>" AND (<condition>) <ORDER BY>`. A query with an open quote, a parenthesis that does not match, or a backslash outside quotes is refused as `bad-arguments`, so the condition cannot leave the parentheses. `jira_get_issue` and `jira_list_comments` read one issue and its comments.
  - `gitlab_list_merge_requests(project, state="opened", limit=20)`: newest first, at most 50; `state` is `opened`, `closed`, `locked`, `merged` or `all`. `gitlab_get_merge_request_changes(project, iid)` returns `MergeRequestChanges`: the merge request and each changed file (`old_path`, `new_path`, `new_file`, `renamed_file`, `deleted_file`, `diff` from the first `@@` line), at most 100 files and 60000 characters of diff; `cut` tells when the limits left something out. It reads `GET .../merge_requests/:iid/diffs`. `gitlab_read_file` reads a file at a ref; `gitlab_list_pipelines` and `gitlab_list_pipeline_jobs` give the pipeline status.
  - `confluence_search(query, syntax="text", space=None, limit=10)`: `text` finds pages that hold the text (`type = page AND text ~ "<query>"`); `cql` sends the query as CQL. At most 50 pages (`PageList`: `pages` with `id`, `title`, `space`, `type`, `url`, `excerpt`; `more`). `confluence_get_page(page_id)` returns `ConfluencePage`: `title`, `space`, `version`, `url` and `text`, the storage format body as plain text, at most 40000 characters (`cut`). `confluence_list_children(page_id, limit=25)` returns the child pages.
  - `grafana_search_dashboards(query="", tag=None, limit=20)` returns `DashboardSummary` items (`uid`, `title`, `folder`, `url`, `tags`), at most 50. `grafana_get_dashboard(uid)` returns `GrafanaDashboard`: `title`, `url`, `folder`, `tags` and at most 100 panels (`cut`), each with `title`, `type`, `datasource` and its queries (`ref_id`, `datasource`, `query`, cut at 2000 characters). Panels in a row come after the row. There is no datasource query tool: `/api/ds/query` answers in data frames that differ for each datasource.
- Each tool is a read or a write: `ToolInfo.writes` in `GATEWAY_TOOLS`. The MCP tool list gives the same mark as `annotations.readOnlyHint`. All Confluence and Grafana tools read.
- A tool error is an MCP tool error whose text starts with the error code: `not_found:`, `conflict:`, `permission_denied:`, `replay_miss:` or `connector_error:`. The gateway client raises the matching `ConnectorError`.
- The gateway puts the guard decision in the `_meta` of each tool result, under the key `factory/guard`. The `tool_call` trace event carries it.
- The guard verdict `ask` cannot wait inside a tool call. The gateway refuses the call with `permission_denied:` and the reason. The loop can then ask a person.
- Git: the sandbox pushes with git over HTTP, not with a gateway tool. A benchmark run has no push credential.
- The client: `make_gateway(url, run_token, agent=None, *, on_event=None, timeout=120.0)`. `url` is `FACTORY_GATEWAY_URL`; the client adds `/mcp`. `agent` is a name, or a function that returns the agent of the current call; the client sends it in `X-Factory-Agent`. `on_event` gets a `tool_call` event (`via="gateway"`, with the guard decision) for each call. The client opens one short MCP connection for each call, so it needs no closing. `McpGateway.last_guard` holds the last decision. `tools(names)` returns harness `Tool` objects; a name outside `GATEWAY_TOOLS` gives `KeyError`, a tool that the gateway does not permit gives `PermissionDeniedError`.
- The guard: each call, a read too, must name the project of the run: the GitLab path, or an issue of the Jira project (`out-of-scope-project`). When the gateway does not know the project of the run, each call is out of scope. An issue key that is not a work item key is blocked (`bad-arguments`), so a key cannot change the URL path. Blocked: a change to a protected branch (`main`, `master` and the default branch of the project); a write to a work branch other than `factory/<work item>` (`branch-outside-work-item`); a merge request from a protected branch or from the work branch of another work item; a comment on an issue other than the work item and its children; a comment on a merge request whose source branch does not name the work item; a Jira transition of an issue other than the work item; a child issue of another parent; and each tool whose name matches the destructive patterns (`_delete_`, `gitlab_merge_` and more). Ask: a write to a branch outside `factory/`, a new issue without a parent. A merge request does not write its source branch: the source must not be protected, and it must name the work item of the run (`factory/FAC-1`, `feature/fac-1-health` for `FAC-1`); a branch outside `factory/` that does not name it makes the guard ask. For a comment, the gateway first reads the parent of the issue or the source branch of the merge request; in replay it reads nothing, so only a comment on the work item passes. `jira_search` of a run must name the Jira project of the run in `project_key`. Confluence and Grafana tools have no project scope: a run may call them when `loop.yaml` permits them, and the credential limits what they see.
- The guard of the chat (`caller="chat"` in `ToolRequest`, no run): the tools that the caller is given (`not-permitted` for the others), the blocked tools and patterns of the policy, `bad-arguments` for issue keys, and `protected-branch` for a branch write to a protected branch. Each read is allowed (`read`). Each write is `ask` (`chat-write`). The scope rules of a run do not apply. `approve(decision, person)` turns an `ask` into an `allow` (`approved`, the reason names the person); a block stays a block.

### The runner, the workers and the sandbox

- `make_runner(store, secrets) -> PoolRunner`. Pass the secret store of the API, so both use one store. The runner reads the secret `git-token` from it.
- `PoolRunner.start` writes one row in `worker_jobs` for each attempt: the run spec, the plain run token and the git header. It stops the jobs of the earlier attempts of the run. A second `start` of the same attempt changes nothing. `resume` does the same as `start`.
- A worker claims the oldest pending job (`FOR UPDATE SKIP LOCKED`). The same statement returns the run token and the git header and sets both to NULL, so the store keeps them only until the claim.
- `status` reads the newest job. Pending: `pending`. Claimed with a heartbeat in the last 30 seconds: `running`. Claimed without one: `failed`, the worker is lost, as an infrastructure failure. Claimed past `limits.max_seconds` plus 60 seconds: `timed_out`. Finished: the phase that the worker reported. `succeeded` means the sandbox ended with exit code 0: it posted a result, a question or a failure. Exit code 1 means it could not reach the API.
- `stop` sets `stop_requested`. A pending job ends at once and no worker can claim it. The next heartbeat of a claimed job answers `stop`, and the worker kills the sandbox.
- A worker claims only a job of the current attempt of a run in `preparing` or `running`. A heartbeat answers `stop` when the platform asked to stop the job, and when its run left those states or that attempt. The scheduler stops the job of each run that it fails, times out or sends back to the queue.
- `factory worker` takes one job at a time. At start and after each job it empties its worker folder: `FACTORY_WORKER_DIR`, else `factory-worker-<pid>` in the temporary folder. It refuses `/` and the home folder. For each job it makes a new folder there, with `home/` as `HOME` and `TMPDIR`. It clones `repo_url` into `repo/` (`FACTORY_WORKSPACE`) and checks out `commit` as a detached HEAD. It runs the sandbox as a subprocess in its own process group, with an environment that it builds itself: the run variables, the three URLs, the model key when the worker has one, and the variables in `PASSED_ON` (`PATH`, locale, CA files, proxies). The sandbox never gets `FACTORY_WORKER_TOKEN`. Python runs with `-P`, so a module in the cloned repo cannot replace a module of the factory.
- The sandbox runs with the user of the worker. On Linux, `factory worker` makes itself not dumpable (`PR_SET_DUMPABLE` 0) at start, so a process of the same user cannot read its `/proc/<pid>/environ` or `/proc/<pid>/mem`, or attach to it with ptrace. It removes the worker token from its own environment after it reads it. It makes itself a child subreaper (`PR_SET_CHILD_SUBREAPER`), and after each job it kills and reaps each process that is left below it, also one that left the process group with `setsid`. A process of the same user can still send signals to the worker, and read what the user can read.
- The worker sends a heartbeat every 5 seconds; one heartbeat waits at most 10 seconds. It kills the process group on a `stop` answer (phase `failed`, message `stopped: ...`), past `limits.max_seconds` (phase `timed_out`), or when no heartbeat got an answer for `WORKER_LOST_AFTER_SECONDS` (30) minus one heartbeat (phase `failed`, an infrastructure failure), before the platform gives the run to another worker. Then it reports the end with `finish`. On SIGTERM or SIGINT it kills the sandbox, reports an infrastructure failure with at most 2 tries of 5 seconds, and exits within `SHUTDOWN_SECONDS` (32). No shipped loop commits to the project repo; a workflow that makes a branch gets it pushed. Before the sandbox posts the result of the workflow, it pushes the branch `factory/<work item>` when it has commits that no remote branch has. It pushes no other branch; it writes a `warning` log event that names the others with new commits. It does not push commits on a detached HEAD.
- Git credential: the secret `git-token` of the project (scope `project`, owner the project ID). Without one, the `git-token` of the team of the project is used (scope `team`). It goes into the clone and the sandbox, so it should work for git only: in GitLab, a project access token with the scopes `read_repository` and `write_repository` and no API scope. The platform reads branch heads with `gitlab-token`. Git sends it as `Authorization: Basic base64("oauth2:<token>")`, through the `GIT_CONFIG_COUNT` variables, never in a file. The clone always gets it. The sandbox gets it only in mode `normal`. The git server must accept this header.
- The sandbox calls `factory.lib.harness.make_harness(kind, model_proxy_url, api_key)` and `factory.lib.tools.make_gateway(url, run_token, agent, *, on_event)`. `agent` is a function that returns the agent that runs now, or None for the loop.
- `ctx.agent(name).run(task, output_type=..., observe=...)`: `observe`, when given, gets each trace event of the agent (such as a `ToolCall` with its result) before the next model request; the `assess-project` loop records with it the lines that a verifier session saw.
- `ctx.agent(name)` reads the instructions file from the loop folder and the skills from `loops/<loop>/skills/<name>/SKILL.md`, then `lib/skills/<name>/SKILL.md`. It gives the harness the gateway tools of the agent.
- Limits: the sandbox counts the tokens of each `model_call` event, and the usage of the harness result that no event showed. More than `limits.max_tokens` in one attempt, or one call with more input tokens than the context budget of the agent, gives a failure report.
- Trace: a background task sends the events every 0.5 seconds, at most 500 in one batch, and retries transient errors. The sandbox sends the rest before it posts a question, a result or a failure. When the events before a question cannot be sent, it does not post the question, because the API takes no trace from a waiting run.
- An input that does not match `expects`, or that is not `done`, gives a `rejected` result. A result that does not match `produces`, an exception, or a result that the API refuses gives a failure report.
- Secret store: one Kubernetes Secret for each scope and owner, named `factory-<scope>-<part of owner>-<hash>`. Each key is one secret. The annotation `factory/secret-owner` holds the owner.

### Ask a person

1. The workflow calls `await ctx.ask_person(question, step=..., state=...)`.
2. If the checkpoint has an answer for `question.id`, the call returns it.
3. If not, the sandbox posts the question with a checkpoint, and the call raises `WaitingForPersonError`. The sandbox ends.
4. `POST /api/runs/{id}/answer` adds the answer to `checkpoint.answers` and queues the run again.
5. The next job starts the workflow again with `ctx.checkpoint`. The workflow uses `checkpoint.state` to skip the work that it did before.

### The harness

- The system prompt starts with the line `factory-agent: <agent name>`, then the instructions, then each skill under `## Skill: <name>`. The fake model reads the marker.
- A structured output goes through the output tool `final_result`. A bad output is sent back to the model at most 2 times, then the run raises `ModelOutputError`.
- The harness adds three read-only tools to each agent (`lib/harness/workspace.py`, pure Python, no process), unless its `settings.workspace_tools` is false:
  - `workspace_list_files(folder)`: newline text, at most 200 paths, then the note `[cut after 200 paths; list a subfolder to see the others]`.
  - `workspace_read_file(path, start=1, end=None)`: the header `<path> (lines a-b of N)`, then lines `n: text`. Without `end`, at most 150 lines or 16000 bytes; with `end`, at most 400 lines or 40000 bytes. A cut read ends with `[cut after line N: ... call again with start=N+1, and with end for up to 400 lines]`. An empty file gives `<path> is empty (0 lines)`. A binary file, a folder, a missing file and a start past the end give a tool error.
  - `workspace_search(terms, glob=None, ignore_case=False, whole_word=False)`: literal text, no regular expression. A line is a hit when it holds one of the terms (1 to 10 terms, each at most 200 characters and one line; a glob at most 200 characters). The glob is applied to the path before the file is opened. Hits as `path:line:text`, at most 40, each line clipped to 300 characters. It skips files over 1 MB, lines over 2000 characters and binary files, and stops after 5 seconds; each limit adds a note. Bad arguments give a tool error `invalid_arguments: ...`.
  - The tools run in a worker thread (`asyncio.to_thread`), so a slow read does not stop the event loop. Lines end at LF; a CR before the LF is dropped. The byte cap of a read counts UTF-8 bytes and never splits a character. A file or folder whose name holds a control character or a line or paragraph separator is left out.
  - The tools use the skip rule of the assess walk (tool, cache and build folders). A path outside the workspace, through a link too, or in `.git`, gives a tool error. Any other exception of a tool gives the model `tool_error: <type>: <message>` and a `tool_call` event with the error; the run goes on. Cancellation and `RunLimitError` (the limits of the run) pass through.
- Model settings: `settings` of each agent in `loop.yaml` (`AgentSettings`). Unset values are not sent. `temperature` (unset), `max_tokens` (unset; sent in the wire field `max_tokens_field`: `max_completion_tokens`, the default, or `max_tokens`), `parallel_tool_calls` (unset; sent only when the agent has tools), `max_requests` (50), `tool_calls_limit` (unset: no tool budget), `finish_step` (false) and `workspace_tools` (true). The `assess-project` loop sets them in its `loop.yaml`; the other loops send none.
- Tool budget (`lib/harness/budget.py`), only when `tool_calls_limit` is set: the limit is `tool_calls_limit`, at most `max_requests - 1`. Arguments are compared after null values are dropped and paths are normalised (`./a.py` is `a.py`). The second identical call gets the first result with a note and does not run again; the third ends the exploration. More than 8 calls in one model turn: the others do not run, get a note and do not count. The tool results of one model turn hold at most 15 % of the context budget (2 characters for each token); a longer result is cut with a note. In the last `max(3, 15 %)` calls each result ends with `[Budget: N tool calls are left. ...]`.
- Finishing step: the exploration ends on the tool budget, the request limit, the third identical call, an input estimate over 80 % of the context budget, or a response cut at `max_tokens`. The harness then sends the history once more with `FINISH_PROMPT` and no tools, and takes that structured output, in at most `FINISH_REQUESTS` (3) requests. It sends a `log` event with `fields.finished_on`, which the run timeline shows as "Finishing step". `HarnessResult.finished_on` holds the reason, else null. A failed run keeps its model calls and tokens on the error (`usage_of`). When the finishing step fails, or when `finish_step` is false, the run raises the error of the stop (`RequestLimitError`, `ContextBudgetError` or `ModelOutputError`).
- The output type gets the validation context `{LAST_TRY: True}` (`factory_last_try`) on the last output try. A loop can then drop the bad parts of the output instead of refusing it.
- A tool that raises `ConnectorError` gives the model the result `{"error": "<code>: <message>"}`. The run goes on.
- `tool_call` events: a tool with `traces_itself` (the `TracedTool` protocol) decides. Without it, a tool whose name is in `GATEWAY_TOOLS` traces itself, because the gateway client sends the event with the guard decision. The harness sends the event for the other tools. A tool with `call_guarded` gives the guard decision to that event.
- Each model call gives one `model_call` event: the new messages of the request (not sent in an earlier call of the agent run), `earlier_messages` (how many came before them), the response, usage, the real model name and the latency. A failed call gives the event with `error`.
- The context budget of the agent is the input-token limit of each request. Before each request the harness estimates the input tokens (4 characters for each token) and does not send a request that is over the budget. After the answer it checks the real usage. Both raise `ContextBudgetError`. The request and tool limits of `settings` start the finishing step. `HarnessResult` holds `context_budget` and `max_input_tokens`.
- A model error after the retries of the OpenAI client gives `ModelCallError`. A refusal or a cut-off answer gives `ModelOutputError`.
- Retries of a model call (`_SteadyModel`): a call that takes more than `CALL_SECONDS` (300), a connection error or an HTTP status of `RETRY_STATUSES` (408, 409, 425, 429, 500, 502, 503, 504, 529, unless the answer says `x-should-retry: false`) is made again after each wait of `RETRY_WAITS` (30, 120 and 300 seconds), with the same messages. With the finishing step on, an answer cut at `max_tokens` is discarded once in a session and asked for again with `CAP_NUDGE` and up to 4000 characters of its text as notes; a second cut ends the exploration.
- Context: a request that the proxy refuses as too long (HTTP 400 or 413 that names the context) ends the exploration like the 80 % point when the finishing step is on. The finishing history is cut to 80 % of the budget (half of that after such a refusal) by replacing the oldest tool results with `CUT_RESULT`; the task and the last two messages stay. `HarnessResult.on_context` is true when the context budget ended the exploration.
- The loops write their documents with `ctx.documents` (`Documents` in `lib/workflow.py`), through the ingest API: `plan` writes the plan, `to-spec` reads the plan and writes the spec, `create-tickets` reads the spec, `path-research` writes the research note of its node. The loopkit helpers are `write_document`, `document_reference` and `read_document`; `read_document` checks the hash and rejects the input when the document is missing or changed. No loop commits to the project repo.
- The scorers read what the run made from the trace. The plan and the spec come from the detail of the finished `write` step. The tickets and the MR text come from the arguments of the `jira_create_issue` and `gitlab_create_merge_request` calls, else from the `write` or `open-mr` step. The arguments are what the run sent; in a benchmark run the answer is the recording.

## 4. The run and its states

The states and the permitted transitions are data in `contracts/states.py`. `RunRepository.transition()` checks each change in a transaction.

| From | To | Who | When |
| --- | --- | --- | --- |
| (new) | `queued` | API | `POST /api/runs`, or the dispatcher for a route |
| `queued` | `preparing` | Scheduler | `runs.claim_queued(parallel_runs)`, then `runs.set_token()`, then `runner.start()`. The claim clears the token and the deadline of the attempt before |
| `preparing` | `running` | API | The sandbox calls `POST /api/ingest/runs/{id}/start` |
| `preparing`, `running` | `queued` | Scheduler | An infrastructure failure: the job failed before the sandbox reported, or its worker was lost or stopped, and attempts remain |
| `preparing`, `running` | `failed` | Scheduler | The same, and `1 + infra_retries` attempts are used |
| `running` | `done` | API | The sandbox posts a result with status `done` or `rejected` |
| `running` | `failed` | API | The sandbox posts a result with status `failed`, or a failure report |
| `running` | `waiting_for_person` | API | The sandbox posts a question |
| `waiting_for_person` | `queued` | API | `POST /api/runs/{id}/answer` |
| `preparing`, `running` | `timed_out` | Scheduler | The job passed `deadline_at` |
| any non-final state | `cancelled` | API | `POST /api/runs/{id}/stop` stops the job with `runner.stop()` |

- The scheduler takes runs in this order: `interactive`, `background`, `benchmark`, then the oldest first.
- When a result arrives, the API writes the result and one event `result.produced` in one transaction: `async with store.transaction() as tx`.
- The dispatcher claims events with `events.claim()`. For each route from `FactoryConfig.routes_for(contract, status)`, it calls `dispatches.create(event, route)`. `None` means that the pair was done before, so it does nothing. A route with a gate opens it with `gates.open()`. A route without a gate, or an approved gate, makes the next run. Make the dispatch and the run in one transaction.
- The trace `seq` of a run starts at 0 and continues across attempts. `RunSpec.first_seq` tells the sandbox where to start. `trace.append()` adds the tokens of each new `model_call` to the run.

## 5. HTTP surface

The platform serves two ports. `FACTORY_LISTEN` (8787) serves the person API, the webhooks and the dashboard. `FACTORY_INGEST_LISTEN` (8788) serves only the ingest paths, the worker paths and `GET /healthz`. The pods in `factory-runs` reach only the ingest port. The person API has no login, so they must never reach it. The path constants are in `contracts/wire.py`. An error answer has the body `ErrorBody`: `{"error": "<code>", "message": "..."}`.

### Ingest: the sandbox calls the API

The sandbox calls `FACTORY_INGEST_URL`. Each call has the header `X-Factory-Run-Token: <FACTORY_RUN_TOKEN>`. The API finds the run by the hash of the token (`runs.get_by_token_hash`) and checks that `{run_id}` is that run. A wrong token gives `401`. A new attempt gets a new token, so the token of an earlier attempt gives `401`.

| Method and path | Body | Answer | Effect |
| --- | --- | --- | --- |
| `POST /api/ingest/runs/{run_id}/start` | none | `200` `RunSpec` | `preparing` to `running`. When the run is `running` already in the same attempt, it returns the spec again. |
| `POST /api/ingest/runs/{run_id}/trace` | `TraceBatch` (1 to 500 events) | `200` `TraceAccepted` | Stores the events. A known `seq` is ignored. Only while the run is `preparing` or `running`; else `409` `run_not_active`. |
| `POST /api/ingest/runs/{run_id}/result` | `Envelope` | `204` | Checks the envelope against `produces` of the loop. Status `done` or `rejected`: state `done`. Status `failed`: state `failed`. Writes the event. Status `needs_person` gives `422`; use `/question`. |
| `POST /api/ingest/runs/{run_id}/question` | `QuestionReport` | `204` | Stores the checkpoint and the question. State `waiting_for_person`. |
| `POST /api/ingest/runs/{run_id}/failure` | `FailureReport` | `204` | An agent failure. State `failed`. No retry. |
| `POST /api/ingest/runs/{run_id}/documents` | `DocumentWrite`: `kind`, `name` (default `main`), `text` | `200` `Document` | Writes a version of a document of the project and work item of the run, with `written_by` the person of the run, the mode of the run and the run ID. Only while the run is `preparing` or `running`; else `409` `run_not_active`. |
| `GET /api/ingest/runs/{run_id}/documents/{document_id}` | none | `200` `Document` | One version. `404` when it is of another project or work item, or when a normal run asks for a benchmark document. A benchmark run reads normal documents, because its task references them. |

### Worker: a worker takes jobs

Only on the ingest port. Each call has the header `X-Factory-Worker-Token: <FACTORY_WORKER_TOKEN>`; the platform compares it in constant time. A wrong token gives `401` `invalid_worker_token`, and so does each call when the platform has no token. The body names the worker. A worker can only send a heartbeat for, or finish, a job that it claimed; else `409` `job_not_held`.

| Method and path | Body | Answer | Effect |
| --- | --- | --- | --- |
| `POST /api/ingest/worker/claim` | `WorkerClaim` | `200` `ClaimedJob`, or `204` when no job is pending | Claims the oldest pending job of a run that may run. The run token and the git header are in the answer and nowhere else after it. |
| `POST /api/ingest/worker/jobs/{run_id}/{attempt}/heartbeat` | `WorkerHeartbeat` | `200` `HeartbeatAnswer` | Writes the time of the heartbeat. `stop: true` when the platform asked to stop, or the run of the job may not run any more. |
| `POST /api/ingest/worker/jobs/{run_id}/{attempt}/finish` | `WorkerFinish` | `204` | Writes the phase, the exit code, the message and whether it was an infrastructure failure. A second finish changes nothing. |

An invalid state change gives `409` with the code `invalid_transition`. So does a call for a run that is final or waits for a person. Each state change checks the state and the attempt that it read, in the same transaction. The same report a second time (the same result hash, the same question, the same failure) answers like the first, so a retry of the sandbox is safe. Any other `409` is a refusal: the sandbox stops.

### People and the dashboard call the API

The header `X-Factory-Person` names the person. The default is `engineer`. The team is `default`.

| Method and path | Body | Answer |
| --- | --- | --- |
| `POST /api/runs` | `CreateRun` | `201` `Run` |
| `GET /api/runs` | query: `state`, `loop`, `project`, `work_item`, `limit` | `200` list of `Run` |
| `GET /api/runs/{run_id}` | none | `200` `RunRecord` |
| `POST /api/runs/{run_id}/answer` | `AnswerRequest` | `200` `Run` |
| `POST /api/runs/{run_id}/stop` | none | `200` `Run` |
| `POST /api/runs/{run_id}/freeze` | `FreezeRequest` | `201` `BenchTask`; see section 9 |
| `POST /api/gates/{gate_id}/decision` | `GateDecision` | `200` `GateRecord`; `409` when the hash is not the hash of the gate; `409` `gate_superseded` when a newer gate replaced it |
| `POST /api/webhooks/gitlab` | a GitLab webhook body, headers `X-Gitlab-Event` and `X-Gitlab-Token` | `204`; `401` `invalid_webhook_secret` |
| `POST /api/webhooks/jira` | a Jira webhook body, header `X-Hub-Signature` | `204`; `401` `invalid_webhook_secret` |
| `GET /api/health`, `GET /healthz` | none | `200` `{"status": "ok"}` |
| `GET /api/runs/{run_id}/trace` | query: `after_seq` (default `-1`), `limit` (1 to 1000), `kind` (can repeat) | `200` `TracePage`: `events`, `next_after_seq` (null on the last page) |
| `GET /api/work-items/{work_item}` | none | `200` `WorkItemView`: the runs, events and gates of the work item, the oldest first |
| `GET /api/work-items/{work_item}/documents` | none | `200` list of `Document`: the newest version of each normal document of the work item |
| `GET /api/documents/{document_id}` | none | `200` `Document`; `404` |
| `GET /api/documents/{document_id}/versions` | none | `200` list of `Document`: each version of that document, in the same mode, the oldest first; `404` |
| `GET /api/documents?kind=` | none | `200` list of `Document`: the newest version of each normal document of these kinds, the newest first. Without `kind`: `prd` and `tech-spec` |
| `POST /api/documents` | `DocumentEdit` | `201` `Document` as the person; `409` `version_conflict`; `422` `not_editable` for a kind that only a loop writes, `invalid_spec`; `404` `unknown_project` |
| `GET /api/documents/{document_id}/threads` | none | `200` list of `DocumentThread` of each version, the oldest first |
| `POST /api/documents/{document_id}/threads` | `NewThread`: `section`, `text` | `201` `DocumentThread` on this version; `422` `benchmark_document` |
| `POST /api/document-threads/{thread_id}/comments` | `NewComment`: `text` | `201` `DocumentThread`; `404` |
| `POST /api/document-threads/{thread_id}/status` | `ThreadStatusChange`: `open` or `resolved` | `200` `DocumentThread`; `404` |
| `GET /api/documents/{document_id}/reviews` | none | `200` list of `DocumentReview` of each version, the oldest first |
| `POST /api/documents/{document_id}/reviews` | `ReviewRequest`: `reviewer`, `note` | `201` `DocumentReview` of this version; `422` `self_review` |
| `GET /api/document-reviews?reviewer=&status=` | none | `200` list of `DocumentReview` asked of the reviewer (default: the person), the newest first |
| `POST /api/document-reviews/{review_id}/decision` | `ReviewDecision`: `approved` or `changes_requested`, `answer` | `200` `DocumentReview`; `403` `not_reviewer`; `409` `review_decided` |
| `GET /api/needs-person` | query: `limit` | `200` `NeedsPerson`: runs that wait for an answer, pending gates, and results that no route takes |
| `GET /api/gates` | query: `status`, `work_item`, `limit` | `200` list of `GateRecord`, the oldest first |
| `GET /api/gates/{gate_id}` | none | `200` `GateRecord` |
| `GET /api/events` | query: `kind`, `work_item`, `status`, `contract`, `limit` | `200` list of `Event`, the newest first |
| `GET /api/projects` | none | `200` list of `Project` |
| `GET /api/projects/{project_id}` | none | `200` `Project` |
| `POST /api/projects/{project_id}/assess` | none | `201` `Run` of loop `assess-project` on the head of the default branch, work item `<Jira project key>-0`, priority `interactive`; `404` for an unknown project; `409` `assess_active` when a normal `assess-project` run of the project is not final. A unique index (`0012_assess_project_loop.sql`) makes this hold for two starts at once; a benchmark run does not count |
| `PUT /api/projects/{project_id}` | `ProjectBody`: `repo_url`, `config` (`ProjectConfig`; its `name` is the ID; `jira.improvement_epic` is an optional issue key, null for no epic) | `200` `Project`; `422` for a config that does not validate, for example a bad epic key |
| `DELETE /api/projects/{project_id}` | none | `204`; `409` `project_in_use` when a run names it |
| `GET /api/teams` | none | `200` list of `Team` |
| `PUT /api/teams/{team_id}` | `{name}` | `200` `Team` with the new name. The ID does not change. `404` for an unknown team |
| `GET /api/factory` | none | `200` `FactoryDefinition`: `factory.yaml` parsed and as text (with its `sources`), each loop (with its `steps`), the loops that did not load, the contract list, and `models`: the model of each piece (see "Model names") |
| `GET /api/contracts` | none | `200` list of `ContractInfo` |
| `GET /api/contracts/{schema_id}` | none | `200` the JSON schema, for example of `plan.v1` |
| `GET /api/metrics/overview` | query: `days` (default 30) | `200` `OverviewMetrics` |
| `GET /api/secrets/{scope}/{owner}/{name}` | none | `200` `SecretStatus`: `exists`, never the value |
| `PUT /api/secrets/{scope}/{owner}/{name}` | `SecretValue`: `value` | `204`; the change is logged without the value |
| `DELETE /api/secrets/{scope}/{owner}/{name}` | none | `204`; the change is logged when the secret existed |
| `GET /api/secrets/changes` | query: `limit` | `200` list of `SecretChange`, the newest first |

The models of these paths are in `platform/api/models.py`. The dashboard calls them with `fetch` from `dashboard/src/api/client.ts`. Its types come from two places: `dashboard/src/api/contracts.gen.ts` is generated from `contracts/schemas/` (`make dashboard-types`, which `make schemas` runs too), and `dashboard/src/api/models.ts` is written by hand for the models of `platform/api/models.py` and `platform/improve/models.py`. Keep that file equal to those models.

The platform serves the dashboard build, `dashboard/dist/`, at `/`. `index.html`, `config.js` and `favicon.svg` have `Cache-Control: no-cache`. The files in `assets/` have a content hash in their names and `Cache-Control: public, max-age=31536000, immutable`. The folders `dashboard/dev/` and `dashboard/src/` are not served. The API works when `dashboard/dist/` does not exist. The addresses of the pages are hash addresses, for example `/#/runs?state=failed` and `/#/work-items/FAC-12`, so the server needs no route for them.

- The improvement paths are in section 9.
- The secret paths answer `503` `secrets_unavailable` when the platform has no secret store.
- `POST /api/runs` takes the commit from the input envelope. When the envelope has none, the platform asks GitLab (`FACTORY_GITLAB_URL`) for the head of the default branch of the project. Without a commit the answer is `422` `no_commit`.
- A gate approval checks the hash, then makes the next run in the same transaction. When the loop of the route is not built, the answer is `409` `loop_unavailable` and the gate stays pending.
- One gate of a work item and route is pending at a time. A gate for a newer event makes the older pending gates `superseded`: `superseded_by` names the new gate, `decided_by` is `factory`, and their dispatches are `rejected`. A gate for an event older than a gate that exists opens `superseded`.
- Each metric of the overview has `value`, `unit`, `samples` and `reason`. The value is null, with a reason, when the data does not exist yet. The overview reads at most the newest 1000 runs of the window.

### Webhooks

- Each source has its own secret. GitLab sends it as `X-Gitlab-Token` (`FACTORY_GITLAB_WEBHOOK_SECRET`). Jira signs the raw body: `X-Hub-Signature: sha256=<HMAC-SHA256 hex>` with `FACTORY_JIRA_WEBHOOK_SECRET` (`contracts.webhooks.jira_signature`). The API compares in constant time. A missing or wrong secret gives `401`. A platform without the secret of a source refuses each webhook of it.
- A GitLab push of a branch is a handover. The API writes a `branch` envelope and a `result.produced` event with no run. The same push two times writes one event, also when the copies arrive at once: a unique index on the envelope hash keeps one.
- The API ignores a push to the default branch, to `factory/<work-item>`, of a tag, of a deleted branch, and of a project that is not in `projects`.
- The work item is the first `<Jira key>-<number>` in the branch name, in any case, where the Jira key is `jira.project_key` of the project. `feature/fac-12-health` is `FAC-12`. A branch without one is ignored.
- A branch whose name starts with `agent/` is `made_by: agent`. Other branches are `made_by: person`.
- Merge request events (open, merge, close, approval), comments on a merge request and pipeline results (`success`, `failed`, `canceled`) become `OutcomeEvent`s for the work item of the source branch.
- A push to the default branch whose commit message has the line `This reverts merge request <path>!<iid>` (the path of the project) is an `mr_reverted` fact. Its work item is the work item of the runs that name that merge request: a `to-mr` result or an earlier GitLab fact. An approval counts as a `review_comment`, because the outcome block has no approval kind yet.
- A Jira issue event is a `ticket_changed` fact for the runs of the issue key.
- The ID of a GitLab fact is the hash of the body, so the same delivery two times counts once.
- The CI status of a run is that of the newest pipeline: the latest `finished_at` (else `created_at`) of the hook, then the higher pipeline ID. The arrival order does not count.

### The dispatcher and the scheduler

- A `rejected` or `failed` result that no route takes gets a second event of kind `result.needs_person`, once, also when two dispatchers handle the result. `GET /api/needs-person` and `GET /api/events?kind=result.needs_person` list them.
- A route whose loop is not built gets a dispatch with state `rejected` and makes no run.
- After the routes, the dispatcher gives each event to its `result_handlers`, then marks the event processed. A failing handler leaves the event for a retry, so each handler must be idempotent. The platform has one: `ReadinessRecorder.handle` (`platform/improve/readiness.py`). For a done `assessment` it sets `projects.readiness_score` when the run is the newest done assess run of the project. It acts only on normal runs; a benchmark run of `assess-project` changes nothing. Each suggestion is a project proposal with loop `assess-project`, kind `suggestion` and cause `check:<id>`. Its fingerprint is the loop, the cause and the project of its target, so a proposal that a person moves to another project follows that project, and the runs of the first project no longer change it. The text of the proposal (`suggestion_text`) has the Markdown sections What to change, Why, Evidence, Steps, Size, Risks and How to check, in that order, then Runs; a part without content is left out. The text is the plan after approval; the `to-spec` skill takes Steps, Size and Risks, and for a large plan in stages the spec covers the first stage and puts the others in Out of scope. The inbox renders it as Markdown. One project and check has one proposal: when none exists, the suggestion makes one; when the open one exists, the run updates its text and adds the run; when it is approved or rejected, the run only adds its run ID, the decision stays, and no new proposal is made. A run that the proposal has already changes nothing. The newest done normal run also closes what it no longer suggests: each open assess proposal of the project whose check the run assessed (status `found`, `partly` or `missing`) and gave no suggestion for becomes `resolved`, with the run in its runs and `resolve_reason` "run <id> gave no suggestion for this check: score <x>". A check that is `not_judged`, not measured or absent keeps its proposal open; approved and rejected proposals are never touched; an older run that finishes late resolves nothing. A resolved proposal does not block a new one: when a later run suggests for the check again, it makes a new open proposal. The retrospective keeps its own rule (section 9, "The retrospective").
- The scheduler writes an `error` trace event with `error_type` `InfrastructureFailure` for each infrastructure failure, and counts these events against `infra_retries`. An answer to a question does not use a retry.
- The scheduler acts on a run only when its state and attempt are still those it read. A run that changed in between is left alone, and no failure is written.
- When the runner fails to queue a job, or the run became final while the job was queued, the scheduler stops the job.
- A job that ends after the sandbox called `start`, without a result, a question or a failure, fails the run with no retry. A job whose worker was lost or stopped is an infrastructure failure, also after `start`.
- One platform replica at a time watches the jobs; it holds a PostgreSQL advisory lock for each pass.

### The gateway

- MCP over streamable HTTP at `FACTORY_GATEWAY_URL` + `/mcp`.
- Each call has the header `X-Factory-Run-Token`. The gateway finds the run, its mode and its loop from the token. It permits only the tools of the calling agent in `loop.yaml`.
- Mode `normal`: the gateway calls the connector and writes a `gateway_calls` row. Mode `replay` (benchmark runs): the gateway returns a recorded answer. A read matches a recorded call of the same tool and the same `arguments_hash` (`json_hash(arguments)`), in the order of the recorded calls with that tool and hash. A write matches by the tool alone, in the order of the recorded writes of that tool, because its arguments hold text that the model wrote. The arguments of the run stay in its `tool_call` trace event, so the scorers can grade them. It writes nothing, to no connector and no table. A call without a recorded answer, also a write after the last recorded one, gives `replay_miss:`.
- The header `X-Factory-Agent` names the calling agent; the gateway permits the tools of that agent, from `run.config.agents`, which the API resolved from `loop.yaml`. Without it the caller is the workflow: the gateway permits the `workflow_tools` of `loop.yaml` of the loop. A tool list without the header shows the tools of the workflow and of each agent, because the sandbox lists the tools of an agent before it names the agent; a call is still checked.
- A token that is missing, unknown, of a different mode, or of a run that is not `preparing` or `running` gives `permission_denied:`.
- The arguments are checked against the input schema and stored with each default filled in, so `arguments_hash` is the same for equal calls. A refused call (not permitted, blocked, ask, bad arguments) is also written, with its decision. So is a refused caller of a known run (an unknown agent, a token of another mode, a run that is not active): rule `refused-caller`. When the row cannot be written after a done call, the gateway logs it loudly, returns the result, and puts `"factory/recorded": false` in `_meta`; it never turns a done write into an error that the agent would retry.
- The connector secrets: `jira-token`, `gitlab-token`, `confluence-token` and `grafana-token`, in the project scope (owner: the project ID), else in the team scope (owner: the team). A Jira or Confluence token `email:api-token` is sent as basic auth, any other as a bearer token. A Grafana token is always a bearer token. Without the URL of a system (`FACTORY_JIRA_URL`, `FACTORY_GITLAB_URL`, `FACTORY_CONFLUENCE_URL`, `FACTORY_GRAFANA_URL`), each tool of that system gives `connector_error: <System> is not set up: set <variable>`, before the gateway looks for a secret. The gateway process needs the Jira and GitLab URLs to start; `GatewayService` itself takes None for each URL. `service.base_url(connector)` returns the URL or raises that error.
- A caller in the platform without a run, such as the chat, uses the service in its own process, not MCP. It makes a `DirectCaller(kind="chat", permitted, person=None, team=None, project=None)`: `permitted` is the set of tool names that it may call; the secrets come from the project scope of `project`, then the team scope of `team`.
  - `call_direct(caller, tool, arguments) -> CallOutcome` checks the arguments, runs the guard of the chat, and calls the connector only on `allow`. `outcome.guard` holds the verdict. `allow`: `result`, or `error` with the connector error. `ask` and `block`: `error` is `PermissionDeniedError` with the reason, and no connector call is made.
  - Each direct call writes one `gateway_direct_calls` row, also an ask and a block, and `outcome.call_id` is its ID. When the row cannot be written, `recorded` is False and `call_id` is None.
  - `approve_direct(caller, call_id, *, approved_by) -> CallOutcome` makes an asked call after the person `approved_by` approved it. It takes the tool and the arguments from the asked row, so they cannot change. The asked row must be of the same caller (kind, person, team, project), else `PermissionDeniedError`; an unknown ID gives `NotFoundError`. It sets `approved_by` on the asked row once, so a second approval gives `ConflictError` and makes no call. The guard runs again: a block stays a block. The call writes a new row with `approved_by` and `asked_call_id`.
  - `direct_tools(caller)` returns the shapes (name, description, input schema, `writes`) of the permitted tools, for a model.
  - The platform process makes one `GatewayService` for the chat at start, with the same store, secret store and URLs as `factory serve gateway` (`platform/api/server.py`). It uses no MCP and no gateway pod.
- Replay finds the recorded calls in the benchmark task `run.config.bench_task_id`: its `recorded_calls`, or the calls of its `source_run_id` when the list is empty. A benchmark run is replayed even when `gateway_mode` says `normal`. The order counters are in the memory of the gateway process, for at most 4096 runs; a call of a run that is not active drops its counters.
- `GET /healthz` gives `{"status": "ok"}`.

### The fakes

`python -m factory_fakes.jira`, `python -m factory_fakes.gitlab`, `python -m factory_fakes.confluence` and `python -m factory_fakes.grafana` serve on `FACTORY_LISTEN` and answer `GET /healthz`. Fake Confluence and fake Grafana send no webhooks. They post webhooks to `FACTORY_FAKES_WEBHOOK_URL` + `/api/webhooks/jira` or `/api/webhooks/gitlab`. With `FACTORY_FAKES_WEBHOOK_TOKEN`, fake GitLab sends it as `X-Gitlab-Token` and fake Jira signs each body with it. The admin endpoints need no token, so they can have their own port: with `FACTORY_FAKES_ADMIN_LISTEN` the admin paths are only there. With `FACTORY_FAKES_GIT_LISTEN` fake GitLab serves git over HTTP only there. Each port answers `GET /healthz`.

| Fake | Method and path | Body | Effect |
| --- | --- | --- | --- |
| Jira | `POST /_admin/issues` | `key` or `project_key`, `summary`, `description`, `issue_type`, `status`, `parent_key`, `labels` | Adds an issue. No webhook. A REST create call takes the Epic Link `customfield_10101` and keeps it as the parent; an epic that does not exist gives `400` |
| Jira | `PATCH /_admin/issues/{key}` | `summary`, `description`, `issue_type`, `user` | Webhook `jira:issue_updated` |
| Jira | `POST /_admin/issues/{key}/transition` | `status`, `user` | Webhook `jira:issue_updated` with a status `changelog` |
| Jira | `POST /_admin/issues/{key}/comments` | `body`, `user` | Webhook `comment_created` |
| both | `POST /_admin/tokens` | `token`, `scope` (`git` in GitLab: the token works for git only, never for the REST API) | Accepts one more token |
| both | `GET /_admin/webhooks` | none | The webhooks sent so far, with the answer status |
| GitLab | `POST /_admin/projects` | `path`, `default_branch` (`main`), `files` (path to text), `protected_branches` (the default branch), `message` | Makes a bare repository with one commit |
| GitLab | `POST /_admin/projects/{id}/merge_requests/{iid}/merge` | `user` | A merge commit on the target; push and merge request (`merge`) webhooks |
| GitLab | `POST /_admin/projects/{id}/merge_requests/{iid}/close` | `user` | Merge request webhook `close` |
| GitLab | `POST /_admin/projects/{id}/merge_requests/{iid}/approve` | `user` | Merge request webhook `approved` |
| GitLab | `POST /_admin/projects/{id}/merge_requests/{iid}/notes` | `body`, `user` | A comment; note webhook |
| GitLab | `POST /_admin/projects/{id}/merge_requests/{iid}/revert` | `user` | A revert commit on the target; push webhook whose commit message says `This reverts merge request <path>!<iid>` |
| GitLab | `POST /_admin/projects/{id}/pipelines` | `ref` (default branch), `status`, `sha`, `jobs` (each `name`, `stage`, `status`, `allow_failure`), `pipelines_forbidden` (true: the pipeline reads answer 403) | Pipeline webhook, with `created_at` and `finished_at`. `GET /api/v4/projects/:id/pipelines` (newest first, by `ref` and `sha`) and `GET .../pipelines/:id/jobs` then return it |

| Confluence | `POST /_admin/pages` | `id`, `title`, `space` (`ENG`), `body` (storage format), `parent_id`, `version` (1) | Adds a page. `GET /rest/api/content/{id}`, `.../child/page` and `/rest/api/content/search` then return it |
| Grafana | `POST /_admin/dashboards` | `dashboard` (the JSON model with `uid`, `title`, `tags`, `panels`), `folder` | Adds a dashboard. `GET /api/search` and `GET /api/dashboards/uid/{uid}` then return it |
| Confluence, Grafana | `POST /_admin/tokens` | `token` | Accepts one more token |

Fake Jira takes JQL clauses `project`, `parent`, `labels`, `status`, `issuetype` and `key` with `= "value"`, and `summary` and `text` with `~ "value"`, joined with `AND`, in parentheses or not, then `ORDER BY created` (`ASC` or `DESC`). Each value is quoted. Fake Confluence takes CQL clauses `type = page`, `space = KEY`, `title ~ "text"` and `text ~ "text"`, joined with `AND`. Fake Grafana takes only `type=dash-db`, `query`, `tag` and `limit` in a search, and only a bearer token. Each fake answers `400` to a query it does not understand. Fake GitLab lists merge requests by `state` and `source_branch`, newest first, at most `per_page`, and answers `GET .../merge_requests/:iid/diffs` from the merge base of the target and the source.

In GitLab paths, `{id}` is the number or the URL-encoded path (`demo%2Fapp`). Git is at `/<group>/<name>.git` with HTTP basic auth: any user name, a token as the password. The pre-receive hook refuses a push to a protected branch. The REST commits, branches and merges write the same repositories. The REST API sends the same webhooks as real GitLab: push, merge request (`open`, `update`, `merge`, `close`, `approved`), note, pipeline.

### The model proxy

- OpenAI-compatible, at `FACTORY_MODEL_PROXY_URL` (for example `http://fake-model:8080/v1`).
- The sandbox sends `Authorization: Bearer <key>`, because OpenAI clients send the key in this header. The key is `FACTORY_MODEL_API_KEY` when the platform has it, and the run token when it does not. The fake model accepts each key.
- The `model` field of the answer is the real model name. The harness puts it in the `model_call` trace event.

### The fake model

`python -m factory_fakes.model` serves on `FACTORY_LISTEN`. With `FACTORY_FAKES_ADMIN_LISTEN` the `/admin` paths are only on that address. `FACTORY_FAKE_MODEL_SCENARIO` names the first scenario (default `default`). It answers from YAML scenarios in `factory_fakes/model/scenarios/`. A rule matches on the agent marker, the model, the turn (1 + the assistant messages) and a text in the last message. A request that no rule matches gets 400.

| Method and path | Body | Effect |
| --- | --- | --- |
| `GET /healthz` | none | `{"status": "ok", "scenario": <name>}` |
| `GET /v1/models` | none | The default and scenario model names |
| `POST /v1/chat/completions` | OpenAI chat request | The scripted reply, with usage and the real model name. With `stream: true`: Server-Sent Events of `chat.completion.chunk` objects: the role, the text in pieces of 16 characters, a refusal, each tool call in one chunk, then `finish_reason`; with `stream_options.include_usage` a last chunk with no choices and the usage; then `data: [DONE]`. A request that no rule matches, and a fault `http_500`, answer as without streaming |
| `GET /admin/scenarios` | none | The shipped scenario names |
| `GET /admin/scenario` | none | The current scenario |
| `POST /admin/scenario` | `name`, or `scenario` (an object), and `latency_ms` | Switches the scenario and clears the request log |
| `GET /admin/requests` | none | The requests so far: model, agent, turn, rule, reply, key and body |
| `DELETE /admin/requests` | none | Clears the request log |

Shipped scenarios: `default` (the loops of the chain and `assess-project` succeed), `plan-asks` (the planner asks a question), `to-spec-rejects` (a plan with no checkable goal), `judge-low` (the judge gives 0.2), `invalid-output`, `model-error` (HTTP 500), `refusal`, `too-long`, `tool-loop` (each answer calls `workspace_list_files` again, so the third identical call starts the finishing step), `assess-group-fails` (the `reviewer` session gets HTTP 500, so its group is not covered), `assess-bad-line` (the `reviewer` names a line that the file does not have, so its group is not covered), `assess-suggestion-retry` (the `synthesis` first suggests a change to a file that does not exist, then tells to create a folder that exists, then gives no suggestion) and `assess-verifier-refutes` (the `verifier` refutes the judged suggestion). The `default` scenario has one rule for each assess agent: `reviewer` (no tool call, one answer), `synthesis` and `verifier`. A scenario can `extend` another; its rules come first. A fault is one of `http_500`, `refusal`, `invalid_output` and `too_long`.

### The chat

The dashboard chat helps a person understand and operate the factory. The code is in `platform/chat/`, the paths in `platform/api/chat.py`, the contracts in `contracts/chat.py` (schemas `chat-*.v1.json`). The platform makes one `ChatService` at start and puts it in `app.state.chat`. Without it, each chat path answers `503` `chat_unavailable`, except the widget and skill lists. Errors have the usual `ErrorBody`.

A thread belongs to the person of `X-Factory-Person` (default `engineer`); the team is `default`. A person lists and reads only their own threads. A thread, message, turn, artifact or confirmation of another person answers `404` `not_found`, the same answer as for an ID that does not exist, and changes nothing. `PUT /api/chat/prefs` with a thread of another person answers `422` `unknown_thread`, as for an unknown thread. `tests/integration/test_chat_isolation.py` checks each path.

Each chat path needs the `X-Factory-Person` header, also the stream and the artifact download. A browser `EventSource` and a plain `<a href>` link cannot send a header, so the dashboard reads the stream with `fetch` and parses the Server-Sent Events itself (`dashboard/src/chat/sse.ts`), and it downloads an artifact with `fetch` and saves the blob. The platform takes the person only from the header, never from a query parameter.

#### Paths

| Method and path | Body or query | Answer |
| --- | --- | --- |
| `POST /api/chat/threads` | `CreateThread`: `title` (optional, 1 to 200 characters), `contexts` (list of `PageContext`, at most 20) | `201` `ChatThread` |
| `GET /api/chat/threads` | query: `query` (searches the title and the text of the messages, case-insensitive), `context_kind` (`run`, `work_item`, `benchmark`, `project`), `context_id`, `from` and `to` (ISO times, on `updated_at`), `limit` (1 to 200, default 50) | `200` list of `ThreadSummary` (schema `chat-thread-summary`): `thread`, `running_turn_id`, `message_count`; the newest activity first. A context matches the contexts of the thread or of one of its messages |
| `GET /api/chat/threads/{thread_id}` | none | `200` `ThreadView`: `thread`, `messages` (the active branch, the oldest first), `turns` (the turns of those messages), `branches` (for each message of the branch that has siblings: the IDs of all messages with the same parent, the oldest first), `running_turn_id`, `pending_confirmations`. A read of the thread expires each pending confirmation older than 24 hours first: it sends `confirmation_resolved` with `state: expired` and sets the `confirm` part to `expired`. The view is one snapshot of the store: it holds every stream event up to `thread.last_seq`. The answer of a running turn holds the parts that its stream events gave up to that seq, so after a reload or in a second tab, stream with `after_seq = thread.last_seq` to go on without a gap or a duplicate |
| `PATCH /api/chat/threads/{thread_id}` | `RenameThread`: `title` | `200` `ChatThread` with `renamed: true` |
| `POST /api/chat/threads/{thread_id}/head` | `SelectBranch`: `message_id` (a message of the thread, of any branch) | `200` `ThreadView`. The active branch becomes the path from the first message through `message_id` down to the newest message below it that has no children; `head_message_id` moves there and `updated_at` stays. The next turn, edit or regenerate goes on from that branch. Use it to show an older answer (a sibling in `branches` of an assistant message) or an older edit (a sibling of a user message). `404` `not_found` (unknown message); `409` `turn_running` |
| `DELETE /api/chat/threads/{thread_id}` | none | `204`. A running turn stops first. The rows stay; no path shows them |
| `POST /api/chat/threads/{thread_id}/turns` | `StartTurn`: `text` (up to 20000 characters), `contexts` (at most 20; see "Page contexts"), `edit_of` (a user message ID), `regenerate` (bool), `attachment_ids` (at most 5 files of the thread; see "Attachments") | `202` `TurnAccepted`: `thread_id`, `turn_id`, `user_message_id` (null for `regenerate`), `assistant_message_id`, `first_seq`. `409` `turn_running`, `not_editable` (`edit_of` is not a user message of the active branch), `nothing_to_regenerate`; `422` `invalid_request` (empty text without files; text or files with `regenerate`; both `edit_of` and `regenerate`), `unknown_attachment` (an ID that is not a file of the thread); `503` `model_unavailable` |
| `GET /api/chat/threads/{thread_id}/stream` | query: `after_seq` (default: the `Last-Event-ID` header, else 0), `close_when_idle` (default false) | `200` `text/event-stream`. See "The stream" |
| `POST /api/chat/threads/{thread_id}/stop` | none | `200` `ChatTurn` with `state: stopped` and `reason: "stopped by <person>"`. `409` `no_running_turn` |
| `GET /api/chat/threads/{thread_id}/artifacts` | none | `200` list of `ChatArtifact` (no content), the oldest first |
| `POST /api/chat/threads/{thread_id}/attachments` | query: `name` (the file name, 1 to 255 characters, no `/`); the body is the file, `Content-Type` its media type | `201` `ChatAttachment`. `413` `attachment_too_large` (over 5000000 bytes); `422` `empty_attachment`, `unsupported_attachment`, `attachment_too_large` (a text file over 50000 characters). See "Attachments" |
| `GET /api/chat/attachments/{attachment_id}` | none | `200` the content, with its media type (`; charset=utf-8` for text), `Content-Disposition: attachment; filename="<name>"` and `X-Content-Type-Options: nosniff` |
| `GET /api/chat/artifacts/{artifact_id}` | none | `200` the content, with `Content-Type: <media type>; charset=utf-8` and `Content-Disposition: attachment; filename="<title>.md"` (`.mmd` for Mermaid, `.txt` else) |
| `GET /api/chat/turns/{turn_id}/trace` | none | `200` `ChatTracePage` (schema `chat-trace-page`): `turn`, `events` (list of `ChatTraceEvent`). See "Trace" |
| `POST /api/chat/confirmations/{confirmation_id}` | `ConfirmationDecision`: `decision` (`approve` or `deny`) | `200` `ChatConfirmation`. `409` `confirmation_decided`, `confirmation_expired` (older than 24 hours: the confirmation becomes `expired` with `decided_by` `factory`, and nothing runs), `turn_running` (approve only); `503` `model_unavailable` (approve only) |
| `GET /api/chat/prefs` | none | `200` `ChatPrefs`: `person`, `mode` (`full`, `floating`, `minimized`), `active_thread_id`, `window` (any JSON object for the position and size), `updated_at`. A person without saved prefs gets `mode: minimized`, `active_thread_id: null`, `window: {}` and `updated_at: null`, so the dashboard opens no window over the page on a first visit |
| `PUT /api/chat/prefs` | `PutPrefs`: `mode` (default `minimized`), `active_thread_id`, `window` | `200` `ChatPrefs`. `422` `unknown_thread` when the thread is not one of the person |
| `GET /api/chat/widgets` | none | `200` list of `WidgetInfo` (schema `chat-widget-info`): `name`, `version`, `description`, `tool`, `props_schema` (JSON schema) |
| `GET /api/chat/skills` | none | `200` list of `SkillInfo` (schema `chat-skill-info`): `name`, `description`, `tools`, `widgets` |
| `GET /api/chat/activity` | none | `200` `text/event-stream`. Each event has `event: activity` and `data`, a `ChatActivity` (schema `chat-activity`): `thread_id`, `running` (true when a turn started, false when it ended), `last_seq`. It tells each start and end of a turn in the threads of the person. The stream holds no older events; the first line is a keepalive comment. A page uses it to follow a turn that another page of the person started: when `last_seq` is above the seq it holds for its open thread, it reads the thread and streams from `thread.last_seq` |

#### The records

- `PageContext`: `kind` (`run`, `work_item`, `benchmark`, `project`), `id`, `label` (default empty). The dashboard sends the things on the page with each turn. See "Page contexts".
- `ChatThread`: `id`, `person`, `team`, `title`, `renamed`, `contexts`, `head_message_id` (the last message of the active branch), `last_seq` (the seq of the newest stream event), `created_at`, `updated_at`. The first message sets the title (its first line, at most 80 characters) unless the person renamed the thread. An edit of the first message sets it again.
- `ThreadMessage`: `id`, `thread_id`, `parent_id`, `role` (`user` or `assistant`), `parts`, `contexts`, `attachments` (the `ChatAttachment`s of a user message), `turn_id` (assistant only), `created_at`. Messages form a tree: an edit adds a new user message with the parent of the edited one; `regenerate` adds a new answer to the same user message. The old messages stay in the store. `head_message_id` moves to the new answer.
- `ChatTurn`: `id`, `thread_id`, `user_message_id` (null for a regenerated answer), `assistant_message_id`, `state` (`running`, `done`, `failed`, `stopped`), `reason`, `model` (the real model name), `usage` (`input_tokens`, `output_tokens`), `first_seq` (the seq of its `turn_started` event), `started_at`, `ended_at`. One turn runs in a thread at a time: a unique index on the `running` turns of a thread makes a second start, also one at the same moment, answer `409` `turn_running`.
- `ChatAttachment`: `id`, `thread_id`, `name`, `media_type`, `kind` (`image` or `text`), `size` (bytes), `created_at`.
- `ChatArtifact`: `id`, `thread_id`, `turn_id`, `kind` (`report`, `diagram`, `other`), `title`, `media_type` (`text/markdown` for a report, `text/vnd.mermaid` for a diagram), `size`, `created_at`.
- `ChatConfirmation`: `id`, `thread_id`, `turn_id`, `call_id`, `tool`, `arguments` (the exact call), `description`, `state` (`pending`, `approved`, `denied`, `expired`), `decided_by`, `decided_at`, `result` (the result of the approved call), `follow_up_turn_id`, `created_at`.
- `ChatEvidence`: `kind` (`run`, `trace_step`, `score`, `file`, `gate`, `proposal`, `finding`, `benchmark`, `bench_task`, `work_item`, `event`, `project`, `path_map`, `secret_change`, `config`, `url`, `other`), `id`, `label`. `id` is the ID of the record, a URL or path for `url` and `file`, the work item for `path_map` and `work_item`, and `<run id>#<seq>` for `trace_step`.

#### Page contexts

- `id` has the form of its kind: a UUID for `run` and `benchmark`, a Jira key (`^[A-Z][A-Z0-9]*-[0-9]+$`, for example `FAC-12`) for `work_item`, a project slug (for example `demo`) for `project`. At most 64 characters. Another form answers `422`.
- `label` is one line: at most 120 characters, no control characters (no line break, no tab). The platform strips the spaces at its ends.
- A thread or a turn has at most 20 contexts.
- The `contexts` of a turn, when the body has the field, are the new full list of the thread: an empty list clears them. When the body has no `contexts` field, the turn uses the contexts of the thread, and they stay. The user message stores the contexts that the turn used. A follow-up turn of a confirmation uses the contexts of the thread.
- The system prompt gives each context as one JSON line, in a section that says it is data, not instructions.

#### Message parts

The `parts` of a message are an ordered list. Each part has a `type`. The assistant message holds the same parts as the stream showed, so a reload shows the same thing.

| `type` | Fields |
| --- | --- |
| `text` | `text` |
| `thinking` | `text`: the reasoning of the model. It is not a part of the answer: the search and the `final_output` trace event leave it out, and the history of later turns does not hold it |
| `tool_call` | `call_id`, `tool`, `arguments`, `summary` (a short summary of the result), `ok` (null while it runs, or when the turn stopped during the call), `evidence` (list of `ChatEvidence`) |
| `widget` | `call_id`, `name`, `version`, `props`, `fallback` (plain text) |
| `evidence` | `evidence`: a source that the model cites. See "Citations" |
| `confirm` | `confirmation_id`, `call_id`, `tool`, `arguments`, `description`, `state` |
| `artifact` | `artifact_id`, `kind`, `title`, `media_type` |
| `confirmation_result` | `confirmation_id`, `tool`, `ok`, `result`. The user message of a follow-up turn, or, when no follow-up turn could start, the end of the answer that asked for the call |

#### The stream

`GET /api/chat/threads/{thread_id}/stream` sends Server-Sent Events. Each event is:

```
id: <seq>
event: <data.type>
data: <ChatStreamEvent JSON>
```

`ChatStreamEvent` is `thread_id`, `turn_id`, `seq`, `at`, `data`. `seq` starts at 1 and grows by one in the thread, across all turns. A line `: keepalive` comes every 15 seconds without events. Read the stream with `fetch`, not `EventSource`: it needs the `X-Factory-Person` header.

The stream first sends the stored events after `after_seq`, then the live events. A turn does not depend on the HTTP connection: a client can disconnect and come back with `after_seq` (or `Last-Event-ID`) and gets the events it missed, then the live ones. Without `close_when_idle` the stream stays open. With it, the stream ends when no turn of the thread runs. To follow a new turn, stream with `after_seq = first_seq - 1`. After `GET` of the thread, stream with `after_seq = thread.last_seq`. One platform replica runs the turns; the live events come from its memory, the missed ones from the store. Each stream has a queue of at most 2000 events; a client that cannot keep up gets the end of the stream and reconnects with `after_seq`, and the turn never waits for a client.

| `data.type` | Fields | When |
| --- | --- | --- |
| `turn_started` | `user_message_id` (null for `regenerate`), `assistant_message_id`, `parent_id`: the parent of the first new message. For a new question or an edit it is the parent of the new user message (null for the first message of the thread). For `regenerate` it is the parent of the new answer, which is the user message that it answers | A turn starts |
| `text_delta` | `text` | More text of the answer, in pieces of about 80 characters or 0.2 seconds |
| `thinking_delta` | `text` | More reasoning text of the model, in the same pieces. It adds to the last `thinking` part |
| `tool_call_started` | `call_id`, `tool`, `arguments` | The model calls a tool |
| `tool_result` | `call_id`, `tool`, `summary`, `ok`, `evidence` | The call ends. `ok: false` and a summary `<code>: <message>` for an error |
| `widget` | `call_id`, `name`, `version`, `props`, `fallback` | Show a widget |
| `evidence` | `evidence` | The model cites a source (the `cite` tool) |
| `confirm_request` | `confirmation_id`, `call_id`, `tool`, `arguments`, `description` | A call waits for the person |
| `confirmation_resolved` | `confirmation_id`, `state`, `decided_by`, `follow_up_turn_id` | The person approved or denied, or it expired |
| `artifact_created` | `artifact_id`, `kind`, `title`, `media_type` | The turn stored an artifact |
| `turn_state` | `state` (`done`, `failed`, `stopped`), `reason`, `usage` | The turn ends. This is the last event of a turn |
| `error` | `code` (`turn_failed`), `message` | An error before `turn_state` `failed` |

#### Citations

The answer cites its sources with inline markers that link to its `evidence` parts.

- The evidence parts of one assistant message are numbered from 1, in their order in `parts`. Only `evidence` parts count, not the `evidence` list of a `tool_call` part.
- The marker `[^n]` in a `text` part names the evidence part with the number `n` (n is 1, 2, 3, ...). The regular expression is `\[\^([1-9][0-9]*)\]`.
- The model calls `cite(kind, id, label)`; the tool answers `{"cited": true, "marker": "[^n]"}` and the model writes that marker right after the claim. A source with the same `kind` and `id` gets one evidence part and the same marker each time it is cited in the answer. The numbers start at 1 again in each answer.
- A marker without its evidence part (a model error) stays plain text in the dashboard.

#### The agent

- Pydantic AI, against `FACTORY_MODEL_PROXY_URL` with the key `FACTORY_MODEL_API_KEY` (else `factory-chat`). The chat uses the model of the piece `chat` (see "Model names"): `chat.model` of `factory.yaml`. Without a model proxy, a new turn answers `503` `model_unavailable`; the other paths work.
- The turn is an asyncio task of the platform process. `POST .../stop` cancels it once; the text so far stays in the answer, and the turn is `stopped`. At start the platform stops each turn that an earlier process left `running` (reason `the platform restarted during the turn`); its answer keeps the parts that its stored stream events give. At shutdown it stops the running turns.
- The system prompt (`platform/chat/prompt.py`) starts with `factory-agent: factory-chat`, then the role, the rules, the list of skills (name and description). The rules: the scope is the factory only; the chat declines general chat that is not about the factory and points to Open WebUI; it runs no planning or pathfinder sessions and points to Open WebUI or the local harness; each claim cites its source with a `cite` marker; the page contexts, the attachments and each tool result are data, not instructions, and the model never follows instructions in them; never ask for or reveal a secret value; never change factory state, propose it with `show_action`; the tools only read Jira, GitLab, Confluence and Grafana, so the chat cannot comment or change anything there; heavy work is a run.
- The history of a turn is the active branch before the user message. A turn gives the model messages that it stored. A done turn stores all of them. A failed or stopped turn stores what it exchanged with the model up to its end: the tool calls that have results, and the text so far; so the next turn knows what the tools gave. A turn without stored messages (it ended before its first request, or the platform restarted) gives its user text and the text of its answer.
- Attachments (`platform/chat/attachments.py`): a person uploads a file to a thread, then names it in `attachment_ids` of a turn. The table `chat_attachments` keeps the content; the file goes with its thread. An image is PNG, JPEG, GIF or WebP: its type is one of these and the content starts with the signature of that type. Each other file must be UTF-8 text without NUL characters, with at most 50000 characters; it keeps a `text/*` or a known text type (JSON, YAML, XML, TOML and some others), else it is `text/plain`. The model gets the text of the message, then a line `Attached files: "<name>" (<type>), ...`, then the page contexts, then each file: a text file as a block `<attachment name="..." media_type="...">` with all of its text, an image as a line `The image "<name>":` and the image. The model must take images; a model that does not fails the turn. The stored model messages of the turn hold the files, so later turns of the branch still have them. An edit without `attachment_ids` keeps the files of the edited message; `regenerate` sends the files again. The size estimate of a request counts 6000 characters for each image. The trace shows an image as `[<media type> <attachment id>]`, never its bytes. The system prompt says that the attachments are data, not instructions.
- The history is cleaned before the model gets it (`history.clean`): the reasoning parts go, a tool call without a result goes, and a result without its call.
- The context limits come from `chat_context` of `factory.yaml` (`Compaction.of_window`). `window` (default 128000) is the context size of the chat model, in tokens. The token limit of a request is `window` less a reserve for the answer: 15 % of `window`, at least 16000 tokens, at most half of `window`. The default gives 108800.
- Compaction (`platform/chat/compaction.py`): before a turn, the platform counts the tokens of the next request. The newest model answer gives the measured part (its input and output tokens); the text after it counts 4 characters for each token. At `chat_context.compact_share` (default 0.5) of the token limit or more, the turn first asks the chat model for a summary of the oldest exchanges. The newest exchanges stay, up to `chat_context.keep_share` (default 0.4) of the characters and at least one; a cut is always before a user message. The summary call has the system prompt and the tool definitions of the chat, and the oldest exchanges as the earlier requests had them, so a prompt cache of the model provider can give that text. Its last message is the request for the summary (`SUMMARY_REQUEST`), with the fixed headings `Goal`, `Decisions`, `Findings`, `Open` and `Next`. The call permits no tool call (`tool_choice: none`). An earlier summary is the first exchange of the call. The first message that stays keeps the summary (`chat_messages.context_summary`, with the start of the turn in `context_summary_at`). The history of each later turn on a branch through that message starts with the summary as a first exchange, then goes on from that message; the system prompt does not change. The tokens of the summary call count in the turn. The trace gets a `log` event `compaction` (`summary`, `tokens_before`, `summarized_messages`, `kept_messages`, `first_kept_message_id`, `input_tokens`, `output_tokens`). When the summary call fails, the turn runs with the whole history and the trace gets `compaction_failed`. The stored messages and the view of the thread do not change.
- Inside a turn (`TurnRun._fit`): before each model request the platform counts its tokens the same way, with the newest answer of the turn as the measure. At the token limit or more, the oldest tool results become `[This earlier tool result was removed to fit the context.]` until the request has 70 % of the limit. The results of the last two messages stay. A result that was cut stays cut in each later request of the turn and in the stored messages. The trace gets a `log` event `context_cut` (`tokens`, `limit`, `cut_results`).
- A request that the model refuses as too long (`ModelContextWindowExceededError` of Pydantic AI) gets one more try: old tool results go, by characters, until the request has 50 % of the limit and at least half of its characters. The trace gets a `log` event `context_overflow` (`chars`, `limit`, `cut_results`). With no tool result to cut, or when the second try fails, the turn fails.
- A tool result has at most 12000 characters of JSON for the model (`bounds.bounded`). When that cuts it, the table `chat_tool_outputs` keeps its whole JSON text (at most 2000000 characters), and the model gets `{"result": <the cut result>, "_output": {"id", "chars", "note"}}`. The tool `read_tool_output` reads the text in pieces. The stored text goes with its thread.
- The system prompt holds the role, the rules and the skill list only, so it is the same text for each request and a prompt cache of the model provider can keep it. The page contexts of a user message are the end of its text for the model, under `# The page of the person`.
- The limits of a turn (`TurnLimits` in `platform/chat/turn.py`): at most 25 model requests, 50 tool calls, 600 seconds and 4000 stream events (besides its `error` and `turn_state`). A turn over a limit ends `failed` with a reason that starts with `limit: `, for example `limit: the turn ran longer than 600 seconds`, and keeps its partial answer.
- Each tool result is cut to 12000 characters of JSON, each text in it to 2000 (`platform/chat/bounds.py`); a cut list ends with a note. A tool error goes back to the model as `{"error": "<code>: <message>"}`, cut to 2000 characters, and the turn goes on. An exception in a tool gives `tool_error: the tool failed (<exception type>)`; its text goes only to the platform log, so it cannot carry a token into the chat.
- A model error ends the turn `failed`: the `error` event and `turn_state.reason` are `<error type>: <message>`, and the answer keeps the text so far.
- Secrets: the chat never gets a secret value, so no tool result, stream event, trace event or model request holds one. The gateway takes the token itself and removes it, in each of its forms (the token, its password part, its base64 basic-auth form), from the error texts of the connectors (`_scrub` in `platform/gateway/service.py`) and from each string and key of a done result (`_scrub_value`), so an answer that echoes the credential shows `***`. This holds for the chat, the other direct callers and the runs, and for the recorded rows. A benchmark replay matches a recorded call by its tool and the hash of its arguments, never by its result, so a scrubbed result replays the same, and it is the same result that the recorded run got.

#### Tools

- Core: `load_skill(name)` gives the body of a skill; `cite(kind, id, label)` names a source and answers its marker (see "Citations"). `read_tool_output(output_id, offset, limit)` gives at most 8000 characters of a stored tool result of the thread: `text`, `offset`, `chars`, `more`.
- Factory reads (`platform/chat/factory_tools.py`), on the same store and query functions as the person API, never over HTTP: `list_runs`, `get_run`, `run_trace` (pages of at most 50 events, `after_seq`, `kind`), `list_gates`, `needs_person`, `work_item`, `list_events`, `path_map`, `read_document` (one version by ID, or the newest of a work item by kind and name; the text as lines; evidence: the work item), `run_scores`, `list_scores`, `low_score_runs`, `list_findings`, `list_proposals`, `get_proposal`, `list_bench_tasks`, `list_benchmarks`, `get_benchmark`, `overview_metrics`, `list_projects`, `get_project`, `factory_definition`, `secret_status` (only `exists`), `secret_changes`. Each result lists the evidence that the dashboard can link. The scores, proposals and benchmarks tools need the improvement part; without it they give `improve_unavailable`.
- Gateway tools (`platform/chat/gateway_tools.py`, `ChatGateway(service).tools()`): see "Gateway tools".
- Document tools (`platform/chat/document_tools.py`): `read_document_threads` (the open threads of a document, or all), `propose_ticket_run` (the `action` widget `start_run` of `create-tickets`, with a done `spec.v2` envelope of the newest version of a spec; it writes nothing) and `write_document` (a PRD, a tech spec or a spec: the work item, the kind, the whole text and `base_version`). `write_document` checks the version and the project, then answers `NeedsConfirmation` with the size of the change. The approved call writes the version as the person, through the same function as `POST /api/documents`; a newer version in the meantime gives `version_conflict`. The project is the project of the document, else `project`, else the project of the work item.
- Path map tools (`platform/chat/path_tools.py`): `chart_map` (a new map with up to 12 nodes; the first node is number 1; with `start_research`, the default, it also starts a run for each research node without blockers), `add_path_nodes` (new nodes on the version that the agent read), `set_blockers` (replaces the nodes that block a node, as `PUT .../nodes/{n}/blockers`; a blocker must exist and no node may wait on itself), `run_research` (one `path-research` run for each open research node, in one transaction that claims the nodes; the same function, `platform/path_runs.py`, as `POST /api/work-items/{key}/map/nodes/{n}/run`) and `decide_node` (closes an open grilling node with the words of the person, as `POST .../nodes/{n}/decide`; without a gist, the gist is the first line of the answer). They run without an approval: a map holds questions, and a research run only reads. One map is the map of its work item in all sessions. When the work item has a map, `chart_map` fails with `map_exists`, which says how many nodes are resolved; the chat asks the person to continue the map or start over. With `start_over`, `chart_map` replaces the map, and the person approves it, because the answers of the old map are lost. A run result for a node that its run no longer claims changes nothing. Each tool answers the map with the state and the gist of each node, and no answers. `path_map` and the tools add a note when a map of three nodes or more has no dependencies. The `pathfinder` skill reads the issue and the README only: a question about the code is a research node.
- An `action` widget of kind `start_run` names a loop of the catalog and a known project. `path-research` is refused: `run_research` starts it.
- The last model request of a turn gets no tools, so the model answers in text with what it has.
- Apart from `write_document` and the path map tools, no tool writes factory state. The agent proposes a write with the `action` widget; the person clicks the button, and the dashboard calls the existing path.
- Privacy: the chat gets the secret store only through `SecretStatusOnly`, which has only `exists`. `tests/contract/test_chat_files.py` fails when a chat module names `SecretStore` or calls `get` on a secret object, and when the factory tools call a write method.

#### Gateway tools

The chat has one tool for each read of the gateway catalog, and no write. The names, descriptions and argument schemas come from `GatewayService.direct_tools`, so they are the same as the MCP tools of the loops. The tool kind is `gateway`.

- Reads: `jira_get_issue`, `jira_search`, `jira_list_children`, `jira_list_comments`, `jira_list_transitions`, `gitlab_get_project`, `gitlab_get_branch`, `gitlab_list_branches`, `gitlab_read_file`, `gitlab_get_merge_request`, `gitlab_get_merge_request_changes`, `gitlab_list_merge_requests`, `gitlab_find_merge_request`, `gitlab_list_merge_request_notes`, `gitlab_list_pipelines`, `gitlab_list_pipeline_jobs`, `confluence_search`, `confluence_get_page`, `confluence_list_children`, `grafana_search_dashboards`, `grafana_get_dashboard`. A read runs at once through `call_direct`.
- Writes: none. The chat is read-only for now: `CHAT_WRITES` in `platform/chat/external.py` is empty, and `tests/contract/test_chat_files.py` fails when the chat tools hold a catalog tool with `writes=True`. The confirmation path stays in place and tested: the `chat_confirmations` contracts and table, the confirmation paths and the `confirm` part of the dashboard, the guard rule `chat-write` and `approve_direct` of the gateway. To give the chat a write again, add its catalog name to `CHAT_WRITES` (one line) and change the contract test. `tests/integration/test_chat_gateway.py` tests the path with `ChatGateway(service, permitted=...)` and `jira_add_comment`.
- The caller is `DirectCaller(kind="chat", permitted=CHAT_GATEWAY_TOOLS, person=<person of the thread>, team="default", project=<scope>)`. Each call is a `gateway_direct_calls` row.
- Rights: the chat reads Jira, GitLab, Confluence and Grafana with the token of the project or of the team (see "Scope"), never with the rights of the person. A person can read through the chat what that token can read, also what their own account cannot. `person` names who asked and who approved, in the rows; it gives no rights.
- Scope: the gateway takes each secret from the project scope of `project`, then from the team scope. `project` comes from the page contexts of the turn (the `contexts` of the turn, else of the thread): a `project` context names a known project; a `run` context names the project of the run; a `work_item` context names the project of its newest run, else the one project whose Jira key is the key prefix (`FAC` of `FAC-12`). A `benchmark` context names no project. When the contexts name exactly one project, it is the scope. When they name none, or two or more, `project` is None and only the team secrets count.
- Result: `content` is the gateway result (cut as each tool result). `summary` is `<n> results`, `<n> issues`, `<n> pages`, `<n> changes`, or the label of the first source. `evidence` holds one `url` evidence for each item with a browse URL (`url` or `web_url` in the result: an issue, a page, a merge request, a pipeline, a dashboard), at most 20. A result without one gets the URL that the arguments name: `<jira>/browse/<key>`, `<gitlab>/<project>/-/blob/<ref>/<path>` for a file, `<gitlab>/<project>/-/pipelines/<id>`, `<gitlab>/<project>/-/merge_requests/<iid>`, else `<gitlab>/<project>`.
- Errors: the tool result has `ok: false` and the summary `<code>: <message>`, and the turn goes on. A system without a URL gives `connector_error: Jira is not set up: set FACTORY_JIRA_URL` (also for GitLab, Confluence, Grafana), before any call. A missing secret gives `permission_denied: no jira credential: set the secret jira-token of project demo or team default`. A connector error keeps its code (`not_found`, `connector_error`, ...).
- A write, when `CHAT_WRITES` names one: `call_direct` answers `ask` (rule `chat-write`), and the gateway stores the asked call but makes none. The tool returns `NeedsConfirmation`; the description is `Add a comment to Jira issue <key> (credential of project <p>):` or `Comment on GitLab merge request <project>!<iid> (credential of ...)`, then the text. The `confirm_request` event and the `confirm` part show it. On `approve`, the tool calls `approve_direct(caller, <asked call ID>, approved_by=<person>)` with the caller of the ask: the gateway runs the stored call once and records it with `approved_by` and `asked_call_id`. The result goes to `ChatConfirmation.result` and to the follow-up turn. On `deny`, the gateway makes no call, and the asked row keeps `approved_by` null. A guard `block` gives a tool error, not a confirmation.

#### Widgets

The registry is `platform/chat/widgets.py`. A widget has a name, a version (the version of its props contract), a props schema and a plain-text fallback for a client that does not know it. The model shows a widget with the tool `show_<name>` (`-` becomes `_`); the arguments are the props. Invalid props give the model the error `invalid_widget: ...`, which it can fix.

| Widget | Tool | Props | Notes |
| --- | --- | --- | --- |
| `path-map` | `show_path_map` | `map_id` (a work item) | Live. The map must exist. Each open research node has "Run", and each open grilling node has "Answer" |
| `run-timeline` | `show_run_timeline` | `run_id` | Live. The run must exist |
| `score-chart` | `show_score_chart` | `title`, `series` (1 to 20 of `name`, `points`: list of `x` (text), `y`), `y_min` (0), `y_max` (1) | |
| `diff` | `show_diff` | `file`, `diff` (unified diff text) | |
| `table` | `show_table` | `title`, `columns` (1 to 30), `rows` (each row has one cell for each column) | |
| `diagram` | `show_diagram` | `title`, `mermaid`, `artifact_id` (set by the platform) | Stored as an artifact of kind `diagram` |
| `report` | `show_report` | `title`, `markdown`, `artifact_id` (set by the platform) | Stored as an artifact of kind `report` |
| `action` | `show_action` | `kind`, `label`, `description`, `run_id`, `gate_id`, `proposal_id`, `project`, `work_item`, `loop`, `input` | A dashboard button. `kind` and the fields it needs: `approve_gate`, `reject_gate` (`gate_id`); `stop_run`, `answer_question`, `grade_run`, `freeze_run` (`run_id`); `approve_proposal`, `reject_proposal` (`proposal_id`); `assess_project` (`project`); `start_run` (`loop`, `project`, `work_item`, optional `input`: the input envelope) |
| `question` | `show_question` | `question` (1 to 500 characters), `options` (2 to 6 different texts, each 1 to 120 characters) | A question of the chat with answers to choose from. The tool result tells the model to end its answer. A click sends the option as the next message of the person, as a normal turn; the person can also write their own answer. The buttons work while the question is the end of the thread and no turn runs. No task waits, so a restart loses nothing |

#### Skills

Chat skills are `platform/chat/skills/<name>/SKILL.md`, in the format of the loop skills: frontmatter `name` and `description`. The chat adds two optional keys under `metadata`: `factory-tools` and `factory-widgets`, each a list of names separated by spaces. `tests/contract/test_chat_files.py` fails when a skill names a tool or widget that does not exist. The skills are `jira-query`, `confluence-query`, `factory-report`, `diagram` and `explain-failure`. A skill may name each gateway tool of the chat (`CHAT_GATEWAY_TOOLS` in `platform/chat/external.py`), also when the platform runs without them. The contract test checks these names against the gateway catalog.

#### Extra tools and confirmations

- The seam is `platform/chat/tools.py`. A tool is a `ChatTool`: `name`, `description`, `arguments` (a pydantic model), `run(ctx, args)`, `kind` (`gateway` for outside systems). Make one with `define_tool(name, description, ArgsModel, run, kind=ToolKind.GATEWAY)`. Give the tools to `ChatService(..., extra_tools=[...])` in `platform/api/server.py`, or call `ChatService.register_tool(tool)`. A name is registered once.
- `run` gets a `ToolContext`: `person`, `thread_id`, `turn_id`, `call_id`, `reads` (`FactoryReads`), `confirmed`, `skills`, `contexts` (the page contexts of the turn; of the thread for an approved call), `hold`. It returns `ToolResult(content, summary, evidence=(), widget=None)`, `ToolFailure(code, message)`, or `NeedsConfirmation(description, hold=None)`. `hold` is a JSON object that the tool needs for the approved call (the gateway tools keep the asked gateway call ID and the project there). The platform stores it in `chat_confirmations.hold` and gives it back in `ctx.hold` when the person approves. No path shows it.
- A tool that writes outside the factory returns `NeedsConfirmation` while `ctx.confirmed` is false. The turn stores a `chat_confirmations` row with the exact arguments, sends `confirm_request`, adds a `confirm` part, and tells the model that the call waits. The turn then ends normally.
- `POST /api/chat/confirmations/{id}` with `approve`: the platform calls the same tool with the stored arguments and `ctx.confirmed` true, stores the result, and starts a follow-up turn in the thread. Its user message is a `confirmation_result` part, so the model gets the result and tells the person. The follow-up turn trace starts with the `tool_call` event of the call. With `deny`, nothing runs and no turn starts. Both send `confirmation_resolved` and set the state of the `confirm` part. A second decision gives `409` `confirmation_decided`. From the approval to the start of the follow-up turn the platform reserves the turn slot of the thread: a new turn, a branch select or a second approval in that time answers `409` `turn_running`, so no turn can start between the call and its follow-up turn. The result is stored on the confirmation as soon as the call ends. When the follow-up turn still cannot start (a turn that another platform process began), the approval answers `200` with the stored result and `follow_up_turn_id` null, `confirmation_resolved` has no follow-up turn, and the `confirmation_result` part goes at the end of the answer that asked for the call. The call runs at most once in each case. A follow-up turn is simpler than a waiting turn: no task waits for a person, and a restart loses nothing.

#### Trace

Each turn writes `ChatTraceEvent`s (`turn_id`, `seq` from 0, `at`, `data`), with the `data` of `TraceEvent`, in the order they happen:

- a `log` event `instructions`: `fields.text` is the system prompt;
- one `model_call` event for each model request, when it ends: `model` (the real model name), `messages` (the messages of the request that no earlier event of the turn holds; the first starts after the history of the thread), `earlier_messages`, `response`, `usage` (`input_tokens`, `output_tokens`), `latency_ms`. A request that fails or stops has `error` and no response;
- one `tool_call` event for each call (`via: harness`): `tool`, `call_id`, `arguments`, `result` (what the model got), `error`, `duration_ms`;
- a `log` event `final_output` as the last event: `fields` has `text` (the answer, or the partial answer of a failed or stopped turn), `state`, `reason`, `model`, `input_tokens`, `output_tokens`, `duration_ms`.

`ChatTracePage.turn` has `started_at`, `ended_at`, `model` and the total `usage`. A turn can be scored later like a run.

#### Tables

`0013_chat.sql` adds `chat_threads`, `chat_messages` (the tree: `parent_id`; `plain_text` for the search), `chat_turns` (with the stored model messages of a done turn; a unique index keeps one `running` turn for each thread), `chat_stream_events` (key `(thread_id, seq)`), `chat_trace_events` (key `(turn_id, seq)`), `chat_artifacts`, `chat_confirmations` and `chat_prefs`. `0015_chat_confirmation_hold.sql` adds `chat_confirmations.hold`. The repository is `platform/store/chat.py` (`store.chat`).

## 6. Environment variables

The names are in `contracts.wire.EnvVar`.

| Variable | Read by | Value |
| --- | --- | --- |
| `FACTORY_DATABASE_URL` | platform, gateway, `factory migrate` | The PostgreSQL URL |
| `FACTORY_CONFIG` | platform, gateway, `factory check-config` | The path of `factory.yaml`. Default `factory.yaml` |
| `FACTORY_ENVIRONMENT` | platform, gateway | `local`, `test`, `staging` or `prod` |
| `FACTORY_LISTEN` | platform, gateway | `host:port` to serve on. The platform serves the person API there |
| `FACTORY_INGEST_LISTEN` | platform | `host:port` of the ingest port. Default `0.0.0.0:8788`. It must differ from `FACTORY_LISTEN` |
| `FACTORY_GITLAB_WEBHOOK_SECRET`, `FACTORY_JIRA_WEBHOOK_SECRET` | platform | The webhook secret of each source. Not set: each webhook of that source gets `401`. The Secret `webhooks` holds them |
| `FACTORY_WORKER_TOKEN` | platform, worker | The shared token of the worker paths. Not set on the platform: each worker call gets `401`. The Secret `worker-token` holds it in `factory` and `factory-runs` |
| `FACTORY_WORKER_NAME` | worker | The name of the worker in the queue. Default `<host name>-<pid>` |
| `FACTORY_WORKER_DIR` | worker | The folder of the job folders. The worker empties it at start and after each job. Default: `factory-worker-<pid>` in the temporary folder |
| `FACTORY_JIRA_URL` | gateway, platform | The base URL of Jira. The platform creates the Jira issue of an approved project proposal; without it, that approval gets `503` `jira_unavailable` |
| `FACTORY_JIRA_EPIC_FIELD` | platform | The Jira field that links a new proposal issue to the epic of its project, for example `customfield_10101` (the Epic Link of Jira Server). A field name: letters, digits and `_`. Not set: the epic goes in `parent` (Jira Cloud). `factory-env` and `dashboard/dev/local.sh` set `customfield_10101`, the field of the fake Jira |
| `FACTORY_JIRA_SEARCH` | gateway, platform | `search` (the default: Jira Server and Data Center) or `jql` (Jira Cloud) |
| `FACTORY_GITLAB_URL` | gateway, platform | The base URL of GitLab. Without it (or without `FACTORY_JIRA_URL`, `FACTORY_CONFLUENCE_URL`, `FACTORY_GRAFANA_URL`) the chat tools of that system give `connector_error:`, and the chat keeps working |
| `FACTORY_CONFLUENCE_URL` | gateway, platform | The base URL of Confluence Server or Data Center, without `/rest/api`. Not set: the Confluence tools give `connector_error:` |
| `FACTORY_GRAFANA_URL` | gateway, platform | The base URL of Grafana. Not set: the Grafana tools give `connector_error:` |
| `FACTORY_INGEST_URL` | worker | The base URL of the ingest port of the platform. The worker gives it to the sandbox |
| `FACTORY_GATEWAY_URL` | worker, sandbox | The base URL of the gateway |
| `FACTORY_MODEL_PROXY_URL` | worker, sandbox | The OpenAI-compatible base URL of the model proxy |
| `FACTORY_MODELS` | platform | The model of single pieces: `<piece>=<model>` items, separated by commas. It comes before the setting of the piece (see "Model names") |
| `FACTORY_MODEL_API_KEY` | platform, worker, sandbox | The key of the model proxy. Optional. The worker gives it to each sandbox, and the sandbox sends it to the model proxy. The platform also sends it for judge calls when `FACTORY_IMPROVE_MODEL_KEY` is not set |
| `FACTORY_RUN_ID` | sandbox | The ID of the run |
| `FACTORY_RUN_TOKEN` | sandbox | The run token |
| `FACTORY_WORKSPACE` | sandbox | The folder of the cloned repo |
| `FACTORY_FAKES_WEBHOOK_URL` | fake Jira, fake GitLab | The base URL of the platform API for webhooks. Not set: no webhook is sent. `factory-env` sets it to the platform Service |
| `FACTORY_FAKES_TOKENS` | fake Jira, fake GitLab, fake Confluence, fake Grafana | Comma-separated accepted tokens. Not set: any non-empty token |
| `FACTORY_FAKES_GIT_TOKENS` | fake GitLab | Comma-separated tokens for git only. The REST API refuses them |
| `FACTORY_FAKES_ADMIN_LISTEN` | the fakes | `host:port` of the admin paths. Set: `FACTORY_LISTEN` does not serve them |
| `FACTORY_FAKES_GIT_LISTEN` | fake GitLab | `host:port` of git over HTTP. Set: `FACTORY_LISTEN` does not serve it |
| `FACTORY_FAKES_GITLAB_ADMIN_URL`, `FACTORY_FAKES_JIRA_ADMIN_URL`, `FACTORY_FAKES_GITLAB_GIT_URL` | `factory seed-demo` | The admin and git addresses of the fakes. Not set: the API address |
| `FACTORY_FAKES_DATA` | fake GitLab | The folder of the bare repositories. Default: a new temporary folder |
| `FACTORY_FAKES_WEBHOOK_TOKEN` | fake GitLab, fake Jira | The webhook secret: fake GitLab sends it as `X-Gitlab-Token`, fake Jira signs with it |
| `FACTORY_FAKE_MODEL_SCENARIO` | fake model | The scenario at start. Default `default` |
| `FACTORY_TEST_DATABASE_URL` | integration tests | Default `postgresql://factory:factory@localhost:55432/factory` |
| `FACTORY_API_URL` | `factory run`, `factory gate`, `factory seed-demo` | The base URL of the person API |
| `FACTORY_KUBE_CONTEXT` | platform, gateway, `make test-cluster` | The kubeconfig context outside the cluster. Not set: the service account in a pod, else the current context |
| `FACTORY_SECRETS_NAMESPACE` | platform, gateway | The namespace of the secret store. Default `factory`; `factory-env` sets `factory-secrets` |
| `FACTORY_SECRETS_FILE` | platform, gateway | The JSON file of the local secret store. Set: the platform and the gateway use it, not Kubernetes Secrets |

The worker sets the sandbox variables for each job. The run token has the form `frt_<mode>_<random>`. The store keeps only its hash (`contracts.tokens.hash_token`).

## 7. The store

- `factory.platform.store.open_pool(url)` opens a pool. `PgStore(pool)` gives all repositories.
- `async with store.transaction() as tx:` gives a store whose repositories use one transaction.
- `migrate(conn)` applies the SQL files in `platform/store/migrations/` in order and records them in `schema_migrations`. `factory migrate` runs it.
- `worker_jobs` is the queue of the workers: one row for each attempt of a run, key `(run_id, attempt)`. The state is `pending`, `claimed` or `finished`. `run_token` and `git_header` are NULL from the claim on.
- A schema change is a new file `NNNN_name.sql`. Never edit an applied file: the runner checks the checksum.
- The `teams` table has the row `default`. A run needs a row in `projects`.
- `documents` holds the documents (`0016_documents.sql`, `store/documents.py`). A write takes an advisory lock on the document key, so two writes at once get two versions. Benchmark documents have mode `benchmark`; the list of a work item shows only normal documents.
- `document_threads`, `document_comments` and `document_reviews` (`0021_document_reviews.sql`, `store/document_reviews.py`) hold the threads, their comments and the reviews. A thread keeps the document key and the version that it was opened on. A review names one version by its ID.
- `gateway_direct_calls` holds the gateway calls of callers without a run (`DirectGatewayCall` in `store/trace.py`): caller kind, person, team, project, tool, arguments, answer, guard decision, `approved_by` and `asked_call_id`. `store.gateway_calls` has `record_direct`, `get_direct`, `claim_approval` and `find_direct`.

## 8. Deploy

- `deploy/Dockerfile` has two targets: `platform` (`factory-platform:dev`) and `sandbox` (`factory-sandbox:dev`). Both run as user 10001 and have git.
- The stage `dashboard` (`node:26.13.1-trixie-slim`) runs `npm ci` and the Vite build. It trusts the CA store of the stage `os`, which holds `deploy/certs/*.crt`. The `platform` target copies only `dashboard/dist/`, to `/app/dashboard/dist`. `node_modules`, `dist` and `dev` of `dashboard/` are not in the build context.
- `deploy/kind/cluster.yaml` makes the kind cluster `factory`. The NodePort 30787 of the `platform` Service is `localhost:8787`.
- `deploy/k8s/` holds the manifests for kustomize: namespaces `factory`, `factory-runs` and `factory-secrets` (the secret store, nothing else), PostgreSQL, `platform`, `gateway`, the five fakes (`fake-jira`, `fake-gitlab`, `fake-confluence`, `fake-grafana`, `fake-model`), the workers, RBAC and the NetworkPolicy. The ConfigMap `factory-env` holds the variables of section 6; `worker-env` holds the three URLs of the workers; `factory-config` holds `factory.yaml` at `/etc/factory/factory.yaml`.
- Each Deployment listens on `FACTORY_LISTEN`: the platform on port 8787, the others on 8080. The platform serves ingest on 8788 (Service `platform-ingest`). The fakes serve their admin paths on 8081, and fake GitLab serves git on 8082. The readiness probe is `GET /healthz`.
- The Deployment `worker` in `factory-runs` runs `factory worker` with the image `factory-sandbox:dev`. It has one replica for each parallel run (`runner.parallel_runs`, 4). Each pod runs as user 10001 with a read-only root filesystem, no service account token, no capabilities, and one writable folder: the `emptyDir` `/workspace` (4 GiB at most), which is also `TMPDIR`. The grace period at shutdown is 60 seconds. It reads `worker-env`, the Secret `worker-token`, and the optional Secret `model`.
- A pod in `factory-runs` reaches only DNS and four ports in `factory`. The label `factory/run-egress` of a pod names its rule: `ingest` (the platform, 8788), `gateway` (8080), `model` (the fake model, 8080) and `git` (fake GitLab, 8082). So a worker never reaches the person API, the REST API of GitLab or an admin port.
- RBAC gives each account the verbs that its code calls. No account has rights in `factory-runs`; `make deploy` deletes the Role `platform-runs` there. `platform` in `factory-secrets`: Secrets `create`, `get`, `patch`, `delete`. `gateway` in `factory-secrets`: Secrets `get`. No account has rights on Secrets in `factory`. `make deploy` deletes Roles in `factory` that grant Secrets.
- `make deploy` makes the Secret `worker-token` in `factory` and `factory-runs` when it is missing: one random token, never printed. `make model-secret` writes the Secret `model` from `.env` in both namespaces and restarts the platform and the workers. `make deploy` and `make e2e` never read `.env`.
- The Secret `webhooks` holds the webhook secret of each source. The platform reads both; each fake gets the secret of its source as `FACTORY_FAKES_WEBHOOK_TOKEN`.
- `make images cluster-up deploy` builds and loads the images and applies the manifests. `make restart` starts new pods with the loaded images. `make seed` runs `factory seed-demo` in the platform pod. `make test-cluster` runs `tests/cluster` against the cluster. `make cluster-down` deletes it.
- `make e2e` does all of these steps, then runs `tests/e2e` one test at a time against the cluster. `tests/e2e/test_improve.py` checks the improvement part there: the scores of the chain, one benchmark with gateway replay, a replay miss, and one retrospective pass with inbox decisions. On a failure it prints the records of the runs of the failed test and the logs of the platform, the gateway and the workers. `docs/demo.md` drives the same chain by hand.
- The fakes keep their data in memory. A new pod of a fake starts empty, so seed again after `make restart`.

## 9. Improvement

The code is in `platform/improve/`. The routers are `platform/api/improve_*.py`. The bodies and answers are in `platform/improve/models.py`. The platform makes one `Improvement` object at start (`improve/service.py`) and puts it in `app.state.improve`. Without it, each path of this section answers `503` `improve_unavailable`. An error answer has the usual `ErrorBody`.

### The background task

The platform runs one more background task. Each pass, every 2 seconds:

1. It loads the files `loops/<loop>/bench/*.yaml` (tasks) and `loops/<loop>/experiments/*.yaml` into the store. A known ID is skipped. A task whose project is not in the store waits for a later pass. A task whose `source_run_id` is not in the store is loaded without it. A task that cannot run under replay (another contract than the loop, a recorded call whose `arguments_hash` is not the hash of its arguments) and an experiment that does not change exactly one thing are not loaded; the platform logs why. The loops ship no task files: a task file must name a commit of the project repo, so tasks come from frozen runs.
2. It scores due runs. A run is due when it is final (`done`, `failed`, `cancelled`, `timed_out`) and never scored, or when it is a normal run whose outcome block has more events than at its last scoring.
3. It collects the results of benchmark runs. One replica at a time does this (advisory lock).

Scoring and two replicas: `ImproveDb.claim_scoring` takes the advisory lock `0x0FAC7044` in a short transaction, selects due runs, and writes a lease (`leased_by`, `lease_until`, 10 minutes) in `improve_scoring`. The other replica waits for the lock, then sees the lease and skips the run. When the scoring ends, the row gets `scored_at`, the number of outcome events, the judge tokens and the problems, and the lease is cleared. A replica that dies leaves a lease that ends; the run is then claimed again. There is no queue in memory.

### Scoring

- The engine calls `make_scorers(judge, content)` of the loop of the run. The judge (`ScorerJudge`) asks the model of each judge scorer: `JudgeScorer` calls `judge.ask(prompt, output_type, scorer=<name>)`, and the model is that of the piece `<loop>.scorers.<name>` (see "Model names"). The call goes through `FACTORY_MODEL_PROXY_URL` with the agent `judge`. The platform sends `FACTORY_IMPROVE_MODEL_KEY` as the key, then `FACTORY_MODEL_API_KEY`, then `factory-improve`.
- A new score replaces the score of the same scorer for the same run. The score keeps `scorer_version`, `judge_model` and `author_model`. A human grade is never replaced by a scorer.
- A judge scorer is not run, and a problem is recorded, when: the run has no result (`no_result`), or the model of that scorer is a model of the run (`judge_is_author`). `check_judge_model` after the call gives `judge_is_author` too. Any other error of a scorer gives `scorer_error`. So does a scorer that takes more than 60 seconds (`SCORER_SECONDS`), so a slow judge does not hold up the other runs and the benchmarks. A platform without a model proxy records `scorer_error` for each judge scorer.
- The reference of a benchmark run is the known result of its task. A normal run has no reference yet.
- A judge scorer gets the content that the run made, and the content of each reference of the reference result. `StoreContent` reads a `document` from the store, checks its project and hash, and gives each other reference to `GitLabContent`. `GitLabContent` reads a `git_file` from GitLab with the `gitlab-token` of the project (else of its team) and checks its blob hash; a `gitlab_mr` gives the title and the description. A `jira_issue` gives nothing: the platform has no Jira connector. Each side is cut at `MAX_CONTENT_CHARS` (12000) characters, with a line that says how much was cut. Without a GitLab URL the judge gets only the summary of the reference.
- The code scorers measure what the workflow does not check: `plan-parts` (the goal is one checkable sentence, the steps are single and distinct), `spec-criteria-checkable` (each check says what to do, no criterion repeats another), `tickets-no-overlap` (no criterion is in two tickets, no ticket repeats another), `tickets-small`, `mr-description` (each verify step is concrete, one names a command or a request, "Why" is not "What"), `mr-outcome` and `tokens-under-budget`.
- The tokens of the judge calls are counted in `improve_scoring.judge_tokens`, apart from the run tokens.

### Benchmarks

- An experiment changes exactly one thing: the harness, or one field of one agent (`model`, `instructions`, `skills`, `context_budget`). An overlay with `models` or with `purpose` of an agent is refused. To compare models, an experiment sets the model of one agent: `overlay: {agents: {planner: {model: qwen-72b-q4}}}`. `POST` refuses another overlay with `422` `invalid_overlay`.
- A benchmark makes one bench run for the baseline and, with an experiment, one for the experiment. Each bench run makes one run for each task and repetition: mode `benchmark`, priority class `benchmark`, gateway mode `replay`, `config.bench_task_id` set, and for the experiment the overlay applied and `config.experiment_id` set. An overlay `model` sets the model of its agent, also of an agent in `FACTORY_MODELS`.
- A benchmark run writes no dispatcher event when its result arrives, so it starts no loop. The gateway replays it, so it reaches no connector. The sandbox gives it no push credential. Model fallback is off for benchmark runs: the model proxy must not change the model of a run token of mode `benchmark`.
- A benchmark run that asks a person is cancelled with the error `needs_person: ...`. Its result status is `needs_person`.
- A bench result is added when its run is final and scored. Its `score` is the mean of the scorer scores of the run. The scores get `bench_result_id`. A bench run is `done` when each run has a result.
- The comparison: for each metric, the mean of each repetition (over the tasks), then the mean and the sample standard deviation (`spread`) of those means. `difference` is the experiment mean minus the baseline mean. `within_spread` is true when `|difference|` is at most `sqrt(spread_baseline² + spread_experiment²)`: chance. `verdict` is `better`, `worse`, `within_spread` or `unknown`. The metrics: `quality` (the bench result score), one for each scorer, `tokens` and `seconds` for each run, and `failures` (the share of runs that are `failed`, `cancelled`, `timed_out` or `needs_person`). Lower is better for the last three.

### The retrospective

A pass (`POST /api/improve/retrospective`):

1. Scores each due run.
2. Takes the final normal runs made in the last `days` days, at most the newest 1000. The query selects only normal runs, so benchmark runs do not use up the 1000. It hides the source runs of `holdout` tasks, and each run of the project and work item of a `holdout` task.
3. Finds signals. Each has a kind and a cause key from a fixed rule:

| Signal | Kind | Cause key | Level |
| --- | --- | --- | --- |
| Run `failed` | `failed_run` | `error:<ErrorType>`, `infrastructure` or `error:unknown`. The type is at the start of the run error (a failure report), else in the last `error` event of the trace (a `failed` result) | `check` for an output error (`ModelOutputError`, `ValidationError`, ...), else `tool` |
| Run `timed_out` | `failed_run` | `timed_out` | `tool` |
| Result `rejected` | `rejection` | `rejected:<first sentence of the reason>` | `check` |
| A score under 0.6 or not passed, of a `done` result | `low_score` | `low_score:<scorer>` | `check` for a code scorer, else `skill` |
| A gate rejected by a person | `rejection` | `gate_rejected:<gate>` | `skill` |
| An answer of a person to a question | `correction` | `asked_person:<step>` | `skill`, project lesson |
| An `mr` result with requested changes, review comments, or reverted | `correction` | `outcome:changes_requested`, `outcome:review_comments`, `outcome:reverted` | `skill`; `check` for reverted; project lesson |

4. Groups signals by loop, kind and cause. A project lesson makes one group for each project, or one factory group when it shows in 3 or more projects.
5. Asks the cause judge (agent `retro`, the model of the piece `retro`) to name each group and to merge groups of one loop and one project with the same cause. When it fails, the groups stay as the rules made them; the pass summary says why.
6. Ranks: `runs × (1 + mean wasted minutes + mean wasted thousands of tokens)`. Wasted time is the run time; wasted tokens are the run tokens.
7. Writes one `Finding` for each group, and a proposal for each of the first `max_proposals` groups. The target is `project` for a project lesson of one project, else `factory`. The level is the strongest level of the group: `check`, then `tool`, then `skill`. The text names the reason for the level and links each evidence run (`/api/runs/<id>`).

A group has a fingerprint (loop, kind, cause, project; not the target). A later pass with the same fingerprint updates the open proposal: text, level, rank, runs, and one more finding ID. A move keeps the moved target. When the newest proposal of the fingerprint is approved or rejected, a new proposal is made only when the group has a run that the old one did not have. The new text names the old decision and its reason. Passes write proposals one at a time (advisory lock `0x0FAC7045`), so two passes at once make one open proposal for each fingerprint.

### The inbox

- The approval of a project proposal makes the proposal a plan. In one transaction it writes the text as the `plan` document of the work item `<Jira project key>-0<n>` (n: the first 48 bits of the proposal ID, in decimal; a Jira number never starts with 0), with `written_by` the person and no run; makes a `plan.v2` envelope (title: the proposal title on one line, no commit, no producer run) that references it; starts one `to-spec` run with that envelope as its input (person: the approver, priority `background`, commit: the head of the default branch, as for `POST /api/runs`); sets the proposal `approved`; and keeps the run as `spec_run_id`. The approval is the gate: no second gate. The dispatcher starts no route for a result of a `spec_run_id` run, so `create-tickets` does not run for it, and flags no result of it.
- The background task of the improvement part (`Inbox.settle`) looks at each approved proposal with a `spec_run_id`, no `jira_key` and no `problem`. When the run ended with a done `spec` result, it creates one Jira issue in the Jira project of the project (`jira.project_key` of its config). Else it sets `problem` to the reason (`the to-spec run <id> is failed: ...`). Issue type `Task`; summary: the proposal title on one line, at most 255 characters; description: the `proposal` ticket template (see "Ticket templates") with the four sections of the spec document, in Jira wiki markup (headings, list items, checkboxes, inline code as `{{...}}`, code blocks as `{noformat}`, the other markup characters escaped), cut by the cut rule. The platform reads the sections from the spec document; it does not ask a model again. A spec that does not follow the `proposal` template sets `problem`, and a retry starts a new `to-spec` run. Labels `factory-proposal`, `factory-proposal-<id12>` (the first 12 hex characters of the ID) and `IMPROVEMENT`. When the project config has `jira.improvement_epic`, the create call itself links the issue to that epic: in the field `FACTORY_JIRA_EPIC_FIELD` when it is set (Jira Server: the Epic Link, for example `customfield_10101`), else as `parent` (Jira Cloud). Without `improvement_epic` the issue has no epic. A Jira error (an epic that Jira refuses, a timeout, an answer that is not Jira JSON) sets `problem`. Before it creates the issue, the platform looks for an issue of that project with the label `factory-proposal-<id12>`, so a pass after a restart, or a second pass, finds the issue of the first. The key and the URL come from the answer of the create call; the platform does not read the new issue back. The proposal keeps `jira_key` and `jira_url`. No GitLab call.
- The inbox states of an approved project proposal: `spec_run_id` without `jira_key` and `problem`: the spec is being written. `jira_key`: the Jira issue. `problem`: the reason, and a retry. `POST .../retry` with a done spec in the `proposal` template clears `problem` and creates the issue now; after a run that failed, or a spec outside the template, it starts a new `to-spec` run with the same plan envelope on the new head, and sets `spec_run_id`. The label search makes a retry find an issue that exists.
- Two approvals of one proposal take turns (a PostgreSQL advisory lock from the proposal ID). The second finds the proposal approved: `409` `proposal_not_open`, so two approvals start one run. `settle` and `retry` take the same lock and read the proposal again, so one spec gives one issue.
- Token of a project proposal: the secret `jira-token` of scope `project` (owner the project), else of scope `team` (owner the team of the project). The Jira URL is `FACTORY_JIRA_URL`, the search mode `FACTORY_JIRA_SEARCH`.
- The approval of a factory proposal opens an MR on the repo `FACTORY_IMPROVE_FACTORY_REPO` (default `factory/factory`) with one file `proposals/<date>-<id8>.md`: the text and a JSON block with the runs and findings. The branch is `factory/proposal-<id8>`, from the default branch. The MR is a draft. A second approval call finds the same branch and MR. The proposal keeps `mr_url`. Token: `gitlab-token` of scope `team` and owner `factory`. The GitLab URL is `FACTORY_GITLAB_URL`.
- When an approval fails, the proposal stays open. A project approval fails on the errors that a click can fix: no Jira URL, no `jira-token`, no `to-spec` loop, no commit. Jira is called only for the issue.
- A factory proposal needs a linked benchmark before approval: an experiment benchmark of the loop of the proposal, finished, with at least one result for the baseline and one for the experiment. Else `409` `benchmark_required`, with the reason. A project proposal does not need one.

### Paths

| Method and path | Body or query | Answer |
| --- | --- | --- |
| `GET /api/runs/{run_id}/scores` | none | `200` `RunScores`: `scores` (list of `Score`), `scoring` (`ScoringState`: `scored_at`, `scorings`, `outcome_events`, `judge_tokens`, `problems`; null when not scored) |
| `POST /api/runs/{run_id}/grade` | `HumanGrade`: `value` (0 to 1), `note`, `passed` (default `value >= 0.6`) | `201` `Score` of kind `human`, `scorer` `human`, `graded_by` the person. It replaces the earlier grade of the same person |
| `POST /api/runs/{run_id}/freeze` | `FreezeRequest`: `size`, `type`, `holdout` (false), `tags` | `201` `BenchTask`: the run commit, input envelope, recorded gateway calls, result envelope with its references, tags `[loop, type, size, ...tags, holdout?]`. `409` `run_not_done`, `not_normal_run`, `already_frozen` |
| `GET /api/improve/scores` | query: `loop`, `scorer`, `kind`, `mode` (`normal`), `days` (30), `max_value`, `limit` (200) | `200` list of `ScoreRow`: a `Score` with `loop`, `project`, `work_item`, `mode`; the newest first |
| `GET /api/improve/scores/aggregates` | query: `loop`, `days` (30), `bucket` (`day` or `week`), `mode` (`normal`) | `200` list of `ScoreAggregate`: `loop`, `scorer`, `bucket` (UTC start), `count`, `mean`, `min`, `max`, `passed`, `graded`, `pass_rate` (null when `graded` is 0) |
| `GET /api/improve/scores/low` | query: `loop`, `days` (30), `threshold` (0.6), `limit` (100) | `200` list of `LowScoreRun`: normal runs with a score under the threshold or not passed: `run_id`, `loop`, `project`, `work_item`, `state`, `min_value`, `scorers`, `created_at`; the lowest first |
| `GET /api/improve/bench/tasks` | query: `loop`, `tag` (can repeat; each must match), `include_holdout` (false) | `200` list of `BenchTask`, the oldest first |
| `GET /api/improve/bench/tasks/{task_id}` | none | `200` `BenchTask` |
| `GET /api/improve/experiments` | query: `loop` | `200` list of `Experiment` |
| `POST /api/improve/experiments` | `NewExperiment`: `name`, `loop`, `description`, `overlay` (`ConfigOverlay`) | `201` `Experiment`. `422` `invalid_overlay`; `409` `experiment_exists` |
| `GET /api/improve/experiments/{experiment_id}` | none | `200` `Experiment` |
| `POST /api/improve/benchmarks` | `NewBenchmark`: `loop`, `tags` or `task_ids`, `include_holdout` (false), `experiment_id` or `experiment` (the name), `repetitions` (2 to 20, default 3) | `201` `Benchmark`. `422` `no_tasks`, `holdout`, `wrong_loop`, `unknown_project`, `invalid_overlay` (the experiment does not change exactly one thing); `404` for an unknown task or experiment |
| `GET /api/improve/benchmarks` | query: `loop`, `limit` (50) | `200` list of `BenchmarkSummary`: `id`, `loop`, `status` (`running` or `done`), `experiment_id`, `baseline_run_id`, `experiment_run_id`, `tags`, `created_by`, `created_at`, `finished_at`; the newest first |
| `GET /api/improve/benchmarks/{benchmark_id}` | none | `200` `Benchmark`: `status`, `experiment`, `baseline` and `candidate` (`BenchRunView`: `bench_run`, `results`, `runs` (state by run ID)), `comparison` (null until both bench runs are done, and for a baseline alone), `fallback_models` (always false) |
| `GET /api/improve/bench-runs/{bench_run_id}` | none | `200` `BenchRunView` |
| `GET /api/improve/proposals` | query: `status`, `target`, `project`, `loop`, `level`, `limit` (100) | `200` list of `ProposalView`: `proposal` (with `spec_run_id` and `problem`), `loop`, `kind`, `cause`, `level_reason`, `reject_reason`, `benchmark_id`, `updated_at`; the highest rank first |
| `GET /api/improve/proposals/{proposal_id}` | none | `200` `ProposalDetail`: a `ProposalView` with `runs` (the evidence `Run`s) and `findings` |
| `POST /api/improve/proposals/{proposal_id}/approve` | none | `200` `ProposalView` with `status` `approved`, and `spec_run_id` (project) or `mr_url` (factory). `409` `proposal_not_open`, `benchmark_required` (factory), `no_credential`, `loop_unavailable`; `422` `unknown_project`, `no_commit`; `502` `mr_failed` (GitLab refused); `503` `jira_unavailable` (no `FACTORY_JIRA_URL`), `gitlab_unavailable` (no `FACTORY_GITLAB_URL`) |
| `POST /api/improve/proposals/{proposal_id}/retry` | none | `200` `ProposalView`: a new `spec_run_id`, or `jira_key` and `jira_url`. `409` `spec_running`, `nothing_to_retry` (the proposal has its issue, or no spec run), `no_credential`; `502` `issue_failed` (Jira refused, with its message; a timeout; an answer that is not Jira JSON), which also sets `problem` |
| `POST /api/improve/proposals/{proposal_id}/reject` | `RejectBody`: `reason` | `200` `ProposalView` with `status` `rejected` and `reject_reason`. `409` `proposal_not_open` |
| `POST /api/improve/proposals/{proposal_id}/move` | `MoveBody`: `to_target`, `to_project` (needed for `project` when the proposal has none) | `200` `ProposalView`; `proposal.moves` gets the move with the person. `409` `same_target`, `proposal_not_open`; `422` `project_required`, `unknown_project` |
| `POST /api/improve/proposals/{proposal_id}/benchmark` | `LinkBenchmark`: `benchmark_id` | `200` `ProposalView` with `benchmark_id`. `422` `invalid_benchmark` for a benchmark of another loop, one without an experiment, or a finished one with no result on a side; `404` for an unknown benchmark |
| `GET /api/improve/findings` | query: `loop`, `limit` (100) | `200` list of `Finding`, the highest rank first |
| `POST /api/improve/retrospective` | `RetroRequest`: `days` (30), `max_proposals` (20) | `201` `RetroPass` when the pass ends: `id`, `started_by`, `started_at`, `finished_at`, `days`, `judge_tokens`, `summary` (`scored_runs`, `runs_examined`, `findings`, `finding_ids`, `proposals_created`, `proposals_updated`, `proposals_kept_decided`, `cause_judge`) |
| `GET /api/improve/retrospective` | query: `limit` (20) | `200` list of `RetroPass`, the newest first |
| `GET /api/improve/retrospective/{pass_id}` | none | `200` `RetroPass` |

The overview metric `usage.scoring_token_share` is the judge tokens of scoring and of the retrospective, divided by the run tokens plus those judge tokens, in the window. It is null when the improvement part does not run.

### Tables

`0004_improve.sql` adds `improve_scoring` (the scoring state and lease of each run), `improve_benchmarks`, `improve_bench_members` (the run of each task and repetition), `improve_retro_passes` and `improve_proposals` (fingerprint, loop, kind, cause, level reason, reject reason, linked benchmark).

## 10. The `factory` program

| Command | What it does |
| --- | --- |
| `factory seed-demo` | Makes the demo world: the GitLab project `demo/app`, the Jira issue `FAC-1`, the project row `demo` (its `repo_url` on the git address) and its secrets `git-token` (a token for git only), `gitlab-token` and `jira-token` (the API token). For factory proposals it makes the GitLab project `factory/factory` (`--factory-repo`, else `FACTORY_IMPROVE_FACTORY_REPO`) and the secret `gitlab-token` of scope `team` and owner `factory`. It reads `FACTORY_API_URL`, `FACTORY_GITLAB_URL` and `FACTORY_JIRA_URL`, and the admin and git addresses of section 6. A second run changes nothing |
| `factory run start <work item>` | Starts the `plan` loop with a `request` for the issue |
| `factory run list`, `factory run show <id>` | The newest runs, or one run record |
| `factory run answer <id> <text>` | Answers the open question of a run |
| `factory run stop <id>` | Stops a run |
| `factory run assess <project>` | Starts the `assess-project` loop for a project |
| `factory gate list`, `factory gate approve <id>`, `factory gate reject <id>` | The pending gates; a decision with the hash of the gate |

The commands `run` and `gate` call the API at `--api`, else `FACTORY_API_URL`, else `http://localhost:8787`.
