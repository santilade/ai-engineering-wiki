---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]"]
related: ["[[Greptile]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Code Review Agents]]", "[[Suraj Gupta]]", "[[Agentic Search]]", "[[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]", "[[Factory Metrics]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, people]
aliases: [Daksh]
---

Daksh Gupta is a co-founder of [[Greptile]], an AI code review and testing company. At AI Engineer New York (October 2026) he explained how to build your own code review agent ([[2026-10-26 How to Build an AI Code Review Agent]]).

## Details

- His recipe: start from a sandbox, a model-independent open-source harness and a PR webhook, then fix its failures with bug-type prompts that skip nitpicks, a dataset of historical incident PRs, model inversion, codebase context and a living wiki, end-to-end testing with computer use, and cheaper models for most subtasks ([[2026-10-26 How to Build an AI Code Review Agent]]).
- Earlier in 2026 he gave an AI Engineer talk in San Francisco on how coding agents fail, which found that Claude and GPT models make different kinds of bugs (Claude about three times more off-by-one errors; GPT more auth bypasses). That talk is not in the wiki ([[2026-10-26 How to Build an AI Code Review Agent]]).
- Positions: grep is not a solution to codebase context ("grep is extremely imprecise" and expensive); "end to end QA is nearly solved" by current vision models; a reviewer "can't tell you about the absence of bugs", so you need a dataset to know whether a change made it worse ([[2026-10-26 How to Build an AI Code Review Agent]]).
- World's Fair 2026 (San Francisco, June): from over a million Greptile-reviewed PRs a month, more than a quarter are largely or fully agent-written (under 1% a year earlier), and on revert rate, P0/P1/P2 counts and review rounds they fall in the human range; failure types differ by agent (Claude about 1.5x human SQL injection, Devin about half the auth bypasses) ([[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]).

## Relationships

- Co-founder of [[Greptile]]. See [[Code Review Agents]] for how his advice compares with [[Matt Pocock]]'s and [[Laurie Voss]]'s.
- Not the same person as [[Suraj Gupta]] ([[Warp]]), who spoke at the AI Engineer World's Fair in July 2026 ([[2026-09-27 Building Self-Improving Agent Software Factories]]).
- See also: [[Agentic Search]].
- Inference: the "earlier AI Engineer talk in San Francisco" mentioned above is probably the June 2026 World's Fair talk now in the wiki ([[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]); its failure-mode figures differ from the October summary (see Open Questions).

## Open Questions

- The October 2026 talk recalls the San Francisco findings as Claude about three times more off-by-one errors and GPT more auth bypasses ([[2026-10-26 How to Build an AI Code Review Agent]]); the June 2026 talk says Claude 1.5x SQL injection and Devin half the auth bypasses, with N+1 queries most common from Cursor ([[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]). Same chart or different findings is unclear.
