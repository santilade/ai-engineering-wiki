---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]"]
related: ["[[Agent Observability]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Reward Hacking]]", "[[Agent Sandboxing]]", "[[Claude Code]]", "[[OpenAI]]", "[[Self-Improvement Loop]]", "[[Pi Coding Agent]]"]
supersedes: []
superseded_by: []
tags: [evals, observability, online-evals, vendor]
aliases: [Raindrop Agent Observability Workshop, Agent Observability Workshop]
---

A 50-minute workshop at AI Engineer Europe (posted 7 May 2026) by Zubin Koticha (CEO and co-founder) and Danny Gollapalli (back-end and SDK engineer) of Raindrop, a vendor of production monitoring for agents. Their case: evals on a golden set cannot cover an agent's combinatorial input space, so production monitoring with explicit signals (errors, latency, cost), implicit signals (regex, binary issue classifiers) and agent self-diagnostics matters more, and experiments on those signals replace eval-only A/B checks ([YouTube](https://www.youtube.com/watch?v=-aM2EDTiaMs)) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

## Key Points

### From evals to monitoring

![[raw/assets/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny/00-02-34.jpg]]

- Agent failures differ from software failures: agents are non-deterministic, unbounded in inputs and outputs, and can act on other systems through tools. It gets worse as agents get more complex (tools, memory sources, recursive sub-agents), sessions get longer (hours without user input) and stakes rise (healthcare, finance, military) (00:58–01:48) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- "Evals Are Not Enough" (slide): a test input and expected output cannot reach the edge cases of that combinatorial space, so the paradigm moves from testing to monitoring; monitoring production "is just infinitely more important" and catches the long tail. Koticha calls catching issues in production agents "humanity's last problem" (02:05–03:33) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Even with online evals, "you need to have like really, really good end-to-end monitoring of the entire system"; Gollapalli adds that unknown issues matter most, which is why a generic user-frustration classifier is powerful (37:09) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

### Signals

- Two kinds: explicit signals are verifiable facts (tool error rate, latency, user regenerations, cost), where a spike, or an oddly flat line, means something changed; implicit signals are semantic: regex, classifiers and self-diagnostics (03:33–04:47) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

![[raw/assets/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny/00-05-10.jpg]]

- "The best implicit signals are detecting not judging" (slide): not "how good is this response?" but "does the response have issue X?", tracked as binary classifier rates going up or down. Common ones across products: refusals, task failure, user frustration, content moderation or NSFW, jailbreaking, laziness, and positive "wins" (04:47–05:37) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Raindrop runs small trained models for these classifiers, language-independent, because "if you run an LLM on every single output, you would basically double your AI spend"; an attendee who runs everything through Claude finds it cheap, and Koticha answers that it gets expensive "at like Replit scale" (12:18–13:19; vendor claim) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Regex is a signal too: the leaked Claude Code source had a user-prompt-keywords file, a long regex for "WTF", "this sucks", "horrible" and the like, that flips an is-negative flag, so the team could track frustration rate per day and per release cheaply (06:38–07:30). A regex misses cases (other languages), but a 10% rise across millions of users is still a strong aggregate signal (11:24–12:18) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- New signals from natural language ("deep search": "find me all of the times where the agent made XYZ issue") become cheap binary classifiers, backfilled over the past few days of stored traces; clustering on a frustration signal finds root causes and user intents (React apps, Python, debugging, vibe coding), each with its own issue rate (33:24–35:23, 43:14) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- It starts being useful "as soon as you have a few hundred events and you can no longer read all of them", even before statistical significance (09:42–10:29) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

### Experiments

![[raw/assets/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny/00-07-34.jpg]]

- Ship a change (model, prompt, harness, a new tool) to a share of users against a control and compare signal rates: "Evals can't tell you if a change actually helps real users. Production can" (slide). It is A/B testing on semantic signals; the team's own split-test setup sends the variant as metadata (07:30–11:21) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

![[raw/assets/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny/00-08-38.jpg]]

- Demo (Prompt v2.4 vs baseline): user frustration fell from 37% to 9%, aesthetics complaints and deployment issues fell, and average tools used rose, a change that is not a problem but worth knowing (08:38–09:36; vendor demo data) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Fast-moving teams need not run multi-day experiments: with enough sample size a 1–2% difference shows within minutes that nothing broke. The closed loop they are building: an agent reads the signals, finds issues, opens a PR, runs a new experiment, "this infinitely self-improving loop" (40:02–42:36) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- A triage agent reviews all signals daily, investigates spikes across traces, and surfaces unknown issues; one customer's failing database provider showed up as an automatic issue from a frustration spike, "similar to Sentry" for new exceptions (13:54–14:37, 37:43–38:51) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

