---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "retire Hermes MR creation and inspection; address-review moves into kitchen; doctor\
  \ warns, person removes"
---
# Where the Hermes MR skills go

## Question

Once kitchen ships the MR loop, what happens to the MR skills in the person's Hermes home: retired, slimmed to instance facts, or kept?

## Answer

Decided with the person, 2026-10-25.

- `gitlab-mr-creation` and `gitlab-mr-inspection` are retired. The `mr` CLI
  and the two kitchen skills (push gate, MR loop) replace them. Their useful
  facts move into `mr` code and the GitLab facts file: numeric project ids,
  the bot's note markers, the artifact schemas, an empty token answering
  404. Their rules that conflict with this map (`--force-with-lease`,
  rebasing onto develop, stage-only by default, encoded-path project ids)
  go with them.
- `address-review` moves into kitchen as a shipped skill. It holds the
  triage rules (fix, decline with a reason, note only) and serves both the
  MR loop and a review the person pastes by hand. Thread calls use
  `mr reply` and `mr resolve`; the stage-only default and the copy-paste
  fallback stay for the manual case.
- `ai-code-review-tooling` and `aihub-cicd-standard` stay in Hermes: one is
  about building the bot, the other about the CI standard and deploy jobs,
  and neither is the MR loop.
- The retired copies are the person's own skills, so `kitchen setup` never
  deletes them. `kitchen doctor` lists Hermes skills that overlap kitchen's
  and names which to remove; the person removes them.
