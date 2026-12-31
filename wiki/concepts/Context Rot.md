---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/langchain-memory-overview]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/web/karpathy-context-engineering-post]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-28-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-10-52.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]", "[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]"]
related: ["[[Context Engineering]]", "[[Context Failure Modes]]", "[[Context Compaction]]", "[[Retrieval-Augmented Generation]]", "[[Agent Instruction Files]]", "[[Simon Willison]]", "[[Hamel Husain]]", "[[Geoffrey Huntley]]", "[[Anthropic]]", "[[OpenAI]]", "[[Progressive Disclosure]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2026-11-30 LangChain Memory Overview]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[Phase Boundaries]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[Dex Horthy]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Ignacio Martinez]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[Long Context]]", "[[Retrieval Engineering]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[2026-05-08 Agentic Search for Context Engineering]]", "[[2026-09-16 Where RL Will Take Search]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, self-hosting, retrieval]
aliases: [Attention Budget]
---

The measured drop in LLM performance as input length grows, even on simple tasks and even when the needed fact is in the context ([[2026-11-30 Context Engineering Research]]). Anthropic describes it as a finite "attention budget" that every token depletes ([[2025-09-29 Effective Context Engineering for AI Agents]]).

## Explanation

- Chroma (Hong, Troynikov, Huber, 2025-07-14) tested 18 models (Claude, GPT, Gemini, Qwen). Performance fell as input grew in every experiment, even on simple tasks: "models do not use their context uniformly" ([[2026-11-30 Context Engineering Research]]).
- On a LongMemEval subset every model scored notably higher with a focused prompt (~300 tokens) than with the full prompt (~113k tokens) ([[2026-11-30 Context Engineering Research]]).
- Shuffled haystacks beat coherent ones in all 18 models ("structural coherence consistently hurts model performance"). One distractor lowers accuracy and four lower it more ([[2026-11-30 Context Engineering Research]]).
- [[Anthropic]]: as tokens increase, recall from the window decreases, in all models. Suggested causes are n² pairwise attention, training data skewed to short sequences and position-encoding interpolation. The result is a gradient, not a cliff ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- LongMemEval: commercial assistants and long-context LLMs lose 30% accuracy on information spread across sustained interactions ([[2026-11-30 Memory Engineering Research]]).
- The term came from a Hacker News comment. [[Simon Willison]] placed the decline around 100k tokens for Gemini 2.5, and a Gemini Pokémon agent began repeating past actions past ~100k tokens ([[2026-11-30 Context Engineering Research]]).
- [[Matt Pocock]], after [[Dex Horthy]]: models have a "smart zone" early in the window and a "dumb zone" later, starting at "around 40%" or about 100K tokens regardless of window size; each added token adds attention relationships that grow quadratically. Of the 1M window: "They shipped a lot more dumb zone to you", fine for retrieval but "less good for coding" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Phase Boundaries]].

- [[Ignacio Martinez]] ([[Oracle]], 2026) answers "just use a 15 million token window" with context rot: the window is short-term memory, attention per item drops as it fills, and the attention matrix grows quadratically because each token relates to every other. Slide "A bigger window is not the fix": "Attention, not capacity, is the budget, so you compact ahead of the limit, not at it" (28:24–30:22) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Context Compaction]].

![[raw/assets/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma/00-28-24.jpg]]

## Examples

- Long histories make models perform worse, get distracted by stale content, and run slower and costlier ([[2026-11-30 LangChain Memory Overview]]).
- [[Geoffrey Huntley]]: only about 170k tokens of context are really available, and the more is used, the worse the outcomes ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Too much or irrelevant context can raise cost and lower performance ([[2025-06-25 Karpathy Context Engineering Post]]).
- [[OpenAI]]: one big AGENTS.md crowds out the task context and rots ([[2026-02-11 OpenAI Harness Engineering]]).
- [[Anthropic]] Applied AI (May 2026) lists context rot ("less coherence as you're getting deeper into that session") as one of three reasons long runs fail, and [[Ash Prabaker]] calls it "a temporary problem ... a failing of today's models", much less so than one model generation ago ([[2026-05-18 Build Agents That Run for Hours]]).
- The canary technique ([[Tejas Kumar]], November 2026): tell the model to start every message with a fixed token (say "Roger"); in a long multi-turn conversation it eventually stops, "and that's when you recognize, aha, this is the point where we're starting to run out of context window" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Brendan O'Leary ([[Kilo Code]], April 2026): quality "can degrade as you get over about 50% full"; his slide rule is "If you're past 50%, you're already in the dumb zone. Wrap up or restart" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).

