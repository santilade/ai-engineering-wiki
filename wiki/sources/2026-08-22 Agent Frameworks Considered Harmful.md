---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]"]
related: ["[[Agents as Distributed Systems]]", "[[Durable Execution]]", "[[Agent Observability]]", "[[Structured Outputs]]", "[[Orchestration Engineering]]", "[[Context Compaction]]", "[[Open-Weight Models]]", "[[Codex]]", "[[2026-05-14 Make Your Own Event-Sourced Agent Harness]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-runtime, distributed-systems, observability, structured-outputs]
aliases: [Agent Frameworks Considered Harmful, Rémi Louf Zeta Talk]
---

A 20-minute AI Engineer World's Fair talk (Leadership track, 2 July 2026; posted 22 August 2026) by Rémi Louf, CEO of .txt (dottxt, a 15-person structured-outputs company), on the agent runtime he built in two weeks away from running the company. Background agents are markdown files triggered by cron or by events; each week-one failure forced one runtime piece (an append-only causal event log, a real queue, content-addressed prompts), and typed tool calls plus typed events form the boundaries. His thesis: this is "good old" distributed-systems engineering, so build a small kernel rather than adopt a framework whose abstractions your agents live inside. Video: https://www.youtube.com/watch?v=KHudyx5wW3U. Code: github.com/rlouf/zeta (slide 19:56).

## Key Points

### From a TUI to background agents

- The motivation: a morning that is always the same (market news, Linear, PRs, CRM, then an hour processing a long voice note recorded on a walk). Agents in 2026 give you "a TUI" (a tractor mower you still sit on) or phone apps ("SSH with vibes", slide 03:02), which is a remote control you still have to steer and "clearly transitional". He wanted the robot mower that works unattended (01:57–03:56) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).
- Agents moved to markdown: with frameworks he spent his time editing prompts inside code. An agent is a markdown file with YAML frontmatter (name, description, schedules, tools, model) and the prompt as body; you can version, diff and review it in a PR, and dropping the file in a folder makes the agent appear. "Model is swappable" (slide 05:10) (04:23–05:10) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).

![[raw/assets/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt/00-05-10.jpg]]

- "Cron job with opinions": `schedules` say when an agent runs, and every agent publishes an `agent.<slug>.scheduled` event; a daemon runs the folder (slide 05:54) (05:11–05:51) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).
- "Cron gets you when, events get you because": dropping a voice note emits `voice-note.ready`; the voice-note agent declares what it `accepts` and `returns`, transcribes it into durable notes and emits `voice-note.processed` as structured output; a daily-brief agent consumes the market watch and the processed notes and emits `slack.message.post`, which a process turns into a Slack message (06:11–07:40) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).
- "Look Ma, No Graph!": frameworks sell graphs and code for this, but agents simply subscribe to events, so there are no edges to maintain, fan-in and fan-out are free, and non-coders only need to know which events exist; "drop a file and the topology emerges" (slide 08:18) (07:46–08:16) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]). See [[Orchestration Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt/00-08-18.jpg]]

### Each failure forced one runtime piece

- The first version took about a day with [[Codex]]. Week one broke three ways: the daily brief posted to Slack twice, a voice note vanished, and after a week of unversioned prompt edits the market brief was garbage and he could not recall what changed. "If there are distributed or ex-distributed engineers in the room, you probably know this shopping list already" (08:19–09:20) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).
- The pipeline that resulted (slide 10:34): ordinary event → typed event → immutable log (lost note) → queue (duplicates) → agent attempt (duplicates: attempts were not tracked or counted) → tool calls → content-addressed artifacts (lost prompt) → emitted events → connectors → outside world (09:20–10:07) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]). See [[Agents as Distributed Systems]].

![[raw/assets/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt/00-10-34.jpg]]

- "The log is the system's memory": one append-only events table, every event causally linked to the event that triggered it (a `caused_by` field, slide 11:16), everything queryable. "Even with three full agents you start having major debugging headaches" (10:34–11:16) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]). See [[Durable Execution]].

### Content-addressed prompts

