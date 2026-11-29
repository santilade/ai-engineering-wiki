---
name: mr-loop
description: Take a finished branch to the person's review - push it through the push gate, open the MR with mr create, wait for CI, fix the failed jobs it may, run up to 3 rounds with the review bot using address-review, and hand over in the session when the MR is done or stuck. Use when the person asks for the MR loop, or to push and open an MR. An open MR starts the loop, and the loop runs to done or stuck unless the person asks for less.
metadata:
  kitchen:
    trigger: the person asks to run the MR loop, or to push and open an MR, on the current branch
    runtime: persistent-session
    writes: mr
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: done (green CI and the bot's pass on the head commit, the person added as reviewer) or stuck, with the hand-off report in the session
    status: mr status
    evidence: the MR (description, threads, pipelines) and the hand-off report in the session
    env: [GITLAB_TOKEN]
---

# MR loop

From a finished branch to an MR that waits for the person: green CI and
the review bot's pass on the head commit. A plan slice comes here on its
branch the same way as any other work. The `mr` commands do the
mechanical steps and enforce the budgets; you do the judgement: triage,
fixes, decline wording, the order of steps, and when to stop.

Asking for the loop approves every write it makes on this MR: the push,
the MR, thread replies, bot re-requests, job retries and the final review
request. The guard asks the person once, at `mr create`; the later `mr`
writes on the MR pass. Merging, force-pushing, pushing to a protected
branch and deleting a protected branch stay blocked, and they stay out of the loop.

Write MR titles, MR descriptions, comments and commit subjects by the
`writing` skill. `mr create` and `mr reply` print `warn` lines on that text,
and the commit-msg hook on a subject. In chat with the person: short sentences, active voice, no
filler, one idea per sentence.

In a person's session, you run the commands the guard asks about (`mr
create`, `mr push --small`, `mr rerequest --extra-round`, `git branch -D`
on a branch of your own); the person does not run them by hand. Before each, post the
paragraph that the `writing` skill's [Before a command that asks the
person](../writing/SKILL.md#before-a-command-that-asks-the-person) gives:
what it does, why now, what changes, how to undo it. When the prompt times
out or the person declines, do not try another way: tell them in one line
what waits, and run it again only when they say yes in chat. An agent in
a guarded role (`KITCHEN_ROLE=worker`) has no person to ask: the guard
blocks each of these.

## Small mode

A small change goes through CI only, without the review bot. Only the
person makes a change small: use it only when the person says so; the
guard asks them at `mr push --small`.

- Push with `mr push --small`. The gate runs every check. After a push to
  the open MR it does not re-request the bot.
- Open the MR with `mr create --small`. The bot is not a reviewer, and the
  description ends with a `Review bot` line. That line tells a reviewer
  that the bot review was skipped at the person's request.
- Never run `mr rerequest`. Never retry the review job.
- Wait for CI with `mr wait`. Fix a failed job as in step 5, but ignore the
  review job.
- Done: every job of the head pipeline but the review job passed. Run
  `mr ready`. Report `done` with the verdict `none` and the summary
  "bot review skipped at the person's request".

An agent role (`KITCHEN_ROLE` set) that passes `--small` is refused: only
the person makes a change small.

## Environment

`mr` needs `GITLAB_TOKEN` (a GitLab personal access token with `api`
scope) in its process environment. It lives in your harness's own
environment: Hermes loads it from `~/.hermes/profiles/kitchen/.env`, OpenCode from the
environment it was started in. Kitchen never stores it and reads no token
from `~/.config/kitchen/.env`. When `mr` says it is not set, stop and tell
the person where it goes; never ask them to paste it, and never print,
echo or `cat` it (the guard blocks that). `mr check` verifies the token and
the GitLab facts read-only.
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

## Budgets and stop rules

- **Done**: the head pipeline passed and `mr status` prints
  `verdict pass <head sha>`. Findings the verdict lets through stay open
  for the person.
- **Review rounds**: at most 3 bot reviews, one per head commit, counted
  from GitLab (`rounds review n/3`). `mr rerequest` refuses past them.
  The person can grant one round more. In a person's session, ask them in
  chat. When they say yes, explain the step and run `mr rerequest
  --extra-round`, then `mr retry <review job>` on the head pipeline; the
  guard asks them at the re-request.
- **CI-fix rounds**: at most 2 pushes that fix a failed CI job, counted
  from GitLab (`rounds ci-fix n/2`). `mr push` refuses past them.
- **Stuck**: the same check or job fails twice after a fix, a round
  produces no new diff, or the bot repeats a finding already declined in
  its thread. Out of budget counts as stuck. A `mr` command that prints
  `stuck <reason>` or refuses with one has decided it for you.

Stuck or done, the loop ends with the hand-off report. There is no other
way out: no merge, no notification outside the session, nothing in Jira.

## Procedure

Post one line in the session at the end of every step, for example
`round 2: fixed 3, declined 1, pushed 1a2b3c4, waiting for CI`.

1. **Push gate.** Run the `push-gate` skill: `mr push`, fixing and
   re-running within its limits. The review bot reviews the MR in CI; the
   gate runs no review. Stuck there ends the loop.
2. **Open the MR.** Run `mr context`: it prints what the plan records for
   the branch (the plan's problem and solution, the slice's title and build
   text), and what you hand it with `--decisions`, `--doubt` and
   `--summary-file` (the plan decisions the slice's Brief listed, the
   doubts accepted while building, a summary of the work). Give the same
   options to `mr create`. Write the description for a reviewer who has not read the
   plan, concise and in the shared `writing` skill's rules:

   - `--problem`: why this change exists, two to four sentences: what was
     wrong or missing, and who or what it affected. Narrow the plan's
     problem to this slice; do not copy the whole plan's problem.
   - `--solution`: how this MR solves it, two to four sentences: the
     approach and the key decisions, with a trade-off or a rejected
     option when the plan or a decision's reason records one.
   - `--change`: 2 to 4 bullets of what changed, from
     `git log origin/<target>..HEAD` (the target as `mr push` named it).
   - `--review-notes`, optional: one or two lines on where to start
     reading and what deserves attention (a risky spot, an accepted
     doubt). Leave it out when nothing stands out.

   Kitchen renders only what you give it and never fills a part itself.
   When a plan names the branch, `mr create` refuses without `--problem`
   and `--solution`; without a plan, write them from the commits or leave
   them out.

   ```bash
   mr create --title "Add the retry queue" \
     --problem "Failed webhook deliveries are lost. Customers miss events and support replays them by hand." \
     --solution "Failed deliveries go to a retry queue with a budget from the facts file. A dead-letter table was ruled out: it still needs a person to replay." \
     --change "Retries failed webhook deliveries from a queue" \
     --change "Adds the retry budget to the facts file"
   ```

   Pass the title without a key: kitchen leads it with the task's key, from
   the branch's plan (its slice key or `ticket`) or the branch name. Never
   invent one, and never use the KITCHEN.md epic or initiative: the review
   bot loads the plan the title's key names. Work with no key has none; a
   key you give that is not the task's is removed, with a `note` line. The
   MR opens ready, since
   the bot does not review drafts; add `--draft` only when the person asks
   for a draft; the bot does not run on it, so the loop hands over at a
   green pipeline (step 7, no `mr ready`).
   `mr create --dry-run` prints the title, the description and the
   context first when you want to check them; a missing `--problem` or
   `--solution` is a `note` line there. The guard asks the person here, once. The command
   prints the MR's URL and then a `next` line: go to step 3 at once. A
   request to push and open an MR is a request for the whole loop. Stop
   before done or stuck only when the person says so. Refused (an MR is
   already open, the branch is not pushed), report the line.
   A plan slice opens only after its code blockers are merged into develop:
   each one not merged yet is a `fail  <key> blocks this slice ...` line (its
   slice id when it has no key);
   report it and stop, the person merges the blocker's MR first.
3. **Wait.** `mr wait` polls GitLab until the pipeline ends, for at most
   300 seconds (`--timeout SECONDS` sets the limit). A poll that does not
   reach GitLab, or gets a 5xx answer, is polled again until the timeout:

   | Exit | Printed | Next |
   | --- | --- | --- |
   | 0 | `pipeline <id> success` | step 4 |
   | 1 | `pipeline <id> failed` (or canceled, skipped, manual, blocked) | step 4 |
   | 3 | `still running: ...` at the timeout | run `mr wait` again |
   | 4 | `fail  ...` (no MR, no pipeline yet for the head) | once more after the push settles, then stuck |

   Wait for at most 30 minutes per pipeline, then the loop is stuck ("CI
   did not finish"). In Hermes, run the wait as one background terminal
   with notify: `mr wait --timeout 1800`. Give the session line, end the
   turn, and continue when the notification comes. Do not put `mr wait` in
   a shell loop with `sleep`: `--timeout` does the waiting. Never wait
   beyond the session. To poll or stop the watcher, call `process_manage`
   through `tool_call`; called directly, Hermes answers that the tool does
   not exist.
4. **Read the state.** `mr status` prints the pipeline and its jobs, the
   bot's `verdict`, open bot `thread`s, `comment`s from people, the
   `rounds` used, and `stuck` when a budget is spent. Then the first that
   applies:

   - `stuck <reason>`: step 7, stuck.
   - a failed job that is not the review job: step 5.
   - a draft MR whose pipeline passed: step 7.
   - the review job failed or was skipped, or the pipeline passed while
     the verdict is `stale` or `none`: step 5, the review job.
   - pipeline passed and `verdict fail`: step 6.
   - pipeline passed and `verdict pass` on the head commit: done, step 7.
   - `verdict unknown` (the note has no reviewer verdicts): step 7,
     stuck, with the note for the person.

   People's comments are not answered or acted on; list them for the
   hand-off report and keep looping.
5. **Failed jobs.** `mr logs <job>` prints the failed part of the trace.

   | The trace shows | You |
   | --- | --- |
   | a code or test failure: assertion, import, type, a lint the local run missed, an integration test | fix it, commit, then push through the gate (step 6's push), which re-requests the bot; this is a CI-fix round |
   | an infra failure: runner, network, cache, unreachable service, timeout | `mr retry <job>` once and go to step 3; a test that passes on retry is named as flaky in the report |
   | the review job gate-skipped (`gate: skipping` in its trace, or a passed pipeline with a stale verdict) | `mr rerequest`, then `mr retry <review job>`; go to step 3 |
   | the review job crashed or timed out | `mr retry <review job>` once; go to step 3 |

   Hand to the person, never touch: an infra failure a retry did not
   clear, the review job still failing after its retry (with the trace), a
   fix that needs CI configuration (`.gitlab-ci.yml`, the review
   component's pin, runner settings; propose the change in the report),
   release and deploy jobs, and any fix that changes the approved plan's
   scope, decisions or acceptance criteria. Retries and review-job
   recoveries are not CI-fix rounds.
6. **Review round.** The bot's findings are its open threads. `mr status`
   gives each thread's id and first line. `mr status --threads` prints all
   open bot threads in full: each note's author, file and line, text and
   resolved state. `mr status --thread <id>` prints one thread. Never call
   the GitLab API by hand: not with `curl`, not with code in `execute_code`
   or `python3`. The guard blocks each call that uses the token. A
   sub-agent you start gets the same rule in its task.
   Then, in this order:

   1. Triage every finding with `address-review`: fix, decline with a
      written reason, or note only. Verify each claim against the code
      first. Compare with the decisions of earlier rounds: a finding you
      declined that the bot raises again makes the loop stuck.
   2. Fix and commit the round's fixes, one commit for the round. When a
      comment settles a name ("call it X, not Y"), the round's commit also
      adds or updates that ontology row, by the `writing` skill.
   3. Reply in the bot's thread with `mr reply <thread id> --body-file -`
      only for declines and premise corrections (the rules are in
      `address-review`). A round where every finding was accepted posts
      nothing; the commit is the reply.
   4. Push with `mr push` (the `push-gate` skill). The MR is open, so
      before the push the gate re-requests the bot and keeps every other
      reviewer, so the pipeline the push starts reviews the new head. Its
      `skip` line for the re-request means the review rounds are spent:
      stuck.
   5. `mr resolve <thread id>` for each of the round's bot threads, once
      the fix is pushed and its declines are answered. It refuses a thread
      a person started or replied in; leave those.
   6. Go to step 3.

   A round where every finding is declined has no new diff: post the
   declines, `mr rerequest`, `mr retry <review job>` once so the bot reads
   the replies at the same head, and go to step 3. A `verdict fail` after
   that is stuck. A head pushed without the gate's re-request (with
   `git push`, or a review job that still gate-skips): `mr rerequest`,
   then `mr retry <review job>` on the head pipeline.
7. **Hand over.**
   - Done: `mr ready` adds the person as reviewer and keeps the bot.
   - Draft, stuck or out of budget: no `mr ready`; the session message
     is the hand-off.

   Then the **hand-off report** in the session, nothing posted on the MR:

   - the MR's URL and its state (done, or stuck and why);
   - what was done: the commits pushed, the fixes, the retries;
   - rounds used: review n/3, CI-fix n/2;
   - declined findings, each with its reason;
   - flaky tests (passed on retry);
   - comments from people, with their thread ids, untouched;
   - the **stuck report** when stuck: what was tried, the last failing
     output, and what the person needs to do or decide (for a CI
     configuration fix, the proposed change).

## Pitfalls

- Telling the person to re-request the bot on GitLab, or to run a command
  the guard asks about. Explain it and run it; the guard asks them.
- Trying another way after an ask timed out or was declined: another
  command, a script, the GitLab page. Tell the person what waits and run
  it again when they say yes.
- Pushing a review round with anything but `mr push`: only the gate
  re-requests the bot before the push, and without it the new head's
  review job gate-skips until a retry.
- Answering or resolving people's comments. They are the person's; the
  report lists them.
- Resolving a bot thread before the fix is pushed, or a thread with a
  decline before the reply is posted.
- Moving the Jira ticket, commenting in Jira, or notifying anyone outside
  the session. The MR loop changes nothing in Jira; GitLab's Jira
  integration links the MR through the key in its title.
- Treating the review job's own status as the verdict. The job may pass
  while the bot asks for changes; the verdict is `mr status`'s `verdict`.
- Rebasing to fix a conflict. Merge `origin/<target>` in through the gate;
  the MR squashes on merge. Every MR is squash-merged except an MR into
  `main` (a hotfix), which lands by fast-forward. After a blocker's MR
  merges, a pushed dependent branch still has the blocker's own commits.
  Merge `origin/develop` in and resolve the blocker's files in favour of
  develop.

## Verification

`mr status` shows the state the report claims: `verdict pass` on the head
commit with a passed pipeline and the person among the reviewers when
done, or the `stuck` reason and budgets the stuck report names.
