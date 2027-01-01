---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]"]
related: ["[[Deterministic Agent Guardrails]]", "[[Feedback Loops]]", "[[Test-Driven Development]]", "[[Code Review Agents]]", "[[Dioxus]]", "[[Verifier's Law]]", "[[Secure by Design]]"]
supersedes: []
superseded_by: []
tags: [software-factories, programming-languages, rust, feedback-loops, vendor]
---

A 16-minute sponsored talk by Daniel Szoke, Rust SDK maintainer at Sentry, at AI Engineer Europe (London, April 2026; posted 27 May 2026). The usual advice picks Python or TypeScript for agentic coding because models write them easily; he argues that ease of writing is the wrong target. A strict compiler is a deterministic guardrail that turns whole bug classes (type, null, data races) into compile errors an agent fixes in its loop, faster and more reliably than tests or a review agent ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]). Video: https://www.youtube.com/watch?v=ugUeZ8-b-u0

## Key Points

### The conventional wisdom

- ChatGPT, asked for the best agentic-coding language, names Python first and JavaScript/TypeScript a strong second; GitHub's Octoverse 2025 says that "By GitHub contributor counts, August 2025 marks the first time TypeScript emerged as the most used language on GitHub, surpassing Python by ~42k contributors", which GitHub attributes to AI-assisted development (00:28–01:53) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-01-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-01-52.jpg]]

- Why those languages: common and familiar, many frameworks and examples, fast to scaffold and run, TypeScript's types help (undermined by `any`); "LLMs are often good at outputting runnable code in these languages on the first try" because they impose few constraints (01:53–03:44) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-03-44.jpg]]

### Easy to write is the wrong target

- The flexibility that makes them easy to write makes mistakes easy, obvious and subtle; added typing is weak. LLMs are non-deterministic and will stay fallible, "just like us humans", so their errors need guarding like human error (03:44–05:31) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-05-00.jpg]]

- Tests help but are not enough: unskilled prompting yields tests written after the code that test implementation details; even with [[Test-Driven Development]] a test can only prove incorrectness when it fails, never every input; and LLM-written tests and code review agents make mistakes too (05:31–06:40) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]). See [[Code Review Agents]].
- "Alien intelligence": Yuval Noah Harari (Nexus) prefers "alien" to "artificial" because LLMs think differently, so "failure modes may be totally unexpected for us humans" (code with good names and comments but a subtle bug, or a heuristic where a direct check exists). With Murphy's law, a language without deterministic guardrails will eventually ship failures despite human review, agent review and tests (06:40–09:28) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]). See [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-08-06.jpg]]

### Rust's constraints as an agent asset

- Rust: compiled, designed for safety and performance, a strict compiler enforcing many invariants (type, memory, concurrency), aimed at beginners, so error messages carry a lot of context, which helps an agent that compiles, fails and must fix (09:28–10:53) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-10-40.jpg]]

- Guarantees: strict type safety (no `any` or unchecked cast); null safety (no universal null; `Option` must be checked before use); "fearless concurrency" (data shared across threads must be thread-safe) (10:53–11:59) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]).
- Demo: 100 tokio tasks increment a shared `Rc<RefCell<i32>>` counter. In TypeScript the equivalent might compile and run and only occasionally give a value other than 100, a data race hard to find in a large app; in Rust it fails to compile ("future cannot be sent between threads safely"), and the note "captured value is not `Send`... has type `Rc<RefCell<i32>>` which is not `Send`" points the agent at the fix, a thread-safe type (11:59–14:22) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-12-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-13-46.jpg]]

- The trade-off: Rust is harder for LLMs to get right first time, "but I think this is a good thing", because the model runs in an agent loop that compiles, checks failures and fixes them; "every compile error is a potential bug avoided in production code". Compile times are slow, but "faster than letting an AI agent review your code", which may not find all the errors the compiler is guaranteed to find; keep review as an extra layer (14:26–15:34) ([[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]). See [[Feedback Loops]] and [[Verifier's Law]].

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-15-34.jpg]]

## Entities

- Daniel Szoke, Sentry, Yuval Noah Harari: no pages. See [[Dioxus]] for another Rust practitioner's view.

## Concepts

- [[Deterministic Agent Guardrails]], [[Feedback Loops]], [[Test-Driven Development]], [[Code Review Agents]], [[Verifier's Law]].

## Notable Quotes

- "Every compile error is a potential bug avoided in production code" (slide, 15:34).
- "The importance of it being easy for the model to write the language is overstated" (03:44).

## Transcript Corrections

- 00:14 "Daniel Zook" → Daniel Szoke (slide; description)
- 01:12 "this article from GitHub" → GitHub Octoverse 2025 (slide)
- 13:46 "RC RefCell i32" → `Rc<RefCell<i32>>` (slide)
- 13:20 "is not send" → is not `Send` (slide)

## Open Questions

- No measurement is given: whether agents in Rust ship fewer production bugs, or how many more loop iterations and tokens a Rust task costs against TypeScript, is asserted, not shown. [[Dioxus]]'s Jonathan Kelley makes the same qualitative claim (agents "fight the borrow checker" for you) ([[2026-09-11 Building Ambitious Software]]).
- Sponsored talk; Sentry's product is unrelated to the argument.
