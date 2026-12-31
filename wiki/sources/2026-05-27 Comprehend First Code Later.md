---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]"]
related: ["[[Code Explainers]]", "[[Cognitive Debt]]", "[[Research Plan Implement]]", "[[Agent Skills]]", "[[AI Slop]]", "[[Armin Ronacher]]", "[[Claude Code]]", "[[Code Review Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, comprehension, code-review]
---

A 17-minute sponsored talk by Priscila Andre de Oliveira, senior software engineer at Sentry, at AI Engineer Europe (posted 27 May 2026), titled on the slide "Comprehend First, Code Later". She had Claude classify 116 of her own Claude Code sessions: 67% were comprehension and 2% code generation. So she built a personal "catch me up" skill with six exploration modes, and adds an "understand what you found" step between research and planning ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]). Video: https://www.youtube.com/watch?v=li0SaBt9RDM

## Key Points

### The setting

- She has not written code by hand since December 2025, "only prompting", and calls herself an "agent manager" (01:12–02:11) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).
- Sentry's codebase: founded 2010, 15+ years of code, about 400 employees, 100k+ organizations depending on it, about 100 PRs merged a day, fair source with outside contributors, components and lint rules changing constantly; "I don't want to just ship slop code" (02:52–03:50, 06:41) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).
- Internal AI tools from a hackathon week: Abacus (tracks internal AI usage), Warden (a code review agent on PRs), Junior (a Slack bot that reads a bug thread and opens a fix PR), and an AI SDK testing repo her team asked her to contribute to by prompt only (03:51–05:42) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]). See [[Code Review Agents]].
- "Quality still matters": Sentry spent a three-month quality quarter removing `any` types, TODOs and unused feature flags (05:48–06:31) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-02-52.jpg]]

### Comprehension is the work

- Slide: "~70% of developer time is spent reading & navigating code" (Minelli, Mocci & Lanza, IEEE ICPC 2015). The agent may misunderstand what it explored, and you need your own understanding to steer it (07:36–08:37) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]). See [[Cognitive Debt]].
- "AI made me faster. But not how you think": tracing a regression with git blame commit by commit, or waiting a day for a colleague in another time zone to explain a product decision, now takes one prompt (08:37–09:38) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-07-36.jpg]]

- Her prompts kept repeating, so Claude analyzed her Claude Code history (Feb 13 to Mar 14, 2026 on the slide): 116 sessions, 929 prompts, 1,435 files read by AI, six categories (comprehension, modification, process, review, generation, other). 67% comprehension, 2% generation (09:38–10:33) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-10-08.jpg]]

### The "catch me up" skill

- `/catch-me-up` (`~/.claude/skills/catch-me-up/SKILL.md`), a personal local skill that sorts comprehension questions into six modes: architecture, convention, feature trace, syntax/API, testing ("how is this tested") and history ("why was this changed", "who changed this"). It has depth guardrails per mode (architecture: top level plus depth 2, 3–5 files), and outputs visual structure (diagrams, tables) because she is "a very visual person" (10:33–11:45) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]). See [[Agent Skills]] and [[Code Explainers]].

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-11-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-11-22.jpg]]

- Demo on the unfamiliar AI SDK testing repo, with Claude Opus: "I am a new contributor. Catch me up on how this repository works and clarify whether it simulates a Sentry envelope and intercepts it during tests." The answer gave the core flow (test definition → template → runner → real SDK sends envelopes to a local collector → validator) and "No — it intercepts real ones" (12:15–13:40) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).
- She also uses it to review a colleague's PR when she has "a lot of context, but not enough to approve" (13:40) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-13-40.jpg]]

### Understand before you plan

- Jake Nations' "Vibe Coding Our Way to Disaster" (drawing on Rich Hickey's "Simple Made Easy") proposes research, planning, implementation. Her workflow inserts "Understand what you found: make sure I actually get it, not just read it" after research: "the agent can research, but you need to actually understand what it found", to steer it before it plans (14:04–14:50) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]). See [[Research Plan Implement]].
- "The bottleneck was never typing": she quotes [[Armin Ronacher]] ("The Final Bottleneck"): "When more and more people tell me they no longer know what code is in their own codebase, I feel like something is very wrong here" (14:50–15:26) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-14-04.jpg]]

- Takeaways: in a large codebase the biggest unlock "isn't generation. It's comprehension"; track your own usage; AI is "the teammate who never gets tired of your questions"; "align your mental model before you prompt", and don't ship slop into "the code base that pays your salary" (15:26–16:18) ([[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]). See [[AI Slop]].

## Entities

- [[Armin Ronacher]]: quoted ("The Final Bottleneck"); a former Sentry engineer, creator of Flask.
- [[Claude Code]]: the tool whose session history she analyzed and where the skill lives.
- Sentry, Priscila Andre de Oliveira, Jake Nations, Rich Hickey, Warden, Junior, Abacus, Verdaccio: plain mentions (single source).

## Concepts

- [[Code Explainers]] (comprehension on demand), [[Cognitive Debt]], [[Research Plan Implement]] (the added "understand" step), [[Agent Skills]] (a personal skill born of repeated prompts), [[AI Slop]], [[Code Review Agents]] (Warden).

## Notable Quotes

- "The biggest unlock from AI in a large code base isn't generation. It's comprehension" (15:26).
- "The agent can research, but you need to actually understand what it found" (slide, 14:04).
- "Align your mental model before you prompt" (16:06).

## Transcript Corrections

- 00:14 "this queue I use the most" → "the skill I use the most" (title)
- 00:26 "Priscilla" → "Priscila" (title)
- 01:22 "Dominik Dorfmeister" kept as heard (no slide)
- 09:38 "let Claude analyze my cache" → "my Claude Code history" (slide "I analyzed my Claude Code history")
- 12:49 "I am using cloud as you can see opus" → "Claude ... Opus" (context)
- 14:04 "Jack Nation's" → "Jake Nations'" (slide)
- 14:04 "even cloud code has this planning mode" → "Claude Code" (context)
- 16:18 "Ship keynote code" [?]: closing phrase unclear; the slide is not legible

## Open Questions

- The 67% / 2% split is one engineer's month of sessions, classified by Claude; no check of the classifier is shown.
- "Ship keynote code" [?] is unclear.
