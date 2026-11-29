---
name: drift-check
description: Find where work and Jira are out of step across every initiative, draft the updates that fix it into a proposals file, and apply the standard ones after one approval from the person. Use when the person asks for a drift check or wants Jira brought up to date with the work.
metadata:
  kitchen:
    trigger: the person asks for a drift check
    runtime: persistent-session
    writes: proposal
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the person approved or declined the proposals, and the approved standard changes are applied
    status: jira status
    evidence: the jira apply output in the conversation; kitchen's drift state records the run
    env: [JIRA_URL, JIRA_PERSONAL_TOKEN]
---

# Drift check

`jira drift` gathers the evidence (git history on every branch of each
initiative's repositories, the person's Hermes sessions, the plans'
`jira.json`, the issues they name) and computes **drift findings**. You
draft the fixes; the person approves once; `jira apply` makes the standard
ones. The output is this conversation, no report file.

Write plan edits, Jira comments and the proposals file's summaries,
descriptions and comment bodies by the `writing` skill. `jira apply` prints
`warn` lines on them before any write. In chat with the
person: short sentences, active voice, no filler, one idea per sentence.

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

1. `jira drift` for the readable list, `jira drift --json` for the data.
   The window is since the last applied run, else 14 days; pass `--days N`
   when the person asks for another.
2. Draft one proposal per finding you can fix, into a **proposals file**
   outside any repository, `~/.config/kitchen/jira/proposals.json`:

   ```json
   {"proposals": [
     {"action": "create", "type": "Story", "summary": "...", "description": "...", "epic": "AIH-900"},
     {"action": "create", "type": "Sub-task", "summary": "...", "parent": "AIH-912", "assignee": "ana"},
     {"action": "transition", "key": "AIH-912", "to": "In Progress"},
     {"action": "comment", "key": "AIH-912", "body": "..."}
   ]}
   ```

   | Finding | Proposal |
   | --- | --- |
   | `unticketed-work` | a Story under the initiative's Epic, or a Sub-task of the Story it belongs to, titled by the behaviour the work delivers |
   | `no-update` | a comment saying what was done, from the commits and sessions |
   | `stale-in-progress` | a comment asking for status; whether to stop it is the person's |
   | `thin-description` | a fuller description, shown in the chat for the person to paste |
   | `merged-not-done` | none: tell the person; Done is theirs |
   | `record-mismatch` | none: a key in a plan's `jira.json` that Jira does not have; tell the person |
   | `edited-in-jira` | none: a teammate changed the Jira ticket; the person merges it into the plan, or replaces it with `jira sync --overwrite <key>` |
   | `unmapped-repo` | none: the person adds it to `initiatives` in the instance facts or to `drift_ignore` |

   Titles follow the slice shape: the behaviour, plain words, about 80
   characters at most, no prefix. Leave `assignee` out unless the evidence
   names the person doing the work.
3. `jira apply ~/.config/kitchen/jira/proposals.json`: the dry run. Show the
   person its output and the findings you made no proposal for, grouped,
   and ask for **one approval**. Drop or reword what they reject and run the
   dry run again.
4. On their explicit yes to that dry run, `jira apply ~/.config/kitchen/jira/proposals.json --apply`;
   the guard asks them once. It stops on the first failure and lists what
   is left; when everything is made, the run becomes the start of the next
   window.
5. Summarise what was made and what is still the person's.

## Pitfalls

- Proposing a move to Done, Blocked or ON HOLD. No jira command sets them;
  `jira apply` lists them "for you".
- Guessing which repository belongs to which initiative. An unmapped
  repository is reported, never mapped by you.
- Creating a Jira ticket for work the person calls presentation or enablement
  material; it belongs in `drift_ignore`.
- Running `--apply` before the person has seen the dry run.
