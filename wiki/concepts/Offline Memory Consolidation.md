---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-13-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-14-02.jpg]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]", "[[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]", "[[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]", "[[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]"]
related: ["[[Memory Engineering]]", "[[Letta]]", "[[Loop Engineering]]", "[[LLM Wiki]]", "[[Anthropic]]", "[[Self-Improvement Loop]]", "[[2026-11-30 Memory Engineering Research]]", "[[Inner Loop and Outer Loop]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Case Harness]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Continual Learning]]", "[[Oracle]]", "[[2026-04-17 State of the Claw]]", "[[OpenClaw]]", "[[Peter Steinberger]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Claude Managed Agents]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Lance Martin]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[2026-08-12 Lessons from Studying Every Memory System]]", "[[2026-10-08 Giving AI Agents Memory That Learns]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, evals]
aliases: [Dreaming, Sleep-Time Compute, Sleep-Time Agents]
---

A second, offline process that reviews an agent's logs and memory between tasks to fix wrong notes, write new ones, build structured representations and decide what to preload next time ([[2026-11-30 Memory Engineering Research]]). [[Letta]] calls it sleep-time agents; [[Anthropic]] calls it "dreaming" ([[2026-11-30 Memory Engineering Research]]).

## Explanation

- Letta shipped sleep-time agents in April 2025 (blog post 2025-04-21): a second agent edits shared memory blocks in the background ([[2026-11-30 Memory Engineering Research]]).
- Anthropic (November 2026): in "dreaming" the agent reviews its logs offline to fix errors, write notes, build representations and decide what to preload ([[2026-11-30 Memory Engineering Research]]).
- It is a second, offline loop next to the task loop ([[2026-11-30 Memory Engineering Research]]).
- Why it is needed ([[Lance Martin]], [[Anthropic]], June 2026): in-band memory written during a session can be wrong, or "locally optimal, but not globally optimal", helpful for the task at hand but not for future ones, and such mistakes "get stuck in memory unless you have an offline process to kind of correct them". The analogy is the hippocampus writing fast daily traces and dreaming moving what matters into long-term memory in the cortex. Dreaming reads the memory store and all prior sessions; slide: transcripts from agents' daily sessions → "Dreaming, periodic batch process" → updated memory state (new insights, organized structure) → "Next day's agent sessions are automatically more intelligent" ([[2026-07-22 Claude for Long-Horizon Tasks]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-13-18.jpg]]

- Is it worth it? Martin says Anthropic has run "a lot of different evals" showing gains, but you should run evals in your own context "to confirm it's actually worth the offline compute" ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Advice: focus consolidation on facts that are likely to change, and tune its frequency to how often memory is read ([[2026-11-30 Memory Engineering Research]]).

## Examples

- In a Pokémon test, dreaming corrected a wrong landmark note against the transcript, and only the corrected run reached Cerulean City ([[2026-11-30 Memory Engineering Research]]).
- The same kind of example as [[Lance Martin]] presented it (June 2026): a wrong location note (slide: raw memory "walks south 'toward Cerulean'", "stored note is WRONG") made Claude mislocalize and fall through a trapdoor in five of five replicates; after an offline pass "corrected the note" ("walks north, back to the cave entrance") it moved on to the next level, while a no-memory baseline stayed stuck ([[2026-07-22 Claude for Long-Horizon Tasks]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-14-02.jpg]]
- Over 128 dreaming sessions, wiki-only accuracy rose from 13% to 48% ([[2026-11-30 Memory Engineering Research]]).
- On Letta's FrontierMemory benchmark the top score was Letta Dream at 73.3%; this is Letta's own benchmark ([[2026-11-30 Memory Engineering Research]]).
- [[Nick Nisi]] (April 2026) plans to add memory pruning to [[Case Harness|Case]] "like that auto dream thing that Claude is now doing where it can kind of prune its memory over time" ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). Inference: this is the Claude Code form of Anthropic's dreaming.

- Scheduled promotion ([[Ignacio Martinez]], [[Oracle]], 2026): a scratchpad on the filesystem holds short-term working memory and "a scheduled pipeline promotes what is worth keeping into long-term memory in tables"; the semantic-layer catalog is likewise refreshed on a schedule so it tracks drift ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). Inference: this is consolidation as a batch job rather than an agent that reviews its own logs.
- Workflow promotion: a long successful workflow is distilled into an improved SKILL.md and the old version retired ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Continual Learning]].

- [[OpenClaw]] (April 2026): "Dreaming" shipped as "REM backfill + diary UI for agent memory", described by [[Peter Steinberger]] as "a way to reconcile memories and ... create a little bit like a dream log, go through your session logs", modelled on sleep, where the brain does "a garbage collect" that moves some memories to long-term storage and drops others; what shipped is "the first little step". swyx adds that the Anthropic source-code leak showed Anthropic works on dreaming too ([[2026-04-17 State of the Claw]]). Memory, wiki and dreaming are plugins in OpenClaw, so each can be swapped ([[2026-04-17 State of the Claw]]).

