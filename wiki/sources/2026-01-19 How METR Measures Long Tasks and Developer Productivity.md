---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]"]
related: ["[[METR]]", "[[METR Time Horizon]]", "[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Computer Use]]", "[[Cursor]]", "[[Factory Metrics]]", "[[AI Product Engineering]]", "[[2026-09-30 The State of AI in Software Development]]", "[[Semantic Layer]]"]
supersedes: []
superseded_by: []
tags: [product, evals, benchmarks, developer-productivity]
aliases: [How METR Measures Long Tasks, Joel Becker METR Session, METR Developer Productivity RCT Session]
---

An unscripted 75-minute discussion session at the AI Engineer Code Summit (frame timestamps 22 November 2025, posted 19 January 2026) in which Joel Becker of [[METR]] walks through METR's papers in a browser and takes questions: a forecast that a compute slowdown would delay [[METR Time Horizon|time horizon]] milestones by years, the July 2025 randomized trial in which experienced open-source developers took about 19% longer with AI allowed, why he doubts the J-curve and self-reported speedups as explanations, an unpublished hackathon with a small effect, and new angles METR wants to measure (watched versus unwatched time horizons, in-the-wild transcripts, open-ended goals like [[Computer Use|AI Village]]) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

Video: https://www.youtube.com/watch?v=k1t2xyWMUdY

Much of the session is audience members speaking; claims below say when the speaker is not Becker. METR's numbers come from its own papers (the RCT and the forecast paper); the hackathon figure is unpublished and Becker calls it "extremely noisy".

## Key Points

### Compute and the time-horizon trend

- The argument (00:13–03:20): if compute growth and time-horizon growth are "causally proportional", halving compute growth halves time-horizon growth, and the delay to a milestone such as a one-month task is "potentially enormous". Constraints: physical and power limits, which Epoch's analyses say do not bite before 2030, and, more likely, dollars ("large tech companies can only spend so much"). The paper argues proportionality follows from "a very contestable but standard assumption from economics", and holds for as long as a software-only singularity is not possible ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- The paper's figure: under a hypothetical slowdown (extrapolated from OpenAI's projected compute spend), "1-month, 50% reliable AI arrives in 2033 instead of 2029"; delays grow from 2 to 8 years for longer horizons and "are more severe for higher time horizons and higher reliability thresholds" (slide, METR_Forecast PDF) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- Becker: straight lines on log-linear plots are "a very highly underrated forecasting tool" and should continue through about as many orders of magnitude unless the inputs break; upside breaks would be a software-only singularity or "another transformer style moment" (03:20–04:22) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-00-22.jpg]]

- Task saturation (04:23–06:06): an audience member notes that the task suite will eventually run out of tasks long enough to measure. Becker says METR has early workarounds; later (46:30) he expects to keep up for about a year, with two or three years "challenging" but possible. On what the axis means: the model's own working time should be "approximate[d] to zero", since models do their successful work early; most calendar time is the human-machine iteration loop, so faster task completion matters less than reliability ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- The chart he shows is METR's software-engineering time horizon at 50% success, rising from GPT-2 to GPT-5.1-Codex-Max (slide, metr.org) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-06-22.jpg]]

### The developer productivity RCT

- The study: 16 developers with moderate AI experience completed 246 tasks on large, complex projects where they had an average of 5 years of prior experience. Forecasts: economics experts and ML experts predicted about 38 to 39% less time with AI, developers about 24% before and about 20% after; the observed result was about 19% more time (slides, metr.org blog and arXiv 2507.09089, July 2025) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-06-38.jpg]]

- The repositories (slide, paper Table 7) include mito-ds/mito, stdlib-js, ghc, haskell/cabal, flairNLP/flair, jsdom, scikit-learn, EleutherAI/gpt-neox and huggingface/transformers, plus anonymized ones; statistics are bucketed to preserve anonymity ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-13-34.jpg]]

- Time estimates: developers forecast close to two hours without AI and about an hour and a half with it; randomized to AI allowed, tasks took "a bit above two hours". The speedup measure is roughly AI-disallowed time over AI-allowed time minus one, on a time-to-complete scale (38:29–40:23) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- Why the slowdown, in Becker's reading (42:03–43:26): AIs "do make progress in the right direction some good fraction of the time", but miss correctness and how the project solves problems and how its parts speak to each other, so experts spend "expensive time verifying" and cleaning up; a non-expert "basically wouldn't know how to do that step". The quality bar is very high: the median PR in the study had zero minutes of post-review work, with a long tail (a GHC maintainer known for arguing in the comments for hours) (45:22–46:24) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- An audience member adds the open-source incentive: maintainers reject PRs that make the project harder to maintain, unlike a business, where "the most important thing actually is to get something done"; another notes that open-source projects hard to onboard onto do not survive, while enterprise legacy code bases survive "because they make money" (13:20–14:01, 43:52–44:56) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- What the evidence does not show (slide, paper Table 2): not that AI will not speed up developers in this setting soon, not that better use of current systems (more sampled tokens, better scaffolding, fine-tuning) could not help, not that much more AI experience would not help, and not that no developer was sped up ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-19-52.jpg]]

