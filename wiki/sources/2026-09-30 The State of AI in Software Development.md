---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-00-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-01-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-02-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-03-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-05-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-06-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-08-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-08-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-09-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-11-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-13-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-14-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-14-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-15-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-16-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-16-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-17-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-18-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-18-30.jpg]]"]
related: ["[[Justin Reock]]", "[[DX]]", "[[Factory Metrics]]", "[[Theory of Constraints]]", "[[Agent Readiness]]", "[[Code Review Agents]]", "[[METR]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]", "[[Enterprise AI Adoption]]", "[[2026-10-22 Better AI Models Won't Fix Your Engineering Team]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, metrics, ai-adoption, developer-experience, enterprise]
aliases: [State of AI in Software Development, DX State of AI Talk, Justin Reock World's Fair Talk]
---

A 19-minute talk by [[Justin Reock]], Deputy CTO of [[DX]], at the AI Engineer World's Fair 2026 (posted 30 Sep 2026). He presents five trends from DX's platform data (about 200,000 engineers; slides say "400+ companies"): velocity is up but perceived speed barely moved; change failure rate became far more volatile; PRs grew from 44 to 72 lines and incremental delivery suffered; juniors use AI most while staff+ engineers save as much time; and gains stay modest (median +7.7% PR throughput) because code generation was never the bottleneck. He also outlines DX's AI Measurement Framework, platform AI readiness and "agent experience", and closes with four case studies ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]). Video: https://www.youtube.com/watch?v=Se8jHLliLXE

## Key Points

### DX and its data

- DX calls itself a research-backed data platform "built from the same folks" who worked on DORA metrics, the SPACE framework and the DevEx framework. Slide timeline: DORA (2018), SPACE (2021), DevEx (2023), DX Core 4 (2024), AI measurement (2025) (00:42, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- DX publishes quarterly "State of AI" and "AI impact" reports from its platform data. This talk covers organizational trends; a separate talk the same day previewed the raw Q2 report (00:18–01:26) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Most charts span Q3 2025 to Q2 2026; the PR-size chart says "Sample from over 400+ companies from July 2025 to June 2026" (slides) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-00-42.jpg]]

### Trend 1: velocity

- Caveat first: PR throughput and deployment frequency are "proxy metrics" for how work flows, "not fully representative of the value generation" (01:27) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- DORA deployment frequency is "steadily increasing", tapering a little; some of the early surge came from people shipping PRs more often. It covers only PR creation to production and says nothing about reverts, defect ratios or change failure rate (01:56–02:53, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Regions: North America keeps trending up; Europe pulled back in the last quarter (he suggests different ways of working, token budgets and regulation); the through line is still up in NA, EU and APAC (02:54, slide "Trends vary across NA, EU, and APAC") ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Perceived rate of delivery (how much faster engineers feel) rose only about 4.5% in a year, despite the spend; slide: "Perceived rate of delivery flat / slightly up", medians about 66% to 70% across Q3 2025 to Q2 2026 (03:33, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- He contrasts the METR study ("small study, flawed study"; METR published a follow-up in February saying some signals were imperfect): 16 engineers, productivity down about 19% while perceived productivity rose about 20%, "like a 40% spread". In DX's aggregate, perception stays roughly flat (04:00–04:30) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]). See [[METR]].

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-01-56.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-03-32.jpg]]

### Trend 2: quality and delivery

- Change failure rate is "very volatile". Slide: "Per-company Change Failure Rate% impact for AI Users vs. Non-AI Users", data from 61 companies, each bar one company, differences from about -2.7 to +2 points ([04:54](https://www.youtube.com/watch?v=Se8jHLliLXE&t=294s), slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- A +2 point rise "doesn't sound like much until you realize that the industry benchmark is about 4%", so potentially 50% more defects shipped (05:20) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Not purely caused by AI: the pattern exists without AI and depends on the release pipeline and automated testing. "The pattern remains the same. The amplitude has changed as a result of AI." (05:20–05:59) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Two survey measures that usually move together split: perceived code maintainability up almost 4%, change confidence down 6%. Agents make code easier to understand and modify, "but I trust the outputs less" (06:02–06:56) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- PR size, "one of the most important metrics that we look at this year": median PR size 44 (Q3 2025), 48 (Q4 2025), 58 (Q1 2026), 72 (Q2 2026) lines of code (07:02, slide "PR size is increasing...") ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
  - His reasons: models trained toward "relatively mediocre code" by the law of averages, and slow builds: with a 45-minute to one-hour pipeline and instant functions, people "cram all that code into a single PR" rather than push four PRs (07:02–07:59).
  - "Every extra line of code is a potential bug, a potential vulnerability. It's more to review." (07:59).
- Developers' sense that they work in small incremental changes is "one of the lowest" developer-experience drivers over the year, down 10% (slide "... associated with diminished incremental delivery") (08:12) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-05-58.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-06-56.jpg]]

### Trend 3: seniority and company size

- Junior engineers use AI the most ("less to unlearn"). Slide "AI adoption by usage level and role seniority": heavy users roughly 50% of juniors, falling to roughly 35% of staff+ (08:50, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- For the same use case, juniors spend more tokens than seniors, "a learning curve" (09:33) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Staff+ engineers save about the same time as juniors while burning fewer tokens; they spot hallucinations more easily and understand the architecture around a change. Slide "Staff+ and junior engineers save the most time" (weekly AI time savings by usage level and seniority; heavy users near 5 on a 0–5 axis in both groups) (09:52, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Smaller companies lead in time savings: simpler release pipelines, less organizational complexity and friction (10:18) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-08-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-09-52.jpg]]

### Trend 4: measurement

- Measuring developer productivity was unsolved before AI, "and we never completed that conversation before kind of throwing accelerant on this". Leaders will be asked: tokens spent, "where's our 10x productivity?" (10:37–11:14) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Slide "Foundational DevEx and DevProd Metrics Still Matter the Most": AI metrics measure what is happening; core metrics measure whether it is working. Use tool telemetry to form cohorts of users, then compare the cohorts on the foundational quality, speed and impact metrics (11:15–11:54, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- DX's AI Measurement Framework has three dimensions: utilization (daily and weekly active users), impact (which metrics should move as utilization rises) and cost ("15 years after the last major hype cycle and we're still trying to figure out cloud cost"). It is also a maturity curve: most start with utilization, then cross-reference to impact (11:54–13:04) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]). See [[Factory Metrics]].
- Example (slide "Correlating DevEx data"): compare two cohorts on PR cycle time, PR size or pushback in review (13:04) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-11-14.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-13-04.jpg]]

### Platform AI readiness and agent experience

- "In 2024 we gave everybody a coding assistant. In 2025 we started building agents. Now, we're realizing that our infrastructure wasn't ready for any of this." Measuring platform AI readiness tells you how efficiently you will spend tokens and supply context (13:27) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]). See [[Agent Readiness]].
- Readiness means clear, accurate, well-structured documentation; data structures with straightforward relations; manageable modular code; reliable local CI; non-flaky test suites. "We used to just call this good developer experience"; "what's good for humans is also good for agents", so organizations may finally make the investments they should have made over the last decades (13:53–14:17) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Agent experience: DX collects qualitative feedback from the agents themselves on where they ran into issues with human steering, the context provided and feedback cycles, to judge how effective teams are at working with AI (14:18) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
  - Dashboard on the slide ("AI effectiveness", data from GitHub, Bitbucket, Amazon Kiro and others, "enriched by DX AI Code Insights"): overall 81/100, adoption 83, velocity 100, quality 59; agent experience 3.8/5; top friction areas: "Output drifted from the original goal" (41.1K sessions), "Unhelpful steering throughout the session" (29.7K), "Poor upfront requirements or context provided" (25.4K).
