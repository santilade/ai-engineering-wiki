---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]"]
related: ["[[Secure by Design]]", "[[Agent Security]]", "[[Code Review Agents]]", "[[Agent Supply Chain]]", "[[Open-Weight Models]]", "[[Agent Benchmarks]]", "[[Anthropic]]", "[[Fable]]", "[[Cursor]]", "[[Claude Code]]", "[[Software Atelier]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]"]
supersedes: []
superseded_by: []
tags: [security, software-factories, code-review, secure-by-design, vulnerabilities, policy]
aliases: [The AI Bugpocalypse Is Here Now What, AI Bugpocalypse Talk, Jack Cable Talk, Corridor Talk]
---

A 20-minute recorded talk ([video](https://www.youtube.com/watch?v=7JgIS42mz7U), AI Engineer channel, published 12 July 2026) by Jack Cable, co-founder and CEO of Corridor ("the security platform for AI coding"), formerly a senior technical advisor at CISA who worked on its secure-by-design initiative. His argument: frontier models now find and exploit vulnerabilities far better than before, while AI writes most new code and still introduces vulnerabilities; since almost all of what models find are old, preventable vulnerability classes, defenders should use AI to eliminate whole classes (memory-safe rewrites, secure-by-default code, review before the pull request) rather than patch one bug at a time ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]). Vendor talk: the Corridor pitch is one slide. See [[Secure by Design]].

## Key Points

### Both sides of the equation shift

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-01-28.jpg]]

- AI coding tools are "scaling faster than any software category in history" (slide): [[Cursor]] $0 to $2B ARR in 13 months and [[Claude Code]] $0 to $2.5B annualized run-rate in 9 months (slide sources: TechCrunch, Fortune; Anthropic, CNBC; reported figures) (01:28) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-02-16.jpg]]

- 2025: 84% of developers use AI coding tools and 30–40% of companies encourage AI coding assistants (Stack Overflow, per Cable); his slide guesses "99.99% of developers? 99% of companies?" for 2026 (02:16). Autonomy is rising too: not autocomplete, often not a developer in the IDE, but agents started from Slack and many running in the background (02:41) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-03-12.jpg]]

- Attack capability: the "Model exploit capability" chart (ExploitBench: V8 bugs; Cable says it comes from [[Anthropic]]) counts environments where a model reached each tier from coverage (T5) to full code execution (T1). All models reach T5 in about 40 environments; at T1 Mythos Preview reaches about 18, GPT-5.5 about 1 and Opus 4.7, Opus 4.6, Sonnet 4.6, Haiku 4.5, Kimi K2.6 and MiniMax M2.7 none (read from the chart) (03:12) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- Adversaries will automate every part of the attack chain, not only discovery, so defenders must find the points where systems can be made resilient (03:45) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

### The good news: the classes are old

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-05-46.jpg]]

- "AI coding can address decades of software insecurity, but it won't come by default" (slide). Risk: "Enterprises are shipping at least 10x as much code as last year, with the same security processes. Security can't inhibit velocity." Opportunity: with the right help, AI can write code that is more secure by default, but the rules coding agents need are "heavily contextual" (05:46) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- The vulnerabilities even frontier models find are new instances, not new classes, and defenders can use that (04:51) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- CISA's secure-by-design paper (March 2023) held that preventing vulnerabilities "isn't really rocket science": a perfectly secure system is hard, but systems resilient to common classes are well understood (05:46–06:39) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-06-40.jpg]]

- "Most vulnerabilities aren't anything complicated" (slide): MITRE's top CWEs in CISA's Known Exploited Vulnerabilities (KEV) catalog are use after free (CWE-416), heap-based buffer overflow (CWE-122), out-of-bounds write (CWE-787), improper input validation, OS command injection, deserialization of untrusted data, SSRF, type confusion, path traversal and missing authentication for a critical function. These are the same classes models such as Mythos find (06:40–07:10) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-08-02.jpg]]

- Memory safety: 60–70% of vulnerabilities in products written in memory-unsafe languages can be eliminated with a memory-safe language (slide; "based on CVE data"); Google, Microsoft and Amazon have documented successes, and parts of the Linux kernel are being rewritten in Rust (08:02). Google's Android chart shows memory-safety vulnerabilities falling as the share of new memory-unsafe code falls; Cable says about 75% (2019) to "maybe 30%" (2022), from writing new code in memory-safe languages, not rewriting old code (08:36) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- Whack-a-mole versus a one-time rewrite: money spent patching open-source libraries one bug at a time could instead move critical libraries to Rust, which "will pay dividends for years", because a language guarantee holds "even if the models get smarter" (09:43–10:42) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

### AI also writes the bugs

