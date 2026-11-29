---
destination: plan
adr: ""
---
# Run the quality loop: patterns, design checks, retro and tech debt

## Destination

An approved plan for the quality loop: a written record of each project's
patterns (one supported way per task, with its best example), used in four
places. Planning follows it and checks a plan's design (deep modules, a
simpler design tried first); review checks changes against it; a retro
turns mistakes seen twice into guardrails at the highest layer that works
(architecture, then checks, then text) through proposals the person
approves; and a tech-debt loop surveys the codebase, freezes what new
guardrails flag in a baseline and pays it down in small slices through the
implementation and MR loops, including switching from one pattern to
another.

## Notes

- Source: `~/projects/ai-engineering-workbook.md` ("Environment design:
  encode lessons in structure", "Determinism vs judgement"), Matt Pocock's
  skills (github.com/mattpocock/skills at 49dd158: `codebase-design`,
  `improve-codebase-architecture`, `retro`, `setup-ts-deep-modules`) and
  poteto's pstack (github.com/cursor/plugins/tree/main/pstack at dbf4981:
  `principle-encode-lessons-in-structure`, `correct`, `architect`, `reflect`,
  `no-comments`). Both fix a mistake seen twice at the highest layer that
  works: architecture, then types, lint and CI, then skills and rules, then
  human review.
- What kitchen has: import-linter contracts, ruff, mypy, pre-commit, GitNexus,
  the ontology, the canonical map, ADRs; the push gate and `implement check`
  run a project's checks; the review bot (ai-code-review, a separate
  repository) reviews MRs; `jira drift` with a proposals file the person
  approves is the prior art for proposals.
- The person asked to be asked as little as possible: research nodes settle
  facts, and each grilling node comes to the person with a recommendation
  drawn from the research.
- Standing preferences: the person approves plans and merges; one-line
  commit messages, no AI attribution; kitchen code is standard library plus
  PyYAML; comments describe current code.
- Skills every session consults: `grilling`, `domain-modeling`, `research`,
  `prototype`.

## Decisions so far

- [What Pocock's quality skills do](nodes/01-what-pocock-s-quality-skills-do.md): codebase-design is vocabulary; the survey writes a throwaway report and only accepted ADRs and glossary terms; retro routes one session's lessons to checks, CODING_STANDARDS.md or steering files; deep modules via import rules; no lasting record or baseline
- [Where kitchen's mistake signals live](nodes/04-where-kitchen-s-mistake-signals-live.md): Only the review bot's ledger is durable and groupable (category per finding, dismissed when declined); implement state is structured but local; other signals have no category or live only in the session
- [How the review bot could check design](nodes/05-how-the-review-bot-could-check-design.md): ai-code-review already has design and complexity reviewers; feed them the patterns record and plan decisions through a collector or the conventions file, read from the target branch; no dedicated design reviewer elsewhere either
- [What poteto's quality skills do](nodes/02-what-poteto-s-quality-skills-do.md): correct: classes of mistakes, a class seen twice fixed at the highest layer, proven by putting a past mistake back, rule-to-enforcer table, add-more-only ratchet, exceptions with expiry; architect's eight red flags and two designs; no stored counter
- [Industry practice for guardrails and baselines](nodes/03-industry-practice-for-guardrails-and-bas.md): Architecture as dependency rules, patterns as lint rules whose message names the fix, existing violations frozen in a committed ratchet baseline; ruff and mypy have no baseline, so kitchen needs a small per-project baseline file
- [The patterns record](nodes/06-the-patterns-record.md): docs/patterns.md named in KITCHEN.md, project-specific only (public standards in tools, kitchen's in the package); entry: task, one way, example, not, enforced by, why, status; changes by MR from retro or switches, first draft by the survey; read by every loop
- [The design check in planning](nodes/07-the-design-check-in-planning.md): to-spec checks design and records it in plan.json (pattern per decision, alternatives considered); rubric: patterns record, eight red flags, deep-module tests; design twice for a new module, interface or pattern; validate gates the mechanical part, red flags are advice
- [The design reviewer](nodes/08-the-design-reviewer.md): The bot's existing design and complexity reviewers; the plan block adds decisions with their patterns and alternatives, design and complexity declare plan, docs/patterns.md through the conventions pointer; breaches are suggestions; findings name the entry for the retro
- [The retro](nodes/09-the-retro.md): Retro on request; hand-offs capture cases quietly into a local journal, plus the bot's ledgers from GitLab; the retro names classes, the CLI counts two in different MRs or slices; a proposals file the person accepts, backlogs or rejects
- [The guardrail ladder](nodes/10-the-guardrail-ladder.md): Four rungs (import contract or refactor; ruff rule, type or stdlib ast rule with Violation/Fix/Why; test; text), highest that works; a test puts the past mistake back; accepted proposals become tech-debt issues picked at intake; text retires in the MR that adds its check
- [The tech-debt loop](nodes/11-the-tech-debt-loop.md): Survey on request; approved findings and accepted retro proposals become GitLab tech-debt issues (hidden key, one ask per batch); a tech-debt intake groups, ranks and picks with the person into a plan; one committed ratchet baseline; no side fixes
- [Switching patterns](nodes/12-switching-patterns.md): Decided by an ADR, then one plan migrates every use in slices, the old entry marked being replaced; its last slice adds the guardrail forbidding the old pattern and removes the old entry
- [One project or every project](nodes/13-one-project-or-every-project.md): Kitchen ships its patterns record and ast rules, inherited by every project (switched off only with a reason); upgrades freeze new violations into the baseline; retro marks 'for every project', the person decides, an issue opens in the kitchen repository, built by hand
- [The quality loop's words](nodes/15-the-quality-loop-s-words.md): Ontology terms added: Quality loop, Patterns record, Pattern, Kitchen standards, Alternatives considered, Quality signal, Signal journal, Lesson, Retro, Retro proposal, Guardrail, Guardrail level, Grandfathered breaks, Architecture survey and finding, Tech-debt issue and intake, Pattern switch
- [Where kitchen's own issues live](nodes/16-where-kitchen-s-own-issues-live.md): A GitLab project for kitchen, created by the person later; no kitchen issue opens before it exists, so 'for every project' proposals stay backlogged until then
- [What the survey report looks like](nodes/14-what-the-survey-report-looks-like.md): HTML page with one ranked table: approve checkbox, finding, kind, guardrail level, proposal; evidence on row click; approved rows open tech-debt issues (prototype/KITCHEN-12-survey-report, variant B)

## Not yet specified

## Out of scope
