---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]"]
related: ["[[Lovable]]", "[[Self-Improvement Loop]]", "[[Continual Learning]]", "[[Agent Observability]]", "[[LLM-as-Judge]]", "[[Context Rot]]", "[[Tool Engineering]]", "[[Error Analysis]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]"]
supersedes: []
superseded_by: []
tags: [software-factories, self-improvement, continual-learning, agent-observability, lovable]
---

A 19-minute talk by Benjamin Verbeek ([[Lovable]], member of technical staff) at AI Engineer Europe 2026 (posted 2 June 2026). Aim: "continuous learning at scale", a mistake happens once and never again. Two loops at 200,000 projects a day: a "Lovable Stack Overflow" built from sessions where a user got stuck and then unstuck, injected by a lightweight model and kept honest with a holdout; and a vent tool that lets the agent complain to Lovable's Slack when the platform blocks it, now triaged by another agent that opens PRs ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]). Video: https://www.youtube.com/watch?v=KA5kPbdkK2E

## Key Points

### Context

- Lovable is a chat-plus-preview builder ("we coined the term vibe coding", in his words) for "the 99% who can't code". Users stay on one project for a long time, so Lovable learns a lot per user. Growth: a few thousand users when he joined about a year earlier, now over 200,000 projects a day (vendor-reported); on his first day GitHub banned them for creating too many repos (01:28–04:00) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]).
- Technical users push past friction (yellow) and blocks (red: a config, an env var, an API key); non-technical users prompt past friction but walk away at the first technical block and never experience successful AI. Goal: no red bars (04:00–05:30) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]).

![[raw/assets/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl/00-04-38.jpg]]

### Defining stuck

- `is_stuck` signals, flagged by an LLM judge over sessions: asking for the same thing more than once, complaining about how something was implemented or that it failed, giving up on a session they would otherwise have continued (05:30–05:56) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]). See [[LLM-as-Judge]].
- Types: (1) stuck but solvable with the right prompting; (2) stuck and easy in principle but not solvable with current tools (a bug, a missing simple feature); (3) not solvable and hard (weeks of work). "There's no excuse to not improve" on the first two (05:56–06:56) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]).

![[raw/assets/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl/00-06-46.jpg]]

### Loop 1: the Lovable Stack Overflow

- Example: "the website is super laggy when I scroll"; the agent claims a fix and makes it worse (`is_stuck = true`), the user repeats, and eventually the agent finds the real cause (overlay text with individual gradients) and `is_stuck` flips back to false. That transition, not a give-up, is "a high signal sample"; the question is "what should we have injected at the start... to jump straight into the solution?" (07:14–08:50) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]).

![[raw/assets/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl/00-08-48.jpg]]

- New knowledge entries are clustered across similar issues to avoid overfitting to one prompt, then checked by a reviewer, usually an agent and sometimes a human, that runs a quick eval on whether the entry resolves the examples in the set (08:50–09:37) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]). See [[Error Analysis]].
- At run time a lightweight model detects a known issue and injects the matching entry into the main agent. For a small sample it injects a blank instead; comparing project success with and without the entry decides whether it is shown more or less. "I cannot emphasize enough how important this step is": the bank goes stale with every model release and feature change, so entries must be rebalanced and thrown away, or they cause [[Context Rot]] and hamper the agent (09:37–11:04) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]). See [[Continual Learning]].

![[raw/assets/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl/00-10-28.jpg]]

- Impact (early data, no numbers given on the frames kept): fewer messages with fix intent or stuck users, more deploys (finished projects, a key metric). On Lovable's internal model ranking, all top models use the Stack Overflow information (11:05–11:58) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]).

### Loop 2: the vent tool

- "Seems easy but doesn't work → frustration": a human would complain to the boss or vent in Slack, so the agent can too. An external reviewer asking "what could have been done better?" of every conversation has low signal-to-noise because it forces an answer each time; the vent tool is used only when the agent is really frustrated, and the threshold can be tuned (12:00–13:42) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]). See [[Agent Observability]].
- Tool description (slide): "Use vent--send_feedback once when tooling, docs, or platform behavior materially slows or degrades your work", e.g. missing or unsuitable tools; unclear tool names, parameters or schemas; confusing or conflicting docs or instructions; broken or unexpected platform behavior; repeated failed attempts caused by environment limitations. Users rarely know a problem's cause; the agent, after several turns on it, often does (13:42–14:32) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]). See [[Tool Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl/00-13-42.jpg]]

- Vents are easy for engineers to relate to ("I just want to be able to send a list of four numbers" about Framer Motion's types). The copy tool silently failed on filenames with spaces; about 20 complaints came in the first hour. After a fix that replaced spaces, reports continued: screenshots from WhatsApp or macOS contain non-breaking spaces the regex missed; other special characters followed until a proper fix (14:33–16:36) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]).

![[raw/assets/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl/00-15-22.jpg]]

- Flow: agent hits an issue, vents, Slack; at first a closed channel the head of product read in full; now an agent monitors it, deduplicates, investigates and opens a PR, and developers review and often merge. Vent volume spikes matched incidents (servers down, sandboxes broken) and the complaints pointed at the right cause. The inline agent has full frontier intelligence and context, which is cheap compared with an external reviewer reading the transcript. The agent even gave meta-feedback that venting was too easy and could not be retracted, which led to a PR limiting it to one call per user message (16:36–18:26) ([[raw/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl]]). See [[Self-Improvement Loop]].

![[raw/assets/software-factories/ai-engineer/2026-06-02-how-lovable-self-improves-every-hour-benjamin-verbeek-lovabl/00-17-12.jpg]]

## Entities

- [[Lovable]]. Benjamin Verbeek: no page (single source).

## Concepts

- [[Self-Improvement Loop]], [[Continual Learning]], [[Agent Observability]], [[LLM-as-Judge]], [[Context Rot]], [[Tool Engineering]], [[Error Analysis]].

## Notable Quotes

- "We want to have a mistake happen once and then never again" (00:56).
- "What should we have injected at the start of this query to jump straight into the solution?" (08:22).

## Transcript Corrections

- 00:34 "Benjamin van Beek" → "Benjamin Verbeek" (title slide; description)
- 03:30 "ripples" → "repos" (context)
- 04:02 "end bar" → "env var" (context)
- 09:37 "level Stack Overflow" → "Lovable Stack Overflow" (slide "LSO known problems and solutions")
- 11:05 "fixing tent" → "fix intent" (context; Inference)
- 14:33 "Frame Motion" → "Framer Motion" (context; Inference)
- 16:36 "event tool", 17:14 "events" → "vent tool", "vents" (slides)

## Open Questions

- Origin of the vent tool: Eric Zakariasson ([[Cursor]], April 2026) relays it from "a friend at Lovable" with a missing image-reading tool as the first find ([[2026-04-28 Building Your Own Software Factory Cursor]]); Verbeek's first find was the filename copy bug (a vent slide also shows an image QA flow slowed because a tool could not read PNGs). Compatible.
- Ben Holmes (Warp) argues agents silently work around roadblocks and you must score traces to see them ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]); Lovable instead asks the agent to report its own frustration. Inference: the two are complementary (prompted self-report vs external scoring), and Verbeek's critique of external reviewers is about forcing an answer on every run.
- The impact chart had no numbers in the captured frames; the improvement claims are vendor-reported.
