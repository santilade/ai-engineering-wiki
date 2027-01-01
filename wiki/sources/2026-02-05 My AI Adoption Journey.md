---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]"]
related: ["[[Mitchell Hashimoto]]", "[[Harness Engineering]]", "[[Encode Lessons in Structure]]", "[[Agent Verification]]", "[[Agent Instruction Files]]", "[[Loop Engineering]]", "[[Claude Code]]", "[[Codex]]", "[[Ralph Loop]]", "[[Feedback Loops]]", "[[Amp]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, ai-adoption, agents]
---

Personal blog post by Mitchell Hashimoto (2026-02-05) describing six steps of adopting AI coding agents, from dropping the chatbot to "harness engineering" and always having an agent running ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).

## Key Points

- Adopting a meaningful tool goes through inefficiency, adequacy, then workflow-altering discovery; the post aims to be measured, non-hyped and was written by hand ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).

### The six steps
1. Drop the chatbot: chat has limited utility for coding, especially brownfield; use an agent, an LLM that can chat and invoke external behavior in a loop ([[Loop Engineering|Agent Loop]]), at minimum read files, run programs and make HTTP requests ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
2. Reproduce your own work: [[Claude Code]] did not impress at first, so Hashimoto redid their own manual commits with an agent. Lessons: split sessions into clear tasks; separate planning from execution for vague requests; give the agent a way to verify its work ([[Agent Verification]]) so it fixes its own mistakes; know when not to use an agent ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
3. End-of-day agents: the last 30 minutes of the day start agents for deep research, parallel exploration of vague ideas, and issue/PR triage (reports only, no agent replies); they usually finished in under half an hour; no all-night loops; result: a "warm start" next morning ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
4. Outsource the slam dunks: delegate tasks the agent will almost certainly solve, one at a time in the background, during deep work; turn off agent notifications so the human controls context switches; manual work on other tasks counters skill-formation loss ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
5. Engineer the harness: agents are more efficient when right the first time; the surest way is fast, high-quality tools that automatically tell the agent when it is wrong ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
6. Always have an agent running: if none runs, ask whether one could do something useful; Hashimoto prefers slower, thoughtful models (Amp's deep mode, which Hashimoto says is basically GPT-5.2-Codex) that may take 30+ minutes for small changes; Hashimoto runs one agent, not many, a background agent about 10-20% of a working day, and only for truly helpful tasks ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).

### Harness engineering ([[Harness Engineering]])
- Hashimoto calls it "harness engineering": whenever an agent makes a mistake, engineer a solution so it never makes that mistake again ([[Encode Lessons in Structure]]); Hashimoto is unsure the term is industry-accepted ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
- Form 1, better implicit prompting: update AGENTS.md ([[Agent Instruction Files]]) for simple repeated errors (wrong commands, wrong APIs); in Ghostty each line answers one bad agent behavior and almost completely resolved them ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
- Form 2, programmed tools: scripts for screenshots, filtered tests, etc., usually paired with an AGENTS.md change so the agent knows they exist ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).
- The aim is both to prevent repeated Bad Things and to let agents verify they are doing a Good Thing ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).

### Stance
- Hashimoto succeeds with AI tooling, does not care whether AI is here to stay, expects to find the post naive later, has no financial stake in AI companies, and worries about skill formation in juniors ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).

## Entities

- [[Mitchell Hashimoto]], [[Claude Code]]; Ghostty and Amp in passing ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).

## Concepts

- [[Harness Engineering]], [[Encode Lessons in Structure]], [[Agent Verification]], [[Agent Instruction Files]], [[Loop Engineering|Agent Loop]] ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]).

## Notable Quotes

- "If you give an agent a way to verify its work, it more often than not fixes its own mistakes and prevents regressions." ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]])
- "Don't let the agent notify you." ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]])
- "It is the idea that anytime you find an agent makes a mistake, you take the time to engineer a solution such that the agent never makes that mistake again." ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]])
- "I don't want to run agents for the sake of running agents." ([[raw/software-factories/web/hashimoto-my-ai-adoption-journey]])
