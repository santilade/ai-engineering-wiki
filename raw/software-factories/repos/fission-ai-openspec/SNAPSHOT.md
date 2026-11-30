Markdown files copied from https://github.com/Fission-AI/OpenSpec on 2026-11-29 (shallow clone, default branch `main`), commit bf31e0b (2026-11-29), package version 2.2.0.

The docs site https://openspec.dev/docs is built from `docs-lab/` (per `docs-lab/README.md` and `website/docs.sync.config.mjs`). Many `docs-lab/` pages are still skeletons (headings and an HTML comment brief). The older `docs/` tree is fuller and is the source of facts for the rewrite.

Copied:
- `README.md`
- `docs/` (the older documentation tree, including `docs/stores-beta/`)
- `docs-lab/` (the tree that the live docs site builds from, including `Notes.md` with the maintainers' brief)
- `skills/` (the `SKILL.md` files that OpenSpec installs into AI tools)

Left out:
- `AGENTS.md`, `test/AGENTS.md`, `openspec/work/AGENTS.md`: agent instructions for contributors; kept out so Claude Code does not load them as vault instructions.
- `CHANGELOG.md`, `CONTRIBUTING.md`, `MAINTAINERS.md`, `SECURITY.md`, `install.md`, `README_OLD.md`, `openspec-parallel-merge-plan.md`.
- The project's own `openspec/` tree (its specs, changes and explorations), source code, tests, `website/`, `scripts/`, assets, `LICENSE` (MIT).
