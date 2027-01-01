---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]"]
related: ["[[Enterprise AI Adoption]]", "[[Agent Verification]]", "[[Test-Driven Development]]", "[[Research Plan Implement]]", "[[AI Slop]]", "[[Code Review Agents]]", "[[Factory Metrics]]", "[[2026-11-20 How to Build an Agent That Builds the Culture]]", "[[2026-08-11 Agents Codebases and Teams]]"]
supersedes: []
superseded_by: []
tags: [enterprise, org-design, leadership, software-factories]
aliases: [How to Get Your Org to Adopt Coding Agents Without Shipping Garbage, Attention-Aware Communication, Figma Agent Adoption]
---

An 18-minute AI Engineer World's Fair talk (30 June 2026, AI-Native Enterprises leadership track, posted 28 August) by Eyal Blum, software engineer at Figma, on Figma's internal adoption of coding agents. Adoption runs in three acts (honeymoon, crash, real skill) and is uneven across teams that must still ship together; the costs are lost developer agency, skeptical best engineers carrying the burden, and bloated communication. His remedies: invest in verification first, plan instead of prompt, hand skeptics the roadmap, mark human against AI text, and meet people where they already work ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).

Video: https://www.youtube.com/watch?v=5Bn0xro2ol8

His one number, a 5x speed-up, is a personal self-reported estimate for one piece of work.

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-00-20.jpg]]

## Key Points

### Three acts, uneven adoption

- Slide "The journey": the honeymoon ("AI completes simple tasks 10x faster, and trust builds quickly"), the crash ("complex work fails, bad decisions slip through, and trust erodes"), the real skill ("with proper planning and verification, AI amplifies human judgment. Complex work is accelerated 2x–5x") (01:04–02:04) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).
- Uneven adoption and coexistence: some teams have transformed their workflows, others are in act one or lost confidence, and all must work together to ship (02:04–02:44) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-01-04.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-02-04.jpg]]

### Other friction points

- Reduced developer agency: engineers who took pride in writing code and flow now sit in a prompt cycle, waiting on output, and burn out (02:53–03:25) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).
- The best engineers adopt last: they hold the codebase together "with their mental duct tape", carry institutional context never written down, see every failure first, and become frustrated bottlenecks (03:25–04:08) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).
- Ineffective communication: design docs, Slack messages and emails are "three or four times as long", there are two or three times as many, and they say about as much; the markers of quality are harder to read (04:08–04:42) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-03-24.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-04-08.jpg]]

### Invest in verification

- The highest-value investment: give agents ways to validate their work and "left shift" validation from humans to agents; Playwright MCP, letting the agent explore the running app instead of a human, was "a big unlock" for many teams. When the agent finds something useful, encode it as a deterministic flow, which saves tokens and time and keeps the LLM for reasoning. Tip: have the agent write code red-green TDD style, since writing tests afterwards fits the test to the code (05:00–06:42) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]). See [[Agent Verification]] and [[Test-Driven Development]].
- The verification pyramid (slide): deterministic analysis at the base (linting, compiler, unit tests), agent review against encoded criteria such as architectural standards in the middle, and human review only at the top, for functionality and "this is the right thing to build" (06:42–07:34) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]). See [[Code Review Agents]].

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-05-00.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-07-34.jpg]]

### Plan over prompt

- Planning gives agency back: spend up to a week on a detailed plan, make every decision, iterate with teammates, then send it to the agent; this "restor[es] some of the joy" (07:34–08:38) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).
- "What makes a good plan" (slide): start with the "why" (an executive summary at the top prevents agent drift, and the agent must not change it); break it down (his size test: would he review the matching PR in one sitting, or need "a cup of coffee" first); each part can be validated independently, with a validation gate or acceptance criteria per phase so later phases do not build on unvalidated ones; then any loop or factory can implement it, one sub-agent per phase (08:38–10:36) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]). See [[Research Plan Implement]].
- He sees "diminishing return in trying to centralize everybody on one thing" as long as others can iterate with each person's workflow (10:36–10:58) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).
- His example: about 20 PRs of 10 to 100 lines from two plans: a week writing the plan and a week aligning with three other teams, then the agent implemented overnight; he counts six weeks of pre-AI coding against about one week including review, "where I got the 5x speed up" (self-reported) (10:58–11:44) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-08-38.jpg]]

