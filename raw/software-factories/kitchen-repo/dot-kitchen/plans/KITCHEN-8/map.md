---
destination: plan
adr: ""
---
# Run dispatched slices from brief to the person's review

## Destination

An approved plan for the implementation loop. After the person dispatches a
plan's code slices, they ask their Hermes or OpenCode session to implement
them. The session, as Coordinator with the `implementation-loop` skill,
drives the work: the `implement` CLI does every mechanical step and holds
the state per plan (order, base branches, worktrees, checks, attempts,
limits, board data) and refuses what breaks a rule; the Coordinator writes
each slice's brief, starts one implementer sub-agent per slice, triages
their doubts and asks the person when needed. A slice ends built and checked
on its branch. The MR loop stays a separate step the person triggers, as it
is for work done by hand in a manual session: a slice is either built by
hand or delegated, and either way the person then starts the MR loop.
Plans with and without Jira both run; non-code slices are the person's.

## Notes

- Source: the operating model (`/home/santilade/projects/ai-kitchen-operating-model.md`),
  sections Roles, Four runtimes, Each part, and Hermes features (worker
  interface decision: subprocess backend first, Kanban later).
- Prior art: the coordinator logs of KITCHEN-6 and KITCHEN-7, run by hand
  with subagents in worktrees; `jira dispatch`, `jira start`, `wt`, the
  `gitflow`, `push-gate` and `mr-loop` skills and the `mr` CLI.
- Out of this destination: the App verifier, the Drift checker, the Kanban
  backend, a cron poll of Jira, the merge queue.
- Standing preferences: the person approves plans, dispatches and merges;
  one-line commit messages, no AI attribution; never force-push, never
  merge; tokens live in the harness environment; kitchen code is standard
  library plus PyYAML.
- Manual development sessions stay a first-class path: the runner is one
  way to build a slice, never the only one, and nothing it adds may assume
  every slice went through it.
- The person wants a board view of the work (Kanban-like), in a terminal.
- Skills every session consults: `grilling`, `domain-modeling`, `research`.

## Decisions so far

