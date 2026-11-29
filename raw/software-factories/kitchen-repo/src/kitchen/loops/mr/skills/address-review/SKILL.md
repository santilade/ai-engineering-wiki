---
name: address-review
description: Triage and act on a code review of an MR, from the review bot or a person - verify each finding, then fix it, decline it with a written reason, or note it; verify the fixes the way CI will, and answer only the declines and premise corrections. Use for each review round of mr-loop, or when the person pastes review feedback or asks to address the review.
metadata:
  kitchen:
    trigger: a review round in mr-loop, or review feedback the person pastes
    runtime: persistent-session
    writes: mr
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: every finding is fixed, declined with a reason or noted; the fixes are verified; the declines are posted or handed over as a copy-paste reply
    status: mr status
    evidence: the round's commit, the replies in the review threads or the copy-paste block, the decision list in the session
    env: [GITLAB_TOKEN]
---

# Address a review

Based on the `address-review` skill in the person's Hermes home.

The goal is not to satisfy every finding. It is to leave the change better,
push back where the reviewer is wrong or the cost outweighs the value, and
leave a written trail of both. Treat every finding as a claim to verify,
not an instruction to follow. Reviews, AI-generated ones above all, carry
false positives, stale observations and suggestions that fit another
codebase.

Write commit subjects and thread replies by the `writing` skill. `mr reply`
prints `warn` lines on a reply before it posts; quoted review text and code
stay as they are. In chat
with the person: short sentences, active voice, no filler, one idea per
sentence.

## Environment

The thread commands (`mr reply`, `mr resolve`, `mr rerequest`, `mr retry`,
`mr status`) need `GITLAB_TOKEN` (a GitLab personal access token with
`api` scope) in their process environment. It lives in your harness's own
environment: Hermes loads it from `~/.hermes/profiles/kitchen/.env`, OpenCode from the
environment it was started in; kitchen never stores it. Without it, use
the copy-paste reply below. Never print, echo or `cat` the token.
When `kitchen doctor --project` reports it set, it is already in your
environment: run `mr` directly and never load a `.env` file yourself.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## Triage first, act second

Read the whole review before touching code, then sort every finding into
one of three:

1. **Fix**: the claim is true and the fix improves the change. Verify the
   claim against the code first; findings sometimes describe code that
   does not exist or behaviour that does not happen. Real bugs and broken
   contracts first, then cheap correctness and clarity wins, then test
   gaps. A finding can be partly valid: fix the valid core, answer about
   the rest.
2. **Decline with a reason**: the claim may even be true, but acting on it
   is wrong for this change: out of scope, a working feature the reviewer
   wants removed, a deliberate trade-off, an accepted risk, or churn that
   unsettles a review in flight. Declining is a first-class outcome, and
   it always carries a written reason, never silence.
3. **Note only**: praise, observations, meta-comments. No action; at most
   correct the reviewer's reasoning about the code, since a wrong claim
   left standing becomes the next reviewer's assumption.

When a finding asks to remove something that works but nothing exercises,
consider the option the reviewer did not offer: keep it and close the gap
(a test, a line of docs). Choose what leaves the codebase better and say
why.

A fix that changes the approved plan's scope, decisions or acceptance
criteria is not yours to make: decline it in the thread as out of scope
for this change and name it for the person.

## Track decisions across rounds

Keep a decision list in the session, one line per finding: round, thread
id, finding, fix / decline / note, and the reason for a decline. Read it
before each new round so settled ground is not argued again. When a new
round contradicts an earlier decision, say so in the reply instead of
silently re-fixing. In `mr-loop`, the bot raising a finding you already
declined in its thread makes the loop stuck.

## Fix well

- Prefer the fix that handles the whole class of problem at one point
  over patching each place the reviewer listed.
- A behaviour fix earns a regression test in the same round when that is
  testable at reasonable cost.
- A mock must force the branch under test: when an earlier check would
  short-circuit, mock that stage to succeed and return the value the
  target check must reject. A test that passes through the short-circuit
  proves nothing.
- When rewriting a whole file with a script, read its bytes from disk,
  never from a tool's line-numbered output; check with `git diff` that only
  the intended change remains.
- Keep each round strictly responsive: unrelated work bundled into a
  review fix invites the next finding.
- When a fix makes an earlier claim stale (the MR description, a README,
  an earlier reply), update or flag it.

