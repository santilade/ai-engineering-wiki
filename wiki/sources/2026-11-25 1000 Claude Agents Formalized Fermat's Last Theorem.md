---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-00-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-01-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-03-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-04-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-05-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-05-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-06-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-10-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-11-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-12-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-14-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-15-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-17-18.jpg]]"]
related: ["[[Lance Martin]]", "[[Anthropic]]", "[[Fable]]", "[[Formal Verification]]", "[[Multi-Agent Systems]]", "[[Long-Running Agents]]", "[[Bitter Lesson]]", "[[Agent Sandboxing]]", "[[Agent Observability]]", "[[Offline Memory Consolidation]]", "[[Continual Learning]]", "[[Memory Engineering]]", "[[LLM Wiki]]", "[[Capability Overhang]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]", "[[Continual Learning Bench]]", "[[Evaluation Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, multi-agent, formal-verification, memory, anthropic]
---

An 18-minute keynote by [[Lance Martin]] ([[Anthropic]], Member of Technical Staff) at the AI Engineer Code Summit 2026 (posted 25 November 2026), titled on its slides "Exploring Claude's frontier". Two stories. First, with the [[Fable]] 5.2 launch, 1,000 Claude agents (one lead, 999 helpers) formalized Fermat's Last Theorem in Lean in about 30 hours with only Git and a SQL database, no domain-specific harness and no human steering on the solution; the lead built its own coordination tables. Second, memory: stronger models know what to write and when to read, and offline "dreaming" over transcripts and notes fixes poisoned memories and builds better wikis (Anthropic-reported) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). Video: https://www.youtube.com/watch?v=wrfbI5eyLAI

## Key Points

### The first formalization (September 2026)

- Fermat's Last Theorem (aⁿ + bⁿ = cⁿ has no solutions in positive integers for n > 2) stood for more than 350 years until Andrew Wiles's 1995 proof (129 pages with Taylor); the slide's timeline ends with "2026: first complete computer-checked proof in Lean". Lean checks every step of a proof computationally (00:32–01:46) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Formal Verification]].
- The September result (slide, 02:24): "Claude completed the proof in 11 days, producing computer-verifiable proofs of 30,300 theorems along the way (using 29,500 in the final proof). Dozens of Claude agents collaborated … At 13 million lines of Lean code, Claude's proof is over 5x the size of Mathlib." It started with about a dozen agents that "didn't work very effectively" until given Prove2Me, a domain-specific harness: a shared graph of statements (proved or open, with "what's left … always visible"), each agent's loop (ask what's open, search before writing, prove it or split it, submit for checking), search and milestones, and a Lean checker on the server; plus "a lot of support from a researcher" (01:46–02:24) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]).

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-24.jpg]]

### 1,000 agents, minimal harness

- The new test (slide, 02:30): "Try with a larger Fable 5.2 agent team: 1000 agent team, minimal harness, no steering" ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]).
- Setup (03:04): each agent has its own sandbox with restricted network access and can reach only Git and a SQL database; real-time monitoring of every tool call for escapes and offline monitoring of all runs every 10 minutes. The prompt names one lead and 999 helpers and describes Git, the database and the problem; "that's really it" ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Agent Sandboxing]] and [[Agent Observability]].
- About five minutes in, unprompted, the lead created tables: **Announce** (the lead's orders to everyone), **Assign** (who works on what), **Notes** (an open board), **Subtasks** (a shared to-do list), **Landed** (a log of finished work), plus others such as a look-up and claim limit. At hour 22.3, 25,878 writes and 279,034 reads had been counted, most by helpers (Notes: 17,315 helper writes, 163,317 reads) (03:58–05:15) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Multi-Agent Systems]].
- The run lasted about 30 hours. For hard parts (a task tree for the Langlands–Tunnell step is shown) the agents built their own abstractions and reassigned themselves across the proof's 60 statements as they were solved. A closing note from the lead: "TOTAL FREEZE of origin/main, EFFECTIVE NOW. Magnificent work, all 999 of you" (05:15–06:47) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Long-Running Agents]].
- "Agents are now sufficiently advanced that they can actually build primitives that they need to solve hard problems"; Anthropic provided structure for safety and monitoring, not for the solution (04:00, 06:47–07:19) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Bitter Lesson]].

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-03-04.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-05-16.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-06-22.jpg]]

### Memory: understood backwards, lived forwards

- From his engineering blog post on memory, quoting Kierkegaard: "Life can only be understood backward, but it must be lived forward." Agents write memory greedily within a session, but memory must be globally coherent and non-redundant; humans resolve the same paradox by replaying the day from hippocampus to neocortex in sleep, and agents benefit from the same split between daily memory and long-term knowledge (07:42–09:05) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]).
- CL-Bench (slide, 10:56), 40 sequential database questions with a fresh session each and a memory directory, no memory prompting beyond saying it exists. Stateless → with memory store: Opus 5.5 0.655 → 0.838; Sonnet 5.5 0.644 → 0.833; Opus 5 0.564 → 0.828; Opus 4.7 0.383 → 0.700; Sonnet 5 0.306 → 0.610; Sonnet 4.6 0.330 → 0.364. Sonnet 4.6 "doesn't reliably know when to write to memory" or read from it; stronger models do, and write "highly verified statements or predictions" (09:16–10:46) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Continual Learning]].
- Pokémon memory directories (slide, 11:22): Claude 3.7 Sonnet writes indiscriminately, a "huge, unwieldy … memory directory"; Fable 5's is much tighter ("strategic insights, tactical knowledge, things you can't just get from game state") and it gets much further in the game: "better instincts for salience" (10:57–12:16) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Memory Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-10-56.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-11-22.jpg]]

