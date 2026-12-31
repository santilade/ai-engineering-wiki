---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]"]
related: ["[[AI Slop]]", "[[Agent Instruction Files]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Skill Evals]]", "[[Tool Engineering]]", "[[Semantic Dependent Typing]]", "[[Code Review Agents]]", "[[Architecture Decision Records]]", "[[2026-12-04 Fighting Slop Aviator]]", "[[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]"]
supersedes: []
superseded_by: []
tags: [software-factories, slop, guardrails, type-systems, code-review]
---

A 21-minute talk by Vaibhav Gupta (Boundary, maker of the BAML language) at AI Engineer World's Fair 2026 (posted 31 July 2026), subtitled "How we ship serious software without ever reading the code". His team builds a programming language with no code reviews, parallel work and no standard AI tooling; it holds the line with small invariants (an `architecture.md`, design docs people must read, CLI checks on the dependency graph) and with agents that constantly try BAML and mine each other's transcripts. He argues the foundations (JavaScript, TypeScript) bake slop in, and shows BAML's agent-first tooling: code maps, zero-cost execution traces, every function as a CLI, inferred error types and cross-language calls ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). Video: https://www.youtube.com/watch?v=AMiyLItEtLA

## Key Points

### No code reviews, and what replaces them

- Team rules (slide): "No code reviews. You must work on things in parallel. Use AI however you want." Yet they ship a programming language, which "has absolutely no room for slop" (00:27–01:08) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[Code Review Agents]].
- "Slop: any code you don't read"; "this is the least amount of slop that your code base will ever have. Cherish it." "To know your slop, you must become your slop" ("Slop Tzu") (01:08–01:42) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-01-42.jpg]]

### Four battles (slide casualties as tokens)

- **Skirmish of standards** (200M tokens lost): engineers use Claude, Codex or whatever is new, so instead of standardizing tools there is one tiny `architecture.md` "that every model can just understand" rather than `CLAUDE.md`, holding only what will not change for months or years: the compiler's layers. Rules by situation: add a feature in the highest (earliest) layer possible; changing the AST is "relatively forgiving"; changing HIR or TIR needs discussion with at least one person who works on it; MIR or emit, at least two people; a new layer needs explicit tech-lead approval. The agent is told to talk to someone as it goes deeper, which slows it a little (01:52–02:36) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[Agent Instruction Files]].

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-02-10.jpg]]

- **Battle of design** (5B+ tokens): "Code can be slop, writing cannot." They built a design-doc tool (BAML Enhancement Proposals, beps.boundaryml.com) with versioning and comments, backed by Markdown files and a `bep` CLI so agents can use it, plus a Slack channel announcing every update, which became the company's most popular channel. When Gupta hit "a little bit of AI psychosis" and shipped 10 design docs a day, the team was "fighting my slop", so the last rule: shipping a doc requires people to read it, in a booked meeting ("if it isn't worth reading, it isn't worth writing") (02:38–03:58) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[Architecture Decision Records]].

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-03-58.jpg]]

- **Battle of architecture**: `cargo stow`, a tool that shows the dependency graph with semantic package boundaries and CLI checks (configured in `stow.toml`) that guarantee invariants: when Claude adds a leaky dependency, CI or the commit history shows exactly where it broke. The architecture has not changed in three or four months (03:58–04:40) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]].

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-04-16.jpg]]

- **Battle of release** (20B+ tokens): agents run constantly (cron), each trying to build something in BAML from scratch; the "Agent Tries BAML" dashboard shows 155 runs (131 success, 9 partial, 13 failed, 2 feedback) with turns, cost (about $0.58–$1.26 a task), wall time and findings. Agents read the whole Claude transcripts and report what was wrong in the language and "what took three tool calls when it should have only taken one"; humans sort real issues from hallucinations and taste, and agents write fixes. A "skill arena" A/B tests language features and skills by tool calls, errors and correct outcomes: "data-driven systems without ever writing a single line of code" (04:40–06:43) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[Agent Observability]], [[Self-Improvement Loop]] and [[Skill Evals]].

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-05-04.jpg]]