## A comment that settles a name

When a comment settles a name ("call it X, not Y"), add or update its row
in the project's ontology (`.kitchen/ontology.md`, or the file the
`ontology` key in KITCHEN.md names). Do it in the same round, on the same
MR. Put X in Term and Y in Avoid, and write the Meaning by the `writing`
skill. Y goes in Avoid only when it is always wrong for X; when it is
wrong only in some places, say where in Meaning.

## Verify the way CI will

Run the commands CI runs, not a subset: the project's checks under
`gitlab.checks` in `.kitchen/KITCHEN.md`, which `mr push` runs before every push.
When CI runs `pre-commit run --all-files`, that is the local check; `ruff
check` passing on unformatted new files still fails the CI job.

## Commit and push

- In `mr-loop` or `push-gate`, the loop commits: one commit for the round,
  a one-line message led by the task's key when it has one, then the most
  important fix (for example `KEY-123: Address review: <headline fix>,
  <second>`), no body, no trailers, no AI attribution. Push only through
  `mr push`.
- For a review the person pastes by hand, the default is to stage the
  verified round and let the person commit and push, unless they hand git
  to you for this session.
- A hook that rewrites files fails the commit: stage them again and commit
  with the same message. After committing, check `git show --stat HEAD`
  and `git status`: every intended file is in the commit. A file left out
  goes in a follow-up commit; never force-push to rejoin commits.

## Answer in the thread

Post only declines and premise corrections:

- No opening line: do not announce the round, name a commit or summarise
  accepted findings. Start with the first decline.
- One short paragraph per declined finding: name it, give the real reason
  (scope, trade-off, accepted risk, wrong premise) and, where honest,
  concede the valid part. A decline reads like a decision record. A
  premise correction stays even when the finding was otherwise fixed,
  phrased as the correction only.
- No em dashes. No marker or signature: the reply goes out under the
  person's token as theirs.
- A round where every finding was accepted posts nothing; the commit is
  the reply.

On the MR of the current branch, the thread id comes from `mr status`
(`thread <id> <first line>`). `mr status --thread <id>` prints the full
thread: each note's author, the file and line, the text and the resolved
state. `mr status --threads` prints all open bot threads in full. Never
call the GitLab API by hand: not with `curl`, not with code in
`execute_code` or `python3`. The guard blocks each call that uses the
token. Then:

```bash
mr reply <thread id> --body-file - <<'EOF'
<the decline paragraphs>
EOF
```

Then, in this order: push through `mr push`, which re-requests the bot
before the push, so the pipeline the push starts reviews the new head;
`mr resolve <thread id>` for each of the bot's threads once the fix is
pushed and its declines are answered. `mr resolve` refuses a thread a
person started or replied in: people resolve their own threads. A head
pushed without the gate's re-request: `mr rerequest`, then `mr retry
<review job>` on the head pipeline. A round with only replies and no code change: `mr
rerequest`, then `mr retry <review job>` so the bot reads the replies at
the same head.

## Copy-paste reply

When the review is not on the current branch's MR, when `GITLAB_TOKEN` is
missing or cannot post, or when the person pasted the review and wants to
post the reply themselves, hand over the reply instead:

- A clearly labelled section ("Copy-paste reply:") holding only the reply,
  fenced with exactly three backticks and no info string, so a TUI shows
  the raw markdown instead of rendering it.
- No inline backticks inside it (they break the fence); bold file names,
  functions and key facts instead.
- Also write the text to a scratch `.md` file outside the repository and
  give its path, so copying never depends on how the TUI painted the fence.
- Any non-code action the review revealed (an MR description edit, a
  follow-up task) goes separately, as the exact replacement text.

## Pitfalls

- Fixing before reading the whole review: later findings change the fix.
- Accepting a finding without checking the code it quotes; refuting one
  from the note alone loses true positives.
- Answering people's comments inside the MR loop. They are the person's;
  the loop lists them in its hand-off report.
- Editing an agent-instruction file (`AGENTS.md`, `.kitchen/KITCHEN.md`) in a fix
  round: the guard blocks agents in a guarded role there. Name it for the person.

## Verification

Every finding is in the decision list with its outcome; the project's
checks pass on the round's commit; each decline is posted in its thread
(or in the copy-paste block), and only the bot's threads of the round are
resolved.