- [How a typed agent fits in kitchen](nodes/03-how-a-typed-agent-fits-in-kitchen.md): acr: pydantic-ai on LiteLLM, typed output with 2 retries, UsageLimits plus its own Budget; kitchen is PyYAML-only, so options are a pydantic-ai extra, acr as a subprocess, urllib to LiteLLM, or a headless harness call
- [How the manual runs went](nodes/01-how-the-manual-runs-went.md): Hand-run: 16 hand-written briefs repeating standing rules, waves by blockers, --no-ff merges with keep-both conflicts in command registries, stale GitNexus, cwd and timeout problems, 4-11 unplanned decisions per slice; script takes the mechanics, judgement stays for slicing, slice briefs and triaging doubts
- [How headless workers run](nodes/02-how-headless-workers-run.md): Guard ask never reaches a person headless: hermes -z (YOLO) likely auto-approves it, hermes chat -q and kanban deny it, OpenCode run turns it into a tool error; block holds everywhere. hermes -z: --skills, -m, --usage-file, no worktree or hard timeout; opencode run: -m, --dir, --format json, no worktree/skills/timeout; kanban has worktrees, max-runtime, failure limit, idempotency key, untried here
- [Approval with no one in the session](nodes/05-approval-with-no-one-in-the-session.md): Workers do nothing outward (asks become blocks, no push, mr, jira --apply or HTTP writes); dispatch approves local building only; push and MR stay in the MR loop the person starts; the hermes -z auto-approve is closed by a separate fix
- [Board views for agent work](nodes/14-board-views-for-agent-work.md): Hermes TUI has no board (only web dashboard and desktop; terminal has list, stats, watch; state in ~/.hermes/kanban.db); Pocock uses GitHub Issues plus sandcastle, no board; poteto's noodle had a web kanban, replaced by per-agent chat; a kitchen Textual board needs a new dependency and runner state that does not exist yet
- [Branches and MRs per slice](nodes/04-branches-and-mrs-per-slice.md): One branch, worktree and MR per slice (per Sub-task, or the Story when it carries its only slice); blocked slices stack on their built blockers' branches; names from the slice's key via wt; mr create refuses until blockers are merged
- [Slices a person does](nodes/16-slices-a-person-does.md): Slices have a kind (code default; release, docs, other are a person's work); the Dispatcher never takes non-code slices; code slices they block start once they are Done in Jira or marked done; their ACs are proven by evidence, not tests
- [Architecture of the implementation loop](nodes/17-architecture-of-the-implementation-loop.md): implement CLI (mechanics, state, limits) plus implementation-loop skill in the person's session as Coordinator, one implementer sub-agent per slice; replaces script runner, typed Coordinator and Dispatcher for now
- [What a slice's loop runs](nodes/06-what-a-slice-s-loop-runs.md): prepare, brief, implementer works test first running its own validations, report and check (push gate without push), triage doubts, built; failed checks start a new attempt; no review bot here; doubts accepted, reworked or asked
- [Jira at work start](nodes/12-jira-at-work-start.md): Coordinator runs jira start for the slices it starts, one ask per call; jira start drops --mr and its comment, assigns and moves to In Progress; no dispatch needed, any slice of an approved plan; nothing outward without Jira
- [Sub-agents in Hermes and OpenCode](nodes/18-sub-agents-in-hermes-and-opencode.md): Hermes delegate_task: up to 10 in-process children, background from an interactive session, JSON summaries, 250 iterations, no wall clock; OpenCode task: parallel children, parent waits, agent steps unlimited; neither sets a child's directory (workdir or absolute paths into a wt worktree); the guard sees child calls but with the coordinator's role, profile and cwd
- [Marking implementers for the guard](nodes/19-marking-implementers-for-the-guard.md): Implementers are separate processes from implement spawn (KITCHEN_ROLE=implementer, the slice's worktree, hard timeout), waited on with implement wait; the guard locks a building slice's worktree to its implementer so the Coordinator cannot do the work; same harness and model as the session
- [Budgets and stuck slices](nodes/08-budgets-and-stuck-slices.md): 3 attempts; stuck also on the same failing check twice, two timeouts or two invalid reports in a row, or an attempt with no new commit; 60-minute hard ceiling per attempt; tokens and time recorded, no cost; a stuck slice holds only its dependents, with a stuck report
- [What the Coordinator decides](nodes/07-what-the-coordinator-decides.md): Coordinator writes the slice brief (plan facts, GitNexus context, blockers' reports, accepted doubts); non-blocking doubts are triaged after; a blocking question waits on the person and resumes the same implementer session; failed attempts retry with the failure or a rewritten brief; splits are the person's
- [Brief and implementer report](nodes/11-the-worker-contract.md): Standing brief: kitchen rules, project validations, report and stop rules; report: outcome, summary, ACs with tests, validations, doubts, question; implement report checks schema and facts; both kept per attempt in implement's state, never committed
- [Where the implement state lives and how a session resumes](nodes/10-where-the-runner-lives-and-how-it-resume.md): State in <git-common-dir>/kitchen/implement/<slug>/ (state.json, events.jsonl, per-attempt brief, report, log); implementers run detached under their own 60-min timer and outlive the session; implement status reconciles on resume; one Coordinator per plan, other plans in parallel
- [Concurrency](nodes/13-concurrency.md): 3 implementers at once by default (KITCHEN.md, --max), counted across the whole machine; Coordinator holds back a ready slice that likely touches what a building one touches (GitNexus); most dependents first, then plan order
- [How the implementation loop tells the person](nodes/09-how-the-runner-tells-the-person.md): One session line per change (started, failed and why, question, built, stuck); hand-off report when nothing more can run (built branches and MR-loop order, stuck reports, questions, non-code slices); nothing sent outside the session
- [Where the person watches the work](nodes/15-where-the-person-watches-the-work.md): Hermes /board widget (read-only overlay like /map), implement status as text elsewhere; columns Blocked, Ready, Building (agent or by hand), Waiting, Stuck, Built, In review, Done; every plan of the repo incl. other worktrees; plan map and /map scan all worktrees, tagged by branch

## Not yet specified


## Out of scope
