---
name: project-init
description: Set a repository up for kitchen - run kitchen init on a branch, which discovers the architecture map, GitLab project, checks and Jira instance; search Jira read-only for the initiative, label and epic and confirm them with the person in one question; check with kitchen doctor, mr check and jira check, and show the person the full diff before anything is committed. Use when the person asks to init, set up or onboard a repository for kitchen, or when mr or jira fails because the project has no KITCHEN.md.
metadata:
  kitchen:
    trigger: the person asks to set a repository up for kitchen, or mr or jira reports a missing KITCHEN.md fact
    runtime: persistent-session
    writes: repo
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: KITCHEN.md holds the GitLab and Jira facts, the ontology and the map are the project's own, kitchen doctor --project, mr check and jira check pass, and the person has seen the diff
    evidence: the init branch, the check output and the diff shown in the session
    env: [GITLAB_TOKEN, JIRA_URL, JIRA_PERSONAL_TOKEN]
---

# Set a repository up for kitchen

Write KITCHEN.md and AGENTS.md text by the `writing` skill. In chat with the
person: short sentences, active voice, no filler, one idea per sentence.

## Environment

`mr check` needs `GITLAB_TOKEN`; `jira check` needs `JIRA_URL` and
`JIRA_PERSONAL_TOKEN`. They live in your harness's own environment: Hermes
loads them from `~/.hermes/profiles/kitchen/.env`, OpenCode from the environment it was
started in; kitchen never stores them. Never print, echo, `cat` or `source`
a `.env` file. When a check says a token is not set, stop and tell the
person; do not fetch it yourself.
When `kitchen doctor --project` reports them set, they are already in your
environment: run `mr` and `jira` directly and never load a `.env` file
yourself.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## Discover before asking

Find every fact yourself first; ask the person only to confirm and to fill
what discovery could not.

- `kitchen init` prints a `found` line per fact it settled (architecture
  map, GitLab instance and project, each check, Jira instance) and a `note`
  line per fact it could not (several maps, no remote, no matching instance
  file). It writes the found facts into `.kitchen/KITCHEN.md`; read that file
  after it runs.
- Checks: init always writes kitchen's standard checks for the language. A
  `note    check: <file> runs `<command>`; the standard is `<standard>``
  line means the repository documents a genuinely different way to run its
  tests or checks (another runner, a make target, tox, another package
  manager). Commands that differ only in reporting flags print no note.
- Jira initiative, label and epic: search Jira read-only with the Jira MCP
  search tool (`jira_search`, JQL), in the instance's project:
  - Initiatives whose summary or labels match the repository name, for
    example `project = AIH AND issuetype = Initiative AND (summary ~ "code
    review" OR labels = ai-code-review)`; try the name's words, not only the
    exact slug.
  - The labels those Initiatives and their Epics carry.
  - Epics under the matched Initiative or carrying its label, with each
    Epic's status and last update. An Epic's status is the name Jira shows
    (`In Progress`, `Backlog`, `Done`), never its category (`indeterminate`,
    `new`, `done`).
  - The stories under an Epic: `"Epic Link" = <epic key>`; one story,
    `"Epic Link" = <epic key> AND key = <story key>`. Jira has no `parentOf`
    function.
  The `jira` program has no search command; never use a Jira write tool or
  `--apply` here.
- When a `note` line names several maps, read them and recommend the one
  that shows the whole system. When each map covers one subsystem, none is
  the architecture map: recommend "no map yet" and draw one in step 5.
- `kitchen init` ends with `kitchen doctor --project`. Read its lines: a
  `fail` or `warn` there is the first thing to fix in step 5.

## Ask once

Send the person one message:

- What init found and wrote (map, GitLab project, checks, Jira instance), as
  statements, not questions.
- The Jira facts as choices built from the search results, the best match
  first and marked recommended: initiative key and summary, label, epic key
  and summary (or "no epic yet"). Offer only keys the search returned; never
  offer an example key or an empty placeholder as a choice. When the search
  found nothing, say so and ask for the keys.
- The epic is the current stage. Recommend the Epic whose status is In
  Progress; when none is, the most recently updated Epic that is not Done.
  Never recommend a Done Epic, and never prefer a Backlog Epic over an In
  Progress one because it was updated more recently. Show every epic choice
  with its status, for example `AIH-1116 Review pipeline (In Progress)`.
