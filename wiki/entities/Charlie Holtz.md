---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]"]
related: ["[[2026-09-27 Orchestras Not Factories]]", "[[Conductor]]", "[[Software Orchestra]]", "[[Software Factory]]", "[[Dark Factory]]", "[[AI Slop]]", "[[Memory Engineering]]", "[[Long-Running Agents]]", "[[Bitter Lesson]]", "[[Charlie Guo]]", "[[Agent Instruction Files]]", "[[Agent Sandboxing]]", "[[Context Engineering]]", "[[Frontier Development]]", "[[Human-in-the-Loop]]", "[[Orchestration Engineering]]", "[[Ralph Loop]]", "[[Sampled Review]]", "[[Taste]]", "[[Worktree Isolation]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people]
aliases: [charlieholtz, "@charlieholtz"]
---

Charlie Holtz is co-founder and CEO of [[Conductor]], a desktop app for running many coding agents at once (X: @charlieholtz). At AI Engineer World's Fair (June 2026) he gave the talk "Orchestras, Not Factories", six principles drawn from watching Conductor's best users, ending with the case against the "software factory" metaphor: "I honestly kind of hate the term" ([[2026-09-27 Orchestras Not Factories]]). Not to be confused with [[Charlie Guo]] ([[OpenAI]]), who spoke at the same conference.

## Details

- Principles (recap at 16:50): stay near the frontier; don't try to beat the market (ask "why isn't this workflow the default?" unless you have "real alpha"); create slop-free zones under strict human review; feed the beast (one database of everything the organisation says, queried by agents); free-range agents in cloud sandboxes; orchestras, not factories ([[2026-09-27 Orchestras Not Factories]]).
- Conductor started inside his team while they were building another app, Chorus: heavy Claude Code use led them to clone their repo five times, then to worktrees, then to Conductor as an internal tool ([[2026-09-27 Orchestras Not Factories]]).
- His metaphor puts a human conductor at the centre of "this intermingling of humans and agents", zooming in on details when needed; he rejects being a "factory line manager" or working in a dark factory ([[2026-09-27 Orchestras Not Factories]]). See [[Software Orchestra]].
- He runs an OpenClaw assistant ("Lord Crandon") with access to Conductor's API, so he can start agent workspaces from his phone ([[2026-09-27 Orchestras Not Factories]]).

## Relationships

- Founder of [[Conductor]].
- Takes a side in the factory naming debate with [[poteto]] ([[Michelin Kitchen]]) and [[Armin Ronacher]] ([[Software Atelier]]) against the factory framing used by [[Warp]], [[Matt Pocock]] and others. See [[Software Factory#Open Questions]].
- See also: [[Agent Instruction Files]], [[Agent Sandboxing]], [[Context Engineering]], [[Frontier Development]], [[Human-in-the-Loop]], [[Orchestration Engineering]], [[Ralph Loop]], [[Sampled Review]], [[Taste]], [[Worktree Isolation]].

## Open Questions

- One source so far; his claims about how the best builders work come from Conductor's own users and are not measured.
