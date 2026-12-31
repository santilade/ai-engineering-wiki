---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]"]
related: ["[[Memory Engineering]]", "[[Continual Learning]]", "[[Offline Memory Consolidation]]", "[[Retrieval-Augmented Generation]]", "[[Context Engineering]]", "[[Lance Martin]]", "[[Gemini]]", "[[OpenClaw]]", "[[Hermes Agent]]", "[[Claude Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, retrieval, memory, personalization, continual-learning]
---

A 19-minute talk by Shlok Khemani (independent; writes at shloked.com) at AI Engineer World's Fair 2026 (posted 12 August 2026). After a year reverse-engineering consumer memory (ChatGPT, Claude, Gemini, Poke) from the outside, he traces how ChatGPT and Claude started from opposite designs and converged on a visible, editable running profile plus tools over past chats. Lessons: there is no single way to do memory, so do not outsource it; memory is a function of compute; continual learning outside the weights is already here; and every architecture is capped by the context it can gather ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]). Video: https://www.youtube.com/watch?v=5ZGyKWjQDr0. All architecture details are his outside reading, not vendor documentation.

## Key Points

### Scope

- "Memory" here means personalization in consumer AI apps, a narrower sense than agent memory; his blog series covers ChatGPT, Claude, Gemini and Poke (00:23–01:05) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]). See [[Memory Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-01-04.jpg]]

### ChatGPT: fact list, then a running profile

- 2023 (after GPT-4): context held within a thread, nothing carried across threads, users carried context by hand (01:34) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).
- Memory v1 (February 2024): "remember that I'm vegetarian" became an extracted fact in a saved-memories list injected into every conversation and editable in settings. Flaws: the burden of memory management fell on the user, and facts went stale (he is still "going to Bengaluru") (02:09–03:49) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-02-50.jpg]]

- v2 (April 2025): "user knowledge memories", which he calls a running profile: every few days ChatGPT reads recent conversations, extracts what matters and rewrites the profile (what others call dreaming; he points to [[Lance Martin]]'s talk the day before), injected into every new chat. Dense keyword "clues" ("every line packs in as much as it can"), 16 sections, about 4,000 tokens; async updates take the burden off the user, but staleness persists: the profile lists travel to Thailand (28 May–5 Jun) and Turkey (29 May–7 Jun) in 2025, from conversations choosing between them; he never went to Turkey. The raw profile was not viewable, only extractable with a jailbreak prompt (04:08–06:45) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]). See [[Offline Memory Consolidation]].

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-04-58.jpg]]

### Claude: tools, then a smaller visible profile

- Claude memory v1 (August 2025): no profile and no fact list, two tools, search past conversations by keyword or topic and retrieve by time window ("what did we discuss last week?"); each conversation starts fresh and retrieves on demand (07:23–08:03) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-08-02.jpg]]

- His 11 September 2025 post called Claude's memory the opposite of ChatGPT's (Hacker News front page); the same day Claude shipped v2 with a running profile, but visible in settings, about 1,000 tokens, in full sentences, consolidated every 24 hours, with explicit user edits that trigger a re-synthesis; tools `conversation_search` and `recent_chats` remain. Unchanged since (08:03–09:16) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-08-24.jpg]]

### Convergence

- ChatGPT then added a tool over past chats (January 2026, `personal_context.search`, returning summarized context) and, in early June 2026, a visible profile (an LLM summary of the profile, itself an LLM summary of conversations), explicit edits, and deprecated the v1 fact list. After three years both have a running profile, visible and editable "somewhat", plus tools over past conversations (09:18–10:09) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-09-32.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-10-08.jpg]]

### Lessons

- There is no single way to do memory: "Everyone assumed RAG was the default. Neither ChatGPT nor Claude ever used it"; architectures converged but specifics differ. [[Gemini]] keeps a running profile with every item timestamped; agents such as [[Claude Code]], [[OpenClaw]] and [[Hermes Agent]] use markdown files, heartbeats, knowledge bases and skills (10:38–11:31) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]). See [[Retrieval-Augmented Generation]].

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-10-38.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-11-30.jpg]]

