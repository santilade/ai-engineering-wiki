---
type: concept
created: 2026-12-29
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-03-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-11-40.jpg]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]", "[[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]", "[[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]"]
related: ["[[Concurrent Delivery]]", "[[Agent Conflict Resolution]]", "[[Patrick Debois]]", "[[Software Factory]]", "[[Steve Yegge]]", "[[Worktree Isolation]]", "[[Orchestration Engineering]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Uber]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Multi-Agent Systems]]", "[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[Harvey]]", "[[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]", "[[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]", "[[2026-12-04 Fighting Slop Aviator]]"]
supersedes: []
superseded_by: []
tags: [software-factories, git, ci, multi-agent]
aliases: [Merge Queues, Merge Train, Merge Trains, Speculative Merge Queue, Speculative Queue, Release Train, Submit Queue, Pre-Merge Queue]
---

A merge queue lines up approved PRs and tests each one against the main it will actually land on, so main stays green while many writers merge. A speculative queue (merge train) tests combinations of queued PRs in parallel, so a failure drops only the PR that caused it and the rest land without a new round of rebases ([[2026-12-14 Multiplayer Software Factories]]).

## Explanation

- The problem it solves: merge to main is the serial point of continuous delivery. With agent factories, "Every PR that lands makes the rest stale" and "Every rebase is another full CI run": every rebase restarts CI for every PR at once, and CI "slows to a crawl" and gets expensive ([[2026-12-14 Multiplayer Software Factories]]).
- [[Patrick Debois]]'s description of a speculative merge queue: instead of checking each PR's build alone, "the system is already trying to test combinations of the PRs so that it knows ahead of time" which can land, and only the failing one has to rebase, because rebasing is costly ("it has to spin up the whole kind of thing again") ([[2026-12-14 Multiplayer Software Factories]]).
- The slide's example: agent PRs A, B and C; CI runs A, A+B and A+C in parallel; A+B fails, so B is dropped and its agent reruns on the new main; A and C land; if main is red anyway, an agent bisects and reverts; a release train batches what landed, and a deploy gate keeps prod "always protected". "IN SHORT Test A, A+B and A+C in parallel. A+B fails, so B drops out and reruns; A and C land, and the release train gates prod." ([[2026-12-14 Multiplayer Software Factories]]).
- Tools named on the slide: Uber SubmitQueue, GitLab merge trains, GitHub merge queue, Mergify, Aviator, Trunk; references to Korlam (Uber), Celenza (GitHub) and Anthropic engineering ([[2026-12-14 Multiplayer Software Factories]]).
- A green merge can still be wrong: the queue checks what agents wrote, not what they assumed, so Debois pairs it with a check on what each agent read (see [[Agent Conflict Resolution]]) ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-11-40.jpg]]
- Merging as a database lock (Hugo Santos, Namespace, May 2026): the repository is a single ledger and merging is serialization; humans held the lock long, machines hold it briefly but often, so "high transaction count leads to high rollbacks" and "time to merge matters". His proposal is a **pre-merge queue**: finished agent changes wait there to be reconciled into a serializable order, and humans approve intent plus outcome (a feature video, a security LLM's report), possibly for several semantically grouped changes, before the ledger ([[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]).

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-09-44.jpg]]

## Examples

- [[Steve Yegge]]'s Gas Town runs many parallel agents under a Mayor coordinator "with a merge serialiser" ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Sonar]]'s slide relays CircleCI's 2026 State of Software Delivery (28 million CI workflows): CI throughput +59%, yet "~3 in 10 attempts to merge into production now fail". "Writing code is no longer the constraint. Checking it is." ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- [[Anthropic]] merges about 30,000 changes a day (October 2026), up from about 2,500 in May; [[Addy Osmani]]'s account of how it copes is about review and verification evidence, not the queue itself ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- Slide 9 cites Tian Pan's post "the merge queue is the new bottleneck" (tianpan.co, 2026-07-02) ([[2026-12-14 Multiplayer Software Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-03-38.jpg]]
- [[Steve Yegge]] (November 2026) puts the merge queue in the "super mechanical" bottom layer of a factory, with CI/CD, reviews and loops: "Claude can build it for you in an afternoon. I don't think you should buy it" ([[2026-11-24 Escape from Trash Mountain]]).
- [[Harvey]] (Oct 2026): company-wide PRs jumped about 60% in a month, a merge took over an hour instead of 15–30 minutes, and the merge queue had to be switched off with 80+ PRs waiting. The fallback is rebase on main, rerun CI, merge if green, so "if main breaks, your CI breaks with it"; "we haven't cracked this one yet" ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).
- Untangle (Oct 2026) adds a merge-queue manager agent on top of GitHub merge queues to coordinate what agents collide on, such as database migration numbers; review and QA loops are capped so they don't hold up the queue ([[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car/00-10-08.jpg]]
- SubmitQueue first-hand (Gautam Korlam, ex-[[Uber]], now [[Sonar]], Oct 2026): Uber's monorepo took thousands of changes a day; serial merging could take up to 20 days to stay green, free merging left main (the iOS monorepo) "red all the time". SubmitQueue tested likely combinations of incoming commits in parallel, predicted which PR would break and returned it to its author, and let a change onto trunk only if it passed with the combinations; it still runs at Uber ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).
- Korlam's wider point: the merge queue is one of several queues built for human speed; review, approval and the audit record also back up under agent PR volume and "break quietly" ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-07-02.jpg]]

## Related Ideas

- [[Concurrent Delivery]]: the merge queue is the "verify" step of Act 1 ([[2026-12-14 Multiplayer Software Factories]]).
- [[Worktree Isolation]] keeps agents apart while they work; the merge queue is where their work meets again.
- In the solo factory the developer is the merge queue ("You are the lock, the merge queue and the memory"); in the multiplayer factory the factory must be ([[2026-12-14 Multiplayer Software Factories]]).
- An audience member suggested Subversion-style conflict resolution needs no rebase queue; Debois answered that the lessons exist, the work is applying them ([[2026-12-14 Multiplayer Software Factories]]).
- See also: [[Multi-Agent Systems]].

## Open Questions

- No source here gives numbers for how much CI cost a speculative queue saves at agent PR volumes.
- Harvey's queue could not keep up with agent PR volume and was switched off ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]); what queue design survives a 60% month-on-month jump is open.
- Korlam gives no figures for SubmitQueue at agent PR rates; his remedy for the queue is mostly upstream (fast incremental CI, checks moved left, AI first-pass review, auto-approval of routine changes) ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).
- Pre-merge queue vs PR-based queues: Namespace drops PRs for intent-plus-outcome review ([[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]), while Qodo and Gitar keep the PR (and the exact tested commit) as the unit to revert, blame and audit ([[2026-12-04 Should This Merge]]; [[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).
