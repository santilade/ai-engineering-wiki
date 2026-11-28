# Demo: the factory on your machine

This page brings the factory up on a local kind cluster. Then you drive the chain by hand: a Jira issue becomes a plan, a spec, tickets, and a pushed branch becomes a merge request.

All outside systems are fakes: fake Jira, fake GitLab and a fake model. No real model is called.

## 1. What you need

- Docker, `kind`, `kubectl`, `uv` and `git`.
- Port 8787 on localhost must be free. The platform API listens there.

## 2. Bring it up

```sh
make e2e
```

This makes the kind cluster `factory` when it does not exist, builds and loads the two images, applies the manifests, starts new pods, seeds the demo world, and runs the end-to-end tests. The first run takes some minutes. A run on an existing cluster takes about four minutes. The tests include the improvement part: scores, one benchmark and one retrospective pass.

To bring it up without the tests:

```sh
make images cluster-up deploy restart seed
```

`make seed` runs `factory seed-demo` in the platform pod. It makes:

- the GitLab project `demo/app` with a small app and `.factory/project.yaml`,
- the Jira issue `FAC-1`, "Add a health endpoint",
- the project `demo` in the platform,
- the secrets `gitlab-token` and `jira-token` (the API token `demo-token`) and `git-token` (`demo-git-token`, valid for git only) of the project.

The fakes keep their data in memory. When a fake pod starts again, run `make seed` again.

Check that the platform answers:

```sh
curl localhost:8787/healthz
```

The dashboard is at http://localhost:8787/.

## 3. Reach the fakes

The fakes are inside the cluster. Each fake serves its API on port 8080 and its admin paths on port 8081. Fake GitLab serves git on port 8082. Open a second terminal and forward the ports:

```sh
kubectl --context kind-factory -n factory port-forward svc/fake-gitlab 18081:8080 18091:8081 18092:8082 &
kubectl --context kind-factory -n factory port-forward svc/fake-jira 18082:8080 18093:8081 &
kubectl --context kind-factory -n factory port-forward svc/fake-model 18094:8081 &
```

The token of the fakes is `demo-token`. It works for the APIs and for git.

## 4. Plan, spec and tickets

Start the plan loop for `FAC-1`:

```sh
uv run factory run start FAC-1
uv run factory run list
```

The run goes `queued`, `preparing`, `running`, then `done`. A worker pod in `factory-runs` takes the run from the queue and runs its sandbox:

```sh
kubectl --context kind-factory -n factory-runs get pods
kubectl --context kind-factory -n factory-runs logs -l app.kubernetes.io/name=worker --prefix
```

Show the full record of a run: the config, the input, the trace and the outcome.

```sh
uv run factory run show <run id>
```

The plan is a document in the factory store. Read it on the run page (tab Results), on the page of the Jira key, or with the API:

```sh
curl -s localhost:8787/api/work-items/FAC-1/documents
```

The gate `plan-approval` waits for you. Approve it:

```sh
uv run factory gate list
uv run factory gate approve <gate id>
```

The approval names the hash of the plan envelope. A wrong hash gives `409`. The `to-spec` run starts, and `create-tickets` follows without a gate. See the new child tickets in fake Jira:

```sh
curl -s -H 'Authorization: Bearer demo-token' -H 'Content-Type: application/json' \
  -d '{"jql": "parent = FAC-1"}' localhost:18082/rest/api/2/search
```

The route from `tickets` to `implement` is off in this version, so the chain ends here.

## 5. A pushed branch becomes a merge request

Push a branch whose name holds the work item, as a person would:

```sh
cd demo-app
git checkout -b feature/fac-1-health
echo 'def health(): return {"status": "ok"}' > app/health.py
git add . && git commit -m "FAC-1: Add the health route"
git push origin feature/fac-1-health
cd ..
```

The push webhook makes a `branch` result, and the `to-mr` loop opens a merge request. Read it:

```sh
curl -s -H 'PRIVATE-TOKEN: demo-token' localhost:18081/api/v4/projects/demo%2Fapp/merge_requests/1
```

Merge it, comment on it, then revert it. Each fact goes into the outcome block of the runs of `FAC-1`:

```sh
mr=localhost:18091/_admin/projects/demo%2Fapp/merge_requests/1
curl -s -X POST $mr/merge -H 'Content-Type: application/json' -d '{"user": "ana"}'
curl -s -X POST $mr/notes -H 'Content-Type: application/json' -d '{"body": "Nice.", "user": "ana"}'
curl -s -X POST $mr/revert -H 'Content-Type: application/json' -d '{"user": "ana"}'
uv run factory run show <to-mr run id>
```

