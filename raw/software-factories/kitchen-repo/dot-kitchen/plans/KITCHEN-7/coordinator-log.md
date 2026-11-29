# KITCHEN-7 coordinator log

Slices of the approved plan, each finished by one implementer in its own
worktree and merged into `develop` with `--no-ff`. A slice's branch is
`feature/KITCHEN-7-<slice>`. S4 lives in the ai-code-review repository on
`feature/kitchen-plan-context` and is merged there separately by the person.

## Slices

| Slice | ACs | Blocked by | Wave | Done |
|-------|-----|------------|------|------|
| S1 mr-base: mr package, GitLab client, GitLab facts (instance file, KITCHEN.md gitlab block, template), fake GitLab, `mr check`, tokens from the environment | AC-12 | none | 1 | merged |
| S2 guard: `mr create` asks, other mr commands pass; revealing token values blocked | AC-13, AC-14 | none | 1 | merged |
| S3 jira-env: jira reads tokens from the environment only | AC-15 | none | 1 | merged |
| S4 acr-plan: review bot collector finds the plan from the title key (ai-code-review) | AC-19 | none | 1 | 2f36d82 on feature/kitchen-plan-context, unmerged |
| S5 create: `mr create` and the description template | AC-1, AC-2 | S1 | 2 | merged |
| S6 reads: `mr status`, `mr wait`, `mr logs`, round counting from GitLab | AC-3, AC-4, AC-5 | S1 | 2 | merged |
| S7 writes: `mr reply`, `resolve`, `rerequest`, `retry`, `ready` | AC-6, AC-7, AC-8 | S1 | 2 | merged |
| S8 gate: `mr push` with checks, branch rules, commit hygiene, acr local before the MR, budgets | AC-9, AC-10, AC-11 | S6 | 3 | merged |
| S9 skills: push-gate, mr-loop, address-review; setup and doctor | AC-16, AC-17, AC-18 | S5, S7, S8 | 4 | merged |

## Decisions

- Each wave's slices run in parallel; the coordinator merges a wave before
  starting the next and resolves conflicts in shared files (`pyproject.toml`
  scripts, the mr subcommand registry, the fake GitLab in tests).
- S7 builds `mr rerequest` without the budget refusal; S8 adds it once
  S6's round counting is merged.
- S5 reads the gate's last result from `<git-dir>/kitchen/gate.json` for the
  Evidence line; S8 writes it.
- S1 owns the fake GitLab server and the `mr` subcommand registry; later
  slices extend both.

## Carried to S9

- `kitchen setup` still offers to save `GITLAB_TOKEN` to kitchen's env file,
  and `kitchen doctor` reads kitchen's and Hermes' env files for
  `requires_env`; both must follow the environment-only token decision.
- The project template's KITCHEN.md says doctor compares `requires_env`
  with the `.env`.
- The Hermes hook matcher does not include `read_file`, so the guard's
  dotenv read block covers only the shell there; setup adds it and doctor
  checks it.

## To confirm on git.loomis.com

- The bot posts a new note per run (read from ai-code-review's source); the
  overall verdict is fail when any reviewer says `request-changes`, the
  commit is the ledger's `head`.
- The reviewer PUT with JSON `reviewer_ids: []` clears the list.
- `mr create`'s read-back `sha` is filled at once after the POST.

## Follow-ups

- The guard's dotenv read block does not know Hermes' `search_files` tool.
- No `mr` command prints a whole thread; `mr-loop` reads a finding with a
  read-only curl.
- This repository's KITCHEN.md has no `gitlab:` block yet (project path and
  checks), so `mr` does not run on kitchen itself.