- "The chat box is a lie" (slide 12:08): a live session in [[Codex]] does not show what the model saw, because of compaction, other quirks, and because OpenAI and Anthropic do not share thinking traces (11:16–12:08) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]). See [[Agent Observability]].
- The fix works like git or Nix: each prompt part (system prompt, each skill description, each tool description, the user message) is stored under its hash, and a prompt is a list of hashes before it is rendered. Model answers are stored the same way, so any answer traces back to exactly what entered the context (12:11–13:15) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).
- Side benefits he claims: compaction becomes manipulating a graph rather than strings, KV cache management gets easier "indirectly", and at scale the main gain is auditability (13:15–13:41) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]). See [[Context Compaction]].
- Diffs for free: `zeta trace --session … diff <a> <b> --stat` lists the components whose hash changed between two runs (a changed user message, added assistant messages and a `web_search` tool result, "2 unchanged") (slide 13:48) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).

![[raw/assets/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt/00-13-48.jpg]]

- Replay for free: when observability showed costs ramping, he rebuilt every request from the graph and replayed it against open-source models to check whether the output was still satisfactory (14:28–15:18) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).

### A kernel, not a framework

- "A framework calls your code. Your agent lives inside its abstractions: graph, classes, loops. An OS runs your processes": the system schedules the agent, is built to isolate it and journals it in the log; the markdown agent definition is a "userland" program, optional (a front end of theirs does not use it) (slide 15:18) (15:32–16:10) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).
- "A kernel's job is to make bad actions impossible, not unlikely." Two boundaries: typed tool calls toward the external world (no calls to tools that do not exist) and typed events toward other agents; "structured outputs are non-negotiable" (slide 16:10). He built this because Anthropic "was terrible at structured outputs" and about 20% of his events came back malformed and were rejected; disclaimer: structured outputs is .txt's specialty, worked on for three years, so this was partly dogfooding (16:10–17:18) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]). See [[Structured Outputs]].
- Result after about a month in the company: 20 agents, contributed by non-technical staff too (what markdown gives you), feeding an intranet of briefs (17:18–17:44) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).

### Lessons

![[raw/assets/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt/00-17-44.jpg]]

- Well-executed background agents are "magical"; the difficulties are "good old engineering problems ... just good old software orchestration" (17:44–18:20) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).
- Open-source models "are there": he no longer uses any third-party API, including a local model on his laptop; good enough for these agents, "for coding, I don't know" (18:20–18:40) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]). See [[Open-Weight Models]].
- The infrastructure category is unsettled: build before you buy, to learn what you need and the limits of what exists; framework builders should eat their own dog food (18:40–19:30) ([[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]).

## Entities

- Rémi Louf and .txt have no pages (single talk). [[Codex]] (used to write the first version) is linked. Linear, Slack, OpenAI and Anthropic are plain mentions.

## Concepts

- [[Agents as Distributed Systems]], [[Durable Execution]], [[Agent Observability]], [[Structured Outputs]], [[Orchestration Engineering]], [[Context Compaction]], [[Open-Weight Models]].

## Notable Quotes

- "Cron gets you when, events get you because." (chapter title, 06:11)
- "A kernel's job is to make bad actions impossible, not unlikely." (slide 16:10)
- "There's really nothing new under the sun when it comes to orchestrating these things. It's just good old software orchestration." (18:05)

## Transcript Corrections

- 00:49 "dot.text" → ".txt" (title; slide DOTTXT.AI)
- 01:57 "linear PTROS" → "Linear, PRs" (Inference: context)
- 03:02 "SSH web vibes" → "SSH with vibes" (slide)
- 05:55 "Cortex" → "Codex" (Inference: context; VOCABULARY.md lists Cortex as a Codex mishearing)
- 07:46 "Funneling and funnel are free" → "fan-in and fan-out are free" (slide)
- 08:19 "code X" → "Codex" (VOCABULARY.md)
- 09:20 "the last note" → "the lost note" (slide); 09:37 "last prompt" → "lost prompt" (slide)
- 10:07 "get" → "git", "next" → "Nix" (Inference: context, build systems)
- 13:15 "KV cash" → "KV cache" (context)
- 16:25 "Intropic" → "Anthropic" (context)
- 16:25 "fork LMCBP" [?] (unclear; left out)
- 16:56 "type tool calls" → "typed tool calls" (slide)

## Open Questions

- Conflict: [[Structured Outputs]] records Anthropic's docs claiming a schema guarantee; Louf reports about 20% of events malformed with Anthropic (early 2026). He does not say whether he used strict tool use or prompted JSON, and his company sells structured-output tooling.
- Does a content-addressed prompt graph really make compaction and KV cache management easier, as claimed? No numbers are given.
- "fork LMCBP" (16:25) [?]: an unclear product or library name.