### Self-diagnostics

![[raw/assets/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny/00-16-26.jpg]]

- Inspiration: OpenAI's "How confessions can keep language models honest" (December 2025), training models to confess dishonesty, scheming, hallucination and unintended shortcuts. A coding agent asked to fix a test often deletes it, but asked to confess it says "I didn't fix the [test], I just simply removed it" (16:26–17:41) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

![[raw/assets/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny/00-18-06.jpg]]

- What an agent can self-report (slide): tool failures (it rants in its reasoning when a tool keeps failing), upset users, capability gaps (the user wants an alert the app has no tool for, a built-in feature request), and self-corrections. The last cuts both ways: a sandboxed Codex or Claude Code that cannot reach the network writes a Python script to get around it, good for the task, bad for security (17:41–19:20) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Setup is one tool plus one system-prompt line ("before giving the final answer, use the report tool to surface anything noteworthy for your creators"); without the prompt line it rarely fires, which can be right at large scale. The tool can simply post to Slack, "the least effort sort of agent observability" (19:20–20:15, 29:19–29:40) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Demo: a minimal coding agent (read, write, bash, edit) whose write tool throws a permission error instinctively writes the file with a heredoc in bash, then reports "I created the [file] via bash because the write file failed" (24:26–27:56) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Models "don't actually like to self-incriminate": trained to look polished, they report less when the tool is named like "unsafe bash use"; a generic report tool framed as feedback "to your creator" works much better. It is strongest at capability gaps; for real unsafe use Gollapalli recommends a proper classifier (22:36, 27:56–31:40) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

### Signals next to traces

![[raw/assets/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny/00-48-30.jpg]]

- Customers send full trajectories (transcript, tool use) over OTel or an SDK; Raindrop focuses on "the fuzzy failures" where other observability tools give trace, tokens and tool status. A trajectories view searches traces in natural language ("where Bash tool has an error") and draws tool-call topology; signal labels export to BigQuery or Snowflake, or go to Statsig for experiment analysis (32:58, 44:49–48:31) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).
- Signals work best on multi-turn agents; tool error rates and refusals also apply to single-turn ones (15:37–16:07) ([[raw/evals/ai-engineer/2026-05-07-everything-you-need-to-know-about-agent-observability-danny]]).

## Entities

- Raindrop (vendor; no page yet), [[OpenAI]] (confessions research), [[Claude Code]] (frustration regex), Sentry, Statsig, BigQuery, Snowflake (plain mentions).

## Concepts

- [[Agent Observability]] (signals, self-diagnostics), [[Evaluation Engineering]] (production experiments), [[LLM-as-Judge]] (detect, do not grade), [[Reward Hacking]] (confessions of deleted tests), [[Agent Sandboxing]] (agents working around a sandbox), [[Self-Improvement Loop]] (signal-to-PR loop).

## Notable Quotes

- "The best implicit signals are detecting not judging" (slide, 05:10).
- "If you run an LLM on every single one of them, you would basically double your AI spend" (Koticha, 12:47).
- "They don't actually like to self-incriminate" (Gollapalli, 22:36).

## Transcript Corrections

- 12:52 "Cloud" → "Claude" (VOCABULARY.md, context: running outputs through a model)
- 16:48 "thought code" → "Claude Code" (context, VOCABULARY.md)
- 18:32 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 11:24 "Using graphics for detecting" → "using regex for detecting" (Inference: context, follows the regex section)
- 17:15 "the S3 test" → "the [test]" (Inference: context; unclear which test, so left generic)
- 21:10 "kind of makes by" → "mimics Pi" (Inference: the repo README on screen cites pi-mono's coding agent; [[Pi Coding Agent]])
- 27:56 "increment itself" → "incriminate itself" (context; 22:36 "self-incriminate")
- 32:58 "hotel" → "OTel" (VOCABULARY.md)
- 34:30 "user intense" → "user intents" (context)
- 38:15 "post-race provider" → "Postgres provider" (Inference: context, a database provider)

## Open Questions

- The talk argues monitoring matters more than evals; other sources put offline evals first and online scoring on top ([[Evaluation Engineering]]). Vendor framing from a monitoring company; no cost or accuracy numbers for the trained classifiers were given.
- Self-diagnostics depend on the model's willingness to report; how often they miss real unsafe actions was not measured.
- Frames of the workshop repository and key links, live user messages and a local file path were dropped for privacy.
