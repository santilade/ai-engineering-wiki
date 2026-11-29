---
name: to-slices
description: Split a written plan into its Jira breakdown - the Epic and numbered slices with what to build, plan ACs, blockers and sizes - by walking the person through a numbered list until they say go, then writing it into plan.json before approval. Use right after to-spec on a project tracked in Jira.
metadata:
  kitchen:
    trigger: a plan.json written by to-spec, on a project whose KITCHEN.md has a jira block
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/plans/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: the person says go, plan validate passes and plan.html shows the breakdown
    status: jira status
    evidence: the jira block and slices in .kitchen/plans/<slug>/plan.json; plan.html
    env: [JIRA_URL, JIRA_PERSONAL_TOKEN, CONFLUENCE_URL, CONFLUENCE_PERSONAL_TOKEN]
---

# To slices

The plan says what to build; the breakdown says in which pieces. It lives in
`plan.json`, so one `plan approve` covers the plan and its slices, and
`jira create` turns them into one Story under the Epic with one Sub-task per
slice. Fields are in `to-spec`'s `references/plan-json.md`.

Write slice titles and `build` text by the `writing` skill: each title an
imperative verb phrase of at most about 8 words, such as "Record the
component version in run.json". In chat with the person: short sentences,
active voice, no filler, one idea per sentence.

## Environment

`jira` needs `JIRA_URL` and `JIRA_PERSONAL_TOKEN` (a Jira personal access
token). `jira check` reads the team's rules page
with `CONFLUENCE_URL` and `CONFLUENCE_PERSONAL_TOKEN` and skips it without
them. Tokens live in your harness's own environment: Hermes loads
them from `~/.hermes/profiles/kitchen/.env`, OpenCode from the environment it was started
in. Kitchen never stores a token and reads none from
`~/.config/kitchen/.env`; `JIRA_URL` and `CONFLUENCE_URL` may sit there or in the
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

## Slicing rules

- A **slice** is one vertical, demoable behaviour that one working
  session can finish. A plan that fits one session is one slice; never
  split for the sake of it.
- Aim for at most 3 plan acceptance criteria per slice. Every plan AC is in
  some slice; `plan validate` fails otherwise and warns above 3.
- `blocked_by` only when a slice genuinely cannot start before another
  finishes. A preferred order is not a blocker.
- Prefactoring is its own first slice. A wide mechanical change is expand,
  migration batches each blocked by expand, then contract.
- **Size** is load, not an estimate: `S`, `M` or `L` (1, 2 and 4 units, and
  as many working days). Propose one per slice with a one-line reason; the
  person adjusts it.
- Title: the behaviour the slice makes work, in plain words, at most about
  80 characters, no prefix. `build` is that behaviour from the user's side.
  No file paths, line numbers or code; a module or interface name is fine.
- **Kind**: a slice is `code` unless it is work a person does. Set `kind`
  to `release` (a release to an environment, such as the POC), `docs` (a
  documentation page) or `other` (an access request, a meeting outcome);
  leave it out for code. Only a code slice gets a branch. An AC
  that is only in non-code slices is proven by evidence, not a test: leave
  its `seam` empty in the plan, and tell the person they attach the
  evidence when the slice is done (Done in Jira, or `plan slice done Sn
  --evidence <link>` without Jira, which only they run). A code slice that
  needs a non-code slice first names it in `blocked_by`.
- **Branch**: give each code slice a `branch`, the short name its branch
  carries after the key (`feature/AIH-1157-record-component-version`): a
  kebab-case slug of two to four meaningful words, at most 40 characters,
  lowercase letters, digits and single dashes. Name what the slice changes,
  not the whole title; `plan validate` checks the format.
- Leave `assignee` out unless the person names one.

## Procedure

1. Read `plan.json`, the closed path nodes behind it if there is a map, and
   the project's `jira` block in `.kitchen/KITCHEN.md`.
   When the plan already has slices in Jira (a `jira.json` sits next to
   it), run `jira status --slug <SLUG>` first. Jira is the source of truth
   for where work stands, the plan for what is wanted: keep Done and In
   Progress slices as they are unless the person says otherwise, plan
   around issues teammates added (`not in plan`), and ask about slices
   `edited by` a teammate before you rewrite them.
2. **Propose the Epic**: the project's `jira.epic` (the current stage Epic)
   unless the plan belongs elsewhere. `jira check` confirms the project's
   Epic exists in Jira; for another Epic, ask the person for its key.
   Kitchen never creates Epics.
3. **Walk the person through the breakdown** as a numbered list, one block
   per slice, then wait:

   ```
   1. <title>  [M]  blocked by: none  ACs: AC1, AC2
      <what it delivers, one line>  (size: <reason>)
   2. <title>  [S]  docs, done by a person  blocked by: 1  ACs: AC3
      <what it delivers, one line>  (size: <reason>)
   ```

   Ask about granularity, wrong edges, merging or splitting, and sizes.
   Rework and show the whole list again until the person says go.
4. Write `jira: {"epic": "<KEY>"}` and `slices` into `plan.json`: ids
   `S1`, `S2`... in the order shown, blockers by id, `kind` on every
   slice that is not code, and `branch` on every code slice.
5. If the person gives a window ("we start Monday, two weeks"), hand off to
   `schedule-slices` before rendering, so the dates are approved with the
   plan.
6. `plan validate`, fix every line it prints. `plan render --open` and tell
   the person the plan and its slices are ready for approval. Run `plan
   approve` only when they say yes in chat; the guard asks them.

## After approval

The person approves, then `plan publish` merges the planning branch (Jira ticket
links point at the plan on develop). Publishing pushes to the shared
develop: ask the person first and wait for their yes, for this publish and
any later one (the one that carries `jira.json`, say). Then:

1. `jira create --slug <SLUG>`: the dry run. It starts with the tree of
   issues it would make (the Epic, the Story, each Sub-task with its
   project, label and Blocks links). Show the person that tree verbatim,
   not a summary of it, and the writes after it when they ask.
2. Wait for an explicit yes to that dry run, even when they said "go ahead"
   earlier: the dry run is what they approve. Then `jira create --slug
   <SLUG> --apply`; the guard asks them once. Commit `jira.json` next to
   the plan.
3. A plan changed after creation is re-approved by the person, then `jira
   sync --slug <SLUG>`: the dry run, shown verbatim the same way, and
   `--apply` only on their yes to it. Removed
   slices are listed for the person to close by hand. A slice a teammate
   edited in Jira is left as is and listed; the person merges the edit into
   the plan or names it with `--overwrite <key>`.

Once `jira.json` holds the keys, name each slice to the person by its Jira key (`AIH-902`), not its slice id; `S1` stays inside `plan.json`. Work on a code slice starts by hand: `wt new` makes its branch and worktree, and `jira start <KEY> --apply` moves its issue to In Progress.

## Pitfalls

- Applying a Jira write in the same turn as its dry run, or after showing
  only a one-line summary of it.

- Horizontal slices (all the schema, then all the API): nothing demoable
  until the last one.
- Blockers that encode a preference; they serialise the schedule for no
  reason.
- Writing slices before the person says go.
- Copying the plan's shared rules into slices; they live once in the plan.
- Running `jira create` before approval: it refuses an unapproved or stale
  plan.
