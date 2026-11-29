# kitchen

Python package, `src/` layout, uv. Python 3.12+.

## Commands

- Tests: `uv run pytest -q` (parallel: one pytest-xdist worker per CPU)
- Unit tests only: `uv run pytest -q tests/unit`; integration tests only: `uv run pytest -q tests/integration`. Select a tier by its folder: `-m unit` still imports the integration modules
- Coverage: `uv run pytest -q --cov --cov-report=term` (`--cov-report=xml:coverage.xml` writes the report CI reads)
- One test, serially, for debugging: `uv run pytest -q -n 0 tests/unit/test_x.py::test_name` (`-n 0` turns off the workers, so `print`, `breakpoint()` and `-s` behave as usual)
- Lint and types: `uv run ruff check --fix . && uv run ruff format . && uv run mypy`
- All checks: `uv run pre-commit run --all-files`

## Where things are

`src/kitchen/` has three layers. Each imports only the layers below it; the import-linter contracts in `pyproject.toml` enforce it.

- `src/kitchen/kitchen_cli/` holds the `kitchen` and `wt` programs. `main.py` dispatches `kitchen` subcommands to `init.py`, `setup.py`, `doctor.py`, `status.py`, `grant.py` and `commit_msg.py`; `wt.py` is the `wt` program. It may import the loops and the core.
- `src/kitchen/loops/` holds one package per loop (`plan`, `jira`, `mr`, `explain`, `architecture`, `quality`, `slides`), each with its own `cli.py`. A loop imports the core, never `kitchen_cli`, and never another loop.
- `src/kitchen/core/` holds everything the loops build on. It imports no loop and nothing from `kitchen_cli`.
  - `formats/`: file formats, keys, branch names and pure derivations from them. `formats/plans/` holds the plan folder's files: `plan.json` in `__init__.py`, plus `approval`, `jira_record` and `ownership` (which slice owns a branch). Standard library only, no network.
  - `clients/`: the outside systems and programs kitchen talks to: Jira, GitLab, Honcho, git, GitNexus and mermaid-cli, one module each.
  - `project/`: the repo kitchen works in. `__init__.py` finds the root and reads `KITCHEN.md`; beside it sit `ontology`, `writing`, `worktrees`, `commit_keys` and `commit_hook`.
  - `machine/`: the person's machine and harness homes: `paths`, `tools`, `envvars`, `models`, `hermes_profile`, `opencode_config`.
  - `skills/`: the shipped skills' `manifests` and their `wrappers`.
  - `guard/`: `rules.py` holds the policy as pure functions. `adapter.py` is the only place that reads stdin, the environment or git. Keep it that way: rules are tested without a shell.
  - `templates/` and `standards/`: the package data the loops share.
- `src/kitchen/loops/plan/` and `src/kitchen/loops/explain/` are the two work-product CLIs, `plan` and `explain`. Both keep their files under `.kitchen/` in the project and follow the same shape: schema, validate, render.
- `src/kitchen/loops/<loop>/skills/` holds the skills that call that loop's CLI; `src/kitchen/shared_skills/` holds the skills no single loop owns; `src/kitchen/vendor_skills/<publisher>/` holds the skills copied unchanged from another publisher, beside their license. `kitchen setup` installs all of them into one flat folder, so skill names must be unique (`paths.skill_sources` fails otherwise).
- Package data: each loop keeps its own beside its CLI in `src/kitchen/loops/<loop>/`, in `skills/` and, when it has them, `templates/` and `widgets/`; code reads it through `kitchen.core.machine.paths.loop_data`. The data the loops share sits in `src/kitchen/core/templates/`, `src/kitchen/core/standards/` (read through `paths.package_dir`), `src/kitchen/shared_skills/` and `src/kitchen/vendor_skills/`. Anything added there must be covered by the `package-data` globs in `pyproject.toml`.
- Tests: `tests/unit/` holds pure logic (no filesystem, subprocess, git or network); `tests/integration/` holds the wiring, with git repositories under tmp, the CLIs and the fake servers. The fakes and helpers sit in `tests/` and import as top-level modules.
- Skills are plain `SKILL.md` in the agentskills shape. No harness-specific frontmatter outside `metadata.kitchen`. A vendored skill keeps its publisher's front matter.

## Conventions

- Standard library plus PyYAML only. A new dependency needs a reason in the MR.
- Commands print what they changed, one line per change, and exit non-zero on the first failure.
- `doctor` never changes anything. `setup` changes the harness home only after printing the exact change, and `--dry-run` prints without applying.
- Comments describe the current code, never its history.

<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **kitchen** (668 symbols, 1499 relationships, 56 execution flows).

> Index stale? Run `node .gitnexus/run.cjs analyze --index-only` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? Bootstrap with `npx`, `bunx`, or `pnpm dlx` — e.g. `bunx gitnexus@latest analyze` (npm 11 npx crash; #1939).

## Always Do

- **MUST run impact before editing.** Use `impact({target: "symbolName", direction: "upstream"})` or `node .gitnexus/run.cjs impact "symbolName" --direction upstream --repo .`; report callers, processes, and risk. Never substitute grep for graph analysis.
- **MUST analyze graph changes before committing.** Use `detect_changes({scope: "all"})` (MCP) or `node .gitnexus/run.cjs detect-changes --scope all --repo .` (CLI fallback). `partial: true` or `truncated: true` is not a clean check — a zero means unseen, not unaffected; re-run it. For regression review: `detect_changes({scope: "compare", base_ref: "main"})` or `node .gitnexus/run.cjs detect-changes --scope compare --base-ref "main" --repo .`.
- MUST warn on HIGH/CRITICAL `risk` pre-edit; never use `riskSharedAxes` to waive a HIGH/CRITICAL `risk` warning. Compare File/symbol: MCP File omits axes; Graph-RAG expands File.
- **MUST treat `risk: UNKNOWN` as unresolved, not as low.** An empty caller set is not evidence the symbol is unused — it can also mean the callers are not resolvable by the index (plain-object property access, dynamic dispatch, cross-language calls). `impact` pairs `UNKNOWN` with a `riskNote` saying so. Confirm with a text search before treating the symbol as safe to change or delete; do not proceed on the strength of a zero.
- **MUST use `query({search_query: "concept"})` for concepts/flows, `context({name: "symbolName"})` for a named symbol, or `impact` for blast radius, on read-only callers, dependencies, imports, or execution flow.** Graph first; text search only for empty/`UNKNOWN`/literals.
- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`).

## Never Do

- NEVER edit a function, class, or method before MCP/CLI impact analysis.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis, and never read `UNKNOWN` as an all-clear — it means the walk could not answer, which is the one verdict that requires confirming by other means.
- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph.
- NEVER commit before MCP/CLI graph change analysis.

## Resources

| Resource | Use for |
| --- | --- |
| `gitnexus://repo/kitchen/context` | Codebase overview, check index freshness |
| `gitnexus://repo/kitchen/clusters` | All functional areas |
| `gitnexus://repo/kitchen/processes` | All execution flows |
| `gitnexus://repo/kitchen/process/{name}` | Step-by-step execution trace |


<!-- gitnexus:end -->
