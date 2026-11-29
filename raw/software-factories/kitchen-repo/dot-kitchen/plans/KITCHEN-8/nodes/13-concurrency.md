---
type: grilling
status: closed
blocked_by: [2, 4]
claimed_by: ""
gist: "3 implementers at once by default (KITCHEN.md, --max), counted across the whole machine;\
  \ Coordinator holds back a ready slice that likely touches what a building one touches\
  \ (GitNexus); most dependents first, then plan order"
---
# Concurrency

## Question

How many slices and groups run at once, and how does the implementation loop avoid two implementers touching the same files?

## Answer

Decided with the person, 2026-10-25.

- At most 3 implementers run at once by default; a project changes it in
  KITCHEN.md, the person per run (`--max N`).
- The limit counts every implementer on the machine, across plans and
  repositories, since they share CPU, ports and test databases: `implement`
  registers each running implementer in a list in the user's state, and a
  start waits while the running count is at the limit.
- Each slice has its own worktree, so writes never collide. Before starting a
  ready slice the Coordinator checks with GitNexus whether it likely touches
  what a building slice touches, and holds it back until that one is built.
  Conflicts left over are solved by merging develop in, as in the MR loop.
- Among ready slices, the ones that unblock the most others start first, then
  plan order.
