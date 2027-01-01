---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-03-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-04-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-07-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-09-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-15-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-19-44.jpg]]"]
related: ["[[Code Review Agents]]", "[[Deterministic Agent Guardrails]]", "[[Human-in-the-Loop]]", "[[Progressive Autonomy]]", "[[Encode Lessons in Structure]]", "[[Retrospective Loop]]", "[[Factory Metrics]]", "[[Trust Ladder]]", "[[Sampled Review]]", "[[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]", "[[Uber]]", "[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[2026-12-04 Should This Merge]]", "[[Dark Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, data-engineering, human-in-the-loop]
---

A 28-minute talk by Chetas Joshi, an engineer on Robinhood's data platform team, at the AI Engineer Code Summit 2026 (posted 10 November 2026), titled on its slides "Who Reviews the Bots? Building a Hybrid PR Reviewer Agent". Coding assistants open data-pipeline PRs (schema changes, pipeline code, config, access grants) at machine speed while review by the few people with platform context runs at human speed. Robinhood's answer: deterministic scripts prove facts against sources of truth, an agent judges what needs context, and people own protected calls. As of 31 August 2026 about 60% of these PRs merge with no human review, saving about 132 engineering hours a month (Robinhood-reported) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]). Video: https://www.youtube.com/watch?v=MQiojLnK-E0

## Key Points

### The problem and the design

- "Pull requests to our production data pipelines now arrive at machine speed. But reviewing them safely still runs at human speed"; the number of people who know what is safe to merge "did not grow at all" (01:16–03:04) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- Three duties, three owners: "Scripts prove what can be proven. An agent judges what needs context and people own the calls only they should make." Layer 1 scripts check a source of truth and turn CI red on failure; layer 2's rules tell the agent what layer 1 already checks, so it looks only for what checks can't catch, scores risk and approves or escalates. Merge needs passing checks and an approving review (by the agent, or by a person after escalation). Using AI only for judgment also keeps cost down (03:34–04:40) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]). See [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-04-40.jpg]]

### Layer 1: scripts check facts in live systems

- Four checks: **data contracts** (schema and keys against the schema registry), **required tags** (every table has an owner, PII labelled in the catalog), **lineage blast radius** (walk every downstream job the lineage tool records for a changed column), and a **performance test** in staging at production data volume with mock data (cluster sizing, freshness SLA). "If either check fails, CI goes red and the PR is blocked until it's fixed. No judgment, no AI" (06:49–09:04) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- The boundary: the lineage check "can only see what is recorded in lineage. Its view of downstream is exactly as complete as that record" (08:19) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).

![[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-07-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-09-04.jpg]]

### Layer 2: the agent reasons over the code

- Inputs: the diff, PR description and commits ("intent never explains away a real finding … the code wins"), and repository-only file tools (read, search, list). It cannot query the live catalog, lineage or production; "live facts stay layer 1's job" (10:28–11:01) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- Rules are configured by change type and target query anti-patterns (an unpartitioned cross join), sensitive-data asks (a grant that opens sensitive data), and consumers outside lineage (11:27) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- The running example: a PR adds a column and widens another from integer to bigint. Every registered consumer passes, but the agent finds a job in the repo that lineage never knew about, which writes the value into a table where the column is still an integer and would fail on the first large value. It scored the risk high and escalated; a person confirmed the job was live; the downstream table was widened first, then the PR merged. "No incident" (11:58–16:48) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- Lineage misses jobs because each query engine must publish its own lineage; "there's [no] single catalog that automatically sees everything". The agent can't see ad hoc queries or dashboards either, so it must say "none found", never "none exist" (13:19–14:36) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- Output has the shape of a good human review: line comments with reasoning, a risk score, and approve or escalate, with the reasoning handed to the person (14:39) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).

![[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-15-54.jpg]]

### Flag, never clear

- Three categories the agent may never approve, however confident: grants touching sensitive data, migrations that change what the data means rather than how it is moved or stored, and verdicts the agent itself is not confident in ("it does not get to round up to approve"). There "its job is only able to surface the risk and its reasoning" (16:49–17:46) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]). See [[Human-in-the-Loop]] and [[Progressive Autonomy]].

### Learning from feedback

