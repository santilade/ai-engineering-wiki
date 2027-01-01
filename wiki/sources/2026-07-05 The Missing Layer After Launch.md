---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]"]
related: ["[[AI Product Engineering]]", "[[Agent Observability]]", "[[Code Review Agents]]", "[[Computer Use]]", "[[Self-Improvement Loop]]", "[[Human-in-the-Loop]]", "[[Harness Engineering]]", "[[Chris Lovejoy]]"]
supersedes: []
superseded_by: []
tags: [product, evals, observability, llm-agents]
aliases: [The Missing Layer After Launch, Raphael Kalandadze Talk, Wandero Operational Agents]
---

A 20-minute recorded talk for AI Engineer World's Fair 2026 (posted 5 July 2026) by Raphael Kalandadze, co-founder and CTO of Wandero AI (an agent product for travel and hospitality companies), on what he calls the missing layer: the operations loop after an agent ships. Because agent failures hide in conversations rather than crashing, Wandero runs agents to operate its agent: an hourly log monitor that opens PRs or Slack alerts, a fresh-context PR reviewer that asks "root cause or symptom?", a session analyzer that scores every conversation into a health score and named patterns, and a computer-use QA agent that drives the live product like a customer. Humans stay at the merge. "The loop is the product" ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

Video: https://www.youtube.com/watch?v=kZsf_Sfm7RU

All numbers are Wandero's own (self-reported); the dashboard frames show anonymized data.

## Key Points

### Shipping is the easy part

- Slide: "We shipped it in 3 weeks": 3 weeks to first product, ~300K lines, ~$35K spent; "Shipping is fast now. That was the easy part." The speech says "100,000 of lines of code" (00:42) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- Most agent talks end at shipping; after launch you must close the loop as fast as possible, and "the loop is at least as important as the product itself, sometimes even more" (00:25–01:25) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-00-42.jpg]]

### Why agents are hard to operate

- "Not a few features. Almost anything": a normal app has five features and three buttons, an agent does whatever you ask, so "if it can do almost anything, almost anything can break" (slide) (01:50–02:23) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- You lose the feel for your own system. Unit tests, regex and rule-based checks and scripted customer simulations each cover "only one slice", because customers always do something different (02:23–03:18) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]). Harrison Chase's post on the slide: "You don't know what your agent will do until it's in production" (03:18).
- Non-determinism: the same input takes different paths and the task space cannot be listed, so it cannot be pre-tested (03:25–03:42) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- The failure hides itself: a long run struggles mid-task, gets lucky, finds a workaround, and no dashboard turns red; that is an early warning of a bug in the code base, because reliability "shouldn't depend on luck". He cites Anthropic's observation that agents mark features complete without checking they work (03:42–04:38) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- A huge tool surface (summarizations, subagents, terminal, third-party services), and "finished" is not "helpful": an itinerary built with the wrong service and miscalculated prices is technically successful but fails the user. "Production is the place when you learn what you need to test in the first place" (04:38–05:47) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

### Operating the agent is an agent problem

- Logs and traces are the source of truth and machines read them better than people, but separating a real bug from noise and a symptom from a root cause takes reasoning: "operating [the] agent itself is an agent problem" (05:47–06:50) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- The closed loop (slide): production sessions → logs and traces → trajectory → code path → diagnosis → pull request (log monitor) → PR review (agent), iterating until ready → human review and merge → dashboard → next fix. "The agents watch and draft. The human decides." The reviewer is a separate agent with fresh context because fixing agents are "pretty eager to send the PR"; it runs focused tests, criticizes, requests changes or closes the PR (06:50–07:47) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- Teams underrate how much calibration this needs before you can trust the loop; once it works it is "the fastest loop that we ever had", with a PR ready in about half an hour (07:47–08:38) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- Two flows: a fast loop that detects and fixes specific problems, and a zoomed-out one that keeps a hand on the pulse (08:38–09:05) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-06-50.jpg]]

### Agent 01: log monitor

- Reads production logs, agent trajectories, code paths, the database (read-only) and traces; runs every hour (or every 15 minutes); detects (pull last hour, filter noise, group by root cause), analyzes, decides whether the user ended up stuck, and either writes a patch and opens a PR or sends a Slack alert with severity (diagram; 09:05–09:46) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- Its PRs carry a short explanation, metadata and diagrams (Mermaid or ASCII, sometimes HTML artifacts) to review "at a glance" (09:46–10:10) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- "It alerts only when it matters, and knows the difference" (slide): an own bug (inbound emails dropped because a 265-character Message-ID overflowed a VARCHAR(255) column) gets a PR; an outside billing issue (LlamaParse returning 402 "exceeded maximum credits", agent recovered via fallback, no user blocked) gets a heads-up and no PR (10:10–10:30) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-09-46.jpg]]

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-10-30.jpg]]

### Agent 02: PR review

