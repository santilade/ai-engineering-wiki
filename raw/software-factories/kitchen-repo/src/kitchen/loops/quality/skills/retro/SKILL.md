---
name: retro
description: Turn the quality signals on record into retro proposals - read quality signals, name each signal's lesson, write the proposals file with quality retro, propose the highest guardrail level that works for each lesson seen twice, and let the person mark each one before quality retro apply opens its tech-debt issue. Use only when the person asks for a retro.
metadata:
  kitchen:
    trigger: the person asks for a retro
    runtime: persistent-session
    writes: proposal
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: every lesson in the proposals file carries the person's mark, and quality retro apply has acted on them
    status: quality signals
    evidence: retro.md in the quality directory, lessons.json, and the tech-debt issues quality retro apply printed
    env: [GITLAB_TOKEN]
---

# Retro

Adapted from Matt Pocock's `retro` skill (github.com/mattpocock/skills,
MIT, see `LICENSE-mattpocock-skills`) and poteto's `correct` skill in
pstack (github.com/cursor/plugins).

A retro runs only when the person asks. Capture is quiet: `mr push`
(failed check) and the guard (a grant used) append quality signals to the
signal journal as they work, with no grouping and no
proposals, the review bot's ledgers on GitLab hold its findings, and Honcho
holds what the harness concluded about the person as it worked. The
retro names a lesson for what went wrong twice and proposes the guardrail
that keeps it from happening a third time. The `quality` commands read,
count and write; you name lessons and propose guardrails; the person
decides.

## Where a lesson lives

Honcho is the inbox: Hermes writes conclusions there on its own, nobody
else does, and a conclusion is a lead, not a lesson. A lesson lives in one
file, by what it is about:

| About | File |
| --- | --- |
| The code, the work or the project's words | the project: `AGENTS.md`, `.kitchen/KITCHEN.md`, the ontology, an ADR, the ticket |
| A kitchen skill, CLI or guard | kitchen's repository, by MR; until then the wrapper skill |
| This machine: paths, services, proxies | the profile's `MEMORY.md` |
| How the person works, in their words | the profile's `USER.md` |

A one-time request ("give me this round as text") is none of these and is
saved nowhere.

Write lessons, summaries and proposals (the tech-debt issue's title and
description) and plan text by the `writing` skill. `quality retro apply`
prints its `warn` lines on each accepted summary and proposal, and on each
accepted lesson without a summary; fix them before the person marks. In chat with
the person: short sentences, active voice, no filler, one idea per sentence.

## Environment

`quality signals` and `quality retro` read the review bot's findings with
`GITLAB_TOKEN` (a GitLab personal access token with `api` scope); without
it they read only the journal and print a `note` saying so. `quality retro
apply` needs it to open issues. It lives in your harness's own environment:
Hermes loads it from `~/.hermes/profiles/kitchen/.env`, OpenCode from the environment it was
started in. Kitchen never stores it. Never ask the person to paste it, and
never print, echo or `cat` it.
When `kitchen doctor --project` reports it set, it is already in your
environment: run `quality` directly and never load a `.env` file yourself.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## Procedure

1. `quality signals` lists every signal: id, kind, where (an MR `!<iid>` or
   a `<plan>/<slice>`), status, the patterns entry it cites and its lesson
   if it has one. `quality inbox` lists Honcho's conclusions since the last
   retro (`--since`), identical texts folded, `explicit` ones the person
   said and `inductive` ones Honcho inferred. Each is a lead: find the
   session and the messages behind it (`session_search`) before it counts.
   A lead with nothing behind it, or one that says the opposite of what the
   person said, is dropped at step 6 and never proposed.
2. **Name lessons.** For each untagged signal that shows a mistake, pick
   its lesson key: reuse an existing key whenever one fits; else the
   patterns entry's name when the signal cites one; else the bot's category
   plus a short name, such as `design.duplication-of-parsers`. Tag them
   with `quality lesson --key <key> <id>...`. Leave one-off noise untagged.
3. `quality retro` writes `retro.md` in the quality directory: one section
   per lesson seen twice (signals from two different MRs or slices), with
   its signals as evidence. Lessons the person rejected before never come
   back.
4. **Fill each section.**
   - `summary`: the lesson in one paragraph of 2 to 4 sentences. It is the
     first text of the tech-debt issue. Say what went wrong, how often
     (the signals and the MRs or slices they come from), and what the
     guardrail does. For example: "Mypy failed on untyped file reads in
     !12 and KITCHEN-9/S2. Each failure cost a CI-fix round. A ruff rule
     stops untyped IO before the push." Do not list the signals: the issue
     shows them under the summary.
   - `level`: the highest guardrail level that works, in this order:
     architecture, check, test, text.
     - architecture: an import-linter contract with
       `broken_contract_guidance`, or a refactor that makes the mistake
       impossible;
     - check: a ruff rule switched on, a type, or a kitchen ast check
       printing Violation, Fix and Why;
     - test: a test that fails on the mistake;
     - text: a patterns entry marked "review only", or a skill or
       KITCHEN.md line, only when nothing above can catch it.
   - `proposal`: the guardrail in one or two sentences. The first sentence
     is an imperative title of at most 8 words, such as "Add a ruff rule for
     untyped IO": it becomes the tech-debt issue's title. A new check comes
     with a test that puts the real past mistake back (taken from the
     signals) and asserts the check fails with its fix message.
   - `for every project: yes` when the lesson is not specific to the
     project: it breaks a kitchen standard or would hold anywhere. Its issue
     opens in kitchen's own GitLab project.
5. Tell the person the file is ready. They set each `mark` to accept,
   later or reject; you never set a mark.
6. `quality retro apply`, once the person has marked. The guard asks the
   person. Accept opens or updates one tech-debt issue per lesson, later
   keeps it for a later retro, reject remembers it so it is never proposed
   again. Report each printed line. Then `quality inbox --drop <id>...` for
   every Honcho lead the person accepted or rejected (the guard asks once):
   an accepted lesson now lives in its file, a rejected one must stop
   steering the agent. Leads marked later stay.

A lesson about a word (two names for one thing, or a word that misleads)
goes to the project's ontology, not to a tech-debt issue. Write the
ontology row in its section: the term, its meaning and the words to avoid.
Tell the person to add the row on an MR and to reject the lesson, so no
issue opens.

Building an accepted guardrail is a tech-debt slice, picked at tech-debt
intake (`tech-debt-intake`), never a side fix. The MR that adds a check
updates the patterns entry's "Enforced by" and removes the matching text
line (skill, KITCHEN.md or "review only") in the same change.

## Pitfalls

- Running a retro the person did not ask for, or writing proposals during
  other work.
- A new lesson key for a lesson that already has one; counting breaks.
- Proposing text when a check or a test would catch the mistake.
- A check without the test that puts the real past mistake back.
- Setting marks, or building the guardrail in the retro.
- Proposing a Honcho lead as a lesson without the session behind it, or
  leaving an acted-on lead in Honcho.

## Verification

`retro.md` shows every lesson marked, and `quality retro apply` printed one
line per issue opened or updated.
