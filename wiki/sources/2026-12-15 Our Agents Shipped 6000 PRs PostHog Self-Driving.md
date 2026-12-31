---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]"]
related: ["[[PostHog]]", "[[Software Factory]]", "[[Issue Triage]]", "[[Agent Observability]]", "[[Memory Engineering]]", "[[Self-Improvement Loop]]", "[[Agent Benchmarks]]", "[[Code Review Agents]]", "[[Generator-Evaluator Loop]]", "[[Agent Verification]]", "[[Sampled Review]]", "[[Token Efficiency]]", "[[Greptile]]", "[[LLM Wiki]]", "[[2026-11-09 What Your Coding Agent Can't See in the Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, posthog, self-driving, scouts, issue-triage, vendor]
---

A 58-minute workshop by Alex Lebedev ([[PostHog]], AI research and self-driving teams) at the AI Engineer Code Summit (10 November 2026, posted 15 December 2026). PostHog's "self-driving" product turns product signals (error tracking, session replays, support tickets, ~40 internal sources) into deduplicated, ranked reports and sandboxed PRs; scheduled agents called scouts with long-term memory find work no trigger would; rubric benchmarks pick models; follow-up checks verify that a merged fix worked; and a "feature factory" turns a large issue into a stack of dependent PRs. A live demo merged audience-submitted feature requests. Vendor talk; all numbers are PostHog's ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). Video: https://www.youtube.com/watch?v=bQp756z71R0

## Key Points

### Numbers and the idea

- Usual loop: metric changes, alert, a human asks an agent to investigate, agent opens a PR, human reviews and ships. PostHog runs background agents over many sources so "the product runs itself" while people build new things (02:00–03:08) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).
- Slide "Out in the wild, July–October" (vendor-reported): 315k+ reports surfaced, 66k+ PRs created, 23k+ PRs merged, 2.8M+ sandboxes launched, 10.7k orgs reached, 3.1k+ orgs that merged PRs; "399+ PRs merged by one person". The title says agents shipped 6,000 PRs to 600+ companies in the first month. A customer quote: he can "merge freely" because "if something messes up, self-driving will notice and fix it faster" (03:08–04:06) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-03-08.jpg]]

### Pipeline: sources, triggers, scouts, research

- Three layers: triggers (a Linear or GitHub issue, an error), scouts (scheduled agents, below) and a research pipeline that writes reports and, "surprisingly complex", skips what does not make sense, because "the attention span, the mental capacity is probably the largest problem in our work right now" (07:55–09:24) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).
- Steps: ingest a source into the data warehouse, denoise, safety check, semantic grouping (one report for 200 issues, not 100 PRs), research whether it is worth fixing and actionable ("build me a whole new CRM" is not), then a PR or a report. Many problems (customers about to churn) need humans, so reports are a product: about half of customers "just don't need any code", they point their own agent at the report (09:24–11:47, 19:16–20:06) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Issue Triage]].

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-09-24.jpg]]

- A 15-minute buffer before generating PRs: a real problem usually comes from 10, 20 or 300 customers, so waiting lets one report cover them all instead of 300 PRs (31:18–32:14) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).
- PostHog's own inbox: about 3 reports needing attention in 3 days for Lebedev, 1,600 company-wide in 7 days, most processed or merged. Examples: a sign-up form that left "role in organization" empty broke sign-ups for 150–200 people a day; a hidden feature-flag field broke saving for 49 people; both fixed with a minute or two of human time (11:47–15:28) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).

### Feature factory

- "Bigger changes become reviewable steps": when one PR would be too big, research returns a stacked plan of 2+ layers, each its own report and PR, linked to a parent, each PR targeting the previous PR's branch, "stacked, merged by a person". A significant part of PostHog is now built by describing a feature in an issue; some customers use self-driving "as the main IDE", creating Linear issues and nothing else (06:12–06:40, 15:28–17:08) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Software Factory]].

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-06-58.jpg]]

### Scouts and memory

- Scouts are scheduled agents with specific skills (about 90 at PostHog; he also says "more than 19"): Discord feedback, feature-flag cleanup, spend, churn risk, accounts worth an upsell call, competitor comparisons, CI improvement, personal scouts per employee. They run a cheap check first and start a sandbox only when something is found. They became useful "only when we added long-term memory"; they improve over the first days (15:46–18:47) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Memory Engineering]] and [[Self-Improvement Loop]].
- Scouts watching scouts: an "agent feedback" scout receives reports of broken things from other scouts and investigates; one found CI logs leaking secret keys and the fix merged in about 40 minutes without human action. A "comparison content" scout found PostHog's LogRocket comparison page was wrong and corrected it; a "CI improvement" scout found a flaky test with an unfrozen date (20:58–25:10) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Agent Observability]].
- Memory is "just markdown files" in long-lived sandboxes; one file for a small scout, an [[LLM Wiki]] for larger ones (52:33–53:01) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).

### Benchmarks and ranking

- Vibes do not scale: define rubrics per scout (e.g. account outreach: claims supported by evidence, useful next step, contract date correct, "can the next run trust what was saved?") and run trials of prompt, model and effort variants; for one scout a larger model was clearly better and the effort levels differed little. GLM 5.3 Flash looked like a cheap clever model from use but "doesn't survive any meaningful benchmarking". At about 2–2.5 trillion tokens a month, a 5% gain from the right model is "a significant amount of money" (20:06–20:58, 26:02–28:03, 40:55–41:40) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Agent Benchmarks]] and [[Token Efficiency]].

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-27-38.jpg]]

