# Architecture

How kitchen's loops fit together, and the rules that keep them separate.
`docs/architecture.mmd` is the module map; this page is the reasoning
behind it. Change the rules here before changing the code that enforces
them.

## The model

**The session is the cockpit.** A person sits in their harness session
(Hermes or OpenCode) and starts things: a loop, a sequence of loops, manual
work, or a mix. A Hermes cron job or a request to run several loops in a
row is the person deciding in advance. Nothing in kitchen decides what runs
next.

**A loop is a tool.** Each loop is one CLI plus the skills that call it,
kept together in its folder under `src/kitchen/loops/`. It does one job
and writes its result to `.kitchen/`. It does not know what ran before it
and does not decide what runs after it. The loops are `plan`, `jira`, `mr`,
`explain`, `architecture` and `quality`.

**`.kitchen/` is the shared memory.** Plain files, committed to git. JSON
for machine facts, Markdown for human facts. Each fact lives in exactly one
file. A loop reads the files that exist and tolerates the ones that do not;
it never requires that a specific other loop produced them.

**The person decides at loop boundaries; loops decide inside themselves.**
The MR loop runs its rounds without asking; whether to run it at all, and
what to do when it stops, is the person's call.

## Why files

The alternatives were weighed and rejected:

- **Python ports and adapters (hexagonal).** Kitchen's consumers are mostly
  not Python: skills are prose read by a model, and the guard reads shell
  commands. A Python interface protects nothing they rely on. The loops
  also run as separate processes already, so the process boundary is the
  interface and files are its wire format. Jira and GitLab have one adapter
  each; a port with one adapter is speculation. Tests reach them through
  HTTP fakes (`tests/fake_jira.py`, `tests/fake_gitlab.py`), so no port is
  needed for testing either.
- **SQLite.** The guard protects `approval.json` by path; rows in one
  database file cannot be told apart. Plans are reviewed in merge requests
  as diffs; a database is not diffable or mergeable. Agents read files with
  `cat`; a query is a shell command the guard must classify. SQLite stays a
  possible later optimisation for one loop's private runtime state, never
  for anything committed.
- **An Obsidian vault.** Fine as a viewer over `.kitchen/`, never as the
  store. Wikilinks and Dataview would make the files depend on one app.

## Rules

1. **One owner per file.** Exactly one loop writes a file. Others read it.
   A loop that wants another loop's file changed runs that loop's command.
2. **Loops never import each other.** They import `kitchen.core`:
   `kitchen.core.formats` (file formats, keys, branch names, the plan
   schema, pure derivations from them), `kitchen.core.clients` (Jira,
   GitLab, git, GitNexus, mermaid-cli), `kitchen.core.project` (the repo
   kitchen works in), `kitchen.core.machine` (the person's machine and
   harness homes) and `kitchen.core.skills` (the shipped skills). `formats` makes no network
   calls; a module that needs Jira or GitLab is not a format. Enforced by
   import-linter contracts in `pyproject.toml`.
3. **A driver imports the loops; nothing imports a driver; its state is
   private.** Anything that drives agents through the loops sits above
   them, takes what it needs by command, argument or `kitchen.core.formats`, and
   keeps its own state where no other module reads it. It may be replaced
   wholesale, and the rest of kitchen must keep working for the
   session-driven path. Kitchen ships no driver.
