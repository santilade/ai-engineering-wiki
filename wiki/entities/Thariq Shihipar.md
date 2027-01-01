---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]"]
related: ["[[Anthropic]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Bash Is All You Need]]", "[[Agentic Search]]", "[[Loop Engineering]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Agent Skills]]", "[[Harness Engineering]]", "[[Tool Engineering]]", "[[Code Mode]]", "[[Context Compaction]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Lethal Trifecta]]", "[[Multi-Agent Systems]]", "[[Agent Verification]]", "[[Progressive Disclosure]]", "[[Deterministic Agent Guardrails]]", "[[One-Way and Two-Way Doors]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Agent Instruction Files]]", "[[Prototyping]]", "[[Code Review Agents]]", "[[Bitter Lesson]]", "[[Error Analysis]]", "[[Lydia Hallie]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2026-07-06 Field Guide to Fable]]", "[[Fable]]", "[[Capability Overhang]]", "[[Finding Your Unknowns]]", "[[Grilling]]", "[[Decision Log]]", "[[Code Explainers]]", "[[Computer Use]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[Human-in-the-Loop]]", "[[Prompt Engineering]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, anthropic, product]
aliases: [Thariq, trq212, "@trq212"]
---

Thariq Shihipar is a member of technical staff at [[Anthropic]] who works on [[Claude Code]] and the [[Claude Agent SDK]] ([[2026-07-06 Field Guide to Fable]]). He teaches the "Anthropic way to build agents": bash and the file system over bespoke tools, agents that gather their own context, and verification wherever rules allow ([[2026-01-05 Claude Agent SDK Workshop]]).

## Details

- Gave the "Claude Agent SDK [Full Workshop]" posted by AI Engineer on 2026-01-05, a two-hour session of theory, Q&A and a Pokémon prototyping demo ([[2026-01-05 Claude Agent SDK Workshop]]).
- His "stick": "Bash is all you need"; he says he discovered how much bash makes [[Claude Code]] good only after joining Anthropic. See [[Bash Is All You Need]] ([[2026-01-05 Claude Agent SDK Workshop]]).
- Says he has built "a ton of spreadsheet agents" before, and came up in web development with jQuery and Backbone, which frames his "React of agent frameworks" analogy for the SDK ([[2026-01-05 Claude Agent SDK Workshop]]).
- Working habits he describes: he rewrites his agent code about every six months, clears Claude Code's context instead of compacting ("I've ... almost never done a compact"), no longer types git commands himself, saves every tool result to a file and returns the path, and prototypes in Bun ([[2026-01-05 Claude Agent SDK Workshop]]).
- Tweets "mostly about Agent SDK stuff" as trq212 on X (x.com/trq212) ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Jediah Katz]] cites him as one of the voices saying the harness was dead: Thariq talked about killing much of [[Claude Code]]'s system prompt ([[2026-10-19 Is the Agent Harness Dead]]). The original post is not ingested.
- Gave "A Field Guide to Fable" at the AI Engineer World's Fair (posted 2026-07-06) on the day [[Fable]] began rolling out: [[Capability Overhang]] ("Claude gets smarter in spiky ways"), [[Finding Your Unknowns]] (the map is not the territory; blind spot passes, interviews, references, implementation notes, quizzes), the grief of no longer coding by hand, and "being unreasonable" ("Good, fast, cheap. Now it's pick three") ([[2026-07-06 Field Guide to Fable]]).
- In that talk he reports that Claude Code removed 80% of its system prompt for the newest models, and that he built AskUserQuestion when he joined Claude Code. This is the source behind [[Jediah Katz]]'s later mention ([[2026-07-06 Field Guide to Fable]]).
- He ran a roughly 30-person YC startup (about 12 engineers) from 2019 to 2024 before Anthropic ([[2026-07-06 Field Guide to Fable]]).

- [[Paul Bakaus]] (June 2026) cites "[Thariq]'s" blog post on HTML as a better way than markdown for agents to communicate, and renders `DESIGN.md` as HTML in [[Impeccable]]'s live mode. Inference: this Thariq; the post is not ingested ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- [[Kent C. Dodds]] (Nov 2026) quotes Thariq on X: eventually "we won't even need AI review of implementations because it will always get it right the first time" ([[2026-12-02 Closing the Agentic Loop]]).
- His "be unreasonable" advice was picked up by Mike Krieger as a product principle: teach users to ask for more ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

## Relationships

- Works at [[Anthropic]], on the [[Claude Agent SDK]], which is built on [[Claude Code]] ([[2026-01-05 Claude Agent SDK Workshop]]).
- Credits a colleague, Adam Wolff (Inference: name heard as "Adam Wolfe"), with the bash tool's handling of parallel subagents ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Lydia Hallie]], also at Anthropic, works on developer relations for [[Claude Code]] ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- See also: [[Human-in-the-Loop]], [[Prompt Engineering]].

## Open Questions

- His exact title and team are not stated in the workshop; the July 2026 talk's lower third gives "Member of Technical Staff, Anthropic" and he says he works on Claude Code ([[2026-07-06 Field Guide to Fable]]).
