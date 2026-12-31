---
type: concept
created: 2026-12-29
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-03-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-07-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-09-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-09-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-10-14.jpg]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]"]
related: ["[[Concurrent Delivery]]", "[[Merge Queue]]", "[[Worktree Isolation]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Domain-Driven Design]]", "[[Patrick Debois]]", "[[Cognition]]", "[[pstack]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[Software Factory]]", "[[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]"]
supersedes: []
superseded_by: []
tags: [software-factories, multi-agent, git, coding-agents]
aliases: [Agent Conflicts, Scope Renegotiation, Agent Turf Wars, Turf Wars, Rerun Don't Resolve, Stale Reads, Intent Check, Work Splitting]
---

How parallel coding agents avoid, absorb and repair conflicts with each other: split the work so nothing needs untangling, replan when agents collide during a run, rerun instead of hand-merging when git conflicts, and check merges for broken intent that git cannot see ([[2026-12-14 Multiplayer Software Factories]]).

## Explanation

### Two kinds of conflict

- Same lines: two agents edit the same file and the merge stops and goes "back to a person" ([[2026-12-14 Multiplayer Software Factories]]).
- Opposing goals, "turf wars": agents working for different people pull one backend in different directions, because each person decided differently and the agents try to reconcile it. The slide quotes an Anthropic Frontier Red Team lab experiment: "We consistently saw a multiagent turf war." ([[2026-12-14 Multiplayer Software Factories]]).
- [[Cognition]]'s 2025 principle is the same root cause: "actions carry implicit decisions, and conflicting decisions carry bad results" ([[2025-06-12 Don't Build Multi-Agents]]).

### Before the run: split the work

- "Agents split the work so nothing needs untangling", at six granularities: epic (declare paths up front), modules (CODEOWNERS for agents), import graph (split along the imports), file (a file lock with a TTL), function (a lock per function, via the AST), keystroke (a CRDT in which every edit merges). The first three are cut by a planner agent and approved by a person; the last three are sorted out by agents at runtime inside one slice ([[2026-12-14 Multiplayer Software Factories]]).
- Default: "Cut by paths and modules, and you approve. Function-level cuts only for hot files." ([[2026-12-14 Multiplayer Software Factories]]).
- Then the agent claims the task and declares the files it will touch on the ticket ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-07-02.jpg]]

### During the run: adapt

Five strategies when agent B collides with agent A, from "B stalls or loses its work" to "B keeps its work and adapts" ([[2026-12-14 Multiplayer Software Factories]]):

| Strategy | What happens |
| --- | --- |
| wait | B waits on a lock until A is done |
| retry | B's work is thrown away and it starts over |
| re-queue | B goes back in line, behind A |
| repair | the runtime informs B, which adjusts its plan |
| renegotiate | A and B split the work ("you take X") |

- "IN SHORT During the run, adapt the plan: repair it, or split the scope. At integration, rerun stale work against the new main." ([[2026-12-14 Multiplayer Software Factories]]).
- Renegotiating the scope of the ticket is what developers already do once they learn what the codebase does ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-09-00.jpg]]

### After the run: rerun, don't resolve

- Example: in `invoice.ts`, agent A edits `total()` and agent B edits `format()` two lines below. Today a person untangles it, "fine at human pace". What agents can do instead: redo it (rerun B on top of A), merge by function (two functions, two edits merge clean), an agent fixes it (merges the intents of two edits to one function), merge every edit (no merge step, one live copy), or see it coming (B is warned while working, by watching open branches) ([[2026-12-14 Multiplayer Software Factories]]).
- "IN SHORT Default: A lands first, B reruns on the new main. Rerun, don't resolve. The rest are for hot files." ([[2026-12-14 Multiplayer Software Factories]]).

### At merge: check what agents read

- A clean, green merge can still break intent. Agent A changes `total()` from dollars to cents and fixes the 12 callers it can find; agent B, in a new file A never saw, builds an invoice page that assumes dollars and tests it with a fake `total()`. No conflict, all green, and the invoice shows $129,900.00 instead of $1,299.00 ([[2026-12-14 Multiplayer Software Factories]]).
- How the factory catches it: (1) record what B read, from its tool calls, or B declares it ("I rely on total() in dollars"); (2) at merge, compare with what landed since B started; (3) on overlap B is stale: hold B, write the test that proves it, rerun B on the new main ([[2026-12-14 Multiplayer Software Factories]]).
- "IN SHORT Git and CI check what agents wrote. Catch this by checking what they read." ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-10-14.jpg]]

## Examples

- Tools and papers named on the slides: Foremerge, Nool, Nerveplane, lanes, Co-Coder, Concord, agentmesh, Zit, Zed DeltaDB (splitting); CoAgent, ralph-tui, Agensh, Tornhill (adapting); CodeCRDT, Mergiraf, Weave, LayerFS, Keel, Mergify (rerunning); Keel's "declared premises" (read checks) ([[2026-12-14 Multiplayer Software Factories]]).
- [[pstack]]'s principle "Separate Before Serializing Shared State": give each agent its own worktree, file or key, because "Instructions are not concurrency control" ([[2026-11-26 pstack Repository Snapshot]]).
- Untangle's merge-queue manager agent (Oct 2026) assigns shared sequence values such as database migration numbers, which builders otherwise "constantly collide" on ([[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]).

## Related Ideas

- [[Worktree Isolation]] prevents file collisions while agents work; this page covers what happens when their work meets. The Worktree Isolation page's inference that worktrees stop file conflicts but not conflicting design decisions is what turf wars and the intent check address ([[2026-12-14 Multiplayer Software Factories]]).
- [[Merge Queue]]: the verify step after reruns and read checks.
- [[Domain-Driven Design]]: splitting by module and domain ("billing, authentication") mirrors how human teams split tickets by expertise ([[2026-12-14 Multiplayer Software Factories]]).
- [[Concurrent Delivery]]: these are steps 4 to 6 of its first act.
- See also: [[Software Factory]].

## Open Questions

- Who renegotiates when the two agents belong to different people with opposing goals? The talk shows the agents splitting scope but not how the owners' decisions are reconciled. Inference: the "decide" step of [[Concurrent Delivery]] (options to the owner, recorded in the ledger) is the likely answer.