## 6. Questions, rejections and failures

The fake model plays a scenario. Change it like this:

```sh
curl -s -X POST localhost:18094/admin/scenario -H 'Content-Type: application/json' -d '{"name": "plan-asks"}'
```

Make a new issue for each try, so that the runs do not mix:

```sh
curl -s -X POST localhost:18093/_admin/issues -H 'Content-Type: application/json' \
  -d '{"key": "FAC-2", "summary": "Add a health endpoint", "description": "GET /health returns 200."}'
uv run factory run start FAC-2
```

- `plan-asks`: the run goes to `waiting_for_person` and its sandbox ends. Answer with `uv run factory run answer <run id> no`. A worker takes the new attempt and goes on from the checkpoint.
- `to-spec-rejects`: the spec run ends with a `rejected` result. It shows in `curl localhost:8787/api/needs-person`.
- `model-error`: the model answers HTTP 500. The run is `failed`, and there is no retry.

`uv run factory run stop <run id>` cancels a run. Its worker kills the sandbox at the next heartbeat.

Set the scenario back to `default` when you are done.

## 7. Improvement

The platform scores each run when it ends, and again when its outcome changes. A code scorer and a judge grade each run. Read the scores of the `to-mr` run:

```sh
curl -s localhost:8787/api/runs/<to-mr run id>/scores
```

Add your own grade:

```sh
curl -s -X POST localhost:8787/api/runs/<to-mr run id>/grade -H 'Content-Type: application/json' \
  -H 'X-Factory-Person: ana' -d '{"value": 0.7, "note": "Clear text."}'
```

Freeze the run as a benchmark task. Then run the task with the shipped experiment `mr-writer-on-large`, two times each:

```sh
curl -s -X POST localhost:8787/api/runs/<to-mr run id>/freeze -H 'Content-Type: application/json' \
  -d '{"size": "small", "type": "api"}'
curl -s -X POST localhost:8787/api/improve/benchmarks -H 'Content-Type: application/json' \
  -d '{"loop": "to-mr", "task_ids": ["<task id>"], "experiment": "mr-writer-on-large", "repetitions": 2}'
curl -s localhost:8787/api/improve/benchmarks/<benchmark id>
```

Name the task by its ID. The loops ship no task files, so each task comes from a frozen run. The benchmark runs have mode `benchmark`, and their sandbox gets no push credential. The gateway gives them the recorded answers, so they write nothing to Jira or GitLab. When the status is `done`, `comparison` shows quality, tokens and time.

Make some failures (section 6), then run a retrospective pass and read the proposals, the highest rank first:

```sh
curl -s -X POST localhost:8787/api/improve/retrospective -H 'Content-Type: application/json' -d '{"days": 1}'
curl -s localhost:8787/api/improve/proposals
```

Each proposal links its runs. Reject one with a reason:

```sh
curl -s -X POST localhost:8787/api/improve/proposals/<id>/reject -H 'Content-Type: application/json' \
  -d '{"reason": "Not now."}'
```

A factory proposal needs a finished benchmark before you approve it, else the answer is `409 benchmark_required`. Link the benchmark, then approve:

```sh
curl -s -X POST localhost:8787/api/improve/proposals/<id>/benchmark -H 'Content-Type: application/json' \
  -d '{"benchmark_id": "<benchmark id>"}'
curl -s -X POST localhost:8787/api/improve/proposals/<id>/approve
```

The approval opens a draft MR in the fake GitLab project `factory/factory`, with one file under `proposals/`. `make seed` makes that project and its token.

### Readiness

Score how ready the project `demo` is. The `assess-project` loop reads the default branch and runs no command of the project:

```sh
factory run assess demo
curl -s localhost:8787/api/runs/<assess run id>
```

Or open the project page in the dashboard and press Assess. While the run is queued or running, the button is off and links to the run. A second start in that time gets `409 assess_active`.

The result has 8 measured checks, 3 judged checks, and the suggestions. With a `.gitlab-ci.yml` and a finished pipeline of the default branch, "Lint passes" and "Tests pass" are measured checks too; else they show as not measured with the reason. "The app starts" shows as not measured. The project gets the total in `readiness_score`, and each suggestion is a project proposal in the inbox:

```sh
curl -s localhost:8787/api/projects/demo
curl -s 'localhost:8787/api/improve/proposals?loop=assess-project'
```

Assess again. The open proposals get the new run added; no proposal is made two times.

## 8. Clean up

```sh
make cluster-down
```
