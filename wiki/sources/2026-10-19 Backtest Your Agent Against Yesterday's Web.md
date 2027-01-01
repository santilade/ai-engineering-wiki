---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]"]
related: ["[[Exa]]", "[[Agentic Search]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[Agent Benchmarks]]", "[[Reward Hacking]]", "[[Token Efficiency]]", "[[Retrieval Engineering]]", "[[Cursor]]"]
supersedes: []
superseded_by: []
tags: [retrieval, web-search, evals, backtesting, vendor]
aliases: [Backtest Your Agent Against Yesterday's Web, Exa Snapshot Workshop]
---

A 27-minute workshop at AI Engineer New York (12 October 2026; posted 19 October 2026) by Ryan Ahern, full-stack engineer at Exa, on Exa Snapshot: version-controlled web search that returns the web as it was on a past date, so a search-powered agent or model can be backtested without look-ahead bias. He covers why agents search more than humans, Exa's quality, cost and latency pitch, content versioning and versioned search, three backtesting patterns, and a hands-on game predicting company acquisitions that ended in a lesson on overfitting without a holdout set. Vendor talk. Video: https://www.youtube.com/watch?v=L4dUFimVDKU

## Key Points

### Agents search more than people

![[raw/assets/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa/00-02-20.jpg]]

- "AIs will search far more than humans" (slide 02:20, a chart of web searches per day crossing over and a "$100B+" market in 2030): agents run many searches, read many pages and keep going until they find the answer, while "humans are kind of lazy" and stop at page one. Exa serves coding agents such as [[Cursor]] (documentation lookups) and apps such as Gamma, plus hedge funds, asset managers and VCs (01:36–03:52) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa/00-03-52.jpg]]

- "What agents need from web search" (slide 03:52): quality (semantic search by meaning; ATLAS, a "regenerative" benchmark for deep and wide agentic search, kept up to date so providers and labs cannot train on a fixed set), cost (Dynamic Highlights returns just the needed tokens, "~95% fewer tokens than full pages"), latency (sub-300 ms search up to a 20-minute research run that found 3,212 video game publishers), and versioning (Exa-reported figures) (03:52–05:46) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]). See [[Token Efficiency]], [[Agent Benchmarks]].

### Versioning the web

![[raw/assets/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa/00-07-18.jpg]]

- Exa stores a version whenever its crawler sees a page change or rediscovers it; its index is about 100 billion documents tracking trillions of URLs (slide: 400B+ snapshots). Two APIs: content versioning (a URL's content as of a date, or the nearest earlier version) and versioned search (run a search as it would have returned at a past date) (06:17–07:14) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]).
- Use cases: what a system would have found about OpenAI's annualized revenue before reports split on gross vs net; adverse-media checks for KYC, KYB or counterparty diligence as they would have looked before an event (07:18–09:33) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]).

![[raw/assets/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa/00-09-46.jpg]]

- "Live search leaks the future into any evaluation of the past" (slide 09:46): an acquisition predictor tested with live search just reads "deal announced" and scores 100%. Setting the snapshot date before the outcome leaves only earlier signals (earnings call, hiring spike), so you can test whether a feature (hiring signals, earnings-call analysis, CEO interviews) actually improves prediction (09:46–11:42) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]). See [[Evaluation Engineering]].
- Publish dates cannot be trusted as a feature: articles are re-dated for real edits and for SEO freshness (12:37–13:11) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]).

### Three backtesting patterns

![[raw/assets/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa/00-12-46.jpg]]

- (1) Traditional models: gather historical features from the versioned web (software prices, sentiment) that could otherwise only be collected live, with Exa not in the prediction at all. (2) Agentic features: add web-search-derived signals (adverse media scans, equity research) to a traditional model and backtest them one at a time, because how you tune a non-deterministic search step changes how often it succeeds. (3) Agentic models: a fully agentic predictor with web search as a tool, constrained to what existed at a date; the same idea freezes a repository just before a PR was merged, so a coding model's success reflects its weights rather than leaked future information (11:42–16:38) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]). See [[Eval Datasets]].
- The pitch: version control lets you "prove that it adds value, not just vibes and hope that it adds value" (16:38–17:20) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]).

### Hands-on: predicting acquisitions, and overfitting

![[raw/assets/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa/00-21-38.jpg]]

- The game: write up to two yes/no features, combined with OR or AND, that predict whether each of 10 public companies (some acquired, some confounders) would be acquired; Snapshot runs versioned search 1, 7 and 30 days before each acquisition (or a random date) and scores +1 per correct call, −1 per false alarm. His example: "has this company lost its CEO or CFO or appointed interim leadership?" caught Delivery Hero but also fired for Qiagen, which was not acquired; adding "reported to be exploring a sale" caught more acquisitions but more false alarms, and AND beat OR (17:20–22:16) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]).
- The winning entries overfit: one feature was simply "is this company other than" the four confounders by name; another named a company outright. "You are the reason why I wanted to have a holdout" set; he had removed it for simplicity. The lesson: backtest against held-out companies, because a known test set is easy to overfit (22:54–26:36) ([[raw/retrieval/ai-engineer/2026-10-19-backtest-your-agent-against-yesterdays-web-ryan-ahern-exa]]). See [[Reward Hacking]].

## Entities

- [[Exa]] (Snapshot, ATLAS, Dynamic Highlights, Exa Agent Ultra), [[Cursor]] (customer). Ryan Ahern has no page; Gamma, Delivery Hero and Qiagen are plain mentions. Winners' names and the leaderboard were left out.

## Concepts

- [[Agentic Search]], [[Evaluation Engineering]], [[Eval Datasets]], [[Agent Benchmarks]], [[Reward Hacking]], [[Token Efficiency]], [[Retrieval Engineering]].

## Notable Quotes

- "Live search leaks the future into any evaluation of the past." (slide 09:46)
- "You are the reason why I wanted to have a holdout." (23:46)

## Transcript Corrections

- 03:52 "put X in your application", 09:33 "with extra", 13:11 "X is not even involved", 13:36 "using X or to like X" → Exa (context)
- 05:46 "Axis Snapshot", 18:26 "Access Snapshot", 19:55 "excess snapshot" → Exa Snapshot (slide)
- 04:15 "regenerative benchmark" kept (slide: ATLAS, "a regenerative benchmark")
- 20:54 "Quagen" → Qiagen (slide game list, 23:46 transcript)
- 20:28 "DeliveryHero" → Delivery Hero (context)

## Open Questions

- All quality, cost and latency numbers are Exa's own (ATLAS, "~95% fewer tokens", WANDR at "half the cost of Opus 5.5" on the slide); no independent comparison is given.
- How complete is the version history for a given date? Versions exist only when the crawler happened to visit, so a snapshot shows the nearest earlier version Exa holds, not necessarily what was live.
