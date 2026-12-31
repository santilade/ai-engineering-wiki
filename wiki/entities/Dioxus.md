---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]"]
related: ["[[2026-09-11 Building Ambitious Software]]", "[[Cognition]]", "[[AI Slop]]", "[[Agent Verification]]", "[[Test-Driven Development]]", "[[Gardening Loops]]", "[[Sampled Review]]", "[[Harness Engineering]]", "[[Claude Code]]", "[[Organic Architecture]]", "[[Prompt Engineering]]", "[[Code Review Agents]]", "[[Disposable vs Durable Software]]", "[[Fable]]", "[[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]", "[[2026-05-27 Why Rust Is the Ideal Language for Vibe-Coding]]"]
supersedes: []
superseded_by: []
tags: [software-factories, open-source, rust, frameworks]
aliases: [Dioxus Labs, Blitz, Subsecond]
---

Dioxus is an open-source cross-platform app framework written in Rust (web, desktop, iOS, Android), founded by Jonathan Kelley in 2021 and built by a team of three core engineers at Dioxus Labs, which [[Cognition]] acquired in 2026 ([[2026-09-11 Building Ambitious Software]]). It is the wiki's example of an "ambitious" foundational project adopting coding agents while keeping line-by-line human review.

## Details

- Design: React-like architecture, signal-based state management, HTML and CSS for UI, bundling and hot reload across platforms, a built-in web server and RPC; one codebase shares components between a full-stack web app and iOS and Android apps ([[2026-09-11 Building Ambitious Software]]).
- Scale (slides, July 2026): 300k+ lines of Rust, 3 engineers; 37k GitHub stars, a top-50 Rust project, 2m+ downloads, an estimated 200m+ cumulative end users ([[2026-09-11 Building Ambitious Software]]).
- **Blitz**: a modular HTML/CSS renderer using Firefox's browser-grade CSS engine (Stylo), its own DOM and a GPU pipeline (WGPU); under 5 MB bundles and under 50 MB RAM ([[2026-09-11 Building Ambitious Software]]).
- **Subsecond**: a hot reload engine for Rust, C and C++ that patches running native code (and WebAssembly) in about 100 ms ([[2026-09-11 Building Ambitious Software]]).
- Until early 2026 every line was written by hand. The first agent push produced tens of thousands of lines that mostly stayed in draft ("slop cannon"); the team then used agents for knowledge-heavy work (Kotlin and Swift build plugins in two to three weeks, CSS-spec debugging in Blitz), release and docs chores, and fuzzing harnesses, while still writing test conditions by hand and reviewing every PR line by line ([[2026-09-11 Building Ambitious Software]]). See [[AI Slop]], [[Gardening Loops]], [[Agent Verification]], [[Test-Driven Development]], [[Sampled Review]].
- Kelley sees Rust's strictness as an advantage with agents: they "fight the borrow checker" for the developer ([[2026-09-11 Building Ambitious Software]]). See [[Harness Engineering]].
- Daniel Szoke (Sentry's Rust SDK maintainer, April 2026) makes the same case in general form: Rust's strict compiler gives agents a deterministic feedback loop that catches type, null and concurrency bugs ([[2026-05-27 Why Rust Is the Ideal Language for Vibe-Coding]]).

## Relationships

- Acquired by [[Cognition]]; the Dioxus team joined Cognition ([[2026-09-11 Building Ambitious Software]]).
- The team used [[Claude Code]] subscriptions for its first agent work ([[2026-09-11 Building Ambitious Software]]).

## Open Questions

- The end-user count is the speaker's "cumulative estimate"; the acquisition date is not given beyond "recently" (July 2026).
