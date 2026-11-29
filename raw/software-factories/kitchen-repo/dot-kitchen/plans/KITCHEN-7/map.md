---
destination: plan
adr: ""
---
# Run the MR loop from push to the person's review

## Destination

An approved plan for two connected pieces. The push gate checks a commit
locally (tests, pre-commit and whatever else What the push gate checks (11)
decides), fixes what fails and pushes only when everything passes; anyone can run it, and every
push the MR loop makes goes through it. The MR loop, when asked, opens an MR
from the template, waits for CI and fixes failed jobs, runs review rounds
with the review bot (address the review, reply in the thread, re-request the
bot, push through the gate) until the MR is done, and finally requests the
person's review. A kitchen skill drives each, a small `mr` CLI does the
mechanical steps, the guard covers the outward writes, and the MR skills in
the person's Hermes home move into kitchen. The review bot learns to find the
plan from the MR title's Jira key, on a feature branch of the ai-code-review
repository merged separately.

## Notes

- GitLab is git.loomis.com (API v4, no glab). The review bot is
  ai-code-review, the last CI job; its user is `ab.svc.aicodereview`.
- Prior art in the Hermes home, read-only: `devops/gitlab-mr-creation`,
  `gitlab-mr-inspection`, `software-development/address-review`,
  `ai-code-review-tooling`, `devops/aihub-cicd-standard`.
- Standing preferences: squash and remove the source branch on every MR;
  one-line commit messages, no AI attribution; never push to a protected
  branch, never force-push, never merge; the person approves plans and
  merges.
- Skills every session consults: `grilling`, `domain-modeling`, `research`.

## Decisions so far

- [What the Hermes MR skills already do](nodes/01-what-the-hermes-mr-skills-already-do.md): Hermes skills script MR create, CI reads and the bot round (reply, reviewer re-request before push, retry, resolve); nothing covers the template, the CI wait, a stop rule or the person's review request; the guard blocks merges and force pushes, which gitlab-mr-creation prescribes on conflict
- [How each harness waits on CI](nodes/02-how-each-harness-waits-on-ci.md): Hermes: a background terminal with notify=true starts a new turn when it ends (foreground calls cut at 420 s); OpenCode: no background shell, a bash call blocks for its timeout (default 120 s) or an experimental background subagent reports back; outliving the session needs cron or an outside script
- [Approval for the outward writes](nodes/03-approval-for-the-outward-writes.md): One approval per loop: the guard asks once at mr create, later mr writes on that MR pass; merge, force-push, protected pushes stay blocked; conflicts are resolved by merging origin/develop in, never rebase
- [When the MR is done](nodes/04-when-the-mr-is-done.md): Done is green CI plus the bot's pass verdict on the head commit; at most 3 review and 2 CI-fix rounds, tests and pre-commit locally before every push; stuck (same failure twice, no new diff, a declined finding repeated) or out of budget hands over with a stuck report
- [What the push gate checks](nodes/11-what-the-push-gate-checks.md): Gate: tests and pre-commit, branch rules (gitflow name, not protected, merged up to date with develop), commit hygiene, then acr local up to 3 rounds; a failing check is fixed and re-run at most 3 times, else no push and a report to the caller
- [Which failed jobs the agent fixes](nodes/05-which-failed-jobs-the-agent-fixes.md): CI code or test failures are read from the trace and fixed through the gate (one CI-fix round); infra and the review job get one retry; infra failing twice, CI config, release and deploy jobs, and any fix that changes the approved plan go to the person
- [What the agent writes in review threads](nodes/06-what-the-agent-writes-in-review-threads.md): Post only declines and premise corrections in the bot's thread (address-review's rule), no agent marker, resolve only bot threads after the fix is pushed; people's comments are left alone and listed in the hand-off report
- [The MR description](nodes/07-the-mr-description.md): Title leads with the Jira key; description rendered by the mr CLI (what changed, Door, Blast radius, Risk score, ACs, Evidence; parts without a source left out, no Plan line); the bot finds the plan from the title key (ai-code-review branch, merged separately); MRs open ready since drafts are not reviewed
- [Hand-off to the person](nodes/08-hand-off-to-the-person.md): Done adds the person as reviewer and ends with a session message; stuck ends with the session message only; the report stays in the session; the MR loop changes nothing in Jira (In Progress at work start belongs to the dispatch loop)
- [What the mr CLI does and what the skill does](nodes/09-what-the-mr-cli-does-and-what-the-skill-.md): mr CLI does mechanical steps and budgets from GitLab; skills do judgement; short repeatable wait; GitLab facts like Jira
- [Where the Hermes MR skills go](nodes/10-where-the-hermes-mr-skills-go.md): retire Hermes MR creation and inspection; address-review moves into kitchen; doctor warns, person removes
- [Where the tokens live](nodes/12-where-the-tokens-live.md): tokens are the person's, in the harness environment; kitchen reads env only; setup and skills explain; guard blocks revealing values
- [Progress between rounds](nodes/13-progress-between-rounds.md): one session line at the end of each step; hand-off report as in 08

## Not yet specified

## Out of scope