4. **Role is an environment variable.** `KITCHEN_ROLE` (`worker` for a
   guarded agent, unset for the person's session) is the only way the
   guard and the loops learn who is acting. Whatever spawns an agent sets
   it. Nothing reads another loop's state to infer a role.
5. **Inputs by argument, not by discovery.** When a loop needs something
   another loop produced, it also accepts it on the command line. A caller
   pushes data in; a callee never digs in the caller's folder.
6. **Idempotent entry, readable state.** Running a loop twice, or after
   partial manual work, does not break it. Every loop answers "where are
   we" from files with a `status` command. A loop exits non-zero on its
   first failure so a sequence stops where it broke.
7. **The guard stays central.** One rules file, one audit point. Every
   subcommand of every CLI has a verdict (allow, ask, block); a test checks
   none is missing. Loops do not declare their own policy.
8. **Skills describe their own job, not the thread.** A skill says what it
   does, when it applies and when it is done. The order of loops is the
   person's, advised by the cockpit (below), never encoded in a loop.

## Layout

```
kitchen/
  kitchen_cli/   the kitchen and wt programs
    main.py        kitchen: dispatches init, setup, doctor, status, grant, commit-msg
    init.py setup.py doctor.py status.py grant.py   the kitchen subcommands
    commit_msg.py  kitchen commit-msg, the check the commit-msg hook runs
    wt.py          the wt worktree command
  loops/         plan/ jira/ mr/ explain/ architecture/ quality/ slides/: the loops, one CLI each;
                 each loop's skills/ holds the skills that call its CLI, and its templates/
                 and widgets/ the rest of its package data (plan/widgets/: the TUI map views)
  shared_skills/ the skills no single loop owns
  vendor_skills/ the skills copied unchanged from another publisher
  core/          everything the loops build on
    formats/       formats, keys, branch names, canonical map; stdlib only, no network
      plans/         plan.json (in __init__), approval, jira_record, ownership (slice of a branch)
    clients/       Jira, GitLab, Honcho, git, GitNexus, mermaid-cli; one module per system
    project/       the repo: root and KITCHEN.md (in __init__), ontology, writing,
                   worktrees (the worktrees and their plan folders), commit_keys, commit_hook
    machine/       the person's machine: paths, tools, envvars, models, hermes_profile,
                   opencode_config
    skills/        the shipped skills' manifests and wrappers
    guard/         the guard: rules (pure) and adapter (stdin, env, git)
    templates/ standards/   the package data the loops share
  loops/*/{skills,templates,widgets}/ shared_skills/ vendor_skills/ core/templates/ core/standards/   package data
```

Import direction: `kitchen.core` ← `kitchen.loops` ← `kitchen.kitchen_cli`.
A layer imports only the layers below it: the core imports no loop and
nothing from `kitchen_cli`, and a loop never imports `kitchen_cli`. Inside
the core, `formats` imports only the standard library.

## Files and their owners

| File | Owner | Readers |
| --- | --- | --- |
| `.kitchen/KITCHEN.md` | `kitchen init`, then the person | everyone, through `kitchen.core.project` |
| `.kitchen/ontology.md`, `.kitchen/patterns.md` | the person, through the domain-modeling and architecture-survey skills | writing checks, plan, quality |
| `.kitchen/plans/<slug>/plan.json`, `map.md`, `nodes/`, `research/`, `plan-record.json` | `plan` | jira, mr, explain, guard |
| `.kitchen/plans/<slug>/approval.json` | the person, through `plan approve`; the guard blocks agents by path | jira, mr |
| `.kitchen/plans/<slug>/jira.json` | `jira` | mr, plan, guard |
| `.kitchen/explain/<slug>/explain.json` | `explain` | nobody else |
| `.kitchen/architecture/<slug>/architecture.json` | `architecture` | nobody else |
| `<git-common-dir>/kitchen/quality/` (journal, `lessons.json`, `retro.md`) | `quality` owns the files; mr and the guard append to the journal through `kitchen.core.formats.journal` | quality |

The branch name (`<type>/<key>[-<slug>]`, `plan/<slug>`) is a contract too.
`kitchen.core.formats` holds the only code that parses it.

## The cockpit

The cockpit is the harness session plus three kitchen pieces. None of them
knows the loops by name.

**Discovery.** Each skill's `metadata.kitchen` front matter is its
manifest: `trigger` (when it applies), `writes` (what it changes), `exit`
(when it is done), `env` (what it needs), and `status` (the command that
reports where that loop stands). A test checks the manifest against the
real CLI parsers and files, so discovery stays truthful.

**`kitchen status`.** A runner: for each skill with a `status` command, run
it and print the output under the skill's name. It imports no loop, parses
no file and joins nothing. A status command's non-zero exit is state (an
unapproved plan, a missing token) and shows as an `exit N` line; the runner
fails only when a command cannot start or does not finish. Output convention: short plain text, one fact per
line. Adding a loop means adding a skill with a `status` line; nothing in
the runner changes. Cross-loop joins ("this branch's slice has an MR in
round 2") belong to the loop that owns the join or to the advisor, never to
the runner.

**The advisor skill.** Reads the discovered manifests, the output of
`kitchen status` and the session's context, and suggests one next step
with a reason. It is stateless: it writes nothing and keeps no notes. The
decision is the person's.

## Unattended runs

The guard's `ask` verdicts need a person. A cron job or a headless sequence
hits an ask and stops, reporting what it needs; it never answers for the
person.

A person may pre-approve asks with a **grant**: a file the person writes
with scope (which commands, which plan or branch) and expiry. The guard
turns the granted asks into allows while the grant is valid and records
each waived ask in the signal journal with the command that ran. Agents
cannot write the grant file, by the same path rule that protects
`approval.json`. A grant never waives a `block`: protected branches,
guarded paths and agent self-approval stay out of reach. It waives asks in
the person's own session, attended or headless, never an agent role's, and
it can never name approving a plan, an unclassified subcommand or writing
grants. `KITCHEN.md` may name more asks that no grant can waive
(`never_grant`).

## Enforcement

- import-linter contracts in `pyproject.toml`: the layer order above, the
  independence of the loops, and the purity of `core.formats` and of the guard
  rules. A driver joins the layers above the loops and gets a contract
  that nothing imports it.
- `tests/integration/test_skills.py`: manifests match parsers and files.
- A guard coverage test: every parser subcommand has a verdict.
- Skill tests pin safety sentences (a guard block is final, never load a
  `.env`) and nothing stylistic.

## Open work

Known gaps between these rules and the code:

- The guard infers a role from the Hermes profile name when `KITCHEN_ROLE`
  is unset (`core/guard/adapter.py`, `_role_from_profile`; a profile named
  `worker` is guarded). Rule 4 says the variable is the only source.
- `drift-check` reports through `jira status`, which describes a plan's
  issues, not drift.
- `explain` has no status command, so the explain loop is absent from
  `kitchen status`.