### Skeptics own the roadmap

- Slide "Collect feedback from the skeptics": they are skeptical because they see where validation is lacking, so "their feedback is your roadmap to adoption"; put them in charge of making AI safe in the codebase rather than persuading them to use it, and they come along once the fixes make their own work easier (11:45–12:45) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-12-32.jpg]]

### Attention-aware communication

- Slide: attention is now the scarcest resource; build a comms culture where authors at least read anything they ask others to read (critical PR parts, newsletters, design docs); source clarity, distinguishing AI-generated from human-authored text "so people know where the author spent time and effort vs where the content is suspect" (12:55–13:38) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).
- His team's convention: every PR description opens with a hand-written line ("Eyal Says"), then the AI description ("AI Says") below, which readers should treat with more suspicion; the same in Slack and email (13:38–14:06) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]). See [[AI Slop]].
- The lesson came from a mistake: he sent a skeptical senior engineer an AI analysis of their PR comments without marking what he had written, and was told it was unexpectedly "sloppy"; he should have said what was his, what was the AI's, and that he needed their context to judge it (14:06–15:16) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-13-38.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping/00-15-26.jpg]]

### Meet people where they work

- Tagging an agent in a Slack thread with a colleague ("let's try to see if the agent can get it this time") and having it close the loop in the thread normalizes AI for everyday tasks, non-passive-aggressively, before any fancier automation; Figma is still working out cloud agents given its build-system dependencies (15:28–17:01) ([[raw/enterprise/ai-engineer/2026-08-28-how-to-get-your-org-to-adopt-coding-agents-without-shipping]]).

## Entities

- Figma (speaker's employer; no page, plain mentions elsewhere). Eyal Blum (no page, first source featuring him). Playwright MCP (plain mention).

## Concepts

- [[Enterprise AI Adoption]] (hub: skeptics, coexistence, communication), [[Agent Verification]] (left-shift validation), [[Test-Driven Development]] (red-green for agents), [[Code Review Agents]] (the verification pyramid), [[Research Plan Implement]] (plan over prompt), [[AI Slop]] (marking AI text), [[Factory Metrics]] (5x, self-reported).

## Notable Quotes

- "Their feedback is basically the road map of how to improve your agent interacting with the code base." (11:45)
- "In the age of AI, human attention is a scarce resource." (12:55)
- "It's not uncommon to spend a week writing a very detailed plan." (08:07)

## Transcript Corrections

- 00:01 "Alon Blum" → "Eyal Blum" (title, slide)
- 01:04 "our AI pal" [?]: unclear; not used
- 01:30 "a real scale" → "a real skill" (slide "The real skill")
- 03:25 "contacts", "institutional contact" → "context", "institutional context" (context)
- 03:25 "getting out of the burden" → probably "getting all of the burden" (Inference: context)
- 05:00 "Playwright and MCP" → "Playwright MCP" (VOCABULARY.md)
- 05:55 "your scale your agent" → "your agent" (context; false start)
- 09:21 "exception criteria" → "acceptance criteria" (context)
- 08:12 "flushing it out" → "fleshing it out" (context)
- 12:33 "Latin hour" [?]: possibly a named session; not used
- 16:36 "cloud agent", "bell system" → "cloud agents", "build system" (Inference: context)

## Open Questions

- "Diminishing return in trying to centralize everybody on one thing" (Figma) sits against Ramp's single shared agent and Amazon AGI Lab's shared setup ([[2026-11-20 How to Build an Agent That Builds the Culture]]; [[2026-08-11 Agents Codebases and Teams]]). See [[Enterprise AI Adoption#Open Questions]].
- The 2x–5x range on the slide and the personal 5x have no method; the "three or four times as long" communication claim is an impression.
