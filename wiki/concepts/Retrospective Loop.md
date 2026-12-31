---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]", "[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]", "[[raw/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear]]"]
related: ["[[Self-Improvement Loop]]", "[[Encode Lessons in Structure]]", "[[Trust Ladder]]", "[[Deterministic Agent Guardrails]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Agent Instruction Files]]", "[[Code Review Agents]]", "[[Error Analysis]]", "[[Memory Engineering]]", "[[Software Factory]]", "[[Gardening Loops]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[poteto]]", "[[Superpowers]]", "[[Shopify River]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[Matt Pocock]]", "[[12-Factor Factories]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Case Harness]]", "[[Nick Nisi]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Warp Skill Doctor]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[Kent C. Dodds]]", "[[Compound Engineering]]", "[[2026-08-20 The Era of Compound Engineering]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[2026-11-09 What Your Coding Agent Can't See in the Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, harness-engineering]
aliases: [Retro, Retrospective, Mining Transcripts, Session Retro]
---

Reading past agent sessions for moments of correction, classifying each lesson, and routing it to a durable home (lint or hook, skill, instruction file, gotcha) so the next run is better. Tools in [[Matt Pocock Skills]] and [[pstack]] propose changes and wait for a human to approve them.

## Explanation

- Routing: lint or hook for mechanical rules, skill for procedures, CLAUDE.md or a rule for facts, a gotchas section for one-offs; skills should shrink as models improve (Tan) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Mine your transcripts (Pocock's tip, endorsed by poteto): find where you corrected the agent and ask an agent to propose lint rules or skills ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Observed-failure bar: Pocock's `SCOPE.md` allows no skill edits for hypothetical failures and keeps `.out-of-scope/` records; Pocock cautions against auto-updating memory loops ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Superpowers]]' RED-first rule: "If the control doesn't exhibit the failure, there is nothing to fix" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Jesse Vincent mined 2,249 memory files and found "Only one or two needed real improvements" ([[2026-10-13 Modern AI Engineering Workbook]]).
- No tool turns transcripts into skills end to end; Claude Code `/run-skill-generator` is scoped to run recipes ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

### Pocock

- `retro` suggests environment changes, not code changes, in categories: navigation, automated checks, coding standards, global AGENTS.md, tool economy, no-ops, information access; presented most severe first ([[2026-11-27 Matt Pocock Skills Repository]]).
- It loads `writing-for-agents` on every run for that skill's definitions (no-op, good skill); it runs in the session it looks back on, before clearing; after a bug fix it asks what would have prevented the bug ([[2026-11-27 Matt Pocock Skills Repository]]).
- It only proposes; nothing changes until the user picks a candidate ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock's talk (September 2026) introduces `retro` as the way to "make your human review matter": "you're not just reviewing the code, you're reviewing the system that creates it", and "you never want to write the same comment twice". Input can be one agent session, a PR plus its session, or "all of the PRs that we've done over the last week, all of the reviews"; it suggests automated checks and coding-standards updates, and also checks navigation pointers (could an AGENTS.md pointer help?), tool economy (more token-efficient tools) and bloat (bloated steering files or skills). By doing human review "you're making the quality of the next human review higher" ([[2026-09-26 Fixing the PR Bottleneck]]).
- `chief-of-staff` runs retro on about one in five subagent sessions, failures first, and acts on the findings itself ([[2026-11-27 Matt Pocock Skills Repository]]).
- Software-factory retro task: triggered by a merged PR (throttled to one in ten), it reads the PR, ticket, reviews and run logs and proposes changes to the factory's own instructions as a PR ([[2026-11-27 Matt Pocock Skills Repository]]).

### pstack and poteto

- `/reflect` reads the transcript, keeps lessons that will hold in six months and change a future agent's work, sorts proposals into Accepted, Rejected and Backlog, and waits for approval; "One weird session is an anecdote, not a rule" ([[2026-11-26 pstack Repository Snapshot]]).
- `/correct` changes the repo so a mistake class cannot return; `/reflect` improves skills from one session ([[2026-11-26 pstack Repository Snapshot]]).
- `/automate-me` mines 2 to 4 weeks of transcripts in parallel slices; patterns seen in 2+ slices are high-confidence ([[2026-11-26 pstack Repository Snapshot]]).
- Bugbot triage reference accumulates learned dismissal patterns with confidence levels candidate, recurring and strong ([[2026-11-26 pstack Repository Snapshot]]).
- poteto's earlier brainmaxxing set: `ruminate` (extracts conversations from `~/.claude/projects/`), `reflect` (three reviewers, a synthesizer, a Backlog for structural fixes), `correct`, `automate-me`, `recall` ([[2026-10-13 Modern AI Engineering Workbook]]).

