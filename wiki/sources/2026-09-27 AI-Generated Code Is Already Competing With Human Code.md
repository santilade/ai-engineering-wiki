---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]"]
related: ["[[Daksh Gupta]]", "[[Greptile]]", "[[Code Review Agents]]", "[[Factory Metrics]]", "[[Agent Verification]]", "[[Codex]]", "[[Claude Code]]", "[[Cursor]]", "[[Cognition]]", "[[Sampled Review]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, factory-metrics, vendor, evals]
---

A 12-minute talk by [[Daksh Gupta]], co-founder of [[Greptile]], on the Expo Stage at AI Engineer World's Fair 2026 (30 June 2026; posted 27 September 2026). From more than a million PRs a month that Greptile reviews, he finds that over a quarter are largely or fully agent-written (under 1% a year earlier) and that on revert rate, issue severity and review rounds they land in the same range as human PRs; the differences are in how they fail. He then argues that validation at 1,000 PRs a month must answer three questions about the user contract and intent ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]). Video: https://www.youtube.com/watch?v=474j-n1Ltxc. Vendor data from the vendor's own product.

## Key Points

### Measuring "fully vibed" PRs

- Timeline slide: 2021–2023 autocomplete; 2024 multi-file agents edit across a repo with humans still reviewing; 2025 to today end-to-end agents (human writes a ticket, AI ships the PR), with December 2025 the point at which agents became "truly autonomous" (00:57–02:09) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-00-58.jpg]]

- Questions: do real companies with real codebases code this way, are end-to-end AI PRs any good, and in what ways do they fail? Data: Greptile's customers (NVIDIA, Coinbase, Scale, Datadog, American Express among them), over a million PRs a month (02:22–03:02) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-02-22.jpg]]

- Detection is hard: under 1% of PRs had Codex, Claude or Cursor as the GitHub author; he added co-author footers in PR descriptions ("Co-authored-by: Claude") and agent branch-name prefixes (Codex names its branches). With these signals about a quarter of PRs in a month are largely or fully AI-generated, up from under 1% early the previous year, with no visible jumps at model releases ("generally diffusing into the economy") (03:02–05:05) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-04-16.jpg]]

### Four measures, same range

- Revert rates (a revert is a follow-up commit that undoes a merged PR, detected by GitHub's `revert-<PR>` branches): Codex about 1 per 1,000 PRs, Devin about 3.5, humans about 2.5 (05:28–06:08) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-05-54.jpg]]

- Revert rate by PR size (reverts per 1,000 merged PRs, human vs AI): 1 file 2.99 vs 3.36 (+12%); 2–3 files 2.99 vs 3.02 (tied); 4–10 files 2.88 vs 2.38 (−17%); 10+ files 3.57 vs 2.57 (−28%). His check of the "agents get the easy work" objection found no sign that human PRs are better (06:08–06:50) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-06-50.jpg]]

- Greptile comment severity per PR (P0 / P1 / P2): Devin 0.038 / 1.47 / 2.64, Codex 0.041 / 1.31 / 2.81, Claude 0.078 / 2.34 / 3.75, Cursor background agents 0.145 / 2.83 / 4.80, humans 0.099 / 1.94 / 2.88; three of four agents produce fewer P0s than humans (06:50–07:43) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-07-12.jpg]]

- Mean review cycles to merge (the common Greptile loop: it comments, the agent addresses comments with a new commit): Devin 2.11, Claude 2.19, human 2.21, Cursor background 2.46, Codex 2.46 (07:43–08:22) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-08-22.jpg]]

### Different failure modes

- Scanning several million Greptile comments (about four per PR) for phrases, with human propensity as 1x: Claude is about 1.5x as likely as humans to produce SQL injection, Devin about half as likely to produce an auth bypass, and N+1 queries are far more common from Cursor (per the description); no frame of this chart was captured (08:22–09:38) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]).
- Conclusion: despite his skepticism, end-to-end coding agents "can contribute in real meaningful ways to enterprise coding environments" (09:38) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]).

### What this means for validation

- Greptile users (tens of thousands of engineers a week): the median writes about 50 PRs a month, P90 about 500, P99 in the thousands, "producing [pull requests] at the rate at which they're coming up with new ideas". Manual review, testing or a QA firm do not scale to that (10:01–10:51) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]). (The description gives commits: median under 50, P99 close to 1,000.)
- Three questions for validation: does the change violate the user contract; does it make a future violation more likely; does it do what the author intended? Greptile answers them with a swarm of agents over changed and related files, blast-radius analysis, and sandboxed browser agents that install dependencies, run localhost, mock inputs and click around to break the app (00:25, 10:51–11:53) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]). See [[Agent Verification]].
- Almost a fifth of PRs Greptile reviews are merged with no human review or testing, a number Greptile wants higher (11:53) ([[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]). See [[Sampled Review]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh/00-00-14.jpg]]

## Entities

- [[Daksh Gupta]], [[Greptile]], [[Codex]], [[Claude Code]], [[Cursor]], [[Cognition]] (Devin).

## Concepts

- [[Code Review Agents]], [[Factory Metrics]], [[Agent Verification]], [[Sampled Review]].

## Notable Quotes

- "Three out of the four agents that we tested performed better than humans in terms of the rate at which they were producing P0s" (07:12).

## Transcript Corrections

- 00:14, 11:56 "Du", "D" → Daksh (description)
- 00:14 and throughout "Gravile", "Grapile", "Graval", "Grubile", "GR", "Graile", "Grapple", "guptile", "reptiles", "graphile", "Graal", "Grav", "Graptile", "gretile.com" → Greptile, greptile.com (slides; description)
- 00:20 and throughout "poll requests" → pull requests (context)
- 00:58 "GBT 3.5" → GPT-3.5 (context)
- 03:30 "codeex or clawed" → Codex or Claude (context; VOCABULARY.md)
- 05:05 "antiendentic" [?] → probably "end-to-end agentic" (context; Inference)
- 05:54 "Devon" → Devin (slides)
- 09:07 "off bypass" → auth bypass (description)
- 02:22 "fully vi PRs" → fully vibed PRs (slide)

## Open Questions

- Revert-by-size chart: AI PRs revert more for one-file changes (+12%) and less for large ones (−28%); the speaker reads this as "very little correlation", but the trend suggests humans hand agents a different mix of large PRs, which the talk does not control for (Inference).
- [[Daksh Gupta]]'s October 2026 talk summarized "an AI Engineer talk in San Francisco on how coding agents fail" as Claude about three times more off-by-one errors and GPT more auth bypasses ([[2026-10-26 How to Build an AI Code Review Agent]]). This talk (San Francisco, June 2026) gives Claude 1.5x on SQL injection and Devin half on auth bypass; whether these are the same chart read differently or different findings is unclear.
- Detection by author, co-author footer and branch prefix undercounts AI PRs whose authors strip those signals, so "a quarter" is a floor (Inference).