- A review agent with a different angle checks out the branch, runs focused tests, runs typecheck and lint, and asks one question: root cause or symptom? It scores and iterates with the fixer until "ready", then hands to a human (diagram; 10:31–11:52) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- Example verdicts: "needs changes: the bug is hidden, not fixed" for a PR that wrapped a webhook handler in a broad try/except (messages now dropped silently with a 200), and "ready: root cause, with a test that reproduces it" (11:52–12:20) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- The human is still the bottleneck: the fixing and reviewing agents send "10 times more PR than the three of us every day" (self-reported). He keeps the human at the merge for now, since the descriptions let him understand a PR in a few minutes, and may remove himself later: "close the loop first", make yourself the bottleneck, then step out (10:31–11:52) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-11-28.jpg]]

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-11-52.jpg]]

### Agent 03: session analyzer

- The hourly log monitor sees a one-hour window and has no high-level view. The session analyzer scores every session on outcome, quality, cost and issues, collapses "the same issue across many sessions" into one pattern, and outputs a health score (77/100 on the slide, 84% success, cost trend). It spends many tokens and runs once or twice a week. Visibility "is the easiest piece" now: before agents you could not read or summarize every conversation (12:20–14:16, 16:07) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- Slide quote: Anterior "hit ~95% on the model, then got to 99% by building this kind of loop over production" (Christopher Lovejoy, Anterior) (13:12) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]). See [[Chris Lovejoy]].
- The dashboard is home-built because he knows what he looks for, though vendors offer the same: health, sessions analyzed, cost, average score, success rate, trends, AI insights (patterns with what, why it matters, root cause, sessions affected, recommended fix: "ungrounded client-facing claims", "hedge instead of guessing", "safety-guard bypass" where the agent hand-rolled a raw write around the safe wrapper), score distribution, per-organization scores, intent performance, sentiment, tool-call success and failures, and per-session drill-down (14:18–16:07) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).
- "Many sessions, one pattern": 200 scattered issues become 6 named root causes, each with an owner; "a list nobody reads becomes a work plan" (slide, 16:12) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-13-12.jpg]]

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-15-08.jpg]]

### Agent 04: QA through computer use

- Logs, code and sessions miss the user's view (UI problems), so a computer-use agent opens the browser, logs in, opens sessions, sends messages and checks the artifacts, "and finds the bug before a customer does" (slide). Codex driving the browser was slow; a skill that knows Wandero's site and DOM was much faster, but it still spends many tokens (16:12–17:40) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-17-40.jpg]]

### The meta harness

- Give the operating agents everything a human would have: logs, trajectories, metrics, the database, the live UI. "Don't give them a keyhole. Give them the whole room"; "give them all of it, or they're guessing" (slide). A QA agent that finds a problem should be able to read the trajectories and the database to explain it. He calls the connected system (live product → signals → internal harness of log monitor, PR review, session analyzer, QA → Slack) a meta harness (17:40–18:32) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]). See [[Harness Engineering]].
- Everyone can have the same model and the same harness; the edge is the internal system that watches the product, finds problems and closes the loop. Closing slide: "you want a production agent? cool. but first, close the loop. the loop is the product" (18:32–19:31) ([[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]).

![[raw/assets/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai/00-18-32.jpg]]

## Entities

- Raphael Kalandadze and Wandero AI (no pages, one talk). [[Chris Lovejoy]] (quoted on a slide). Harrison Chase (LangChain), Anthropic, Codex and LlamaParse (LlamaIndex) as plain mentions.

## Concepts

- [[AI Product Engineering]] (operate after launch), [[Agent Observability]] (score every session), [[Code Review Agents]] (fresh-context root-cause reviewer), [[Computer Use]] (QA agent on the live product), [[Self-Improvement Loop]] (production signals to PRs), [[Human-in-the-Loop]] (human at the merge as bottleneck), [[Harness Engineering]] (meta harness).

## Notable Quotes

- "The loop is at least as important as the product itself, sometimes even more." (01:09)
- "Operating [the] agent itself is an agent problem." (06:43)
- "Production is the place when you learn what you need to test [in] the first place." (05:37)
- "Close the loop first." (11:40)

## Transcript Corrections

- 01:58 "cloud code" → "Claude Code" (VOCABULARY.md)
- 03:18 "Harrison for it in the same way" → "Harrison [Chase] put it the same way" (slide: Harrison Chase post)
- 03:42 "the failure height itself" → "the failure hides itself" (inference: context)
- 04:28 "make marketing features as complete" → "mark features as complete" (inference: context, Anthropic's long-running agent post)
- 06:43 "the operate operating agent itself" → "operating the agent itself" (false start)
- 13:20 "runs a lot of state agents" → "runs a lot of sub-agents" (inference: context)
- 18:28 "they're not casing what is happening" → "they're not guessing" (slide: "or they're guessing")
- 05:59 "taking rise and scripts" [?]: probably grep and scripts; paraphrased, not quoted

## Open Questions

- Slide versus speech: the slide says ~300K lines in 3 weeks for ~$35K; the speech says "100,000 of lines of code". The wiki uses the slide figure.
- The video description lists four operating agents (conversation judge, log and health watcher, test writer, PR reviewer); the talk shows log monitor, PR review, session analyzer and computer-use QA. No test-writing agent is shown.
- How the session analyzer's scores are calibrated against human judgment is not said; he only says the loop needs calibration before it can be trusted. Compare [[Agent Observability#Open Questions]] (who reads the traces).