- When init printed `note    check:` lines: one choice for the checks,
  keeping the standard (recommended) or switching to the repository's
  command, quoting the file each note names. With no such note, do not ask
  about the checks.
- Anything a `note` line left open (which map, which instance). For the
  map, offer "no map yet" next to the maps found when none shows the whole
  system.

Jira facts go into KITCHEN.md only after the person confirms them.

## Procedure

1. Start clean: `git status --short` is empty, then
   `git fetch origin && git checkout -b chore/kitchen-init origin/develop`.
   Never commit on develop or main.
2. `kitchen init` (add `--lang python|typescript|none` when detection would
   be wrong). Besides the `found` and `note` lines it prints one line per
   file: `wrote` or `kept`. Kept files are the project's own and stay as
   they are; never pass `--force` without the person's word. It ends with
   the `kitchen doctor --project` lines.
3. Discover the Jira facts and ask once, as above.
4. Fill what is still missing in the `.kitchen/KITCHEN.md` front matter,
   keeping every other key and what init wrote. The finished shape:

   ```yaml
   architecture_map: docs/review-pipeline.drawio
   gitlab:
     instance: loomis
     project: group/name
     checks:
       - uv run pytest -q
       - uv run pre-commit run --all-files
   jira:
     instance: aih
     project: AIH
     initiative: <confirmed initiative key>
     label: <confirmed label>
     epic: <confirmed epic key>
   ```

   Leave `epic` out when there is none yet. Replace init's commented
   `# initiative, label, epic` line with the confirmed keys. When the person
   chose the repository's command over the standard, put it in its place in
   `gitlab.checks` and in AGENTS.md's Commands section.
5. Seed the domain knowledge with the `domain-modeling` skill, before the
   diff:
   - The ontology. Init's `.kitchen/ontology.md` holds examples only. Read
     the main modules and write the project's own terms: one row per term
     (Term, Meaning, Avoid, In code), the relations between them. Ten to
     thirty terms is the usual size.
   - The map. When init wrote the starter map, or the person chose "no map
     yet", replace it with a map of the whole system: one node per component
     people talk about, one container per layer, stable ids, the import or
     call direction as edges. Use the format of the maps the repository
     already has; draw.io when it has none. Keep the path `architecture_map`
     names.
   Then `kitchen doctor --project` again: it fails when the map file is
   missing and warns on an ontology with no terms or with stale `In code`
   references.
6. Check, in this order, and fix only what is yours to fix:
   - `mr check`
   - `jira check`
   A failure in the instance files under `~/.config/kitchen/` or in a token
   is the person's: report it, do not edit those files. Project facts never
   go in the instance files.
7. Show the person every file, new ones included: `git status --short -uall`,
   then `git add -N . && git diff` (intent-to-add makes the new files show in
   the diff). Summarise the facts, including the map and checks init found.
   Wait; commit only on their word, one line:
   `Set the repository up for kitchen`. Then take it to an MR with the
   mr-loop skill when they ask.

## Pitfalls

- `.kitchen/KITCHEN.md` and `AGENTS.md` are guarded paths: the guard flags your
  edits in this session and blocks a guarded agent role's. That is expected here.
- An existing `.pre-commit-config.yaml` is kept. Do not merge kitchen's
  template into it unasked.
- Running `kitchen init` twice is safe; it keeps what exists.
- Init writes the starter `docs/architecture.drawio` only when `docs/` has
  no `.mmd` or `.drawio` map. Do not ask about the map when init found one
  that shows the whole system, nor about the checks unless a `note    check:`
  line names a different command; mention them in the summary.
- The starter map is a placeholder (API, Core, Data). Step 5 replaces it;
  a repository set up for kitchen never keeps it.
- A `KITCHEN.md` at the repository root is ignored: kitchen reads only
  `.kitchen/KITCHEN.md`, and `kitchen doctor --project` fails until it is
  moved there (`git mv KITCHEN.md .kitchen/KITCHEN.md`).

## Verification

`kitchen doctor --project`, `mr check` and `jira check` pass, the ontology
holds the project's terms, the map shows the whole system, `.kitchen/KITCHEN.md`
names the GitLab project and the Jira facts the person confirmed, and the
full diff, new files included, has been shown before any commit.
