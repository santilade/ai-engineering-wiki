---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]"]
related: ["[[Enterprise AI Adoption]]", "[[Decision Log]]", "[[Cognitive Debt]]", "[[Research Plan Implement]]", "[[Context Engineering]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Spec-Driven Development]]"]
supersedes: []
superseded_by: []
tags: [enterprise, org-design, software-factories]
aliases: [Velocity Sickness, What Happens When Your Whole Team Gets 10x Faster, Docs Not Chat]
---

A 20-minute AI Engineer World's Fair talk (2 July 2026, posted 9 August) by Matt Dailey, CEO and founder of Ref (ref.tools), on "velocity sickness": the stress of a sudden AI-driven output increase that yields output without impact, for individuals and whole teams. His fix is to separate a decision layer from the implementation layer and make a shared, durable document, not a chat, the unit of that work: the doc holds the state and the agent supplies the action ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).

Video: https://www.youtube.com/watch?v=Kz4QJmNrVXU

Ref sells a tool "built for the decision layer", so the argument points at the speaker's product; the talk gives no numbers.

## Key Points

### Four symptoms

- Slide: (1) too many PRs to merge (merge conflicts, the merge queue breaks down); (2) moving in too many directions (individually, too many agents to track; organizationally, engineers sprinting in different directions); (3) "declaring agent bankruptcy": a day with 12 terminals open, then next morning "walking into just a room of strangers", so you kill them and start over, doing the same work and spending the tokens twice; (4) critical decisions made by agents, the most important: an engineer who lets an agent make a critical decision is "[ceding] control of your code", and at company scale "you no longer own the product" (01:22–03:46) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).
- Velocity sickness: "the stress caused by sudden output increases thanks to AI"; it affects individuals or teams and results in output without impact, moving fast without the expected results (03:52–04:26) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).

![[raw/assets/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x/00-03-52.jpg]]

- The parable: a newsletter writer with an agent pipeline that amplifies their voice ("very much not slop") says they are "basically writing a book every week"; the audience is not reading a book a week. "Unread pages" versus "words that matter": products should connect with people (04:26–06:35) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).

![[raw/assets/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x/00-06-08.jpg]]

### How the work changed shape

- Before AI: plan, a long heads-down implementation, polish; the IDE was built for individual implementation. Now: plan, the agent implements ("arguably should not even be on this slide cuz it's not our human work anymore"), and polish, where you hold the result and ask whether it is what you wanted. Plan and polish are the creative, collaborative parts where engineers express craft (06:35–08:28) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).
- Planning is "exploratory, creative, collaborative" (slide): understanding the contours of a complex system and expressing taste about where it should go, work that a group of people owns together however team shapes change (08:00–09:12) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).
- This is a separate "decision layer"; the new skill is knowing which gear you are in and whether your tool fits it (09:12–09:56) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).

![[raw/assets/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x/00-07-28.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x/00-09-12.jpg]]

### Docs, not chat

- Slide "Docs, not chat": docs are "brain on, shared, durable, key decisions are clear"; chat is "brain off, isolated and ephemeral", a relic of building for implementation. Decisions made in a chat are not shared and vanish while the code survives, and agents nudge you to accept "the recommended option" without thinking (09:56–11:23) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).
- "Our work now is figure out what decisions matter and then make those decisions and then get out of the way while the agents fill in the rest." A lead facing misalignment would never say "let's all work in Slack DMs" (11:23–11:50) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).
- Not plan mode (still "a rich chat message" in an isolated, ephemeral session) and not full spec-driven development (which defines behaviours at the product level and is "a little far away from the engineering reality"), but something in between: the plan as a "portal to the software system" that pulls out the parts relevant to the decision, Tony Stark style (11:50–13:10) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]). See [[Research Plan Implement]].
- The conceptual flip is pulling out the state: "separate the agent as the action and the doc as the state", so agents are largely stateless, several can start from the same context, and the doc is where you do context engineering that the team can read (13:10–14:30) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]). See [[Context Engineering]].

![[raw/assets/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x/00-09-56.jpg]]

### What changes when teams do it

- First sign: people plan and do not implement the plan, which is prioritization; the shift is "from code velocity to idea velocity", exploring more of the idea maze instead of falling into "prototype gravity" down one path (14:30–15:54) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).
- Against the four symptoms: review moves earlier, so code review gets simpler because "the hardest part of any code review is … what actually matters here"; teams align on plans before anyone spends a day prototyping; agent bankruptcy disappears because the state is in the doc ("if you need to rebuild your human context, you just read the doc"); and "humans own the decisions" (15:54–17:29) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).
- Other benefits: easier parallel agents from shared context; a durable decision log agreed up front instead of an LLM summarizing sessions later and "maybe picking the wrong things"; and more collaboration: "the future of engineering is multiplayer" (17:29–18:43) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]). See [[Decision Log]].
- Three steps: think of the work as plan and polish and notice when one session drifts between them; treat the plan as a portal to the system; share a plan with a teammate before giving it to an agent (18:43–20:00) ([[raw/enterprise/ai-engineer/2026-08-09-velocity-sickness-what-happens-when-your-whole-team-gets-10x]]).

## Entities

- Ref (ref.tools; the speaker's company, no page; also a passing mention on [[2026-05-03 Context Is the New Code]]). Matt Dailey (no page, first source featuring him).

## Concepts

- [[Enterprise AI Adoption]] (hub: output without impact), [[Decision Log]] (decisions agreed up front), [[Cognitive Debt]] (agent bankruptcy, agents making critical decisions), [[Research Plan Implement]] (plans as shared docs, not plan mode), [[Context Engineering]] (the doc as state). Compare the multiplayer factory argument in [[2026-12-14 Multiplayer Software Factories]].

## Notable Quotes

- "The result is output without impact." (03:52)
- "Is your audience reading a book every week?" (05:21)
- "Separate the agent as the action and the doc as the state." (13:40)
- "You're shifting from code velocity to idea velocity." (15:01)

## Transcript Corrections

- 00:18 "Ref" kept as the company name (slide "ref.tools", description)
- 03:16 "seeding control" → "ceding control" (context)
- 11:50, 12:42 "spectrum and development" → "spec-driven development" (context; VOCABULARY.md)
- 16:54 "in the stock" → "in the doc" (context)

## Open Questions

- The talk offers no data on whether doc-centred planning reduces PR load or rework; the evidence is the speaker's observation of teams, and he sells such a tool.
- How this relates to spec-driven development is a matter of altitude in his framing (engineering decisions, not product behaviours); other sources treat specs as engineering documents too (see [[Spec-Driven Development]]).
