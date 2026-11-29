---
name: to-spec
description: Turn the decisions already made into one plan for an idea - problem, solution, acceptance criteria tied to test seams, implementation decisions, risk estimate - written to .kitchen/plans/<slug>/plan.json and rendered for approval. No new interview, only synthesis. Use after grill-with-docs, after a cleared pathfinder map, or when the deciding is already done.
metadata:
  kitchen:
    trigger: a shared understanding of one idea, after grill-with-docs or a cleared pathfinder map
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/plans/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: plan validate passes and plan.html is rendered; the person approves
    status: plan status
    evidence: .kitchen/plans/<slug>/plan.json and plan.html
    env: [JIRA_URL, JIRA_PERSONAL_TOKEN]
---

# To spec

Adapted from Matt Pocock's `to-spec` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

Synthesise what the conversation already settled into a plan. Do not
interview again: if something is missing, it goes under `open_questions`,
and an open question blocks approval.

One plan per idea, however many slices it becomes: on a project tracked in
Jira, `to-slices` splits it into slices before approval. After a pathfinder map, the plan goes next to the
map and draws on its closed nodes and their answers.

Write every plan text by the `writing` skill: an imperative title of at most
about 8 words, short active sentences, one condition per acceptance
criterion. In chat with the person: short sentences, active voice, no
filler, one idea per sentence.

## Environment

`jira` needs `JIRA_URL` and `JIRA_PERSONAL_TOKEN` (a Jira personal access
token). Tokens live in your harness's own environment: Hermes loads
them from `~/.hermes/profiles/kitchen/.env`, OpenCode from the environment it was started
in. Kitchen never stores a token and reads none from
`~/.config/kitchen/.env`; `JIRA_URL` may sit there or in the
environment. When `jira` says one is not set, tell the person where it
goes; never ask them to paste a token, and never print, echo or `cat` one
(the guard blocks that).
When `kitchen doctor --project` reports them set, they are already in your
environment: run `jira` directly and never load a `.env` file yourself.

Read Jira through the `jira` CLI first: `jira status --slug <SLUG>` shows
each of a plan's issues (key, status, assignee, Target start and end,
summary, who last edited it), and `jira check` and `jira drift` cover the
project's facts and the work out of step. Send a direct HTTP GET with the
person's token only for what no `jira` subcommand shows (an issue's
description, say), and never write to Jira over HTTP.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## Procedure

1. `plan init <SLUG> --title "<the change as an order>"`. It switches to
   the `plan/<SLUG>` branch, creating it if needed. After a map, use the
   map's slug and check `plan validate` reports the map clear.
2. Explore the code the plan touches, if you have not. Use the ontology's
   words throughout and respect the ADRs in the area. When the plan already
   has slices in Jira (a `jira.json` sits next to `plan.json`), run `jira
   status --slug <SLUG>` before changing it: Jira is the source of truth for
   where work stands, the plan for what is wanted. Plan around Done and In
   Progress work and around issues teammates added (`not in plan`), and
   ask the person about slices `edited by` a teammate.
3. **Find the test seams.** The places a test can prove the change from the
   outside. Prefer existing seams to new ones, the highest one possible, and
   as few as possible: one is ideal. Check with the person that the seams
   match what they expect before going on.
4. **Design check**, before writing the implementation decisions:
   - Name the pattern each decision follows: an entry from `quality
     patterns --list` (kitchen standards, then the project's patterns
     record), or `new` when none fits.
   - Design it twice when the plan adds a module, changes a public
     interface or introduces a pattern not in the record: two structurally
     different designs, and the decision's Alternatives considered says why
     one won. When the choice needs seeing, it is a prototype node on the
     map. Small changes inside existing patterns are exempt.
   - Look for the eight red flags: shallow module, information leakage,
     temporal decomposition, pass-through method, split ownership, two ways
     to do one task, importable internals, hand-synced list.
   - Apply the deep-module tests: a small interface that is the test
     surface, the deletion test (deleting the module would spread its
     complexity to its callers), a real seam to swap it.
   - Red flags you keep go to `red_flags` as advice for the person; they do
     not block. A design question the check leaves open goes back to
     grilling (`grill-with-docs`), not into the plan.
5. Fill `plan.json` (fields in `references/plan-json.md`):
   - `ticket`: the work's own Jira ticket when it has one, else the slug.
     Never the Epic or initiative it lands under: those go in `jira.epic`,
     and `jira create` makes the Story and records its key in `jira.json`.
   - `problem` and `solution`: one or two sentences each, from the user's
     side.
   - `acceptance_criteria`: `AC1`, `AC2`... Each is one behaviour someone
     can observe, and names the seam that proves it. These ids follow the
     work into slices, test names, the drift check and the MR.
   - `implementation_decisions`: modules and interfaces built or changed,
     schema and API changes, technical clarifications, each as `{decision,
     pattern, alternatives?}` from the design check. No file paths: they
     go stale. A snippet only when it states a decision more precisely than
     prose (a state machine, a schema, a type), trimmed to the decision.
   - `red_flags`: the design check's advice, one line each.
   - `testing_decisions`: what a good test looks like here (external
     behaviour only), the modules tested, the prior art to copy.
   - `touched_modules`: component ids or labels from the canonical map;
     `plan validate` lists the ids.
   - `risk`: reversibility, entanglement, impact, each 1 to 3 with one line
     why, by the operating model's Risk score table.
   - `out_of_scope`, `open_questions`, `adrs` (records written during the
     grilling), `notes`.
   - Optionally `explanation.html` next to it: diagrams or options
     considered, as an HTML fragment. No agent reads it; it is for the
     person.
6. `plan validate`, fix every line it prints. On a project whose
   `.kitchen/KITCHEN.md` has a `jira` block, hand off to `to-slices` here: it writes
   the breakdown into `plan.json` and ends at step 7.
7. `plan render --open`, and tell the person the plan is ready. Approval is
   theirs: they read the plan and say so in chat. Only then run `plan
   approve`, after one paragraph on what it records (the `writing` skill,
   before a command that asks the person); the guard asks them. It refuses
   while questions are open and records the hash of the version they read.
8. Commit the plan on the planning branch. Once `plan status` reports it
   approved, `plan publish` merges the branch into develop and pushes it.
   Publishing pushes to the shared develop: ask the person first and wait
   for their yes, every time, a second publish too (after `jira create`
   adds `jira.json`, say). Never publish in the same breath as a commit.

## Pitfalls

- Interviewing again. Unknowns become open questions.
- Criteria that describe code rather than behaviour.
- Several seams where one would do.
- File paths in decisions.
- A decision with no pattern named, or a new module, public interface or
  pattern with one design only.
- Fixing tech debt the plan did not pick: debt is fixed only in slices
  picked at tech-debt intake (`tech-debt-intake`).
- Marking the work ready or creating slices. Readiness is the person's
  approval; the breakdown comes from `to-slices`, the Jira issues from
  `jira create` after approval.
- Merging or pushing the planning branch with git. `plan publish` is the
  only way, and only after approval and the person's yes to publishing.
- A commit subject led by a key that is not the plan's: `plan publish`
  and the commit-msg hook refuse it. Keyless subjects are fine.
