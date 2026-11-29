---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Only the review bot's ledger is durable and groupable (category per finding, dismissed\
  \ when declined); implement state is structured but local; other signals have no\
  \ category or live only in the session"
---
# Where kitchen's mistake signals live

## Question

Where can a retro read what went wrong in kitchen and its projects (review-bot findings and verdicts, address-review declines, MR loop stuck reports and CI-fix rounds, implement stuck reports, attempts and doubts, reverts, the person's MR comments, Jira drift findings), in what shape, and which of them are durable enough to count a mistake seen twice across sessions?

## Answer

Only the review bot's ledger is both durable and groupable: a base64 JSON block in the bot's newest MR note in GitLab, each finding with a fixed `<family>.<name>` category (such as `func.edge-case`), severity, id and status, `dismissed` with the reply URL when kitchen declined it; ids name a place (agent, family, file, symbol), so counting a mistake seen twice means grouping by category. Implement's state.json, events.jsonl and stuck.md are structured with a small fixed set of stuck reasons and check names, but untracked and lost with the clone. Everything else is recounted from GitLab without a category (rounds, the person's comments, decline replies) or never stored outside the session (MR-loop and push-gate stuck reports, address-review's decisions, Jira drift findings, whose `kind` is fixed but never written). Bot CI artifacts expire after a week; git history holds almost no reverts or fixups, since MRs squash. Findings: [research/04-where-kitchen-s-mistake-signals-live.md](../research/04-where-kitchen-s-mistake-signals-live.md)