- Extraction by a separate agent ([[Warp]], July 2026): in Oz an outer-loop agent extracts facts, learnings and outcomes from an agent's runs into its memory store, which humans can review, version and edit ([[2026-09-27 Building Self-Improving Agent Software Factories]]). Inference: the talk does not say whether extraction runs after each run or offline in batches.

- Dreams in [[Claude Managed Agents]] (October 2026): attach a memory store, run sessions or flows, then pass a set of sessions through "this dreaming process where it can kind of like crystallize and ... improve the memory store that is related to those sessions"; "you can either use the product dreaming or you can use flows to implement dreaming" ([[2026-10-16 Why One AI Agent Isn't Enough]]).

- Sleep-time compute over traces ([[Vivek Trivedy]], [[LangChain]], July 2026): "Scaling Sleep Time Compute & Dreaming" (slide) means reading all of the traces over the agent's life cycle and then updating agent state. "We are not append-only logs of information": agents working with people for years cannot append everything to one big file and search it, so memory files must be rewritten over time ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). See [[Continual Learning]].
- [[Lance Martin]] (Nov 2026) on dreaming: it reflects over transcripts and notes to fix them, build representations such as wikis and promote memories to injected context. On an anonymized Stainless corpus (25 questions), a dreamed wiki alone went from 13% at 2M to 48% at 128M dreaming tokens (1M tokens per session), wiki plus search from 54% to 61%, against 53% for search alone; dreaming also filled placeholder pages and created an index ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-17-18.jpg]]
- Dreaming as presented by Anthropic Applied AI (June 2026): a periodic batch over daily transcripts and the memory state that extracts insights and reorganizes memory; part of a planned unified memory system that adds organization-scale memory such as team runbooks. No numbers given ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).
- Consumer dreaming (Shlok Khemani's reading, World's Fair 2026): ChatGPT rewrites a roughly 4,000-token user profile from recent chats every few days; Claude consolidates a roughly 1,000-token profile every 24 hours. Consolidation did not remove staleness: ChatGPT's profile kept a trip to Turkey he only considered ([[2026-08-12 Lessons from Studying Every Memory System]]).
- LangChain's framing (July 2026): sleep-time compute and dreaming are the write half of a read-write cycle that moves filtered signal from traces into long-term memory, during runs or between them ([[2026-10-08 Giving AI Agents Memory That Learns]]).

## Related Ideas

- [[Memory Engineering]]: consolidation is one of its techniques, aimed at drift and staleness ("memory rots") ([[2026-11-30 Memory Engineering Research]]).
- [[Loop Engineering]]: consolidation adds an outer, offline loop ([[2026-11-30 Memory Engineering Research]]).
- [[LLM Wiki]]: the wiki's lint pass (contradictions, stale claims, orphans) plays a similar maintenance role for a human-curated knowledge base. Inference.
- [[Self-Improvement Loop]]: both turn past runs into better future behaviour; consolidation edits memory, while self-improvement loops usually edit prompts, skills or the environment. Inference.

## Open Questions

- All evidence comes from the vendors who sell the feature (Anthropic, Letta) ([[2026-11-30 Memory Engineering Research]]). Martin's June 2026 talk adds a public example (five replicates of one Pokémon situation) but cites the broader evals without numbers ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Same experiment? The research notes say only the corrected run "reached Cerulean City" ([[2026-11-30 Memory Engineering Research]]); Martin's slide shows the wrong note sending the agent south "toward Cerulean" and the corrected one north to a cave entrance ([[2026-07-22 Claude for Long-Horizon Tasks]]). Inference: probably the same case described from different ends, but the sources do not confirm it.
- Visibility: [[Ben Holmes]] ([[Warp]]) argues that with memory and dreaming "it's very invisible what the agent actually decided or what takeaways that it got", and prefers scoring with a dashboard plus PRs a human reviews ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
- [[Suraj Gupta]] (same company, July 2026) shows memories that link to their source run and keep versions ([[2026-09-27 Building Self-Improving Agent Software Factories]]), a partial answer to Holmes' objection. Both kept; see [[Memory Engineering#Open Questions]].
- Dating: OpenClaw shipped a dreaming feature by April 2026 ([[2026-04-17 State of the Claw]]), before the November 2026 Anthropic description in the research notes ([[2026-11-30 Memory Engineering Research]]); the leak swyx mentions is not otherwise in the sources.
- The research note's "128 dreaming sessions, 13% to 48%" is the same result as Martin's November slide, whose axis is dreaming tokens at a 1M-token budget per session ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).
