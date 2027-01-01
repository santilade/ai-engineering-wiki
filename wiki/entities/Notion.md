---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]"]
related: ["[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Geoffrey Litt]]", "[[Code Explainers]]", "[[12-Factor Factories]]", "[[2026-07-23 Notion's Token Town]]"]
supersedes: []
superseded_by: []
tags: [software-factories, collaboration, product, inference-economics]
aliases: [Notion AI, Notion Agents, Notion Workers, AI Switzerland]
---

Notion is a collaborative workspace for documents and databases. In mid-2026 it added HTML blocks that agents can fill with interactive simulations and let coding agents such as Claude and Cursor work inside Notion ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Details

- HTML blocks in Notion pages launched on 1 July 2026 (the morning of [[Geoffrey Litt]]'s talk), so agents can put interactive simulations into pages; Litt's `/explain-diff` explainers use them for interactive figures ([[2026-07-10 Understanding Is the New Bottleneck]]). See [[Code Explainers]].
- Coding agents in Notion: "we just launched last week the ability to bring coding agents into Notion. So Claude and Cursor can now live in Notion" (late June 2026); Litt's team "builds a lot of our code in Notion itself" because the work sits in a shared space ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Exploring multiplayer chat threads in which several humans and agents talk in one thread, so a developer and a PM see each other's agent exchanges ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Shared documents as a place to discuss agent output: a plan an agent wrote can be commented on by the team in place ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Notion's stated interest is tools for "collective understanding", such as shared names for parts of a system ([[2026-07-10 Understanding Is the New Bottleneck]]).

### AI engineering and model strategy (Sarah Sachs, July 2026)

- Sarah Sachs leads Notion's AI engineering teams and negotiates its model contracts; her July 2026 keynote sets out Notion's stance: cost is the structural barrier to AI products, "your supplier is your competitor", and an application company should win on product rather than token economics ([[2026-07-23 Notion's Token Town]]).
- Auto model: it sits above the named frontier models in Notion's picker and handles about 75% of traffic (self-reported); Notion switches models underneath and offers customers the choice without vendor lock-in, its "AI Switzerland approach". The July 2026 picker lists Sonnet 4.6, Opus 4.6 and 4.7, Gemini 3.1 Pro, GPT-5.2, GPT-5.4 and the open-weight Kimi K2.6 ([[2026-07-23 Notion's Token Town]]). See [[Model Routing]].
- Its model-agnostic playbook: build for multi-model, evaluate on cost per capability per second, switch every 2 to 3 weeks, give labs eval scorecards in exchange instead of large commits, and forgo discounts for optionality ([[2026-07-23 Notion's Token Town]]).
- Notion Workers run deterministic jobs on CPUs instead of LLMs (CSV to PDF, CLI tool calls, SQL) ([[2026-07-23 Notion's Token Town]]).
- Multi-vendor agents in one task page: a Claude agent scopes the task and writes the PR, a Decagon agent summarizes customer feedback, a Codex agent reviews; internally "almost all of our polish and large feedback" runs through Notion's software factories, with a Slack feedback router filing bugs (self-reported) ([[2026-07-23 Notion's Token Town]]). Compare the coding agents in Notion in [[Geoffrey Litt]]'s talk above.

## Relationships

- Employer of [[Geoffrey Litt]] ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Elsewhere in the wiki Notion appears as one of the places where plans, specs and decisions scatter away from the code ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]; see [[12-Factor Factories]]) and as a "general work tool" ticket tracker type ([[2026-11-27 Matt Pocock Skills Repository]]).

## Open Questions

- Inference: Litt's case for keeping agent work in Notion (shared discussion next to the work) and Dex Horthy's case for a unified "AI-native forge" that holds plans and designs with the code both aim at the same scatter, from different sides; neither source compares them.