- People reply to the agent's verdict, agreeing or disagreeing and explaining why; replies are collected daily, and once a week the on-call engineer updates the review rules by hand. "Nothing retrains itself"; an incident-investigation agent to help is an idea, not built (17:46–18:42) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]). See [[Retrospective Loop]].
- False alarm example: a column tagged PII upstream is encrypted by the ingestion pipeline before it is written, so the author proposed a non-sensitive label; the agent flagged it, a human agreed with the author, and that context goes into the rules. Caution: it depends on that pipeline encrypting first; "not a blanket rule" (18:42–20:14) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- Miss example: privacy re-tagged columns as PII, moving them out of an open copy of the data; the PR was approved and a downstream reader of the open copy broke. "It wasn't a failure of judgment. It was a gap in the rules", so it became a rule: when a column is re-tagged as sensitive, search the code for anyone still reading it from the copy that will lose it (21:09–22:34) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]). See [[Encode Lessons in Structure]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-19-44.jpg]]

### Evaluating the reviewer

- Two kinds of mistake: a bad PR approved (a miss, dangerous because it ships) and a fine PR escalated (a false escalation, costing a person's time). "A gate that escalates everything may avoid misses, but it has not reduced the review load." Miss rate about 2% as of 31 August 2026, mostly from rule gaps rather than judgment failures; no clean false-escalation number, but missing context is the dominant cause. "Misses give us new rules and false escalations show us context the reviewer needs" (20:14–21:09) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).

### Results (Robinhood-reported, as of 31 August 2026)

- About 60% of data-pipeline PRs merged without human review; about 75% less manual review effort; about 132 engineering hours a month saved; incidents tied to these PRs down about 30%. "The goal is less review work, not removing accountability" (23:07–24:04) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]). See [[Factory Metrics]].

### What they got wrong, and the proposal

- Layers 1 and 2 run as separate, parallel systems: neither sees the other's pass, fail or outage state; the agent knows what scripts are configured to cover, "not what happened when they ran"; it can't call live checks; when one side can't finish, a human waits, with no automatic fallback (24:15–25:13) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- Proposal, not built: one entry point where a classifier decides which changes in a PR to review separately or together, and layer 1 checks become callable tools for the agent (25:13–26:06) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).
- Three lessons: prove what you can cheaply; flag and never clear the scary changes; count the false escalations, because a gate that escalates everything "is just moving the work around" (26:06–27:34) ([[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]).

![[raw/assets/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos/00-03-22.jpg]]

## Entities

- Robinhood: the company; no page of its own (single source).
- Chetas Joshi: speaker; no page (single source).

## Concepts

- [[Code Review Agents]], [[Deterministic Agent Guardrails]] (layer 1), [[Human-in-the-Loop]] and [[Progressive Autonomy]] (protected calls), [[Retrospective Loop]] and [[Encode Lessons in Structure]] (misses become rules), [[Trust Ladder]] (scripts before judgment), [[Sampled Review]], [[Factory Metrics]].

## Notable Quotes

- "Scripts prove what can be proven. An agent judges what needs context and people own the calls only they should make" (03:34).
- "None found is not the same as none exist" (14:10).
- "It wasn't a failure of judgment. It was a gap in the rules" (22:07).
- "A gate that escalates everything is not actually saving anyone any time. It's just moving the work around" (26:34).

## Transcript Corrections

- 00:25 and 23:07 "Jas" → "Chetas" (Inference: title slide and description give Chetas Joshi; he may also use a short form)
- 00:25 "Robin Hood" → "Robinhood" (description)
- 00:00 "linder" → "linter" (context)
- 00:25 "data injection" → "data ingestion" (context; "ingestion pipeline" on slides)
- 09:29 "leanage", "lenage" → "lineage" (slide)
- 12:24 "late table" → "lake table"; "right fails" → "write fails" (context)
- 13:44 "ad hawk" → "ad hoc" (context)
- 14:36 "an allcle" → "an all-clear" (context)
- 21:09 "an open copy of the sum of some data" → "an open copy of some data" (context)
- 22:07 "coroner case" → "corner case" (context)

## Open Questions

- All numbers are Robinhood-reported and cover one class of PR (data-pipeline changes reviewed by the data platform team). The 30% incident drop and 75% effort cut come with no baseline period or method.
- Robinhood merges about 60% of these PRs with no human review, while [[Uber]] still has a human approve every change and only expects some automatic approvals ([[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]). Inference: Robinhood's narrower PR class and its "flag, never clear" categories are what make it safe to skip review there; the talks don't compare.
- The rule loop is manual and weekly; whether it scales as PR volume grows is untested.
