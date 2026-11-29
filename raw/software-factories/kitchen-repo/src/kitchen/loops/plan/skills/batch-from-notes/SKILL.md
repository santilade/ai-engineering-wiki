---
name: batch-from-notes
description: Turn a page of notes (a meeting, a list of asks, work for teammates) into a batch - several Jira Stories with their Sub-tasks and owners - walked through with the person as a numbered list, written to plan.json of kind batch and rendered for approval. Use when the person brings notes rather than an idea to plan.
metadata:
  kitchen:
    trigger: notes the person wants turned into Jira Stories
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/plans/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: the person says go, plan validate passes and plan.html is rendered
    status: jira status
    evidence: .kitchen/plans/<slug>/plan.json of kind batch; plan.html
    env: [JIRA_URL, JIRA_PERSONAL_TOKEN]
---

# Batch from notes

A **batch** is a `plan.json` of kind `batch`: no test seams, touched
modules or risk; instead `stories`, each with its own slices. Slice shape,
approval, dry run, `jira create` and `jira.json` are the same as for a plan.
Fields are in `to-spec`'s `references/plan-json.md`, section Batch.

Write Story and slice titles and their text by the `writing` skill:
imperative titles, short active sentences. In chat with the person: short
sentences, active voice, no filler, one idea per sentence.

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

## Where it lives

- In `.kitchen/plans/` of the repository the work is about.
- When it spans several repositories or none, in `~/projects/jira`, set up
  with `kitchen init`. It has no git remote, so its slices carry a summary
  of the notes in Context and no plan link; the batch stays on the person's
  machine.

## Procedure

1. Read the notes. Look up what you can (existing issues, the Epic, who
   owns what) instead of asking.
2. `plan init <SLUG> --title "<what the batch delivers>"` in the right
   repository; the slug names the batch, such as `notes-2026-11-02`.
3. **Walk the person through the batch** as a numbered list, then wait:

   ```
   Story A. <title>  owner: <user or unassigned>
      1. <title>  [S]  blocked by: none  owner: <user>
         <what it delivers, one line>  (size: <reason>)
   ```

   Ask about missing work, merges or splits, owners, sizes and wrong
   blockers. The slicing rules of `to-slices` apply: one demoable
   behaviour per slice, at most 3 criteria, blockers only when real.
   Rework and show the whole list again until the person says go.
4. Write `plan.json`: `"kind": "batch"`, `problem` and `solution` in one or
   two sentences each, `out_of_scope`, `jira: {"epic": "<KEY>"}`, and
   `stories[]` of `{title, context, assignee?, acceptance_criteria?,
   slices}`. Remove the plan-only fields the skeleton carries
   (`acceptance_criteria`, `test_seams`, `touched_modules`, `risk`,
   `testing_decisions`).
   - `context`: where the work comes from, with a link to the notes where
     one exists, else a short summary of them.
   - A Story's criteria are `AC1`, `AC2`... with a `behaviour` each; its
     slices' `acs` name them, and every one is in some slice.
   - Slice ids `S1`, `S2`... are unique across the batch, so a blocker
     may sit in another Story.
   - `assignee` only where the person named one; unnamed stays unassigned.
   - Rules shared by every slice go once in a Story's context, or as a
     link, never copied into slices.
5. A window from the person goes to `schedule-slices` before approval.
6. `plan validate`, fix every line, `plan render --open`, and tell the
   person the batch is ready for approval. Run `plan approve` only when
   they say yes in chat; the guard asks them.
7. After approval, and the person's yes to pushing the shared develop:
   `plan publish`, then `jira create --slug <SLUG>` (dry run). Show the
   person the issue tree it starts with verbatim and wait for an explicit
   yes to it, even after an earlier "go ahead": the dry run is what they
   approve. Then `jira create --slug <SLUG> --apply`; the guard asks them
   once.

## Pitfalls

- Inventing work the notes do not ask for. A gap is a question for the
  person.
- Guessing owners.
- An Epic that does not exist: `jira create` refuses it. Kitchen never
  creates Epics.
- Copying private notes verbatim into slices the team will read.
