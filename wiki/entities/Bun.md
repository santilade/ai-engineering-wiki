---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]", "[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]"]
related: ["[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[Claude Code]]", "[[Anthropic]]", "[[Agent Verification]]", "[[Graph Engineering]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Laurie Voss]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[AI Slop]]", "[[Multi-Agent Systems]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, runtimes, product]
aliases: [bun compile, Bun runtime]
---

Bun is the JavaScript and TypeScript runtime created by Jarred Sumner, built on WebKit's JavaScriptCore; it is the runtime behind [[Claude Code]], and Sumner now works at [[Anthropic]] ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]). It appears in the wiki as the subject of two of the largest agent-written code changes on record: a Zig-to-Rust port and an ahead-of-time compiler.

## Details

### The Zig-to-Rust port

- The Bun team rewrote Bun from Zig to Rust in 11 days (Sumner's slide). It was "an easy project to do a Rust rewrite" because Bun's tests are written in TypeScript and spawn `bun`, so the same suite ran on both builds, with 0 tests skipped or deleted ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- Other accounts: about 750,000 lines and a 99.8% test pass rate in eleven days with Claude Code dynamic workflows, hundreds of agents and two reviewers per file ([[2026-11-30 Graph Engineering Research]]); "about a million lines" in six days, 99.8% passing, 13,044 `unsafe` blocks, and a final PR that deleted all Zig code and was flagged as slop, per [[Laurie Voss]] ([[2026-09-30 The Death of the Code Review]]).

### The ahead-of-time compiler (`bun compile`)

- A multi-million-line PR, written by agents over 46 days and five designs, compiles JavaScript and TypeScript ahead of time; Claude Code starts 2.2x faster with 4.4x less memory (Anthropic-reported). Trust comes from tests that predate the project (Claude Code, test262, WebKit, Bun, Node.js), three builds that must produce the same output (JIT, AOT, AOT without types), and fuzzers ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- Limits: code that relies on `eval` or `new Function` is slower; `Object.prototype` can't be modified ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- `bun check` is a TypeScript type checker built into Bun, added during the project ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).

### As an agent runtime

- Thariq Shihipar prototypes agents in Bun because it runs TypeScript without a compile step and has linting built in ([[2026-01-05 Claude Agent SDK Workshop]]).
- Deployment target: Claude Code's better deployment story with Bun led Mike Krieger to port a Labs project from Python to TypeScript (2026) ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

## Relationships

- Runtime of [[Claude Code]]; part of [[Anthropic]].
- Example in [[Agent Verification]] (inherited test suites as the trust anchor) and [[Graph Engineering]] (dynamic workflows).
- See also: [[AI Slop]], [[Multi-Agent Systems]].

## Open Questions

- Port duration: 11 days (Sumner's slide; [[2026-11-30 Graph Engineering Research]]) vs six days ([[2026-09-30 The Death of the Code Review]]). Two sources against one favour eleven days.
