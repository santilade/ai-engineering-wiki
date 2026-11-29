---
name: architecture-survey
description: Survey a project's architecture - run quality survey for the measured findings, add judged ones (GitNexus coupling and blast radius, pattern drift against the patterns record, several ways of doing one task, artifact contracts, fake drift) each with a guardrail level and proposal, re-rank, render the page for the person to tick, and draft the patterns record when the project has none. Use only when the person asks for an architecture survey, for example before a big build.
metadata:
  kitchen:
    trigger: the person asks for an architecture survey, for example before a big build
    runtime: persistent-session
    writes: proposal
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the survey page is rendered and open for the person, and a drafted patterns record is on a branch for its MR when the project had none
    status: quality patterns
    evidence: the findings JSON and its page in the quality directory's survey folder; the tech-debt issues the person's approve command printed
---

# Architecture survey

Adapted from Matt Pocock's `improve-codebase-architecture` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

An architecture survey runs only when the person asks, every so often or
before a big build. `quality survey` measures what code and git history can
tell (long functions, pass-throughs, fan-in, import cycles, change hot
spots, grandfathered breaks and their trend, journal hot spots); you add
the architecture findings only reading the code shows; the person picks which are
real, and each one they approve becomes a tech-debt issue. You fix
nothing here: debt is fixed only in slices picked at tech-debt intake.

