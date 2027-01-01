---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]"]
related: ["[[User Simulation]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Automatic Prompt Optimization]]", "[[Self-Improvement Loop]]", "[[Open-Weight Models]]", "[[Human Evaluation]]"]
supersedes: []
superseded_by: []
tags: [evals, simulation, customer-support, finance, vendor]
aliases: [SimulationMaxxing, SimulationMaxxing How We Ship Agents 20x Faster, Nubank Snowglobe Simulations]
---

A 16-minute talk at AI Engineer World's Fair (AI in Finance track, 2 July 2026; posted 29 July 2026) by Aman Gupta, principal machine learning engineer at Nubank, and Shreya Rajpal, CEO of Snowglobe. Evals are metrics plus data; metrics have a playbook (aligned LLM judges), but multi-turn, stateful agent data is the bottleneck. Snowglobe wraps an agent, mocks its tools, and generates persona-driven conversations grounded in synthetic account data, and Nubank says simulation cut its release cycle from weeks to hours, tracked production metrics closely enough to rank changes, and let it benchmark 12 open-model variants before any A/B test. Numbers are Nubank's and Snowglobe's own. Video: https://www.youtube.com/watch?v=KMR_RBoCa4M

## Key Points

### Nubank and the result

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-01-18.jpg]]

- Nubank: 135M customers in Brazil, Mexico and Colombia (115M+ and 15M on the slide), US launch coming, quarterly revenue above $5B in Q1 2026. Customer support is hybrid: AI handles routine intents end to end, human "Xpers" take the hardest and long-tail cases (00:32–01:18) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]).
- Across five production agents, average tNPS (transactional NPS) rose over a few quarters from poor to approaching, and for many exceeding, human quality; a KDD paper on it was to be presented in Korea in August (01:34–02:21) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]).

### Why data is the bottleneck

- "Evals are really only about two things ... metrics and ... data." Metrics have a playbook: LLM-as-a-judge classifiers aligned with human judgment and tuned with automatic prompt optimization. Data remains slow and expensive: for a multi-turn agent each data point is a trajectory with stateful tool calls, far costlier than ML rows or single-turn QA (03:04–04:49) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]). See [[LLM-as-Judge]], [[Eval Datasets]].
- Manual authoring means hand-planning every state update and keeping synthetic state consistent across tool calls; production traces are free but test on live users and do not allow many parallel experiments (04:49–05:46) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]).

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-07-18.jpg]]

- The release cycle: changing the harness takes a few hours either way; offline evals on hand-curated data 2–3 days, in simulation a few minutes; an A/B test in production with sparse, noisy feedback-form signal 2–3 weeks, with simulation a few hours (05:46–07:20) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]).

### How the simulation works

- Point the Snowglobe SDK at the agent (no code changes), choose which tools to mock, and steer with personas, use cases and data points; the output is thousands of multi-turn conversations against the real agent with mocked tools, scored per turn by judges and piped into the eval pipeline (07:35–08:42) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]). See [[User Simulation]].

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-08-42.jpg]]

- A grounded, fully synthetic persona: "Maria Souza", 34, a designer and first-time credit-card customer who wants a new card, with a fake address and card that stay consistent through the run, a tone (curt, one-line messages) and account data; mocked tool calls return valid results (the address can be verified) (08:48–10:10) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]).

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-10-08.jpg]]

- The self-improvement loop at Nu: ship and observe (watch production signals), auto-eval (robust evals built with automated prompt optimization such as GEPA), generate simulations, optimize the agent harness against simulated and real data, confirm (regression-test in sim), ship; all on aligned eval metrics (10:10–10:57) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]). See [[Self-Improvement Loop]], [[Automatic Prompt Optimization]].

### Does simulation track production? (Nubank-reported)

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-11-14.jpg]]

- Online: eval-metric trends matched between 200 simulations and 5% of live traffic. Offline: Spearman 0.80 and Pearson 0.74 between sim and real data, "strong enough to rank treatments". Human review: about 80% of domain-expert labels confirmed sims give usable insight, including for greenfield agents (11:14–11:55) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]). See [[Human Evaluation]].

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-11-54.jpg]]

- Derisking: of two candidate fixes for high human-handoff rates, one made handoffs worse and was killed in sim, the other shipped; a fix promising higher self-service rate (SSR) had its downside measured offline and found negligible. Slide results: about 2x tNPS for one agent, about 3 weeks of A/B waiting saved, +4pp SSR. Teams now run many ideas in sim and launch one A/B test instead of five or six (11:55–13:33) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]).

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-13-32.jpg]]

- Could an open model replace the closed agent backbone? 12 variants across models, reasoning levels and quantizations ran in parallel in sim, scored on eval metrics plus deterministic safety checks and pruned to a few configs for production A/B tests (running at the time); about 6 weeks saved in online experiments (13:33–14:24) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]). See [[Open-Weight Models]].

### Takeaways

- Generate eval data in simulation instead of waiting on production; close the sim-to-real gap with offline, online and human-review checks before trusting sim results; with aligned metrics and reliable data, a self-improving loop is "very easy to put together" (14:24–16:01) ([[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]).

## Entities

- Nubank, Snowglobe, Aman Gupta and Shreya Rajpal are plain mentions (no pages).

## Concepts

- [[User Simulation]], [[Eval Datasets]], [[Evaluation Engineering]], [[LLM-as-Judge]], [[Automatic Prompt Optimization]], [[Self-Improvement Loop]], [[Open-Weight Models]], [[Human Evaluation]].

## Notable Quotes

- "If you generate your eval data in sim instead of waiting on production data you can ship agents 20x faster." (01:18)
- "Evals are really only about two things, right? There's metrics and there's data." (03:04)

## Transcript Corrections

- 00:12 "Shrea", 01:18 "Shria", 05:46 "Fria", 11:55 "sh" → Shreya (description)
- 00:12 "Snow Globe", 07:35 "snow globe" → Snowglobe (description)
- 00:12 "Ammon", 02:21 "Amen" → Aman (title)
- 00:18 "new", 00:32 "New Bank" → Nubank (title, slide logo)
- 00:39 "human Xpers" kept (slide: "Human Xpers")
- 02:05 "KD paper" → KDD paper (context)
- 03:04 "LM as a judge" → LLM-as-a-judge (context)
- 07:35 "you can gro" → you can grok (context; Inference)
- 10:31 "Japa" → GEPA (VOCABULARY.md)
- 01:34, 13:01 "TNPS", "TPS" → tNPS (slide)

## Open Questions

- The 20x figure is the title's; the talk's evidence is the release-cycle chart (days and weeks down to minutes and hours) and the slide results, all Nubank's own.
- Against [[Lyft]]'s too-nice simulated users, whose prompted simulator gave "over optimistic" 90%+ pass rates ([[2026-07-19 Build Evals That Actually Matter]]): Nubank reports sim metrics tracking production (Spearman 0.80) and 80% expert agreement that sims are usable, without saying how its personas avoid the politeness problem (see [[User Simulation#Open Questions]]).