- Long-context benchmark ([[Daniel Han]], late June 2026, MRCR-style average score by context bin): GPT-5.5 recalls about 50% at 512K tokens; Opus 4.6/4.7 drops to 0% at 256K ("this might be a benchmark flaw"); open models (DeepSeek, GLM 5.1) degrade faster than closed ones. Advice: on 1M-context models compact at "maybe maximum 600k" ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-10-52.jpg]]

- The model maker's counterpoint ([[MiniMax]], June 2026): MiniMax calls M3's 1M-token context "actually functional" through sparse attention and argues agents need it. No benchmark is given ([[2026-09-04 Why AI Agents Need Million-Token Context]]). See [[Long Context]].

- One floppy disk of context (Jo Kristian Bergum, [[Hornet]], World's Fair 2026): in his opinion current models hold about 350K to 370K tokens "before they start degrading in quality", about 1.44 MB of text, or 0.05% of BrowseComp-Plus's 736M-token corpus; so "retrieval decides which floppy-sized slice the model gets to reason over", even for future models ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).
- Document pipelines (Adit Abraham, [[Reducto]], World's Fair 2026): dumping a whole document may pass a needle-in-a-haystack test, but "there is erosion that you find in quality outside of just the token economics as a result of passing in too much"; classify documents and split long packets so the model sees only relevant snippets ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Irrelevant search results (Monigatti, [[Elastic]], April 2026): agents now reason over whether hits are relevant and discard noise within a turn, but irrelevant results that stay in a long conversation's window can confuse the agent later ([[2026-05-08 Agentic Search for Context Engineering]]).
- Search noise: Rumpf (SID.ai) argues bad results an agent finds while searching stay in its window and lower its odds of being right, so search belongs in a sub-agent that hands over only good results ([[2026-09-16 Where RL Will Take Search]]).

## Related Ideas

- [[Context Failure Modes]] names specific ways long contexts go wrong (poisoning, distraction, confusion, clash); context rot is the general length effect underneath them. Inference: the two pages describe the same problem at different grain.
- [[Long Context]]: the window-length debate (MiniMax's 1M vs Revolut's 256k) and the serving cost of long windows.
- [[Context Compaction]] and [[Progressive Disclosure]] keep the window short; [[Context Engineering]] treats long loops as the place where rot appears ([[2026-11-30 Context Engineering Research]]).
- [[Retrieval-Augmented Generation]]: Chroma's data is used as an argument for retrieval over long context ([[2026-11-30 Context Engineering Research]]).

## Open Questions

- Chroma sells a retrieval database and benefits from the conclusion ([[2026-11-30 Context Engineering Research]]).
- Why rot happens is not known. Anthropic names attention, training data and position encoding ([[2025-09-29 Effective Context Engineering for AI Agents]]); the research notes say architecture and attention are suspected, citing [[Hamel Husain]] ([[2026-11-30 Context Engineering Research]]).
- Thresholds differ: about 100k tokens for Gemini 2.5 (Willison) vs about 170k usable tokens (Huntley); the models and tasks differ ([[2026-11-30 Context Engineering Research]]; [[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Martinez states quadratic attention as the cause without hedging ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]); the sources above treat the cause as unknown, with attention one candidate among several.
- Dumb zone threshold as a share of the window: about 50% (O'Leary ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]])), "around 40%" or about 100K tokens (Pocock, after Horthy, [[2026-04-24 Full Walkthrough Workflow for AI Coding]]), 40-60% kept in use at HumanLayer ([[2026-11-30 Context Engineering Research]]). All are rules of thumb with no measurement behind them.
- Is rot a property of dense attention or of all long context? MiniMax claims a functional 1M window with sparse attention ([[2026-09-04 Why AI Agents Need Million-Token Context]]), while Han's chart shows open models degrading faster than closed ones ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]); M3 is not on that chart.
- Linsky ([[Bridgewater]]) says agents are "far less sensitive to precision. If the data is there, they'll find it", and that anything handed to them "will get attended to" ([[2026-10-24 How Bridgewater Turned 100 Million Documents Into an Edge]]). That reads against the measured degradation on this page; he gives no measurement, and his comparison is with a human reading 10 results.