Write the survey, its findings and the patterns record by the `writing`
skill. A finding's `title` becomes the tech-debt issue's title: an
imperative of at most 8 words, such as "Split the long functions in
`app.core`". Its `summary` is the first paragraph of the issue (see
[The summary](#the-summary)). Its `proposal` becomes the issue's fix and
follows the sentence rules. Its `evidence` lines are data (`file:line` and
counts), outside the rules. `quality survey render` and `quality survey
approve` print `warn` lines on titles, summaries and proposals, and on each
finding without a summary; fix them before the person approves. In chat with the person:
short sentences, active voice, no filler, one idea per sentence.

## Procedure

1. `quality survey` writes the findings JSON (`wrote  <path>`) and prints
   one `finding` line per measured finding. Before it measures, it
   refreshes the GitNexus index, or creates the index when the project has
   none. It prints `refreshed gitnexus`, `bootstrapped gitnexus` or
   `skipped gitnexus ...: <reason>`. It leaves out the survey excludes:
   fixture folders, the repositories of eval cases and the globs in
   KITCHEN.md `survey_exclude`; `note  survey: left out ...` names them
   when it left out files. Read the patterns record
   (`quality patterns --list`) and the measured findings before judging.
2. **Judge.** Use GitNexus (`query`, `context`, `impact`) on the hot spots
   and the high fan-in modules, and add the findings it shows. If step 1
   printed `skipped gitnexus`, there is no graph. Then judge from the code
   alone, say in each judged finding's evidence that it has no graph, and
   tell the person the reason from the skipped line. The judged findings
   are:
   - coupling: modules that change together or reach into each other's
     internals;
   - blast radius: a symbol whose change reaches far more than its job
     needs;
   - pattern drift: code doing a task the patterns record covers another
     way, citing the entry;
   - several ways of doing one task: two or more patterns for the same
     task, none or more than one in the record;
   - artifact contract (`artifact-contract`): a file or folder that one
     side writes through a typed model (a pydantic model, a dataclass, a
     serializer) and another side reads as raw dict or JSON access, or
     writes raw and reads through the model, so the reader and the writer
     can drift apart. For example, the writer dumps a model with a
     `{verifications, actions}` object and one reader indexes it as a
     list. The evidence has one `writer: <file:line> ...` line and one
     `reader: <file:line> ...` line for each side;
   - fake drift (`fake-drift`): a test fake or stub of an outside API (an
     HTTP client, an SDK response, GitLab, an LLM provider) whose shape no
     recorded real response or real type backs, so the tests pass against
     a shape the real API does not return. The evidence has one
     `fake: <file:line> ...` line and one `real: <file:line> ...` line
     that names the real call site or type the fake copies;
   - the design red flags that show in the code (shallow module,
     information leakage, temporal decomposition, pass-through method,
     split ownership, importable internals, hand-synced list).
   Judge nothing under the survey excludes: that code is test or eval
   data, not the project's.
   Append each to `findings` with the same fields as the measured ones:
   `id` (unique, such as `pattern-drift-1`), `kind`, `title`, `summary`, `evidence`
   (`file:line` lines), `level` (the highest guardrail level that works:
   architecture, check, test, text), `proposal` and `key` as
   `<kind>:<module>:<rule>`, one per rule in a module, not one per break;
   `<rule>` is the patterns entry's name when the finding cites one.
   Reuse a measured finding's key when yours is the same finding.
   Each measured finding comes with a template summary from its data.
   When the code tells you more (what the long function mixes, which
   callers the cycle hurts), replace that summary with your own.
3. **Re-rank** every finding: 1 is the one that costs most to leave
   (blast radius, how often the journal shows fixes there, grandfathered
   breaks). Ranks are unique.
4. `quality survey render` writes the page next to the JSON and prints its
   path; open it for the person. Before it writes, it warns on each finding
   whose evidence names only files under the survey excludes; take those
   findings out of the JSON and render again. Against the survey before
   it, it prints a `new` or `resolved` line per finding, matched by key,
   and a count with the unchanged ones; the page marks the new findings
   and lists the resolved ones. Tell the person what is new and what went
   away. It shows one ranked table with a tick per
   finding and the approve command for the ticked ones.
5. The person ticks the real findings and runs the copied `quality survey
   approve --findings <file> <ids>` command; the guard asks when an agent
   runs it. Each approved finding opens or updates one tech-debt issue,
   keyed so a later survey updates it. The command prints each issue's
   number, title, state and URL. `quality issues` lists the tech-debt
   issues later, with number, state, key and URL; use it, never the
   GitLab API by hand.

## The summary

A finding's `summary` is one paragraph of 2 to 4 sentences, in the
descriptive sentence rules of the `writing` skill. A reader of the issue
learns from it what is wrong and what to do, without the evidence. Say,
in this order:

1. What is wrong, with the module or file and a number: "`app.core` has 3
   functions over 80 lines".
2. Why it matters: the risk or the cost of leaving it. Name who or what it
   hurts: a change that breaks callers, a review that grows, a test that
   cannot reach one step.
3. What the fix is, in one sentence. The `proposal` gives the detail.

For example: "`app.billing` and `app.orders` import each other. A change in
one of them can break the other, and no test can load one of them alone.
Move the shared price types into `app.prices`, and forbid the way back with
an import contract."

Use the ontology's terms. Do not list the evidence: the issue shows it
under the summary.

## A project without a patterns record

`quality survey` prints `note  no patterns record at <path>`. Then draft
`.kitchen/patterns.md` (or the path KITCHEN.md `patterns` names) from the
code: for each kind of task the code does several times, the one supported
way, in the entry shape, with Task, Way, Example (a path and a symbol),
Not, Enforced by ("review only" unless a check enforces it), Why and
Status (`current`):

    ## Commands print one line per change

    - Task: a CLI command that changes things
    - Way: print `<verb>  <thing>` per change, exit non-zero on the first failure
    - Example: src/app/cli/start.py run
    - Not: logging, summaries at the end
    - Enforced by: review only
    - Why: one line per change reads the same in every command
    - Status: current

Leave out what kitchen standards and public tools (ruff, mypy) already
cover. Run `quality patterns` until it prints no `fail` line, commit the
draft on its own branch and give it to the person for review in an MR; the
record changes only through MRs. Where the code does a task two ways, the
draft names the better one and the survey lists the other as a finding.

## Pitfalls

- Running a survey the person did not ask for.
- One finding per break instead of one per rule in a module.
- A judged finding without `evidence` or `summary`, or a key that is not
  `<kind>:<module>:<rule>`.
- A summary that repeats the title or lists the evidence instead of saying
  why the finding matters.
- Running `quality survey approve` yourself, or fixing what the survey
  found.
- Copying public standards or kitchen standards into the drafted record.

## Verification

The page lists every finding in rank order, and the findings JSON passes
`quality survey render` without a `fail` line.
