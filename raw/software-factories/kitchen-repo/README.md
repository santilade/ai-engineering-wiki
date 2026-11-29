# AI Hub Kitchen

[![pipeline](https://git.loomis.com/ai-hub/ai-hub-kitchen/badges/develop/pipeline.svg)](https://git.loomis.com/ai-hub/ai-hub-kitchen/-/pipelines?ref=develop)
[![coverage](https://git.loomis.com/ai-hub/ai-hub-kitchen/badges/develop/coverage.svg)](https://git.loomis.com/ai-hub/ai-hub-kitchen/-/pipelines?ref=develop)
[![release](https://git.loomis.com/ai-hub/ai-hub-kitchen/-/badges/release.svg)](https://git.loomis.com/ai-hub/ai-hub-kitchen/-/releases)

AI Hub Kitchen is a framework of shared tools for coding agents. Its goal is
to become a software factory.

```
  STAGE 1                  STAGE 2                  STAGE 3
  Fully manual             Automated processes      Fully autonomous
                           (we are here)

  ┌──────────────┐         ┌──────────────┐         ┌──────────────┐
  │ People       │         │ Loops and    │         │ The pipeline │
  │ control the  │         │ skills do    │         │ runs         │
  │ agent at     │  ────▶  │ parts of the │  ────▶  │ autonomously.│
  │ each step.   │         │ process.     │         │ People       │
  │              │         │ People       │         │ review only  │
  │              │         │ orchestrate  │         │ the critical │
  │              │         │ the loops    │         │ changes.     │
  │              │         │ and approve  │         │              │
  │              │         │ the results. │         │              │
  └──────────────┘         └──────────────┘         └──────────────┘
```

This package gives a set of guards, loops, skills and tools. All AI Hub
initiatives use them. A project can extend them, and a person can extend
them for their own agent.

```
        ┌─────────────────────────────────────────────┐
        │  KITCHEN          shared by all initiatives │
        │  guards · loops · skills · tools            │
        └─────────────────────────────────────────────┘
              │                               ▲
   overrides  │                               │  escalation
   (extend)   ▼                               │  (lessons)
        ┌─────────────────────────────────────────────┐
        │  PROJECT          .kitchen/KITCHEN.md       │
        │  guard rules · Jira and GitLab facts        │
        └─────────────────────────────────────────────┘
              │                               ▲
   overrides  │                               │  escalation
   (extend)   ▼                               │  (lessons)
        ┌─────────────────────────────────────────────┐
        │  LOCAL AGENT      ~/.config/kitchen/local   │
        │  wrapper skills · grants                    │
        └─────────────────────────────────────────────┘

  Down: each level extends the level above it.
  Up:   a lesson that is good for all goes to the level above it.
```

## Install

Prerequisites:

- uv
- SSH access to `git.loomis.com`

Install kitchen at a release tag:

```bash
uv tool install git+ssh://git@git.loomis.com/ai-hub/ai-hub-kitchen.git@<tag>
```

To update kitchen, install it again with the new tag and `--force`.

To install the latest release, install from `main`, which always holds the
newest tagged release:

```bash
uv tool install git+ssh://git@git.loomis.com/ai-hub/ai-hub-kitchen.git@main
```

`uv tool upgrade kitchen` then moves an install from `main` to the newest
release.

## First steps

### 1. Set up your harness

```bash
kitchen setup --harness hermes      # or --harness opencode
```

Setup prints each change before it applies it. Use `--dry-run` to see the
changes without applying them.

Setup also prints a block for each program that is not on PATH, and a block
for the environment variables that are not set. Each block tells you where
to get the value. Put the variables here:

- Hermes: `~/.hermes/profiles/kitchen/.env`
- OpenCode: your shell profile

Then check your setup:

```bash
kitchen doctor
```

### 2. Start a kitchen session

kitchen keeps its own Hermes profile and its own OpenCode config. Your usual
Hermes and OpenCode setup does not change.

Hermes:

```bash
hermes -p kitchen --accept-hooks    # first session only: approve the guard hook
hermes -p kitchen                   # all sessions after the first
```

OpenCode:

```bash
opencode-kitchen                    # takes the same arguments as opencode
```

For more about the profile and the config, see [Harnesses](docs/harnesses.md).

### 3. Add kitchen to a project

In the root of the repository:

```bash
kitchen init
kitchen doctor --project
```

`kitchen init` writes `AGENTS.md`, `.kitchen/KITCHEN.md` and `.agents/skills/`.
It finds the facts it can, for example the GitLab project and the
architecture map, and prints a `found` line for each. It prints a `note`
line for each fact that it cannot find.

Then, in a kitchen session, tell the agent to use the `project-init` skill.
The skill finds the Jira initiative, label and epic, and asks you to confirm
them.

### Join a project that uses kitchen

Clone the repository, then run:

```bash
kitchen doctor --project
```

If doctor shows a warning about the commit-msg hook, run
`kitchen setup --project`.

For more about the project files, the commit-msg hook and the GitNexus
index, see [Projects](docs/projects.md).

## Loops

A loop does one task and writes its result to `.kitchen/`. Each loop has a
command and its own skills. You orchestrate the loops: a loop does not start
another loop.

| Loop | Skills | Description |
|------|--------|-------------|
| [plan](src/kitchen/loops/plan/README.md) | `grill-with-docs`, `pathfinder`, `to-spec`, `to-slices`, `batch-from-notes` | Makes the plan for an idea, from the first questions to approval |
| [jira](src/kitchen/loops/jira/README.md) | `schedule-slices`, `drift-check` | Writes approved plans into Jira and keeps Jira in step with the work |
| [mr](src/kitchen/loops/mr/README.md) | `push-gate`, `mr-loop`, `address-review` | Pushes through the push gate, opens the merge request and does the review rounds |
| [explain](src/kitchen/loops/explain/README.md) | `explain-work` | Explains to the reviewer how the work for a ticket was done, as a deck |
| [architecture](src/kitchen/loops/architecture/README.md) | `architecture-explain` | Explains how a system works, as an interactive page on the project map |
| [quality](src/kitchen/loops/quality/README.md) | `architecture-survey`, `retro`, `tech-debt-intake` | Finds quality problems, records lessons and turns tech debt into plans |
| [slides](src/kitchen/loops/slides/README.md) | `presentation` | Makes a PowerPoint presentation on your slide template |

## Shared skills

These skills are not part of one loop. Other skills use them, and you can
also use them alone.

| Skill | Description |
|-------|-------------|
| [grilling](src/kitchen/shared_skills/grilling/SKILL.md) | Asks you questions until you and the agent agree on an idea |
| [domain-modeling](src/kitchen/shared_skills/domain-modeling/SKILL.md) | Keeps the project terms and the decision records |
| [research](src/kitchen/shared_skills/research/SKILL.md) | Answers one question from primary sources, with each claim cited |
| [prototype](src/kitchen/shared_skills/prototype/SKILL.md) | Builds a throwaway prototype on its own branch to answer one question |
| [writing](src/kitchen/shared_skills/writing/SKILL.md) | Rules for text that stays, in ASD-STE100 |
| [gitflow](src/kitchen/shared_skills/gitflow/SKILL.md) | Rules for branches, commits, pushes and releases |
| [worktree](src/kitchen/shared_skills/worktree/SKILL.md) | Makes one git worktree for each ticket, with `wt` |
| [project-init](src/kitchen/shared_skills/project-init/SKILL.md) | Sets up a repository for kitchen |
| [next-step](src/kitchen/shared_skills/next-step/SKILL.md) | Tells you which skill or command to use next |
| [skill-wrappers](src/kitchen/shared_skills/skill-wrappers/SKILL.md) | Keeps what an agent learns about a kitchen skill in a wrapper skill that it owns |

## Grafana skills

kitchen also ships the skills from
[grafana/skills](https://github.com/grafana/skills) (Apache-2.0), copied
unchanged into `src/kitchen/vendor_skills/grafana/`. `kitchen setup`
installs them with the other skills.

| Group | Skills |
|-------|--------|
| grafana-app-sdk | `admission-control`, `app-sdk-concepts`, `cue-kind-definition`, `reconciler-logic` |
| grafana-cloud | `adaptive-metrics`, `admin`, `app-observability`, `assistant-mcp`, `cloud-integrations`, `cost-management`, `database-observability`, `dpm-finder`, `fleet-management`, `frontend-session-rca`, `infrastructure`, `loki-label-analyzer`, `ml-ai`, `oncall-irm`, `private-connectivity`, `prometheus-cardinality-troubleshooter`, `prometheus-label-strategy`, `send-data`, `synthetic-monitoring-checks`, `testing` |
| grafana-core | `alerting-irm`, `alloy`, `beyla`, `dashboarding`, `grafana-oss`, `opentelemetry`, `promql`, `skill-authoring` |
| grafana-datasources | `datasources-provisioning` |
| grafana-k6 | `k6`, `k6-browser-test`, `k6-cloud-investigate-test`, `k6-docs`, `k6-manage`, `k6-perf-test-website`, `k6-test-maintenance`, `k6-trend-analysis` |
| grafana-lgtm | `loki`, `mimir`, `performance-rca`, `profilecli-insights`, `prometheus`, `pyroscope`, `tempo` |
| grafana-plugins | `audit-and-reduce-dependencies`, `check-npm`, `grafana-scenes`, `plugin-bundle-size`, `react-19-plugin-migration` |

## Guard

`kitchen-guard` examines each command, file change and MCP call from an
agent before it runs. It allows the action, asks a person, or stops it.
[More about the guard](src/kitchen/core/guard/README.md)

## Models per role

The model of the Hermes `delegate_task` sub-agents is set in
`~/.config/kitchen/config.yaml`:

```yaml
models:
  hermes:
    subagent: Qwen3.8-Flash-Next-NVFP4-no-thinking  # delegate_task sub-agents
```

With Hermes, `kitchen setup` fills the role when it is missing. When the
profile's model ends in `-thinking` and the profile lists the same name
ending in `-no-thinking`, `subagent` gets that model. Setup then sets the
profile's `delegation.model` to the `subagent` model, so the research
sub-agents of `delegate_task` run without thinking; it saves a copy of
config.yaml first. Setup never changes a role you set. `--dry-run` prints
the changes only.

Your own session keeps the profile's model. `kitchen doctor` shows each
role's model and how to start your session on the model without thinking:
`hermes -p kitchen -m <model>`.

## Release

1. On `develop`, set `version` in `pyproject.toml` to the new version and
   push.
2. Merge `develop` into `main` with a fast-forward MR.
3. Tag the merged commit on `main` with the same version and push the tag:

   ```bash
   git fetch origin && git tag -a v0.2.0 origin/main -m "kitchen 0.2.0"
   git push origin v0.2.0
   ```

The tag pipeline publishes the package to this project's PyPI registry
(Deploy → Package registry), then creates the GitLab Release. It publishes
nothing when the tag is not on `main` or does not match the version in
`pyproject.toml`.
