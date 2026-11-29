# $project_name

Navigation pointers only. Procedures live in `.agents/skills/`; the kitchen
rules live in `.kitchen/KITCHEN.md`.

## Commands

- Tests: `$test_command`
- Checks: `$check_command`
- Run the app: see the `verify-$project_slug` skill once it exists

## Where things are

- Source: `$source_dir`
- Tests: `$tests_dir`
- CI: `.gitlab-ci.yml`

## Conventions

- Branches: `feature/<KEY>-<slug>` from `develop`; `wt new <KEY>` creates branch and worktree. A bugfix starts from the open `release/<x.y.z>` branch, a hotfix from `main` (`wt new <KEY> --type bugfix|hotfix`).
- Commits: one line, imperative, no body. Lead with the task's Jira key only when the task has a ticket; never invent one or use the epic's.
- MRs target `develop`; a bugfix MR targets its release branch, a hotfix MR `main`. Nobody merges, cuts a release branch or tags through an agent. Tags go only on `main`; nobody moves or reuses a tag.
- Never edit the checks that measure your work: pre-commit, CI, conftest, this file, `.kitchen/KITCHEN.md`.
- Text that stays (Jira, plans, maps, ADRs, commits, MRs, tech-debt issues, reports) follows the `writing` skill: STE100 rules, with the ontology's terms for domain things. Chat with the person: short sentences, active voice, no filler, one idea per sentence.
- Planning and design ("let's plan", "design", "how should we build") start with the `grill-with-docs` skill.
- A guard block is final: never retry what it blocked another way. A missing variable goes to the person by name (Hermes: `~/.hermes/profiles/kitchen/.env` and `terminal.env_passthrough` in `~/.hermes/profiles/kitchen/config.yaml`, then a restart).
- The person's approval covers the credential they approved; another one, even read-only, needs asking first.
