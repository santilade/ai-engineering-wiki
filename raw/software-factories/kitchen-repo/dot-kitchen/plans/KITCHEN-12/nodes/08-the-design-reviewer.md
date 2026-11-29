---
type: grilling
status: closed
blocked_by: [5, 6]
claimed_by: ""
gist: "The bot's existing design and complexity reviewers; the plan block adds decisions\
  \ with their patterns and alternatives, design and complexity declare plan, docs/patterns.md\
  \ through the conventions pointer; breaches are suggestions; findings name the entry\
  \ for the retro"
---
# The design reviewer

## Question

Who reviews a change's design in the MR loop (a review bot reviewer, a kitchen step before the MR, or the implementer's validations), what it checks against the patterns record, and how its findings reach the retro?

## Answer

Decided with the person, 2026-10-26.

- The review bot's existing `design` and `complexity` reviewers review a
  change's design; no new reviewer and no extra model run per review. The
  `design` reviewer already checks a change against the patterns it infers
  from the surrounding code.
- They get the written context too, through a small extension of the bot (in
  the ai-code-review repository, merged separately): the plan block of the
  plan-context collector (`feature/kitchen-plan-context`, which today carries
  problem, acceptance criteria and out of scope to the functionality, scope
  and tests reviewers) adds the implementation decisions, each naming its
  pattern, and the alternatives considered, and `design` and `complexity`
  declare `plan`; `docs/patterns.md` reaches them through the bot's
  conventions file pointer. Both are read from the target branch, so an MR
  cannot change its own rules. No new collector.
- A pattern breach stays a non-blocking suggestion; the MR loop's
  address-review fixes it or declines it with a reason. A breach worth
  blocking becomes a check through the guardrail ladder (10).
- Reviewers name the patterns entry they cite; the retro reads the bot's
  ledger (category, fixed or dismissed) and groups design findings by entry,
  so a pattern broken twice gets a check proposed.