### Dreaming

- Framing (slide, 12:50): transcripts (searchable event log), memory notes (salient observations written by Claude), memory representations (compiled from transcripts and notes, such as wikis) and injected context (loaded into every session). Dreaming reflects over transcripts and notes to fix them, build representations and promote memories to injected context (12:51–13:46) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[Offline Memory Consolidation]].
- Correcting mistakes (slide, 14:46): a wrongly written landmark location made Claude mislocalize, fall through a trapdoor and regress; "raw memory … crashes out", while memory plus dreaming rescues the mistake and Claude reaches the next level ("progress toward Cerulean" chart, 15:26) (13:56–15:16) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]).
- Building representations (slide, 17:18): on an anonymized corpus from Stainless (acquired by Anthropic in May; documents and Slack), 25 questions answerable only from the corpus. Search tool alone 53%; wiki alone rises from 13% at 2M to 48% at 128M dreaming tokens (log scale; budget of 1M tokens per session); wiki plus search 54% → 61%. The example wiki grew from 103 pages and 766 links after 2 sessions ("like a new employee's first days") to 222 pages and 12,893 links after 128 ("like a seasoned employee's knowledge"); wikis built by Opus 5 (15:27–17:19) ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]). See [[LLM Wiki]].
- Filling gaps (17:19–18:15): a wiki built without dreaming had placeholder pages that didn't exist; dreaming filled them and created an index ([[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]).

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-12-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-14-46.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-17-18.jpg]]

## Entities

- [[Lance Martin]]: speaker.
- [[Anthropic]]: ran the Fermat formalization and the memory experiments.
- [[Fable]]: Fable 5.2 ran the 1,000-agent team; Fable 5 is the Pokémon comparison model.
- Plain mentions: Andrew Wiles, Richard Taylor, Lean, Mathlib, Prove2Me, Søren Kierkegaard, Stainless.

## Concepts

- [[Formal Verification]] (Lean), [[Multi-Agent Systems]] (self-organized lead and helpers), [[Long-Running Agents]] (30 hours), [[Bitter Lesson]] (no domain harness), [[Agent Sandboxing]] and [[Agent Observability]] (per-agent sandboxes, tool-call monitoring), [[Offline Memory Consolidation]] (dreaming), [[Continual Learning]] (CL-Bench), [[Memory Engineering]], [[LLM Wiki]] (dreamed wikis), [[Capability Overhang]].

## Notable Quotes

- "Agents are now sufficiently advanced that they can actually build primitives that they need to solve hard problems" (04:00).
- "TOTAL FREEZE of origin/main, EFFECTIVE NOW. Magnificent work, all 999 of you" (agent note, 06:22).
- "Life can only be understood backward, but it must be lived forward" (Kierkegaard, 07:42).
- "Better models … have much better instincts for salience" (11:47).

## Transcript Corrections

- 00:24 "Fable 5 2", 02:30 "for 52" → "Fable 5.2" (slide "Try with a larger Fable 5.2 agent team")
- 00:32 "A to the end is B to the end equals C to the end" → "aⁿ + bⁿ = cⁿ" (slide)
- 01:46 "to me", 02:30 "prove to me" → "Prove2Me" (slide "Prove2Me's architecture")
- 02:30 "able to agents" → "Fable agents" (Inference: context and slide)
- 05:16 "Lagrange's tunnel" → "Langlands–Tunnell" (Inference: the Langlands–Tunnell theorem is a step in Wiles's proof)
- 06:22 "total freeze of the origin" → "TOTAL FREEZE of origin/main" (slide)
- 09:05 "CL Bench" → "CL-Bench" (slide)
- 09:16 "Opus 55" → "Opus 5.5" (slide)
- 09:48, 10:16 "Sonnet 46", "Sonic 46", "Sonic 5" → "Sonnet 4.6", "Sonnet 5" (slide)
- 10:57, 11:22 "Claude 37", "Sonic 37" → "Claude 3.7 Sonnet" (slide "Claude Sonnet 3.7")
- 10:16 "director" → "directory" (context)
- 15:57 "an email set of 25 questions" → "an eval set" (Inference: context)

## Open Questions

- All results are Anthropic-reported. The Fermat run's correctness rests on the Lean checker, but the talk gives no failure count, cost or token figures for the 1,000-agent run, and "no human steering" applies to the solution, not to the safety setup.
- CL-Bench numbers moved between talks: in June Martin showed [[Fable]] 5 going from 0.555 to 0.839 ([[2026-07-22 Claude for Long-Horizon Tasks]]); this slide has no Fable bar and shows Opus 5 at 0.564 → 0.828, with Opus 4.7 and Sonnet 4.6 unchanged. Inference: a re-run or relabelled model; the talk doesn't say.
- The research note's "over 128 dreaming sessions, 13% to 48%" ([[2026-11-30 Memory Engineering Research]]) matches this slide once sessions are read as 1M-token budgets (2M to 128M dreaming tokens).
- Harness or no harness: the September run needed Prove2Me and a researcher; two months later, Fable 5.2 needed neither. This supports the wiki's "make structure easy to remove" stance ([[Bitter Lesson]]), but it is one task in a domain with a perfect verifier (Lean).
