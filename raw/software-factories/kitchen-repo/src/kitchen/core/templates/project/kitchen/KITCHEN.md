---
kitchen_version: "$kitchen_version"
protected_branches: [develop, main]
# Files an agent in a guarded role may not change: its own checks. The MR
# description flags a person's edits to them; the guard never blocks those.
guarded_paths:
  - .pre-commit-config.yaml
  - .gitlab-ci.yml
  - .gitlab/**
  - "**/conftest.py"
  - .agents/skills/**
  - AGENTS.md
  - .kitchen/KITCHEN.md
# Environment variables a person needs before working here. `kitchen doctor
# --project` says which are set in the current environment, never their
# values. Tokens live in the harness's own environment (Hermes ~/.hermes/profiles/kitchen/.env,
# OpenCode's environment), never in kitchen's env file.
$requires_env
# Project guard rules, checked before the chain's built-in policy. First match
# wins. decision: allow | ask | block; match on tool, command, path (globs).
guard_rules:
  - name: no-jira-delete
    decision: block
    tool: "mcp*jira_delete*"
    reason: deleting Jira issues is a person's decision
# One entry per chain procedure this project changed, and why.
overrides: []
# The canonical architecture map every explanation derives its picture from.
# Mermaid flowchart (.mmd) or draw.io (.drawio). Remove the key if none exists yet.
$architecture_map
# The project's domain words, the words to avoid, and how terms relate.
ontology: .kitchen/ontology.md
# GitLab project facts for `mr`, over the instance file in
# ~/.config/kitchen/gitlab/<instance>.yaml: the project path, the push gate's
# checks in order, target_branch when MRs do not go to develop, and
# data_paths, the folders that hold data, not code. The review bot reviews
# the MR in GitLab CI.
$gitlab
# Jira project facts for `jira`, over the instance file in
# ~/.config/kitchen/jira/<instance>.yaml: the initiative key, its label and
# the current stage Epic, each confirmed by a person.
$jira
# How this project builds things: one supported way per kind of task, checked
# by `quality patterns`. Default: .kitchen/patterns.md. Kitchen standards apply
# on top of it; switch one off only with a reason.
# patterns: .kitchen/patterns.md
# patterns_off:
#   - entry: Tests come first at the plan's seams
#     reason: why it does not hold here
# Paths the architecture survey leaves out, as globs from the project root
# (`*` matches across `/`; a leading `**/` also matches at the root). They add
# to the defaults: tests/fixtures/**, **/fixtures/** and eval/cases/**/repo/**.
# survey_exclude:
#   - vendor/**
# Where `wt` puts worktrees. Default: a sibling directory named <repo>.worktrees
# worktrees_root: ../$project_name.worktrees
---

# $project_name: how this kitchen runs

This project follows the chain standards at the version above. The operating
model describes the gates, roles and loops; this file records what is
specific here.

## Owners

- $owner

## Release profile

Library: no environments, so no release branch. `develop` reaches `main`
by a reviewed fast-forward MR, and a tag on `main` is the release.

Change it to the service profile when the project gets environments:
`release/<x.y.z>` from `develop`, deployed to staging, bugfixes on the
release branch, a fast-forward MR to `main` after sign-off, the tag on
that commit, and the release branch merged back into `develop`. The
`gitflow` skill has both profiles. Tags go only on `main`; nobody moves
or reuses a tag.

## One-way doors

Paths whose changes cannot be undone with a revert. Any change touching them
scores 3 on reversibility and gets full review.

- (none yet)

## Overrides

None. When this project adapts a chain procedure, list it under
`overrides` in the front matter and explain the reason here.

## Handover notes

What a new owner needs to know that is not in AGENTS.md.