### Others

- [[Shopify River]]: patterns from 59,918 public sessions feed back into skills, prompts and AGENTS.md ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Case Harness|Case]] ([[Nick Nisi]]) ends every run with a retro agent that reads the run logs and the Claude and Codex JSONL transcripts for doom loops and parallel-tool patterns, then writes lessons into general or per-framework markdown memory files itself, so a broken TanStack Start `start.ts` is not repeated ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- [[Warp Skill Doctor]] ([[Warp]], Oct 2026) reads local Claude Code, Codex or Pi transcripts, grades them with scorer rubrics, and proposes skill diffs, each citing failed session IDs; the user applies them. Holmes also mentions teams that zip everyone's `.claude` folders into a shared S3 bucket to mine the whole team's sessions ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- Robinhood (Nov 2026): reviewers reply to the agent's verdict with agreement or disagreement and a reason; replies are collected daily and the on-call engineer updates the review rules by hand once a week. "Nothing retrains itself" ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]).
- Friction logs ([[Kent C. Dodds]], Nov 2026): after each shipped PR the agent is asked what made the work hard (flaky or slow tests, data seeding, too much context) and files friction issues; overnight an agent groups them and dispatches fixes, "where most of my PRs come from". An agent also filed an unrelated "Expires [object Object]" bug it noticed in passing ([[2026-12-02 Closing the Agentic Loop]]).
- [[Compound Engineering]] (Kieran Klaassen, June 2026): at least 50% of each unit of work goes to "what did I just decide? Codify it once"; `/ce-compound` stores the lesson as a solution document in the repo ([[2026-08-20 The Era of Compound Engineering]]).
- [[Cursor]] automations (April 2026): ask the agent to mine your chat history for repetitive tasks; "read merged PR comments" stores human review comments from every merged PR in memory; a continual-learning plugin turns corrections in transcripts into rules ([[2026-04-28 Building Your Own Software Factory Cursor]]).
- Same pattern at [[Linear]] and [[Cursor]] in 2026: a scheduled automation reads merged PRs' human review comments and turns them into agent guidance (Linear into AGENTS.md, Cursor into memory) ([[2026-11-09 What Your Coding Agent Can't See in the Code]]; [[2026-04-28 Building Your Own Software Factory Cursor]]).

## Related Ideas

- [[Self-Improvement Loop]] (Warp) automates the same idea at factory scale: agents cluster scorer failures across all runs and open PRs against the factory definition. The Retrospective Loop starts from human corrections in one session or a batch of transcripts and keeps a human choosing.
- [[Encode Lessons in Structure]] says the lesson should land in structure, not prose; [[Trust Ladder]] ranks the homes (architecture, then checks, then prose). A retro is how lessons are found; those pages say where they go.
- [[Error Analysis]] is the eval-side counterpart: read traces, cluster failures, then fix.
- [[Gardening Loops]] mine the codebase; retros mine the transcripts.
- [[Memory Engineering]]: Pocock's warning against auto-updating memory loops is the line between a retro and self-editing memory.

## Open Questions

- What `retro` reads: the talk says one session, a PR plus its session, or a week of PRs and reviews ([[2026-09-26 Fixing the PR Bottleneck]]); the 2026-11-27 snapshot says it runs in the session it looks back on, before clearing ([[2026-11-27 Matt Pocock Skills Repository]]). The talk names "bloat", which the snapshot's category list does not (Inference: it may fall under no-ops).
- Who applies the lesson: Pocock's `retro` and pstack's `/reflect` only propose, while `chief-of-staff` acts on findings itself ([[2026-11-27 Matt Pocock Skills Repository]]; [[2026-11-26 pstack Repository Snapshot]]).
- Case's retro writes memory without approval ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]), unlike Pocock's `retro` and pstack's `/reflect`, which only propose, and against Pocock's warning about auto-updating memory loops.
- The workbook says no tool turns transcripts into skills end to end ([[2026-10-13 Modern AI Engineering Workbook]]); Warp Skill Doctor goes from transcripts to proposed skill edits, including one new skill (`push-to-pr`), though a human still applies them ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
