---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Open WebUI]]", "[[Hermes]]", "[[Agent Loop]]", "[[Run Record]]", "[[Context Engineering]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[Retrospective Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, agent-memory]
aliases: []
---
Personal memory store in the vault owner's proofs of concept (POCs). The factory POC design (as of 2026-11-14) keeps only what is about the person in it, and loops that run without a person do not read it ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]], [[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).

## Details

### In the factory

- In the factory POC design (2026-11-14, repeated in the 2026-11-22 docs), Honcho holds only person-related memory, not project facts or rules; project knowledge lives in git so a [[Run Record]] can name one commit ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]], [[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- In that design, Honcho is shared by [[Open WebUI]] and the local harness through the same user identity; private, and visible and deletable only by the person ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]).
- In that design, unattended loops never read it; the run record notes any use of personal memory ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]], [[2026-11-22 Factory Project Docs Snapshot#Gateway, guard and secrets]]).
- The Stage 3 design (2026-11-14) proposes that the factory POC's plan loop reads Honcho ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]). Inference: this fits the rule, because planning is the one part that needs a person while it works ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- Candidate store for per-loop-per-project loop memory, undecided in the POC design ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]). See [[Agent Loop]].
- Out of scope for the factory POC's first build (as of 2026-11-22) ([[2026-11-22 Factory Project Docs Snapshot#Out of scope for the first version]]).
- Factory POC (as of 2026-11-22): chat memory across threads, as Hermes does it with Honcho (a rules memory of at most 600 lines, Honcho for session memory, chat skills that keep and query both), is out of scope for the first version; the memory text must go into the history, not the system prompt ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]).

### In the kitchen

- In the kitchen POC plan (as of 2026-10-16), [[Hermes]] provides Honcho memory, used for the personal tier only; each worker role is its own Honcho peer ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- Kitchen POC choice (as of 2026-11-03): each memory store has one role. Project files (AGENTS.md, KITCHEN.md, ontology, ADRs, ticket) hold codebase facts, MEMORY.md machine facts, USER.md the person's ways of working, and Honcho is an inbox that only [[Hermes]] writes ([[2026-11-28 Confirmed Past Session Conclusions#Memory Store Roles]]).
- Kitchen POC choice (as of 2026-11-28): Hermes-written Honcho conclusions are leads for the retro. Each lead is confirmed in its session first, the person marks the lesson, the lesson lands in one file, and `quality inbox --drop` deletes the acted-on conclusion ([[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]). See [[Retrospective Loop]].


## Relationships

- Planned memory for [[Open WebUI]] and the local harness in the [[Factory Project]] POC; memory backend of [[Hermes]] in the [[Kitchen Project]] POC.

## Open Questions

- Loop memory: using Honcho for per-loop-per-project memory would clash with its person-only rule and with the rule that a run record names one git commit; the design lists the git conflict, benchmark leakage, expiry and prompt injection as open issues ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]).
- Kitchen vs factory: in the kitchen POC plan each worker role is a Honcho peer ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]), while the factory POC design keeps Honcho away from unattended loops ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]). Inference: the factory POC design is newer and stricter; no source says it overrides the kitchen POC choice.
