---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]"]
related: ["[[Code Review Agents]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Human-in-the-Loop]]", "[[Progressive Autonomy]]", "[[LLM-as-Judge]]", "[[Theory of Constraints]]", "[[Software Factory]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]", "[[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]", "[[2026-12-04 Fighting Slop Aviator]]", "[[2026-12-02 Closing the Agentic Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, merge-risk, human-in-the-loop]
---

A 12-minute vendor talk by Itamar Friedman (Qodo) for AI Engineer (posted 4 December 2026). AI review tools report findings, but automating the merge needs a different answer: what could go wrong. He splits merge risk into three orthogonal signals (blast radius, behavioral complexity, potential damage), explains each in one sentence like a senior reviewer, re-scores after every mitigation round, and routes PRs into three lanes: auto-approve, focused human review, deep guided review. That is his route to "L4" software-factory autonomy, where "the system knows when to call a human" ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]). Video: https://www.youtube.com/watch?v=u97zh6Rx8to

## Key Points

### The bottleneck

- Agents split a task into many subtasks done at once, so PRs pile up and review SLAs get worse; slide: "Agents write PRs faster than humans can read them" (187 PRs in queue, P50 time to review 2 days 8 hours against a 24-hour SLA, as illustration). AI review tools give findings, "but we're still having humans needing to review that" (00:00–01:26) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]). See [[Theory of Constraints]].
- "It's not a PR anymore. It's a work package": one user story at Qodo (Perforce support) was 9 PRs in 4 repos, 100k+ lines and 93 findings, to merge in order. The PR is still useful as a unit to revert and blame, but review must see the package and each PR (01:28–02:06) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]).

![[raw/assets/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo/00-01-28.jpg]]

### Findings are not merge risk

- "Findings tell you what's wrong. Not what could go wrong": can I revert it, how far does a failure reach, how bad is it and what does recovery take. Slide quote: "Resolving findings does not automatically lower Merge Risk" (02:06–02:45) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo/00-02-02.jpg]]

- Three orthogonal questions, "not one score" (02:45–04:45) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]):
  - **Potential damage**: how bad if it lands wrong (criticality, consequence, recovery); a shared transaction library outranks docs.
  - **Blast radius**: how far a fault can reach (user stories and components touched implicitly), plus whether it is a one-way or two-way door; database migrations are the classic one-way door. See [[One-Way and Two-Way Doors]].
  - **Behavioral complexity**: how hard the change is to get right, "not lines changed"; a small concurrency, ordering or algorithm change can be complex, for humans and AI alike, while a big mechanical rename is not.

![[raw/assets/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo/00-04-12.jpg]]

### Explain, mitigate, re-assess

- Labels in the PR list help triage (native in GitHub, GitLab and Azure DevOps; one label per PR that only goes up) but "a label isn't enough. Every factor ships with its reason": a senior-reviewer-level readout, e.g. "Merge risk: Medium" because blast radius high, complexity medium, damage medium, one sentence each, a link to a full report, and a prompt an agent can use to move the risk from medium to low (04:45–05:55) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]).
- Run risk as its own step, independent of the findings review, and re-score every round: in a real Qodo PR the author fixed all four bugs, each pinned by a test, and risk was "still Medium" because "the fixes narrowed the reach, but added an ordering dependency". The aim is the same spec at lower risk, which also shifts developer mindset (05:55–06:39) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]).

![[raw/assets/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo/00-05-52.jpg]]

### Three lanes

- Low → auto-approve, "only if findings pass too. Unknown never does"; even a 30% green lane has very high throughput. Medium → focused review, "the riskiest parts first. Minutes, not an hour", a human on the PR or the work package. High → deep guided review, "a human, even with zero findings", possibly also on the spec and plans. Policies are a strong default but configurable; "L4: verified, bounded autonomy: routine calls run alone, risky ones escalate" (06:39–08:01) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]). See [[Sampled Review]] and [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo/00-07-06.jpg]]

- Summary: orthogonal metrics beat one number; explanation, not only a label; "do not allow unknown, that's high risk"; score the work package as well as the PR; make merge risk a composable, independent signal you can re-run. "L4 isn't humans watching": not people making every small judgment, but a "system that knows when to call a human" (08:01–09:20) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]). See [[Progressive Autonomy]].

### Appendix: separation of duties and labels

- "The author can't grade its own merge": a coding agent's goal is to finish this task and its self-check passes, while an independent risk agent asks what else could break (in the slide example, reach found 3 capabilities). Cited research: self-gates see one task and break others when dropped, a rule learned for SQL tasks cut tool-use accuracy by 6.8 points (Chen et al., DeepMind/Mila 2026), and LLM evaluators rate their own generations higher (Panickssery et al., NeurIPS 2024) (09:20–09:58) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]). See [[LLM-as-Judge]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo/00-09-28.jpg]]

- Labels per factor (blast radius, complexity, potential damage, risk) on real PRs: two PRs both "Risk: Medium" but one "eligible for approval" and one "not eligible yet". The difference is not the factors: approval also needs the other signals, such as findings addressed (not necessarily agreed with) and security checks. Labels re-run every review round, so eligibility is re-earned each time (09:58–11:14) ([[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]).

## Entities

- Qodo and Itamar Friedman: no pages (single source; Qodo's product is the vendor pitch behind the talk).

## Concepts

- [[Code Review Agents]] (findings vs merge risk), [[Sampled Review]] (three lanes), [[One-Way and Two-Way Doors]] (reversibility in blast radius), [[Human-in-the-Loop]] (the system calls the human), [[Progressive Autonomy]] (L4), [[LLM-as-Judge]] (self-preference bias), [[Theory of Constraints]] (review as the bottleneck), [[Software Factory]].

## Notable Quotes

- "Findings tell you what's wrong. Not what could go wrong" (slide, 02:06).
- "Do not allow unknown. That's high risk" (08:01).
- "L4 isn't humans watching" (slide, 08:54).

## Transcript Corrections

- 00:31 "Coder is one of them" → "Qodo" (slides; the speaker's company)
- 10:24, 10:54, 11:14 "Coto" → "Qodo" (slides)
- 02:36 "review merge risk two, merge risk medium" → paraphrased (garbled)
- 09:28 "score himself provider own merge risk" → "score its own merge risk" (context)

## Open Questions

- Friedman keeps a human on every high-risk change "even with zero findings" and treats L4 as bounded autonomy; [[Kent C. Dodds]] and Thariq Shihipar expect review to become unnecessary ([[2026-12-02 Closing the Agentic Loop]]), while Robinhood's protected calls are close to Friedman's red lane ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]).
- No accuracy figures for the risk estimator are given; "high accuracy" is asserted. Vendor talk.
- "L4" is used without defining the level scale it refers to.