- "Tell people less": customers who got hundreds of reports stopped reading. A small neural network predicts which of the top 20 reports will be opened, actioned and fixed; for PostHog's own project it hits 58% against a 20% random baseline, lower for customers (28:23–30:55) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).

### Replay Vision

- A vision encoder PostHog trained on session recordings (customers consent to training, which he calls an "unfair advantage") finds struggles with no error and no ticket: confusing UI, buttons that only look clickable, hidden elements. Last 30 days (slide): 32% of all sources, second only to error tracking; 236k triggers, 67k reports, 3.2k projects, 1.3k merged PRs. Cheap "scanners" flag sessions where users did or did not do X; one found invite sign-ups failing silently on short passwords (32:39–36:00) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-32-42.jpg]]

### Follow-up checks

- "A fix isn't proof the problem is gone. So we measure it": research sets a metric or agent check and a time window; after merge, monitoring re-checks it (24 hours by default); if it did not work or came back, a new signal opens a linked report. Agents are "kind of a casino" and research can chase a red herring; with 10,000 organizations on Django, Rust or Laravel, follow-ups were the only way to a stable experience (36:00–38:19) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-40-58.jpg]]

### Lessons and code review

- Lessons: benchmarks from the start; send less to humans; few problems resist "throwing agents" at them across 3–4 million runs ("LLMs were there" at Opus 4.8; newer models need fewer guardrails); without memory agents repeat errors and waste money (40:55–43:38) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).
- "You're (still) the driver": self-driving never merges for customers. Internally PostHog generates up to 10,000 PRs a month, dropped [[Greptile]] and CodeRabbit for its own reviewer, and has "StampHog", an agent that approves simple PRs when the author has a good history in that code. One PR went from scout to merge with no human, after which PostHog blocked that path at the prompt and sandbox level as "kind of scary" (43:38–45:06) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Sampled Review]].

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-43-38.jpg]]

- Review benchmarks (his blog post "How to benchmark AI agents"): level 1, an answer key of bugs from one PR, already beats most commercial reviewers but overfits; level 2, a golden set from 33 real PostHog incidents (the causing PR and the fixing PR): would the reviewer have prevented it? Also: isolate benchmark runs and freeze the environment with mocked MCP replies (48:05–49:31) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb/00-49-06.jpg]]

- Separation of duties: review, validation and implementation run as isolated agents, validation on a different vendor (OpenAI reviews, Anthropic validates); "the model can't review the code it has written... can't validate the findings it reviewed... can't write based on the findings it validated". Fewer than 10% of LLM findings survive; more than 15,000 PRs merged this way "and we didn't have any serious accidents" (50:31–51:39) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]). See [[Generator-Evaluator Loop]].
- Context size has no silver bullet: ship, track PR merge and open rates, interview users, adjust (52:05–52:33) ([[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]).

## Entities

- [[PostHog]] (speaker's company), [[Greptile]] (dropped). Alex Lebedev: no page (single source). LogRocket, CodeRabbit: passing mentions.

## Concepts

- [[Software Factory]] (feature factory), [[Issue Triage]], [[Memory Engineering]], [[Self-Improvement Loop]], [[Agent Observability]], [[Agent Benchmarks]], [[Token Efficiency]], [[Agent Verification]], [[Code Review Agents]], [[Generator-Evaluator Loop]], [[Sampled Review]], [[LLM Wiki]].

## Notable Quotes

- "A fix isn't proof the problem is gone. So we measure it" (slide, 40:58).
- "The model can't review the code it has written" (51:13).
- "Vibes don't work on a scale" (41:00, paraphrased from "wipes don't work").

## Transcript Corrections

- 01:14, 07:55 and others "post-hoc", "postal", "Posthog" → "PostHog" (slides)
- 03:08 "66 PRs", 10:54 "66,000 PRs" and "3,000 reports" → slide: 66k+ PRs created, 315k+ reports surfaced
- 03:08 "3,099 PRs" → slide "399+ PRs merged by one person"
- 15:46 "rock bots, dots" → unclear [?]; probably cron-style bots (context)
- 18:21 "more than 19 scouts" vs 15:46 "roughly like 90 scouts" → unclear [?] which number is right
- 26:10, 41:00 "wipes" → "vibes" (context)
- 26:50 "Soul X high against Soul medium against Luna medium" → "gpt-5.6-luna" is on screen; "Soul" probably "gpt-5.6-sol" (Inference; frame shows only luna)
- 26:50 "Clay", "Vitaly" → Clay, Vitally (data tools; Inference)
- 44:07 "Grabtile and CodeRabbit" → "Greptile and CodeRabbit" (VOCABULARY.md)
- 44:07 "stomp hog", "stomped" → "StampHog", "stamped" (context; Inference)
- 36:00 "astral like fable" → unclear [?]
- 45:17 "Beat Wombat", 06:58 "bit one butt" → the demo site Beat Wombat (frame; Inference)
- 21:30 "reply queue" → probably "replay queue" (context; Inference)

## Open Questions

- PostHog dropped [[Greptile]] and CodeRabbit for an in-house reviewer; [[Greptile]]'s own talk lists PostHog among its customers ([[2026-10-26 How to Build an AI Code Review Agent]]). Time-ordered, not contradictory: Greptile's slide predates the switch.
- Scout count: "roughly 90" vs "more than 19" in the same talk.
- PostHog ran one PR from scout to merge with no human, then blocked it; Kent C. Dodds and others expect review to become unnecessary ([[2026-12-02 Closing the Agentic Loop]]). PostHog's stance is closer to "the system knows when to call a human" ([[2026-12-04 Should This Merge]]).
- All usage, accuracy and safety numbers are vendor-reported; the ranking model's 58% is on PostHog's own project.
