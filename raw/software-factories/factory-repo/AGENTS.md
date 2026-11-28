# factory

A software factory: agent loops that run in Kubernetes, with a full run record. Python 3.12, `uv`, `src/` layout.

Read `docs/build-spec.md` first. It says what the first version builds. `docs/interfaces.md` says how the parts connect.

## Commands

- All checks: `make db-test-up && make check`. The check runs the dashboard checks and build (`npm ci` when needed, eslint, `tsc`, vitest, the contract type check, `vite build`), then ruff, the format check, mypy (strict), import-linter, and the unit, contract and integration tests.
- Dashboard: `make dashboard-check` (lint, types, tests), `make dashboard-build` (writes `dashboard/dist/`). In `dashboard/`: `npm run dev` (live reload; `/api` goes to the platform of `dashboard/dev/local.sh`), `npm test`, `npx vitest run src/views/Runs.test.tsx`. Read `dashboard/README.md` before you change a view.
- Lint and types: `make lint`. To fix: `uv run ruff check --fix . && uv run ruff format .`
- Tests: `make test`, or one tier: `make unit`, `make contract`, `make integration`.
- One test, serially: `uv run pytest -q -n 0 tests/unit/test_states.py::test_terminal_states`
- Coverage: `make coverage`. The slowest tests: `make slowest`.
- Schemas: `make schemas` writes `contracts/schemas/` and the dashboard types `dashboard/src/api/contracts.gen.ts`. Run it after you change a contract.
- Test database: `make db-test-up` starts PostgreSQL 16 in Docker on port 55432. `make db-test-down` removes it.
- Config check: `uv run factory check-config`
- On kind: `make e2e` brings up the cluster, deploys, seeds and runs `tests/e2e` (a few minutes). `make test-cluster` runs `tests/cluster`. `docs/demo.md` drives the chain by hand.

## Where things are

- `factory.yaml`: the loops, the routes, the gates, the sources, the runner limits, and the models of the chat and the retrospective. Each agent and judge scorer names its model in its `loop.yaml`.
- `src/factory/contracts/`: the pydantic models that the parts exchange. No IO.
- `src/factory/lib/`: connectors, guard, harness, gateway client, `config.py` (the loaders), `workflow.py` (`LoopContext`), `scoring.py` (`Scorer`).
- The loops: `plan`, `to-spec`, `create-tickets` and `to-mr` make the chain; `assess-project` scores the readiness of a project, and a person starts it.
- `src/factory/loops/<loop>/`: `loop.yaml`, `workflow.py`, `agents/`, `skills/`, `scorers/`, `bench/`, `experiments/`, `tests/`, `OWNERS`.
- `src/factory/platform/`: `store/` (pool, migrations, repositories), `api/`, `dispatcher/`, `runner/` (the queue of the workers), `worker/` (`factory worker`), `sandbox/`, `gateway/`, `improve/`, `secrets/`.
- `src/factory/cli/`: the `factory` program.
- `src/factory_fakes/`: fake Jira, fake GitLab, fake Confluence, fake Grafana and fake model server.
- `dashboard/`: the dashboard, React and TypeScript built with Vite. `dashboard/README.md` says how a view is written.
- `tests/unit/`: pure logic. No filesystem, no network, no database.
- `tests/contract/`: the repo files agree: the chain, the loop files, the schema files.
- `tests/integration/`: the real PostgreSQL. A test fails when the database is not running.
- `tests/factories.py` and `tests/fakes.py`: builders and in-memory fakes that each test can import.
- `tests/AGENTS.md`: how a test is written. Read it before you add a test.

## Rules

- Imports go one way: `contracts`, then `lib`, then `loops`, then `platform`, then `cli`. A loop never imports a different loop. `factory_fakes` imports only `factory.contracts`. import-linter enforces this.
- A contract change only adds optional fields. To remove or change a field needs a new version. The contract tests check this.
- `steps` of a `loop.yaml` are the steps that its workflow writes to the trace. Change both together. The dashboard draws the flow from `factory.yaml` and the `loop.yaml` files. A contract test checks the steps.
- Platform code is async. The store uses plain SQL. A schema change is a new file in `store/migrations/`. Never edit an applied migration.
- Do not weaken a check. A `noqa` or `type: ignore` names the rule and the reason.
- The dashboard never renders HTML strings (`dangerouslySetInnerHTML`, `innerHTML`) and loads nothing from outside. eslint and `tests/integration/test_dashboard_static.py` check this.
- Comments describe the current code, never its history. Few comments.
- Documents use short sentences in simple English.
