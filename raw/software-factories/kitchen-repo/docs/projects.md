# Projects

What kitchen writes in a project, and how it keeps it in good condition.

## Start or join a project

```bash
kitchen init           # inside a repo: AGENTS.md, .kitchen/KITCHEN.md, .agents/skills/
kitchen doctor --project
```

## The project files

Kitchen's project files live under `.kitchen/`: `KITCHEN.md`, the ontology
(`.kitchen/ontology.md`) and the patterns record (`.kitchen/patterns.md`),
next to the plans and explanations. `AGENTS.md` and `.agents/skills/` stay at
the root, where the harnesses look for them. Kitchen reads only
`.kitchen/KITCHEN.md`; `kitchen doctor --project` fails on a `KITCHEN.md` left
at the root.

## What kitchen init finds

`kitchen init` fills the facts it can find on its own and prints a `found`
line for each: the architecture map (the one `.mmd` or `.drawio` under
`docs/`; the starter `docs/architecture.drawio` only when there is none), the
GitLab instance and project from the `origin` remote, the push gate's checks
(kitchen's standard for the language), and the Jira instance when only one is
configured; `requires_env` lists the tokens those blocks need. A `note` line
names each fact it left open, and each test or check command the repository
documents (README, MAINTAINERS, CONTRIBUTING, AGENTS.md, `.gitlab-ci.yml`,
`pyproject.toml`, `package.json`) that departs from the standard by more than
reporting flags. The
Jira initiative, label and epic come from the `project-init` skill, which
searches Jira read-only and asks the person to confirm.

## The commit-msg hook

`kitchen init`, `plan init` and `wt new` install a
`commit-msg` git hook (once per repository, shared by its worktrees) that
checks a commit subject's Jira key with the push gate's commit hygiene
message: on a branch with a task key the subject leads with that key as
`KEY-123: Subject` (a merge commit may go without it), and on a branch with
none (develop, `plan/<slug>` without a ticket, a detached HEAD) it carries
no key. It lives in
the hooks folder, untracked, and does nothing where `kitchen` is not on
PATH, so teammates without kitchen are not affected. Next to pre-commit's
own `commit-msg` hook (`pre-commit install --hook-type commit-msg`) it goes
to `commit-msg.legacy`, which pre-commit runs first; any other existing
hook, or a `core.hooksPath` inside the working tree, is left alone with a
note. The key rule holds from a start date per clone
(`<git-common-dir>/kitchen/commit-key-rule.json`, written by `kitchen init`,
`setup --project`, `wt new`, or the hook and push gate on first use);
keyless commits made before it pass the push gate as they are.
`plan publish` refuses a wrong key in the commits it merges.
`kitchen doctor --project` warns when a kitchen project lacks the hook or
the start date, and `kitchen setup --project` installs both there (nothing
else; `--dry-run` says what it would write), for a repository set up before
the hook existed.

## The GitNexus index

The architecture survey's judged findings read
the project's GitNexus index (`.gitnexus/`). `quality survey` creates it when the
project has none, then refreshes it with `node .gitnexus/run.cjs analyze
--index-only`. To create it, kitchen runs `analyze --index-only` through the
first runner on PATH: `gitnexus`, `pnpm dlx`, `bunx` or `npx` with
`gitnexus@latest`. `--index-only` writes only `.gitnexus/`, never AGENTS.md,
CLAUDE.md or skills. GitNexus puts a `.gitignore` holding `*` in that folder,
so the project needs no ignore line and nothing there is committed. Each
step prints one line; a missing runner or a failure prints `skipped gitnexus
...: <reason>` and the command goes on. `quality survey --no-index` skips the
index. `kitchen doctor --project` warns when there is no index and names the
command that creates it.
