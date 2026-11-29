---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Architecture as dependency rules, patterns as lint rules whose message names the\
  \ fix, existing violations frozen in a committed ratchet baseline; ruff and mypy\
  \ have no baseline, so kitchen needs a small per-project baseline file"
---
# Industry practice for guardrails and baselines

## Question

How do teams encode architecture and patterns as checks and pay down what they flag: fitness functions (Building Evolutionary Architectures), import-linter, ArchUnit, dependency-cruiser, custom ruff or semgrep rules, lint baselines and bulk suppressions (eslint, betterer, mypy, ruff per-file ignores), OpenAI's golden principles and gardener agents; what of it suits a Python project with standard library plus PyYAML tooling?

## Answer

Teams turn architecture into dependency rules (import-linter, ArchUnit, dependency-cruiser) and patterns into lint rules whose message names the fix (semgrep's required `message`, import-linter 2.14+'s `broken_contract_guidance`, OpenAI's custom linters). They adopt a new rule by freezing existing violations in a committed baseline that works as a ratchet: new violations fail and fixed ones must be removed, so debt only shrinks (ArchUnit `FreezingArchRule`, eslint 9.24+ `eslint-suppressions.json` counting per file and rule, betterer, mypy-baseline with burndown, dependency-cruiser `--baseline`; import-linter's `ignore_imports` already fails on a stale entry). ruff has no custom rules and no baseline (issues #283, #1149) and mypy has none, so kitchen would need its own small baseline layer: a per-project file of counts per rule and file, eslint style, filled from each tool's JSON output. Project-specific rules could be semgrep YAML (cross-language, large dev dependency), a pylint plugin (a second linter) or a stdlib `ast` script as a local pre-commit hook (no new dependency, Python only). OpenAI's golden principles and cleanup agents and the fitness-function book are second-hand only (pages refused). Findings: [research/03-industry-practice-for-guardrails-and-bas.md](../research/03-industry-practice-for-guardrails-and-bas.md)
