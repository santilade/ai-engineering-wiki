---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]"]
related: ["[[Memory Engineering]]", "[[Context Graphs]]", "[[Harness Engineering]]", "[[Context Engineering]]", "[[Claude Code]]", "[[Codex]]", "[[Decision Log]]"]
supersedes: []
superseded_by: []
tags: [software-factories, memory, agent-harness, multi-repo, vendor]
---

A 20-minute recorded talk by Victor Savkin, creator of Nx, for AI Engineer World's Fair 2026 (June 2026; posted 26 June 2026). Coding agents are like a genius (John Carmack in his prime) who sees only a thousandth of the codebase and forgets everything between conversations: constrained in space (one repo at a time) and time (no episodic memory), so the human re-explains and becomes the memory. Polygraph, Nx's agent-agnostic "meta harness", builds a dependency graph across an organization's repos, runs one agent per repo in a shared session, treats their CI as one, and captures every session (intent, repos, PRs, CI, agent traces) so it can be resumed, shared and searched ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]). Video: https://www.youtube.com/watch?v=jVjt-2g8NMY. Vendor talk and demo.

## Key Points

### The cost of re-explanation

- Example: four repos (UI library, module 1, module 2, platform). Changing a button and propagating it took seven explanations of one change: the original intent, re-explaining it in module 1, going back to UI to explain the change and the incompatibility, re-explaining the fix in module 1 and module 2, explaining how it fits in the platform, and a week later explaining the original change again to fix a production bug in the UI. Each box can be a different person (00:57–02:49) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-02-48.jpg]]

### Space and time

- Space, repo boundaries: reads stop at the repo edge, so without a model of how repos fit together the agent leans on the human for research, cannot align code with the rest of the system, and cannot see standards that live in other repos; writes stop at the repo edge, so it cannot validate downstream (module 1's CI should have failed), cannot update consumers although it knows exactly what changed, and cannot refactor everywhere: "changing something across 20 repos means re-explaining things 20 times", in developer time and tokens (02:58–04:28) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-03-38.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-04-28.jpg]]

- Time, amnesia: "The agent has no episodic memory. Every session is a blank slate. And the human ... becomes the memory" (04:28) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]). See [[Memory Engineering]].
- The graph of the work: a repo graph (the artifacts an organization produces plus the open-source repos it depends on, maybe a thousand owned and tens of thousands open source) under a session graph (all agent conversations and the decisions in them). "This is what the agent should see"; it actually sees one session and a small slice of code. Imagine an agent that sees one file and five messages back (04:46–06:18) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]). See [[Context Graphs]].

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-05-24.jpg]]

### Polygraph

- The synthetic monorepo: analyze every repo a GitHub user can reach (his own graph has about 300 owned repos plus thousands of open-source dependencies), extracting what each project produces and consumes (packages, APIs) into a unified dependency graph without changing any repo, and give the agent "an illusion of one big code base" it can read and write anywhere (06:32–07:44) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]). See [[Harness Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-06-46.jpg]]

- A session brings in the relevant repos: clones them, installs dependencies, starts an agent per repo and wires them together. Writing is the hard part: ten repos means ten PRs and ten CI runs, so Polygraph "treats all the CI as one vector": if module 1 fails, it works out whether module 1 needs a patch or the UI change itself is incompatible (07:44–09:20) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).
- Fixing amnesia with the same machinery (slide): capture intent, repos, pull requests, CI statuses and all agent traces; analyze how sessions relate; restore that state on any machine or reference it from anywhere: "an agent with eidetic memory of the entire organization" that "remembers every session by every developer" (09:20–10:26) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-09-52.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-10-02.jpg]]

### Demo

- Start a session from the CLI, pick repos (a backend and a frontend), name it, pick any installed agent (Claude here); the agent plans and implements a change across both repos and opens linked draft PRs; the session page shows a cross-repo description, repos, PRs, CI and captured agent logs. One explanation instead of two (10:26–12:36) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-10-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-12-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-12-08.jpg]]

- Resume and share: a coworker resumes the session on another machine with a different agent (Codex); the same repos at the same SHAs are set up and each repo's agent is primed with the captured trace, "less memory and more about the state" ("close to the transporter in Star Trek"). He reviews PRs this way: resume the author's session and ask his agent about the decisions, instead of asking the person; also useful to switch from Claude to Codex mid-session (12:36–15:05) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-13-26.jpg]]

- Debugging: reference the earlier session and say it is broken; the agent pulls what it needs (description, then repos at the right SHAs and agent logs) and fixes the bug with no further explanation (15:05–16:06) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-15-46.jpg]]

- Selection by intent: "find every repo that depends on a particular version of a library and update it"; or search past sessions ("did anyone do something relevant to adding a vector index to the PR collection?"), load them and replicate an approach "used by an engineer I respect", for consistency across repos (16:06–17:49) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-16-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-17-04.jpg]]

- From inside an existing Claude Code session: ask Polygraph to add the Vitest repository so the agent reads the real source, which he prefers to Context7 because the agent "can go really deep" (17:49–18:56) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-18-30.jpg]]

- Summary: lift both limits, all the code the organization can reach and every decision made, across developers, so "the agent can have more context than any single developer", "almost like sort of the Borg" (18:56–19:50) ([[raw/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx]]).

![[raw/assets/software-factories/ai-engineer/2026-06-26-a-genius-with-amnesia-victor-savkin-nx/00-19-06.jpg]]

## Entities

- [[Claude Code]], [[Codex]]. Victor Savkin, Nx, Polygraph, Context7, Vitest: no pages (single vendor talk).

## Concepts

- [[Memory Engineering]], [[Context Graphs]], [[Harness Engineering]], [[Context Engineering]], [[Decision Log]].

## Notable Quotes

- "The human becomes the memory" (03:24).
- "Polygraph treats all the CI as one vector" (08:51).

## Transcript Corrections

- 00:04 "his eight days" → "his heyday" (context; Inference)
- 00:04 "You burn it in the outline" → unclear [?]
- 07:12 "I want to have about 300 repos I own" → "I have about 300 repos I own" (context)
- 10:54, 17:49, 18:02 "Cloud", "Cloat" → Claude (VOCABULARY.md)
- 13:04, 17:49 "Cortex" → Codex (context: "switch from say Claude to Codex"; Inference)
- 13:26 "the same shine", "correct shard", 15:16 "relevant shards" → same SHA, correct SHA, relevant SHAs (context)
- 18:02 "this NX repo" → Nx repo (description)
- 18:30 "context seven" → Context7 (VOCABULARY.md)
- 19:50 "try.poligraph.com" → trypolygraph.com (slide)

## Open Questions

- Captured traces as shared memory: resuming another developer's session primes the agent with their full trace; how that interacts with [[Context Rot]] in long sessions, and with privacy across developers, is not discussed.
- Searching sessions to copy "an engineer I respect" makes past agent sessions a source of conventions; compare [[Context Graphs]] (decision traces as organizational memory).
