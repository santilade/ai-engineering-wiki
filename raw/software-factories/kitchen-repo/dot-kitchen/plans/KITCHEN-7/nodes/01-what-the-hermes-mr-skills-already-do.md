---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Hermes skills script MR create, CI reads and the bot round (reply, reviewer re-request\
  \ before push, retry, resolve); nothing covers the template, the CI wait, a stop\
  \ rule or the person's review request; the guard blocks merges and force pushes,\
  \ which gitlab-mr-creation prescribes on conflict"
---
# What the Hermes MR skills already do

## Question

Which steps of the MR loop do the Hermes-home skills (gitlab-mr-creation, gitlab-mr-inspection, address-review, ai-code-review-tooling, aihub-cicd-standard) already cover, with which GitLab API calls and rules, and what in kitchen (guard rules, gitflow skill, explain, jira start) already touches MRs?

## Answer

The Hermes skills already script, as curl against API v4, the push and MR creation (squash, remove_source_branch, read-back), pipeline, job and trace reads, and the full bot round: reply through the discussions endpoint, re-request the bot with a `reviewer_ids[]` PUT pair before pushing, retry gate-skipped jobs, and resolve the thread. Nothing covers the MR template, waiting for CI as a loop step, fixing failed test jobs, a stopping rule, or requesting the person's review. Kitchen blocks only merges (git, glab/gh, HTTP `/merge`) and force or protected pushes, and allows every other GitLab write. Its force-push block includes `--force-with-lease`, which gitlab-mr-creation prescribes. Findings: [research/01-what-the-hermes-mr-skills-already-do.md](../research/01-what-the-hermes-mr-skills-already-do.md).
