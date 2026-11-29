---
type: grilling
status: closed
blocked_by: [1, 2, 3]
claimed_by: ""
gist: "docs/patterns.md named in KITCHEN.md, project-specific only (public standards in\
  \ tools, kitchen's in the package); entry: task, one way, example, not, enforced\
  \ by, why, status; changes by MR from retro or switches, first draft by the survey;\
  \ read by every loop"
---
# The patterns record

## Question

Where does a project keep its patterns record, in what shape (one supported way per task, its best example, when it applies, the check that enforces it, the ADR behind it), who writes and changes it, and how do planning, implementers and reviewers read it?

## Answer

Decided with the person, 2026-10-25.

- Three layers of standards; only the last is per project. Public standards
  (PEP 8, style guides, deep modules, design red flags) live in tools (ruff
  rule sets, mypy strict) and in the review bot's reviewers, never copied.
  Kitchen standards, shared by every project kitchen serves, ship with the
  kitchen package (One project or every project, 13). The project's patterns
  record holds only what is specific to that codebase.
- The architecture map says what is (components and their relations); the
  patterns record says how the project builds things: for each kind of task,
  the one supported way and its best example.
- It is `docs/patterns.md`, its path named in KITCHEN.md (`patterns:`), one
  Markdown file with a fixed shape that a small validator checks, like the
  ontology. Reviewers and the loops read it from develop, so an MR cannot
  change its own rules.
- An entry holds: name; the task it covers; the one supported way; the best
  example (path and symbol); what not to do instead; what enforces it (a
  check, or "review only"); why (an ADR link); status (current, or being
  replaced by another entry).

      ## Commands print one line per change

      - Task: a CLI command that changes things
      - Way: print `<verb>  <thing>` per change, exit non-zero on the first failure
      - Example: src/kitchen/jira/start.py run
      - Not: logging, summaries at the end
      - Enforced by: review only
      - Why: docs/adr/0003-...
      - Status: current

- It changes only through normal MRs the person approves: from retro
  proposals, a pattern switch, or by hand. Its first version is drafted by
  the architecture survey from the existing code and reviewed by the person.
- Every loop reads it by entry: `to-spec` names the pattern each
  implementation decision follows; the Coordinator puts the entries that
  match a slice into its brief, and GitNexus finds the example; the review
  bot's design and complexity reviewers get it (The design reviewer, 08); the
  retro and the survey read it and propose changes.
