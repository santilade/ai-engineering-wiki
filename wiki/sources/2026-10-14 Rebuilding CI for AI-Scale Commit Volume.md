---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]"]
related: ["[[Merge Queue]]", "[[Sonar]]", "[[Uber]]", "[[Code Review Agents]]", "[[Sampled Review]]", "[[Theory of Constraints]]", "[[Feedback Loops]]", "[[Factory Metrics]]", "[[Decision Log]]", "[[Software Factory]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-12-04 Should This Merge]]", "[[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ci, merge-queue, code-review, compliance]
---

A 19-minute talk by Gautam Korlam (co-founder and CTO of Gitar, now a principal engineer at [[Sonar]] after the acquisition; about nine years on build and merge infrastructure at [[Uber]]), slides marked AI Engineer New York 2026 (posted 14 October 2026). The queues of the delivery line (build, test, review, approve, record) were built for human speed; agents move the bottleneck into them. His fixes: fast incremental CI, shift checks left, AI first-pass review, risk-based approval policies that separate author from approver, and records of the tested commit, findings and overrides that outlive expiring CI logs. Numbers are from his own systems (vendor talk) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). Video: https://www.youtube.com/watch?v=7b9tov5Uc5s

## Key Points

### SubmitQueue: agent-scale volume before agents

- Uber's monorepo took thousands of changes a day with long builds; merging one at a time could take up to 20 days to stay green, and merging freely left main red (the iOS monorepo "red all the time"), because changes green alone broke together. SubmitQueue (published as a paper) tested likely combinations of incoming commits in parallel, predicted which PR would break and sent it back to its author, and let a change onto trunk only if it passed with the combinations; it still runs at Uber (01:13–02:53) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). See [[Merge Queue]].

### The factory line was built for human speed

- CI and review queues are centralized SDLC bottlenecks sized for humans making a few changes an hour; agents open many PRs at once and background agents trigger more, so "everything slow[s] down to a crawl" (02:53–03:53) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). See [[Theory of Constraints]].
- Gitar's own commit rate grew almost 10× in about three years with the same small team; PRs Gitar reviews grow about 25% month over month (vendor-reported) (03:53–04:52) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]).
- Slide "The factory line was built for human speed": Build rebuilds code that did not change on every pass; Test, flaky failures reject good changes; Review, reviewers become the new queue; Approve, approvals turn into rubber stamps ("folks are just rubber stamping them because they cannot keep up"); Record, "a status that expires, not a record". "CI breaks loudly. Review, approval and the record break quietly" (05:24–07:08) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]).

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-07-02.jpg]]

- "Every repair loop is another CI pass": on Gitar's platform 13% of PRs had at least one recorded CI failure, each a round trip (read logs, root-cause, fix, push, rerun), and humans wait for green CI before reviewing, so review cannot run in parallel (07:08–08:11) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). See [[Feedback Loops]].

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-08-08.jpg]]

### Make CI fast, move checks left

- Make the CI step quick (offload expensive checks post-merge if needed; parallelize, shard, cache); give fast multi-pass review signals; move checks left, where it is cheaper and the local agent has more context to fix (08:11–09:36) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]).
- Gitar's own CI (Rust build) went from about 10 minutes to under a minute for incremental runs by caching outputs, making compilation more cacheable (less invalidation) and sharding; the slide shows retained build outputs cutting the cost of each CI pass by 25% against fresh outputs every run (10:44–11:37) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]).

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-11-12.jpg]]

- "Review cannot become the new queue": at Uber most of the P90 time from PR to production was in review. AI reviews first, an agent on CI iterates on its findings, and humans review what is left; in one example Gitar caught a cross-contamination bug in a shared test database under parallel test runs, committed a fix and added the engineer as co-author (11:38–13:28) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). See [[Code Review Agents]].

### Policies, approval and records

- Policies beyond CI: Uber lost its London operating licence after a feature-flag change let drivers on without all checks; regaining it needed lineage for every change affecting London (does it, and what controls apply). HIPAA, DORA and similar rules are not known to agents unless enforced and recorded (09:36–10:44) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]).
- Risk-based auto-approval: routine changes (docs, non-breaking dependency bumps, security patches, low-risk internal tooling) can be auto-approved by plain-English rules; sensitive paths such as payments or auth need a human approver; "you don't want to have the agent who made the change approve its change because that would not be zero trust"; changes outside the criteria escalate. Adoption of auto-approve and auto-merge is growing even in 1,000+ developer orgs (vendor-reported) (13:28–15:03) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). See [[Sampled Review]].
- "A pipeline status is state. An audit reads records": CI data expires and a force-push after a flaky rerun moves the branch off the tested code, so record what was tested and why a failure was accepted (15:03–16:53) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). See [[Decision Log]].
- "When an agent writes the change, the record needs more": author (coding agent, with plan and session linked); prompted by (the engineer who started the session); tested revision (the exact commit CI ran); results (a saved test report, not a status); review (each finding and how it was resolved); approver ("a human who neither wrote nor prompted it"); override (named, with a reason, when a check failed); landed (the same revision that was tested). "An agent cannot approve its own change. Neither can another agent acting for the same author." "The engineer who prompted it is an author too" (16:53–18:10) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]).

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-18-10.jpg]]

- "A factory runs at the speed of its slowest station": build (stop rebuilding what did not change), test (catch breaks and flaky tests early), review (agents first, humans the rest), approve (written rules approve the routine), record (every decision saved for the audit). Measure the whole path from proposed to accepted change (18:10–19:00) ([[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar/00-18-56.jpg]]

## Entities

- [[Sonar]]: acquired Gitar; Korlam is now a principal engineer there.
- [[Uber]]: SubmitQueue and the London licence story.
- Gautam Korlam and Gitar: no pages (Korlam is also cited on Patrick Debois's merge-queue slide; see [[Merge Queue]]).

## Concepts

- [[Merge Queue]] (SubmitQueue), [[Theory of Constraints]] (the slowest station), [[Feedback Loops]] (repair loops, shift left), [[Code Review Agents]] (AI first pass), [[Sampled Review]] (approval policies), [[Decision Log]] (records for audit), [[Factory Metrics]] (CI failure rate, proposed-to-accepted path), [[Software Factory]].

## Notable Quotes

- "CI breaks loudly. Review, approval and the record break quietly" (slide, 07:02).
- "A pipeline status is state. An audit reads records" (slide, 15:02).
- "An agent cannot approve its own change. Neither can another agent acting for the same author" (slide, 18:10).

## Transcript Corrections

- 00:34, 03:53, 13:14 and throughout "QAR", "guitar", "GAR", "gitas" → "Gitar" (slides)
- 00:34 "Solar" → "Sonar" (slide)
- 01:40 "summit cube" → "SubmitQueue" (description)
- 02:53 "PCI", "BCI" → "CI" (context)
- 08:39 "you can chart" → "shard" (context; 11:12 "by sharding")
- 10:16 "HIPPA", "Tora" → "HIPAA", "DORA" (context; Inference for DORA)
- 12:47 "next text" [?]: the tool used to parallelize tests; unclear

## Open Questions

- The slide's CI saving (−25% per pass from retained outputs) and the spoken "10 minutes to under a minute" for incremental runs measure different things; the talk does not reconcile them.
- Merge queues at agent volume: Korlam's SubmitQueue design tests combinations, while [[Harvey]] switched its queue off at agent PR volume ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]); he gives no numbers for SubmitQueue at today's agent rates.
- Gitar growth and adoption figures are vendor-reported.