### The J-curve and self-reports

- An audience member describes a Meta presentation at a developer-productivity summit: with the best quantitative developer-experience measurement of any company, Meta saw a J-curve of three to six months when it gave people agents (06:52–07:53). Becker agrees J-curves are real in many economic settings but thinks it is "not explaining that much" of the gap here ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]). Inference: the event named "developer community engineering summit" in the captions is probably a developer productivity engineering summit; not on a slide.
- Tool familiarity: all developers used LLMs in their workflow, but about three quarters were new to Cursor at the start. Subgroup plots (prior Cursor use, excluding early AI issues) show "no movement in point estimates", and he warns not to "put a lot of stock" in any subset plot given the sample (14:38–16:16) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- The one plot read as J-shaped, speedup above 50 hours of Cursor experience, rests on conservative hour coding: one developer with Cursor as primary IDE in 2024 logged 140 hours but estimated 50, landing in the 30-to-50-hour bucket; moving that developer balances the last buckets "back to essentially zero". "Don't rule anything out" (16:16–17:40) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-16-16.jpg]]

- What convinced him was the screen recordings: "I just do not see" advanced workflows the developers are missing; they work "very reasonably" (11:09–11:43) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- Self-reports: an audience member says surveys can ask how much more productive people feel and get answers that correlate with quantitative data, but never how long a task took. Becker: developers "will tell you that they were faster when they weren't", so he puts little faith in asking researchers how much they have been sped up as a measure of R&D automation (08:47–10:13) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

### Unpublished hackathon

- A large hackathon with half of teams randomized to AI allowed, as a maximally greenfield contrast to the brownfield RCT, scored by many judges per project: the point estimate was about four percentile points higher with AI, after controls, with enormous overlap. Not published, not reviewed; "you shouldn't draw any conclusions" (21:41–23:03, 41:37–42:03) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

### New angles METR wants to measure

- METR's stated goals (slide, Google Doc): measure whether an AI can complete really long tasks, up to about 80 hours for a human expert, which "will require novel work"; study how compute scaling mediates time horizon; try costlier grading (asking project leaders whether they would accept AI code wholesale rather than running pre-defined tests); expand developer-productivity work to autonomous agents, other developers and math research; study large in-the-wild conversation datasets; and "very open-ended evals" such as running a small business ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-46-30.jpg]]

- Watched versus unwatched time horizon (48:24–50:39): measure the horizon while AI monitors read transcripts for suspicious behavior and escalate to humans; he expects close monitoring to cut the effective horizon on dangerous-capability tasks "by maybe an order of magnitude or two" (40-hour tasks unwatched, perhaps 2-hour ones watched), buying more doublings for extrapolation ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- Scoring: METR's algorithmic scoring covers more than "SWE-bench and unit tests" but has the same character; it misses whether work can be built on later, which might move the horizon like going from 50% to 80% success (an hour versus 30 minutes) (51:14–52:27) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- Triangulation (52:52–55:20): time horizons and the RCT have "different pros and different cons"; in-the-wild transcripts from Cursor, Claude Code and other products are less experimental but "more real" and enormous ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).
- AI Village (56:10–58:27): many models with computer use pursue fuzzy goals (organize an event in the park, run a merch store, run a human-subjects experiment) and "fall on their faces". Reasons to discount it: computer use is "considerably worse" than CLI and text-based work, and many models share a village instead of one orchestrated setup. He would like a text-only version with good tools and elicitation, to see qualitatively where models fail: incoherence, "a strange psychological basin with one of the other models", external services or resource use ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/00-56-10.jpg]]

- Benchmark-shaped versus world-shaped work (01:01:08–01:03:34): models can be "incredibly performan[t]" on benchmark-shaped problems, or problems reshaped to look like them, and still not "flexibly substitute for human workers", since that requires setting up the problem yourself. METR's domain chart suggests similar doubling times but very different intercepts across domains, with vision and physical tasks lagging (slide "AI time horizons are increasing in many domains") ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/01-04-06.jpg]]

### Data science and messy enterprise data (audience)