- A widely shared February 2026 post (slide, dropped from the capture for personal data) says code co-authored by Claude Opus 4.6 set an asset's price wrong in a smart-contract change, leading to a $1.78M loss; Cable's point is that security is contextual and the model may lack the context to see it is introducing a vulnerability (10:42–11:13) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- BaxBench (ETH Zurich, UC Berkeley) finds the best models introduce vulnerabilities about 20–40% of the time when writing code. Reasons: models learn from human code, which was never secure, and the bugs Corridor sees in customers are increasingly contextual (authorization bugs that need the company's business logic and threat model) rather than one-liners (11:20–12:24) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

### Review moves to AI

- The autonomy ladder runs from autocomplete to synchronous agents (Cursor, Claude Code) to autonomous agents working for hours on large changes, and next to agents reviewing code. Corridor believes that within 6–12 months most shipped code will be reviewed by AI, not humans, because code review is now the bottleneck (12:36–13:43, forecast) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- Corridor's pitch (vendor): prevent coding-agent vulnerabilities "before the pull request" and give security teams visibility into how AI coding tools are used. Security teams should not ask whether to allow coding agents ("obviously yes") but how to do it with guardrails, so code can be reviewed by AI and merged with less human oversight (13:44–14:51) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

### Policy

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-14-52.jpg]]

- Slide: Axios, 14 June 2026, "Cyber leaders defend Anthropic's banned model". Cable signed a letter urging the White House to lift the export controls on the Mythos and [[Fable]] models: they are dual-use, but "the benefit to defenders far outweighs the risk"; he credits Anthropic with safeguards in the Fable release that skew it toward defenders (14:52–15:52) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- Distillation attacks, in which open-weight providers train on closed models' outputs, shrink the gap between a closed frontier release and open-weight parity, so "adversaries already have access to incredibly powerful models"; the task is to get the capability to defenders quickly (15:52–16:40) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-19-36.jpg]]

- His recommendations to the US Congress (testimony a few days before Mythos and Fable came out): 1. prevent vulnerabilities in new code; 2. harden the open-source foundation, the likely "proving ground" for adversaries because anyone can run a model over public code, with systemic rewrites rather than one-off patches; 3. foster an ecosystem of American-made open-weight models, partly because fine-tuning needs open weights (16:40–18:58) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).
- Close: in a fast-moving space, "go back to the basics": fundamental controls that protect against whatever models find now or later (18:58–19:36) ([[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]).

## Entities

- Jack Cable, Corridor: speaker and his company; no page (one talk).
- [[Anthropic]], [[Fable]] (Mythos and Fable export controls, ExploitBench chart), [[Cursor]], [[Claude Code]].
- CISA, MITRE, Stack Overflow, Google (Android data), Axios: cited in plain text.

## Concepts

- [[Secure by Design]]: the talk's thesis, eliminating vulnerability classes rather than single bugs.
- [[Agent Security]]: hub of the security line.
- [[Code Review Agents]]: AI review as the next rung and Corridor's forecast.
- [[Agent Supply Chain]]: hardening the open-source foundation.
- [[Open-Weight Models]]: distillation and the call for American open weights.
- [[Agent Benchmarks]]: ExploitBench and BaxBench.
- [[Software Atelier]]: the same call to spend AI capacity on memory-safe software.

## Notable Quotes

- "AI coding can address decades of software insecurity, but it won't come by default." (slide, 05:46)
- "It isn't really rocket science when it comes to preventing vulnerabilities in software." (06:13)
- "The benefit to defenders far outweighs the risk." (14:52)
- "Security cannot be the blocker when it comes to companies accelerating their development ... acceleration is always going to win out." (13:44)

## Transcript Corrections

- Title, 00:01 "bug apocalypse" → "bugpocalypse" (title, slide)
- 01:28 "Cursor, Copilot Code" → "Cursor, Claude Code" (slide: Cursor and Claude Code ARR charts)
- 08:02 "CV data" → "CVE data" (context)
- 10:10 "memory-safe D vulnerabilities" → "memory safety vulnerabilities" (context)
- 10:42 "Opus 46" → "Opus 4.6" (the slide's post reads "Claude Opus 4.6")
- 11:20 "Backsbench ... backsbench.com" → "BaxBench ... baxbench.com" (Inference: context, ETH Zurich and UC Berkeley benchmark of backend code security; not on a kept slide)
- 13:15 "we at Quarter" → "we at Corridor" (description, slides)
- 18:02 "American weight made open-weight models" → "American-made open-weight models" (slide)

## Open Questions

- Who led the letter to the White House? Heard as "Mikayla Gyalcsamis" [?]; the name is not on a slide.
- The platform on which Cable ranked in the top 100 hackers in high school is missing from the captions ("the top 100 rank of hackers on when I was in high school") [?].
- Android numbers: Cable says memory-safety vulnerabilities fell from about 75% (2019) to "maybe 30%" (2022); the kept slide shows about 76% (2019), 70% (2020) and 52% (2021), with 2022 hidden behind the speaker's video. Inference: check Google's published figure before quoting the 2022 value.
- Cable says any language other than C or C++ makes memory-safety bugs "impossible to introduce"; Inference: this overstates the guarantee (unsafe blocks, FFI), and the slide says 60–70% can be eliminated, not all.
- Fable availability: this talk names export controls on Mythos and Fable and a White House decision, which partly answers the open question on [[Fable#Open Questions]] about what the restriction was; it does not say when or how it was lifted.
- Possible policy line: the export-control and open-weight competitiveness arguments are policy, not engineering; kept brief here.
