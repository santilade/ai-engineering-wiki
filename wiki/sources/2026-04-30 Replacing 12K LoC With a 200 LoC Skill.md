---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]"]
related: ["[[Cursor]]", "[[Worktree Isolation]]", "[[Agent Skills]]", "[[Multi-Agent Systems]]", "[[Skill Evals]]", "[[Braintrust]]", "[[Deterministic Agent Guardrails]]", "[[Agent Sandboxing]]", "[[2026-09-14 Agents Without Code]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, worktrees, cursor, skill-evals]
---

A 19-minute talk by David Gomes ([[Cursor]]) at AI Engineer Europe 2026 (posted 30 April 2026). Cursor deleted its hard-coded git-worktree and best-of-N feature (the PR shows 151 files, +2,142 / −15,328 lines) and rebuilt it from two existing primitives, [[Agent Skills]] and subagents, as about 200 lines of markdown. Gains: less code, worktrees mid-chat, multi-repo support, better judging. Losses: the agent is no longer physically confined to its worktree, it feels slower and is harder to discover. Fixes in progress: evals and RL; and Cursor 3.0 brings back a native worktree implementation in the new Agent Window ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]). Video: https://www.youtube.com/watch?v=WE_Gnowy3uw

## Key Points

### The old feature

- Git worktrees are separate checkouts that let agents work in parallel without interfering; in Cursor an agent runs on its own worktree, its commands and lints are scoped to it, and "open a PR" opens one from that worktree. Best-of-N gives the same prompt to several models at once and lets you compare, including visual previews of front-end changes; shipped around October 2025 with Cursor 2.0 (00:59–03:10) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]). See [[Worktree Isolation]].
- The code had to cover: UI/UX for worktree creation and management, agent-loop and tool-call worktree scoping (agents "could not escape"), setup-script execution, best-of-N judging (a judge model puts a thumbs-up on the best implementation), harness changes and system reminders to keep the agent on track, and cleanup because users spin up hundreds of worktrees and fill their disks (03:10–04:15) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).

![[raw/assets/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor/00-04-58.jpg]]

### The new implementation

- All of it was struck through except worktree cleanup, replaced by a "~200 LoC skill"; Gomes says about 15,000 lines were deleted and the result is "almost as good as the previous one" (04:18–04:54) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).
- Two primitives: skills and subagents, both existing Cursor features. The `/worktree` skill tells the model how to create a worktree, run the user's setup scripts and stay on that checkout. The `/best-of-n` skill (about 40 lines, against "maybe 4,000 lines of code" before) tells the parent agent to create one subagent per model, each in its own worktree, wait for all, then compare, grade and criticize the results in a table (05:32–07:13) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]). See [[Multi-Agent Systems]].
- Considerations written into the skill: cross-platform instructions (Windows vs Linux and macOS), per-worktree setup scripts, and, hardest, "staying on the worktree, and never modifying the primary checkout", done "with some aggressive prompting" (07:20–07:58) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).

![[raw/assets/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor/00-07-20.jpg]]

- Commands: `/worktree`, `/best-of-n`, `/apply-worktree` (bring changes into the primary checkout) and `/delete-worktree`. They are technically commands, not skills, but load into context only when invoked, like skills; they are commands so the prompts live on Cursor's servers and can be iterated without a client update (07:58–08:56) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).
- Demo: one task to Kimi, Grok, Composer, GPT and Opus; five subagents, each with its own worktree and context; the parent compares the submissions ("these two did basically the same thing") and can merge the parts the user likes from different models (08:56–09:58) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).

![[raw/assets/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor/00-09-36.jpg]]

### Pros and cons

