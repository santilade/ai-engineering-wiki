---
kitchen_version: "0.1.0"
protected_branches: [develop, main]
guarded_paths:
  - .pre-commit-config.yaml
  - "**/conftest.py"
  - AGENTS.md
  - .kitchen/KITCHEN.md
requires_env:
  - GITLAB_TOKEN
architecture_map: docs/architecture.mmd
ontology: .kitchen/ontology.md
guard_rules: []
overrides: []
---

# kitchen: how this kitchen runs

The chain repository is itself a restaurant: it follows its own rules. The
canonical map in `docs/architecture.mmd` is the picture every explanation of
a change here is cut from.

## Owners

- santiago.parlade

## One-way doors

- `kitchen setup` edits files outside the repository (harness configs). A
  code revert does not undo an already-applied setup; the `.kitchen-bak`
  backups do.

## Overrides

None.