- Break agent work down by use case to see which give the most efficient token spend. Slide "Agent work", 87.6K sessions: test updates 29.8K, refactors and rewrites 27.1K, dependency or config updates 27.1K, new features 23.1K, bug fixes 21.6K, architecture design and planning 16.7K (14:42, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
  - Inference: the dashboard looks like a demo or aggregate view; the talk does not say whose data it is.

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-14-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-14-42.jpg]]

### Trend 5: code generation was never the bottleneck

- "Code generation was never the bottleneck in the first place." Even with 100% accurate instant code, you would attack "maybe 14 to 16% of the overall value stream" (14:57) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]). See [[Theory of Constraints]].
- Gains are "more modest than expected": a DX study found a median 7.7% increase in PR throughput, a 13% average, top performers "in the 70% range"; "Nobody hit 2x, nobody hit 5x, nobody hit 10x." ([15:16](https://www.youtube.com/watch?v=Se8jHLliLXE&t=916s)) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Why: AI time savings are outweighed by non-AI factors. Slide "Non-AI factors still outweigh AI benefits", annualized distribution of developer time by workflow phase (400+ companies), in order: meeting-heavy days (about 250), interruption frequency (about 200), AI time savings (about 185), build and test wait time (about 140), dev environment toil, review wait time, code comprehension, information-seeking (60 to 85 each); unit "Annualized cost" not stated (15:44, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- Citing Eli Goldratt ("The Goal", inspiration for "The Phoenix Project"): an hour saved on something that isn't the bottleneck is worthless. Slide "Find the bottleneck. Fix the bottleneck." over a value stream map (15:44–16:22) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-15-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-16-18.jpg]]

### Case studies: AI across the SDLC

Each slide is laid out as The Bottleneck, The AI Solution, The Impact.

- **Morgan Stanley, legacy code refactoring**: "DevGen.AI" agents read legacy code (in speech: mainframe Natural, COBOL, Perl), gather context and generate detailed developer specs, removing the reverse-engineering step. Slide: "over 280,000 developer hours annually"; speech: "about 300,000 hours a year" (16:27–16:46, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- **Zapier, administrative automation**: an agent ecosystem runs async stand-ups, summarizes team updates, automates onboarding steps and integrates with Slack; stand-ups went from five to two a week; new engineers productive within about two weeks against an industry benchmark of over a month. About 15% more value per engineer, so Zapier is "hiring more than they have in the history of their entire company": "This is a throughput story ... not a headcount replacement story." (16:46–17:40, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).
- **Faire, automated code review**: an agent named "Fairey" triggers on every GitHub pull request, pulls context from surrounding code and docs and comments. It completes roughly 3,000 code reviews a week on superficial issues; humans stay in the loop, and the agent's review stays in the PR comments as the system of record, so the next human reviewer sees what it already checked (17:40–18:04, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]). See [[Code Review Agents]].
- **Spotify, incident management**: an incident agent monitors logs, correlates alerts and posts remediation steps from runbooks into the SREs' channels, so the SRE has context immediately. Slide: handles 90% of all incidents at Spotify, "dramatically reducing" MTTR (18:04–18:30, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-16-46.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-17-40.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-18-04.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-18-30.jpg]]

## Entities

- [[Justin Reock]] (speaker), [[DX]] (his company).
- [[METR]]: its developer productivity study is cited as small and flawed.
- Case-study companies, no wiki pages: Morgan Stanley (DevGen.AI), Zapier, Faire (Fairey; Faire's earlier numbers are on [[Factory Metrics]]), Spotify (incident agent; distinct from Spotify Honk, its coding agent).
- Passing mentions: DORA, SPACE, DevEx, DX Core 4, Eliyahu Goldratt ("The Goal"), "The Phoenix Project", GitHub, Bitbucket, Amazon Kiro (data sources on the dashboard slide), Microsoft (event sponsor).

## Concepts

- [[Factory Metrics]]: DX's velocity, quality and PR-size numbers; the AI Measurement Framework.
- [[Theory of Constraints]]: code generation is 14–16% of the value stream; non-AI friction outweighs AI savings.
- [[Agent Readiness]]: platform AI readiness as good developer experience; agent experience feedback.
- [[Code Review Agents]]: Faire's Fairey.

## Notable Quotes

- "The pattern remains the same. The amplitude has changed as a result of AI." (05:47)
- "Agents and assistants are making it easier for me to understand and modify the code that's in front of me, but I trust the outputs less." (06:30)
- "Every extra line of code is a potential bug, a potential vulnerability. It's more to review." (07:59)
- "What's good for humans is also good for agents." (13:53)
- "Code generation was never the bottleneck in the first place." (14:57)
- "Nobody hit 2x, nobody hit 5x, nobody hit 10x." (15:16)
- "This is a throughput story. This is an increased innovative capacity story. This is not a headcount replacement story." (17:14–17:40)

## Transcript Corrections

- 00:12 "Justin Rio" → "Justin Reock" (description).
- 00:42 "Dora metrics and the space framework and the DevX framework" → "DORA metrics and the SPACE framework and the DevEx framework" (slide).
- 04:00 "infamous flawed MER study" → "METR study" (wiki page [[METR]]; context: 16 engineers, -19% vs +20% perceived).
- 15:44 "Ellie Goldroat" → "Eli Goldratt" (wiki page [[Theory of Constraints]]; context: "theory of constraints and the goal").
- 16:27 "DevGen AI agent" → "DevGen.AI" (slide).
- 16:27 "mainframe natural and cobalt" → "mainframe Natural and COBOL" (context; Inference: "Natural" read as the mainframe language).
- 16:27 "Pearl" → "Perl" (context).
- 16:27 "PRDS" → "PRDs" (context; the slide says "detailed developer specs").
- 17:10 "a twoe period" → "a two-week period" (slide: "~2 weeks").
- 17:40 "Fair." → "Faire" (slide "Faire - Automated Code Review"): the 3,000 weekly code reviews are Faire's, not Zapier's, though the transcript runs them together.
- 18:04 "S SRRES", "SR communication channels", "the S sur" → "SREs", "SRE communication channels", "the SRE" (slide).

## Open Questions

- 15:16: the throughput study window is "from November to to 2024 to February this year" [?]. Unclear whether it is November 2024 to February 2025 or a later window; the 7.7% median and 13% average are kept without a date.
- Median or average PR size: speech says "around 44 lines on average per PR up to 72"; the slide says median PR size. This page follows the slide.
- Morgan Stanley's savings: 280,000 hours (slide) vs about 300,000 (speech; "300K" in the description).
- Sample size: "about 200,000 engineers" (speech, description) vs "400+ companies" (slides); the change-failure chart uses 61 companies. The talk does not say how the per-company change-failure comparison controls for anything other than AI use.
- Conflict with Faros: DX shows DORA deployment frequency "steadily increasing"; the [[2026-12-06 Faros AI Engineering Report 2026]] finds deployments per week -11% between low and high AI adoption (measured by about 10% of its dataset). Different designs (DX: trend over time; Faros: low vs high adoption quarters within a team) ([[Factory Metrics]]).
- Conflict with Factory's slide: [[2026-09-27 What It Actually Takes to Build a Software Factory]] shows top-quartile adopters at +108.5% productivity in April 2026, citing Stanford, GitClear and DX; Reock says DX's top performers were "in the 70% range" and "nobody hit 2x". Different studies and metrics (PR throughput here); which figure is DX's is not clear.
- The case-study numbers are the companies' own, relayed by a vendor; the slides cite no sources.
- DX's AI Measurement Framework white paper and the Q1/Q2 2026 reports are not in raw/; possible sources.
- [[McKinsey]] (October 2026) says the top 20 to 25% of a few hundred surveyed companies see "2x end-to-end improvements", against Reock's "nobody hit 2x" on PR throughput. McKinsey's is a survey with no named metric; DX's is system data. Recorded on [[Factory Metrics#Open Questions]] ([[2026-11-08 What AI Coding Leaders Do Differently]]).
- Cognition's self-reported 40.4x merged PRs on 2.7x headcount (about 15x per engineer, Nov 2025 to Oct 2026) sits far above "nobody hit 10x" ([[2026-11-18 40x More Merged PRs at Cognition]]); a coding-agent vendor on its own codebase, not part of DX's sample. See [[Factory Metrics#Open Questions]].
