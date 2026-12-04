---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/karpathy-context-engineering-post]]"]
related: ["[[Andrej Karpathy]]", "[[Context Engineering]]", "[[Prompt Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Context Compaction]]", "[[Context Rot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering]
---

X post by Andrej Karpathy (2025-06-25) quote-posting Tobi Lutke (2025-06-19), endorsing "context engineering" over "prompt engineering" and describing LLM apps as a thick software layer, not "ChatGPT wrappers" ([[raw/software-factories/web/karpathy-context-engineering-post]]). Text was fetched from the fxtwitter mirror because x.com returned HTTP 402 ([[raw/software-factories/web/karpathy-context-engineering-post]]).

## Key Points

- Tobi Lutke prefers "context engineering" because it better describes the core skill: providing all the context needed for the LLM to plausibly solve the task ([[raw/software-factories/web/karpathy-context-engineering-post]]).
- [[Andrej Karpathy]] gives "+1" to [[Context Engineering]] over [[Prompt Engineering]]; people associate "prompts" with short task descriptions in day-to-day use ([[raw/software-factories/web/karpathy-context-engineering-post]]).
- In industrial-strength LLM apps, context engineering is filling the context window with just the right information for the next step ([[raw/software-factories/web/karpathy-context-engineering-post]]).
- It is a science because it involves task descriptions and explanations, few-shot examples, RAG ([[Retrieval-Augmented Generation]]), related (possibly multimodal) data, tools, state and history, and compacting ([[Context Compaction]]) ([[raw/software-factories/web/karpathy-context-engineering-post]]).
- Too little or wrong-form context starves the LLM; too much or irrelevant context may raise cost and lower performance; doing it well is highly non-trivial ([[raw/software-factories/web/karpathy-context-engineering-post]]).
- It is an art because of the guiding intuition around "LLM psychology" ([[raw/software-factories/web/karpathy-context-engineering-post]]).
- Beyond context, an LLM app must break problems into control flows, pack context windows, dispatch calls to LLMs of the right kind and capability, handle generation-verification UI/UX flows, guardrails, security, evals, parallelism, prefetching and more ([[raw/software-factories/web/karpathy-context-engineering-post]]).
- Context engineering is one small piece of an emerging thick layer of software that coordinates LLM calls into full apps; "ChatGPT wrapper" is the wrong term ([[raw/software-factories/web/karpathy-context-engineering-post]]).

## Entities

- [[Andrej Karpathy]]; Tobi Lutke (quoted post) in passing ([[raw/software-factories/web/karpathy-context-engineering-post]]).

## Concepts

- [[Context Engineering]], [[Prompt Engineering]], [[Retrieval-Augmented Generation]], [[Context Compaction]] ([[raw/software-factories/web/karpathy-context-engineering-post]]).

## Notable Quotes

- "context engineering is the delicate art and science of filling the context window with just the right information for the next step." ([[raw/software-factories/web/karpathy-context-engineering-post]])
- "Too much or too irrelevant and the LLM costs might go up and performance might come down." ([[raw/software-factories/web/karpathy-context-engineering-post]])
- "The term "ChatGPT wrapper" is tired and really, really wrong." ([[raw/software-factories/web/karpathy-context-engineering-post]])
