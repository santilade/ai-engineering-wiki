---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]"]
related: ["[[Linear]]", "[[Inner Loop and Outer Loop]]", "[[Context Engineering]]", "[[Issue Triage]]", "[[Code Review Agents]]", "[[Decision Log]]", "[[Encode Lessons in Structure]]", "[[Retrospective Loop]]", "[[Agent Instruction Files]]", "[[Agent Verification]]", "[[Taste]]", "[[METR Time Horizon]]", "[[poteto]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, code-review, issue-triage, linear]
---

A 21-minute talk by Tom Moor ([[Linear]]) at AI Engineer New York (14 October 2026, posted 9 November 2026). Code is no longer the bottleneck; the failure mode is losing product coherence, because coding agents read the code but not the intent, history, conventions, other work, ownership and risks behind it. Linear carries that context from intake to merge in four stages, each leaving context for the next: a triage agent that enriches issues, implementation with verification, a review agent that checks changes against past decisions, reverts and incidents, and a daily automation that distills merged-PR review feedback into AGENTS.md ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). Video: https://www.youtube.com/watch?v=Xw9utONfhIY

## Key Points

### Why context moves to the outer loop

- Timeline slide: 2021 GitHub Copilot (tab completion), 2022 ChatGPT, 2024 coding agents (early), 2025 Claude Code (mature), 2026 software factory ("orchestration is frontier"). Moor is unsure "factory" is the right word; Linear's co-founder gave a talk arguing against it (01:48–03:37) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]).
- Intelligence keeps getting cheaper (his chart: what cost $100 three years ago costs 5 cents) and task horizon is exponential (METR measured plus a projected 4–7 month doubling); he rejects the "free ride's over" claim. When fast agents run for hours or days, humans will not start and stop them, so context moves "out of that inner loop and largely into the outer loop" (03:44–05:46) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Inner Loop and Outer Loop]] and [[METR Time Horizon]].

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-04-42.jpg]]

- "Thousands of locally correct changes create an incoherent product." Great products come from "consistency, restraint, trade-offs, and lots of tiny decisions that reinforce one another" (06:04–06:57) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Taste]].
- What the agent misses (slide): intent (why this matters), history (why it works this way), conventions (how it should fit), other work (what else is changing), ownership (who decides trade-offs), risks (what this could break), e.g. a revert in this area two weeks ago (06:57–08:16) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Context Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-07-50.jpg]]

- Pipeline: "Intake → Implement → Review → Distill", "each stage leaves context for the next"; most of it runs in production at Linear and is available to customers, but "the principles apply broadly" (08:16–08:56) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]).

### Intake: the triage agent

- Ideas and bugs arrive from Zendesk, Slack, Teams, Gong, Twitter, the product team, the CEO and Datadog alerts into triage. The triage agent labels, assigns, groups into themes, closes duplicates, routes to people and teams, asks for input when needed, and investigates; the result stays on the issue: requester, customer value ("the third time they've requested this in a month"), stack traces, Datadog logs, internal IDs via MCP, related issues and their decisions (08:57–11:02) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Issue Triage]].
- Examples: it reproduced a bug where video captions kept turning on and found an automatic browser action mistaken for user intent, which was key to fixing it automatically; for a feature request it checked for regressions, found the customers asking and a likely starting point in the code (11:02–12:12) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]).

### Implement

- Small bugs are fixed automatically when the triage agent judges them small enough. Inputs: the enriched context, MCP access to org context, a verification skill, CI failures fed back to the agent. He calls implementation "kind of a solved problem today" given verification and CI feedback, and recommends [[poteto]]'s skills for generating a verification skill (12:16–13:40) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Agent Verification]].

### Review with product history

- Standard review bots (Codex, CodeRabbit, Greptile) take context from the code base and focus on logical correctness, and catch many bugs. Linear's review agent also gets: the original issue (base context, intent), product history (previous decisions, reverts, regressions, incidents in the area), related issues, other PRs in the stack (overlapping or conflicting work), the full agent session (explicit decisions), and ownership (who decides, where review coverage is missing, possibly a product lead or the CEO). The question becomes "is this the right change for the product?" (13:40–15:53) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-14-50.jpg]]

- Examples from recent weeks: (1) slow attachment downloads holding a DB transaction open, flagged as incident risk from related changes 6 and 7 months old, "and Codex did not find it"; (2) a PR re-adding iconography that had been dropped a year before and rejected several times; (3) workspace labels shown below team labels, against a previous revert and issue. "There's no place in the code that defines that." Comments go back to the coding agent (15:53–17:49) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Decision Log]].

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-17-10.jpg]]

- Linear built a review UI ("Review Guide") that walks a human through the change set and surfaces decisions and judgment calls (17:49–18:16) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]).

### Distill

- Rejected approaches and why, decisions recorded with the change, rationale available to the next agent. A daily Linear automation, "Learn from merged PR reviews" (owned by Moor), reviews PRs merged in `linear/linear-app` in the past 24 hours, extracts "durable, actionable lessons specifically supported by changes made in response to review" (not the whole diff, not unimplemented suggestions), compares them with the current AGENTS.md, records concise lessons with links to the PR, and compresses old learnings only with high confidence ("age or absence from recent reviews is not sufficient evidence"). AGENTS.md must not grow to "a million lines", so the prompt needs tuning (18:16–20:04) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]). See [[Encode Lessons in Structure]], [[Retrospective Loop]] and [[Agent Instruction Files]].

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-20-02.jpg]]

- Payoff: fewer changes that solve the wrong problem, builds on earlier decisions, conflicts caught at review, less rework and faster iteration; human judgment becomes context for the next loop. "Our judgment matters more as code gets cheaper" (20:04–21:02) ([[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]).

## Entities

- [[Linear]] (speaker's company), [[poteto]] (verification skills). Tom Moor: no page (single source).

## Concepts

- [[Inner Loop and Outer Loop]], [[Context Engineering]], [[Issue Triage]], [[Agent Verification]], [[Code Review Agents]], [[Decision Log]], [[Encode Lessons in Structure]], [[Retrospective Loop]], [[Agent Instruction Files]], [[Taste]], [[METR Time Horizon]].

## Notable Quotes

- "Thousands of locally correct changes create an incoherent product" (slide, 05:44).
- "Less about is this code correct and more about is this the right change for the product?" (15:43).
- "Our judgment matters more as code gets cheaper" (21:02).

## Transcript Corrections

- 09:28 "roots things" → "routes things"; "serves serves as decisions" → probably "surfaces questions" (context; Inference)
- 10:19 "slack stack traces" → "stack traces" (context)
- 13:22 "Lauren at XAI you would probably potato on Twitter" → "Lauren at xAI, you probably know as [poteto] on Twitter" (wiki page poteto; VOCABULARY.md)
- 13:50 "Code rabbit, reptile" → "CodeRabbit, Greptile" (wiki page Greptile; context)
- 19:00 "troll through" → "trawl through" (context)
- 04:31 "Pitch is great software" → Pitch, the presentation app (context)

## Open Questions

- Moor calls implementation "kind of a solved problem" given context, verification and CI feedback; several wiki sources treat implementation quality (slop) as the main open problem ([[2026-12-04 Fighting Slop Aviator]]). Inference: they agree that review and coherence are where the effort now goes.
- The cost chart ($100 to 5 cents over three years) and the 4–7 month horizon doubling are shown without sources on the slide.
- Linear's co-founder's talk against the word "factory" is mentioned but not identified or ingested.