- So memory cannot be outsourced: "If you're a serious team, you do not outsource memory"; top consumer products across chatbots, coding agents, assistants and companions (Character.ai, Tolan and others) each have memory and none outsources it (11:31–12:12) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-11-50.jpg]]

- Memory is a function of compute: a profile costs to maintain (update frequency × compute per update) and to serve (its length, in every context window). With no limits you would update after every conversation, "task Fable with a bunch of Opus sub-agents", and keep 400,000 tokens; in practice ChatGPT pays more to serve (4,000 tokens) and less to update (every few days), Claude the opposite (1,000 tokens, daily) (12:12–13:37) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).
- "Continual learning is already here": the running profile shapes each conversation, conversations bring new information, dreaming folds it back into the profile, repeatedly, a learning loop outside the weights. Open questions: will it move into weights; enterprise models amortize training across employees and customers, but will each individual get a continually learning model, what data starts it, and who pays? He recommends an essay "Guardian Angels" on one model per person (13:37–15:39) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]). See [[Continual Learning]].

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-14-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-15-10.jpg]]

### The context problem

- "The best memory architecture in the world. Infinite compute poured into it. Even continual learning, tuned to you. Still capped by the context it can gather about you." The Turkey/Thailand decision was made in person, but flight and hotel bookings sat in his email; ChatGPT, even with email connected, does not reason over it, and worse, "doesn't realize that there is a conflict. It's not curious". "It's not a technology problem. It's a product problem" (15:39–17:34) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]). See [[Context Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-16-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-16-50.jpg]]

- Context fragmentation: each product he uses (ChatGPT, Claude, Claude Code, Codex, Poke, Meta, OpenClaw and others) builds its own memory of him, none share it, and none connects well to existing context stores (Gmail, Calendar, Messages, Photos, Chrome). "When will personal AI feel like personal AI?" (17:34–18:33) ([[raw/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde]]).

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-17-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-12-lessons-from-studying-every-memory-system-shlok-khemani-inde/00-00-22.jpg]]

## Entities

- [[Lance Martin]], [[Gemini]], [[OpenClaw]], [[Hermes Agent]], [[Claude Code]]. Shlok Khemani, Poke, ChatGPT memory, Claude memory: no pages (ChatGPT and Claude memory are covered on [[Memory Engineering]]).

## Concepts

- [[Memory Engineering]], [[Offline Memory Consolidation]], [[Continual Learning]], [[Retrieval-Augmented Generation]], [[Context Engineering]].

## Notable Quotes

- "If you're a serious team, you do not outsource memory" (11:31).
- "Memory is a function of compute" (12:12).
- "It's not a technology problem. It's a product problem" (17:18).

## Transcript Corrections

- 00:12, 03:22, 06:36 "Schllo", "sllo" → Shlok (description)
- 01:34 "GPD4" → GPT-4 (context)
- 02:09 and throughout "Chad GPT", "Chad GPD", "chat gi" → ChatGPT (context)
- 04:08 "dream now called dreaming", 13:47 "the streaming process" → dreaming (context; [[Offline Memory Consolidation]] alias)
- 06:04 "stainless problem" → staleness problem (context)
- 07:24 "So in van" → "So in v1" (context)
- 11:14 "cloud code" → Claude Code (VOCABULARY.md)
- 12:59 "GPU constrainted" → GPU-constrained (context)
- 14:22 "amotized" → amortized (context)
- 15:12 "Guan recently wrote an essay called Guardian Angels" [?]: author unclear

## Open Questions

- "Memory cannot be outsourced" sits against managed memory offerings in the wiki ([[Letta]], [[Zep]], [[Amazon Bedrock AgentCore]]'s long-term memory, see [[Memory Engineering]]). His evidence is consumer products, which all build in-house; whether it holds for agent builders is not argued.
- "Neither ChatGPT nor Claude ever used RAG": by his description both retrieve over past chats with tools; he means no chunk-embed-vector pipeline, not no retrieval (Inference).
- Author of the "Guardian Angels" essay: transcript says "Guan" [?].
