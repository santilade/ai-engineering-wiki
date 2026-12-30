---
type: entity
created: 2026-12-29
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]"]
related: ["[[Tessl]]", "[[Concurrent Delivery]]", "[[Merge Queue]]", "[[Agent Conflict Resolution]]", "[[Software Factory]]", "[[Decision Log]]", "[[One-Way and Two-Way Doors]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Theory of Constraints]]", "[[Sandbox Persistence]]", "[[2026-07-13 From Fork to Fleet]]", "[[Dru Knox]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[2026-05-03 Context Is the New Code]]", "[[Context Development Lifecycle]]", "[[Context Engineering]]", "[[Skill Evals]]", "[[Agentic Control Loops]]", "[[Agent Sandboxing]]", "[[Factory Metrics]]", "[[Context Graphs]]", "[[Worktree Isolation]]", "[[Issue Triage]]", "[[Code Review Agents]]", "[[Domain-Driven Design]]", "[[Agent Skills]]", "[[Feedback Loops]]", "[[Dark Factory]]", "[[Human-in-the-Loop]]", "[[Gardening Loops]]", "[[2026-04-26 Collaborative AI Engineering]]", "[[Maggie Appleton]]", "[[GitHub Ace]]", "[[Databricks]]", "[[Eval Datasets]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, devops]
aliases: [Debois, jedi.be]
---

Patrick Debois works remotely for [[Tessl]] and speaks on how context and software factories change agent work: in May 2026 on context as code ([[2026-05-03 Context Is the New Code]]), in November 2026 on how software factories change when a whole team shares them. He frames agent factories as the next step after continuous delivery and DevOps, and collects what teams are trying at concurrent.cd ([[2026-12-14 Multiplayer Software Factories]]).

## Details

- Gave the talk "Multiplayer Software Factories" at the AI Engineer Code Summit (10 Nov 2026), on [[Concurrent Delivery]]: many writers, people and agents, sharing one main and one board ([[2026-12-14 Multiplayer Software Factories]]).
- Comes from DevOps: he opens with "the history of DevOps", and says that when asked about the future of DevOps he answers that he first needs to know how dev evolves, which meant leaving "my DevOps buddies" for a while ([[2026-12-14 Multiplayer Software Factories]]).
- Runs concurrent.cd, a site that documents the ways people work with concurrent agents and holds "every source and quote" from the talk; his blog is jedi.be ([[2026-12-14 Multiplayer Software Factories]]).
- Wrote a Tessl blog post cited on his risk slide, titled in the slide URL as "review isn't the bottleneck, risk is" (partly hidden on screen) ([[2026-12-14 Multiplayer Software Factories]]).
- Views he argues: conflict is routine and must be designed for; "Rerun, don't resolve"; check merges for intent by checking what agents read; spend human review on risk, not on every line; full automation to production "could be suicide for your business"; a factory needs a platform team and a budget ([[2026-12-14 Multiplayer Software Factories]]).
- Sends the slides only to people who DM feedback on LinkedIn (linkedin.com/in/patrickdebois) ([[2026-12-14 Multiplayer Software Factories]]).

- Earlier talk: "Context Is the New Code" opened the architect track at AI Engineer Europe, London (posted 3 May 2026). He presented the [[Context Development Lifecycle]] (generate, evaluate, distribute, observe), framed by his own history: in 2009 he asked "what if ops looked more like dev?", and now asks what a development lifecycle for context looks like ([[2026-05-03 Context Is the New Code]]).
- Views in that talk: "context is the new code"; context needs tests ("you change two lines in your [CLAUDE.md]. Do you know the impact?"), run 5+ times against error budgets; skills are becoming the package format, with "dependency hell" to come; "99.9 [percent] ... of the skills is crap"; agent logs, PR comments and production failures are feedback on context; a "context filter" should screen loaded context like a web application firewall ([[2026-05-03 Context Is the New Code]]).
- Curates the content of AI DevCon (London, 1–2 June 2026) and voice-codes because he is "way more elaborate" speaking than typing ([[2026-05-03 Context Is the New Code]]).

## Relationships

- Works for [[Tessl]], from remote, while engineering sits in London ([[2026-12-14 Multiplayer Software Factories]]).
- Cites John Cutler for the single-player, shared and multiplayer levels ([[2026-12-14 Multiplayer Software Factories]]).
- Colleague of [[Dru Knox]], Tessl's head of product and design, whose July 2026 talk describes Tessl's issue-to-sandboxed-agent-to-PR control plane and its product ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
- [[Maggie Appleton]]'s [[GitHub Ace]] (April 2026) is a product take on his multiplayer level; an audience member at his talk named "Ace" as similar ([[2026-04-26 Collaborative AI Engineering]]; [[2026-12-14 Multiplayer Software Factories]]).

## Open Questions

- His role at Tessl is not stated in the talk.