- Without these tools a language would take "tens of thousands of man-hours"; with them eight people did it in under two years by spending "millions of tokens" (06:18–07:01) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]).

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-07-00.jpg]]

### Winning the battles, losing the war

- The foundations are broken: TypeScript's design balances correctness with (human) productivity; `[11, 2, 23, 3].sort()` sorts as strings, and `1 as unknown as string` type-checks: "slop baked into the language ... and you know what my agent loves? This part of TypeScript." "The most broken thing is the way we code is different now", so why keep patching JavaScript (07:22–09:22) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]).

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-09-38.jpg]]

### BAML from first principles

- "If we aren't reading the code, does the foundation even matter?" Demo: a code map you can expand into exact lines, opting in to what you read ("let that be slop"), and a full execution trace with time per step; "in a world where we don't read all the code, the only way to understand the code is ... the execution trace", made near zero-cost by design and navigable by Claude to find bugs and inefficiencies (09:24–11:30) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]).
- "Agents-first CLI tools, not IDE-first UI tools": instead of ripgrep, a `describe` command returns docstrings, source and every usage in one tool call, also for external libraries ("the code is always the source of truth ... the docs may lie"); every function is runnable as a CLI command and packable into a standalone binary for any OS or WASM (11:44–14:46) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[Tool Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-11-44.jpg]]

- Errors: agents nest try/catch and give up with `console.log`; in TypeScript "the type system has no idea what pipeline() can actually throw". In BAML error types are inferred through calls (divide throws division by zero, and so does calculate, which calls it), so the compiler proves exhaustive handling and a "never throws" API fails to build until errors are caught. "Code is a matter of trust": we trust compilers; we don't trust AI code "because the systems underneath them don't have enough rigidity" (15:12–17:44) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]). See [[Semantic Dependent Typing]].

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-17-16.jpg]]

- No rewrite needed: BAML functions are callable, type-safe, from Python, TypeScript, Rust, Go, Ruby or Java (sync and async), and lambdas, generics and closures cross the boundary; "the type system becomes the absolute center of truth". An engineer built a partial C compiler purely in BAML (17:57–19:58) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]).
- Close: processes must evolve to ship at agent speed (like adding CI/CD: three months slower, then faster); build the sloppy tools, then fix the foundations: "I think we do need a new Git ... a new database, and yes, ... a new programming language" (19:58–21:04) ([[raw/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary]]).

## Entities

- Boundary, BAML and Vaibhav Gupta: no pages (single source; BAML is the vendor product).

## Concepts

- [[AI Slop]] (slop as unread code), [[Agent Instruction Files]] (`architecture.md`), [[Architecture Decision Records]] (design docs that must be read), [[Encode Lessons in Structure]] and [[Deterministic Agent Guardrails]] (`cargo stow`), [[Agent Observability]] and [[Self-Improvement Loop]] (agents mining agent transcripts), [[Skill Evals]] (skill arena), [[Tool Engineering]] (agent-first CLIs), [[Semantic Dependent Typing]] (inferred error types), [[Code Review Agents]] (no reviews).

## Notable Quotes

- "Slop: any code you don't read" (slide, 01:42).
- "Code can be slop, writing cannot" (02:46).
- "In a world where we don't read all the code, the only way to understand the code is actually by the execution trace" (10:40).

## Transcript Corrections

- 01:08 "Slop Sue" → "Slop Tzu" (slide)
- 02:10 "Claude.md" → "CLAUDE.md" (context)
- 05:08 and throughout "ML code", "Bemo" → "BAML" (slides, title)
- 08:44 "now we're trying to build a fact" [?]: unclear
- 17:16 "we don't use ML code blindly" → "AI code" (Inference: context, "we don't trust it yet")

## Open Questions

- Gupta's "slop is any code you don't read" differs from the wiki's usual sense (low-quality AI output); by his definition reading is the remedy, while by the other, structure and verification are.
- "No code reviews" at Boundary vs human review of every PR elsewhere (Duolingo, Aviator) and risk-routed review (Qodo); Boundary relies on stable invariants, design docs and agent-run testing instead ([[2026-12-04 Fighting Slop Aviator]]).
- Token "casualties" per battle (200M, 5B+, 20B+) are slide labels without context.