- Pros (slide): far less code to maintain and a less polluted prompt UI, for an advanced feature used by a minority of power users; switch into a worktree halfway through a chat; works with multi-repo workspaces (two repos, two worktrees, two PRs; the old feature was disabled there); the parent judges best-of-N with much more context; the user can ask it to stitch pieces from different subagents (09:58–12:15) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).
- Cons (slide, with mixed user feedback on Cursor's forum): (1) the agent is sometimes hard to keep in the right directory over long sessions; before "it was physically impossible" to touch files outside the worktree, "now we're trusting the model... it's a bit vibes-based", and weaker models "go a bit haywire"; (2) it feels slower because the user watches the agent create the worktree; (3) harder to find, since the local/cloud/worktree drop-down is gone, which Cursor accepts for a power-user feature (12:15–14:14) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]). See [[Deterministic Agent Guardrails]] and [[Agent Sandboxing]].

![[raw/assets/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor/00-12-22.jpg]]

### Making the skill better: evals and RL

- RL: Composer 2's many thousands of RL tasks contained none in this worktree environment; Cursor is adding them so later Composer versions handle it, and shares feedback with other labs (14:17–15:18) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).
- Evals, built with [[Braintrust]] by prompting an agent ("you don't have to know almost anything about evals"): start an agent in a worktree with the headless Cursor CLI, then two scorers: files were actually modified in the worktree, and no files changed in the primary checkout (`git status --porcelain`) (15:18–16:22) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]). See [[Skill Evals]].
- Results (chart, N=20+ per model, "we have yet to make these evals much more complicated"; no long sessions yet): claude-4.5-haiku wrote the proof file in the worktree 40% of the time (root checkout unchanged 100%); composer-2 100/100; grok-4-20 95/95; kimi-k2.5 100/100. Gomes: Haiku "will very often deviate and start working in the primary checkout". Next: harder evals, prompt fixes from the patterns, better system reminders (16:22–17:05) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).

![[raw/assets/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor/00-16-28.jpg]]

### What next

- A "small step back": a more native, "not so much agentic" worktree implementation in the new Agent Window of Cursor 3.0, possibly with several agents on one worktree ("stay tuned for Cursor 3.1"), because the people who parallelize locally are the ones who use that agent-first UI; the skills stay for the traditional editor. Cursor is also prototyping local parallelism without git worktrees, which are slow to create, use disk space and only work in git repos (17:05–18:52) ([[raw/software-factories/ai-engineer/2026-04-30-replacing-12k-loc-with-a-200-loc-skill-david-gomes-cursor]]).

## Entities

- [[Cursor]] (speaker's company); [[Braintrust]] (eval tooling). David Gomes: no page (single source).

## Concepts

- [[Worktree Isolation]], [[Agent Skills]] (markdown as product code), [[Multi-Agent Systems]] (subagents per model), [[Skill Evals]] (scorers on the file system), [[Deterministic Agent Guardrails]] (what was lost), [[Agent Sandboxing]].

## Notable Quotes

- "Markdown is basically the new code" (00:20).
- "It was physically impossible for it to do so. Now, we're trusting the model" (12:46).

## Transcript Corrections

- 02:24 "best of 10", 06:16 "best event", 07:58 and 08:56 "passive end" → "best-of-N" / `/best-of-n` (slides "Best of N judging", Pros slide; context)
- 07:58–09:24 "word tree" → "worktree" (slides; VOCABULARY.md)
- 10:28 "paralyzing" → "parallelizing" (context)
- 00:20 "As Deja has already sort of previewed" → unclear, probably the host's introduction; not compiled.

## Open Questions

- Line counts differ: title "12K LoC", speech "around 15,000 lines", PR badge on the slide −15,328 / +2,142 across 151 files. [[Philipp Schmid]]'s relay gives "12,000–15,000 lines of TypeScript" ([[2026-09-14 Agents Without Code]]). Consistent within range.
- Schmid presents the rewrite as model-driven code replacing hard-coded orchestration ([[2026-09-14 Agents Without Code]]); Gomes's own account adds that Cursor 3.0 is bringing back a native, less agentic worktree implementation for the Agent Window and that confinement is now "vibes-based". The talk is a partial retreat as well as a deletion.
- The eval covers short sessions only; Gomes says drift happens in long ones, so the 95–100% numbers may overstate reliability.