- An audience member expects AI to help data scientists less than software engineers: at LinkedIn "there are 5,000 tables with the name impressions", fields change meaning at undocumented cut-off dates, and a task like the P90 time between deployments by team hierarchy needs data that lives in no one system. Models are "great at telling me how to write SQL" but fail on complex tasks, and he knows of no benchmark for it (25:28–32:18). Becker's reply: give the model context, such as a rules file pointing to where the hierarchy lives (32:18) ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]). Compare [[Semantic Layer]].

### Software-only singularity and robotics

- Becker is skeptical of a software-only singularity: automating AI research without automating chip design and production would hit compute bottlenecks from a fixed number of experiments (01:06:36). Epoch AI's chart (slide, August 2025) shows leading robotic-manipulation models train on about 1% of frontier compute, a roughly 100x gap at similar growth rates; Becker wonders what closing it would show. Audience members argue fabs and manufacturing move far slower than software ([[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]).

![[raw/assets/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev/01-12-44.jpg]]

## Entities

- [[METR]] (speaker's organization), [[Cursor]] (the study's AI tool). Joel Becker (no page; first source featuring him). The paper's authors on the slide: Joel Becker, Nate Rush, Elizabeth Barnes, David Rein. Epoch AI, AI Village (AI Digest), Meta, LinkedIn, Capital One, Harvey, OpenAI (plain mentions).

## Concepts

- [[METR Time Horizon]] (compute-slowdown forecast, watched horizons, task saturation), [[Agent Benchmarks]] (benchmark versus field evidence), [[Evaluation Engineering]], [[Computer Use]] (AI Village, computer use worse than CLI), [[Factory Metrics]] (self-reported speedups), [[AI Product Engineering]] (measure what people do), [[Semantic Layer]] (messy enterprise data).

## Notable Quotes

- "Straight lines on log linear plots [have] been … a very highly underrated forecasting tool." (03:20)
- "Developers will tell you that they were faster when they weren't. And I think that is worth knowing." (09:46)
- "The humans not only need to spend expensive time verifying, but also clean up all the stuff." (42:56)
- "Basically all the time they find that the models fall on their faces." (56:38)

## Transcript Corrections

- 00:13–17:40 "meter" → "METR" (title, VOCABULARY.md)
- 02:51, 03:52 "software any singularity" → "software-only singularity" (chapter title)
- 10:13, 14:10, 15:26, 17:14 "Jacob things", "Jacob cutoff", "Jacob explanations" → "J-curve" (chapter title "Meta's J-Curve", context)
- 06:52 "developer community engineering summit" → a developer productivity engineering summit (inference: context; see Open Questions)
- 13:35 "Quad Coach" → "Claude Code" (VOCABULARY.md, context)
- 36:45, 40:23 "five coding" → "vibe coding" (VOCABULARY.md, context)
- 51:14 "sweep benches" → "SWE-bench" (description, VOCABULARY.md)
- 54:59 "traces of the deaths that they've contributed to codes" → "traces of the diffs they've contributed to code" (inference: context)
- 55:20 "their recent chains" → "their reasoning chains" (inference: context)
- 55:46 "agent village. AI village, sorry" → "AI Village" (frame)
- 52:27 "computer slowdowns" → "compute slowdowns" (context)
- 01:02:12 "near to bench models" → "neurodivergent models" (inference: context, the previous exchange)
- 32:18 "a Cursorless file" → "a Cursor rules file" (inference: context)
- 26:59 "GPTN" → "GPT-N" (context)

## Open Questions

- 45:22 The GHC maintainer: Becker says "Simon Marlow maybe? I'm not sure"; the name is unconfirmed in the talk and left as spoken.
- 01:05:52 "Hazel Hopper and Arjun Ramani" [?] are named as authors of a paper listing the capabilities needed for AGI; the first name is unclear from the captions.
- 06:52 Which Meta presentation and event showed the J-curve is not on a slide.
- Growth rate: Becker's forecast assumes a compute slowdown would slow time-horizon growth, and defaults to the log-linear line continuing; later sources in the wiki report the doubling time shortening (Time Horizon 1.1, January 2026; [[Daniel Han]]'s 3.5 months since reasoning models, June 2026) ([[METR Time Horizon#Open Questions]]). Not a direct conflict: the forecast is conditional on compute.
- [[Justin Reock]] (2026) says METR released a follow-up "back in February" saying some of the RCT's signals were imperfect ([[2026-09-30 The State of AI in Software Development]]); this session (November 2025) predates it, and Becker already calls the subgroup evidence weak and mentions a larger follow-up study including greenfield projects (19:08).
- Possible source for another line: the audience's chip-fabrication tangent (AI for mask computation and yield, 01:13:53) is off-topic for the wiki's lines.
