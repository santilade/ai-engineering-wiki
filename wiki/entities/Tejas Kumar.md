---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-18-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]"]
related: ["[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[IBM]]", "[[Harness Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Claude Code]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Claude Managed Agents]]", "[[Prompt Caching]]", "[[Context Compaction]]", "[[Multi-Agent Systems]]", "[[Tool Engineering]]", "[[Durable Execution]]", "[[Anthropic]]", "[[2026-10-09 Building on the Codex Harness]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, agent-harness]
aliases: [Tejas, "@TejasKumar_", tejasq]
---

Tejas Kumar is an AI developer advocate at [[IBM]], where, in his words, the lab trains frontier models and builds harnesses ([[2026-05-17 Harnesses in AI a Deep Dive]]). In November 2026 he describes his role as AI research and development at IBM, which builds the Bob coding agent and trains the Granite models ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

## Details

- Talk "Harnesses in AI: A Deep Dive" at AI Engineer Europe 2026 (published 17 May 2026): defines the agent harness as "everything around the model that gives it grounding in reality" and builds one live around a GPT-3.5 Turbo browser agent, adding guardrails, context trimming, an outer retry loop, a deterministic verify step and a harness-side login handler without changing the prompt ([[2026-05-17 Harnesses in AI a Deep Dive]]). See [[Harness Engineering]].
- Holds that agent reliability comes from the harness rather than from prompting harder, and that a great harness lets cheap models (Qwen, GPT-OSS) go far ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Predicts 2027 as "the year of dynamic on-the-fly generated harnesses", where an agent writes its own harness before doing a task ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Online: https://x.com/TejasKumar_, https://www.linkedin.com/in/tejasq/, https://tej.as ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Workshop "Build a Coding Agent Harness From an Empty Loop" at the AI Engineer Code Summit (10 November 2026, published 3 December 2026), the one-hour version of the Europe talk, which he dates to March: from a ten-line chat loop around Claude Haiku 5.5 he adds a tool loop, a tool registry, step and token budgets with an ask-first gate, prompt caching, server-side compaction, result truncation and "phases", then swaps in a local Granite model and browser tools and ports it to [[Claude Managed Agents]] ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Harness Engineering]].
- His harness now has three parts rather than six: tools, context primitives and guardrails; "the model answers just a request ... The harness does literally everything else" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Build versus buy: build the tool registry, gates, phases, checkpoints and budgets; buy the loop, caching and compaction, sessions that survive a deploy and streams that resume, because "you want someone you can sue if you lose money" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Durable Execution]].
- Reports from a side product a 120-step task succeeding 29% of the time in one loop and 85% split into phases of fresh-context sub-agents, as "my own research" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Multi-Agent Systems]].
- Predicts a "super-harness" that picks or creates sub-harnesses (ChatGPT and Codex merged under one), "the path to AGI" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Gave an evals workshop at AI Engineer World's Fair; says Code Summit was his third AI Engineer event ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

## Relationships

- Works at [[IBM]] and presents its OpenRAG project as an example of an enterprise harness ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Uses [[Claude Code]] as his example of "a harnessed coding agent" ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Uses [[Anthropic]]'s SDK and APIs and calls [[Claude Code]] "the greatest harness of all time for now", crediting its caching ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Ports his workshop harness to [[Claude Managed Agents]] to show the buy option ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

## Open Questions

- His harness definition moved: in May the model was a listed component ([[2026-05-17 Harnesses in AI a Deep Dive]]); in November the model only "answers a request" and the harness is everything else ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Harness Engineering#Open Questions]].
- His 29% versus 85% phases figures read like a calculation from 99% per-step success rather than measured runs; see [[2026-12-03 Build a Coding Agent Harness From an Empty Loop#Open Questions]].
