---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]"]
related: ["[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Geoffrey Litt]]", "[[Code Explainers]]", "[[12-Factor Factories]]"]
supersedes: []
superseded_by: []
tags: [software-factories, collaboration, product]
aliases: []
---

Notion is a collaborative workspace for documents and databases. In mid-2026 it added HTML blocks that agents can fill with interactive simulations and let coding agents such as Claude and Cursor work inside Notion ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Details

- HTML blocks in Notion pages launched on 1 July 2026 (the morning of [[Geoffrey Litt]]'s talk), so agents can put interactive simulations into pages; Litt's `/explain-diff` explainers use them for interactive figures ([[2026-07-10 Understanding Is the New Bottleneck]]). See [[Code Explainers]].
- Coding agents in Notion: "we just launched last week the ability to bring coding agents into Notion. So Claude and Cursor can now live in Notion" (late June 2026); Litt's team "builds a lot of our code in Notion itself" because the work sits in a shared space ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Exploring multiplayer chat threads in which several humans and agents talk in one thread, so a developer and a PM see each other's agent exchanges ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Shared documents as a place to discuss agent output: a plan an agent wrote can be commented on by the team in place ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Notion's stated interest is tools for "collective understanding", such as shared names for parts of a system ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Relationships

- Employer of [[Geoffrey Litt]] ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Elsewhere in the wiki Notion appears as one of the places where plans, specs and decisions scatter away from the code ([[2026-12-06 12-Factor Factories and the War on Slop]]; see [[12-Factor Factories]]) and as a "general work tool" ticket tracker type ([[2026-11-27 Matt Pocock Skills Repository]]).

## Open Questions

- Inference: Litt's case for keeping agent work in Notion (shared discussion next to the work) and Dex Horthy's case for a unified "AI-native forge" that holds plans and designs with the code both aim at the same scatter, from different sides; neither source compares them.
