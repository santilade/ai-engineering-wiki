---
type: source
created: 2026-12-06
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/web/humanlayer-show-me-skill]]"]
related: ["[[Dex Horthy]]", "[[HumanLayer]]", "[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Agent Skills]]", "[[Prototyping]]", "[[12-Factor Factories]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Multimodal Code Review]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Code Explainers]]", "[[2026-07-10 Understanding Is the New Bottleneck]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, visual-communication, code-review, program-design]
aliases: [show-me skill, HumanLayer show-me]
---

Blog post by [[Dex Horthy]] on the [[HumanLayer]] blog, dated 2026-08-12. It presents `show-me`, a coding agent skill that makes the agent answer with compact visual forms (trees, call stacks, diagrams, pseudocode, types, diffs, HTML) in place of "walls of prose" ([[raw/software-factories/web/humanlayer-show-me-skill]]).

## Summary

- Install: `npx skills add humanlayer/skills --skill show-me`. The skill is live in the HumanLayer product and works in other coding agents ([[raw/software-factories/web/humanlayer-show-me-skill]]). See [[Agent Skills]].
- Use: invoke `/show-me`, or ask the agent to use the skill. Point it at a route, service, feature, pull request or the current topic, or use it to make the model restate something. Examples: "this is too much content. show me." and "/show-me as an html explainer" ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- The post says the text forms are "lighter and faster than HTML, good enough for most dev-work shaped problems" ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- The raw file has the text only; the images of the post (tweets, screenshots of answers) are placeholders ([[raw/software-factories/web/humanlayer-show-me-skill]]).

## Key Points

### The problem

- "Coding agents are pretty much unreadable." The post shows complaints from a former CEO of Reddit, from Mario Zechner (creator of pi) and from Connor of Replicas ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- Dillon Mulroy made a skill, `/bro`, that asks the model to restate its last message without jargon, "like one human talking to another" ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- The author's view: agents became more intelligent on paper, but the experience of reading them became worse; answers are "walls of jargon that make eyes glaze over", several times a day ([[raw/software-factories/web/humanlayer-show-me-skill]]).

### The idea

- Partly inspired by a talk by Coda Hale on intuition and attention in infrastructure systems: to analyze information is hard and exhausting; the visual cortex processes rich visual information without effort; tools should be optimized for that ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- "Software must fit the human mind to be useful" ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- Main use: program design, "the phase many folks skip these days, but that I think is essential". Discuss the shape of the code (types, signatures, call stacks) before agents write it ([[raw/software-factories/web/humanlayer-show-me-skill]]). The link for "program design" goes to the "Why Software Factories Fail" text; see [[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]].
- Second use: explore a large diff after the fact, to find what to examine in review ([[raw/software-factories/web/humanlayer-show-me-skill]]).

### What is inside

The post lists nine forms ([[raw/software-factories/web/humanlayer-show-me-skill]]):

| Form | Use |
| --- | --- |
| Component trees | Frontend: components with the state hooks and module boundaries that matter |
| Call stacks | Orchestration, control flow, "any backend-shaped problem"; the shape came from Dillon Mulroy |
| Diagrams | Inline mermaid, where the chat interface supports it; state and sequence diagrams preferred |
| File layouts | A shallow file tree with one line of responsibility per entry; "where does this live", scope of a refactor |
| Pseudocode | Algorithmic work |
| Types and signatures | "The shape of the code before any of it exists" |
| Diff syntax | Changes to any of the above when most content is unchanged (component, call tree, file layout, control flow) |
| HTML mockups | Prototypes; "HTML has replaced figma for a lot of our prototyping work" |
| HTML diagrams | Explainers; HumanLayer lets the agent put HTML directly in its responses, or the file opens in a browser |

- On mermaid diagrams: "Sometimes they're still slop, but it's usually better than reading words" ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- A person named tanish wrote a tool that computes call stacks from the AST ([[raw/software-factories/web/humanlayer-show-me-skill]]).

### Credits in the post

- The post gives a "hat tip" to [[Matt Pocock]] "for the html explainers that are generated by his `/teach` skill - very good", under "other inspiration" ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- The post does not mention a `show-me` skill by Matt Pocock ([[raw/software-factories/web/humanlayer-show-me-skill]]). The [[Matt Pocock Skills]] repository has a `show-me` skill that credits Horthy and HumanLayer ([[2026-11-27 Matt Pocock Skills Repository]]).

## Entities

- [[Dex Horthy]]: author.
- [[HumanLayer]]: publisher; the skill is in `humanlayer/skills` and in the HumanLayer product.
- [[Matt Pocock]] and [[Matt Pocock Skills]]: the `/teach` skill is named as an inspiration.
- Dillon Mulroy (`@dillon_mulroy`): `/bro` skill and the call stack form. Inference: the same person as the `dmmulroy` account of [[2026-12-06 anti-slop Oxlint Rules README]], because the handles match.
- Passing mentions: Mario Zechner (pi), Connor (Replicas), Coda Hale, tanish, the models "claude" and "sol", Codex, Figma, mermaid.

## Concepts

- [[Agent Skills]]: the skill and its install path.
- [[12-Factor Factories]]: the practice "align visually" names this skill ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[Prototyping]]: HTML mockups in place of Figma.

## Notable Quotes

- "make your agent converse visually instead of in walls of prose." ([[raw/software-factories/web/humanlayer-show-me-skill]])
- "Just as an axe must fit the human hand to be useful, software must fit the human mind to be useful." ([[raw/software-factories/web/humanlayer-show-me-skill]])
- "You should be discussing the shape of the code (the types, the signatures, the call stacks) before agents get to work on writing it." ([[raw/software-factories/web/humanlayer-show-me-skill]])

## Open Questions

- The post gives no install count. The later talk says about 40,000 installs; its slide shows 37.3K installs and 5.7K GitHub stars for `humanlayer/skills`, with the same install command (11:16) ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- The talk describes the skill as "HTML mockups, tables and charts" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). The post puts text forms first (trees, call stacks, pseudocode, types, diffs) and calls them lighter and faster than HTML; it does not list tables or charts ([[raw/software-factories/web/humanlayer-show-me-skill]]).
- The post gives no measurement of the effect on review time or on rework ([[raw/software-factories/web/humanlayer-show-me-skill]]).
