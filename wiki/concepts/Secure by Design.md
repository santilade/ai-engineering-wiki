---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]", "[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]", "[[raw/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison]]"]
related: ["[[2026-07-12 The AI Bugpocalypse Is Here Now What]]", "[[Agent Security]]", "[[Code Review Agents]]", "[[Agent Supply Chain]]", "[[Open-Weight Models]]", "[[Agent Benchmarks]]", "[[Software Atelier]]", "[[Fable]]", "[[Anthropic]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[2026-05-27 Why Rust Is the Ideal Language for Vibe-Coding]]", "[[Armin Ronacher]]", "[[Steve Yegge]]", "[[2026-11-17 2026 in LLMs]]", "[[Simon Willison]]"]
supersedes: []
superseded_by: []
tags: [security, software-factories, secure-by-design, vulnerabilities, code-review]
aliases: [Secure-by-Design, Secure by Default, Bugpocalypse, AI Bugpocalypse, AI Bug Apocalypse, AI Vulnerability Discovery, AI-Introduced Vulnerabilities, Vulnerability Class Elimination, Memory Safety, Memory-Safe Languages]
---

Secure by design means building software so whole classes of vulnerability cannot occur (memory-safe languages, safe defaults, checks before code merges), instead of finding and patching bugs one at a time. The AI-era argument for it: frontier models now find and exploit vulnerabilities at scale while AI writes most new code and still introduces vulnerabilities, but nearly everything models find belongs to old, preventable classes ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).

## Explanation

### The "bugpocalypse"

- Discovery and exploitation: on an Anthropic chart (ExploitBench, V8 bugs) Mythos Preview reaches full code execution in about 18 environments, where other frontier and open models reach one or none; attackers will automate the whole attack chain, not only discovery (Jack Cable, Corridor, July 2026) ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).
- Open weights close the gap: Cable says distillation attacks shorten the time until open-weight models match a closed frontier release, so adversaries already have strong models ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]); [[Steve Yegge]] relays a Five Eyes warning that open-weight models are "months, not years" from Mythos-level hacking ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]). See [[Open-Weight Models]].
- Open source is the proving ground: anyone can run a model over public code, so open-source libraries are where novel vulnerabilities will be found first ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]). See [[Agent Supply Chain]].

### AI writes vulnerabilities too

- BaxBench (ETH Zurich, UC Berkeley): even the best models introduce vulnerabilities about 20–40% of the time when writing code, per Cable ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).
- The bugs are increasingly contextual (authorization flaws that depend on business logic and the company's threat model), which a model trained on public code cannot know; a smart-contract loss of about $1.78M was attributed to code co-authored by Claude Opus 4.6 ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).
- Old classes persist: [[Fable]] wrote an XSS vulnerability during Yegge's two days with it, and a Fable hardening pass left 241 findings for Snyk ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).
- Volume: enterprises ship "at least 10x as much code as last year, with the same security processes" (Corridor slide, vendor claim) ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).

### Eliminate classes, not instances

![[raw/assets/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor/00-06-40.jpg]]

- The top weaknesses in CISA's Known Exploited Vulnerabilities catalog (MITRE's ranking) are decades-old classes: use after free, buffer overflows, out-of-bounds writes, input validation, command injection, deserialization, SSRF, type confusion, path traversal, missing authentication ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).
- Memory safety: 60–70% of vulnerabilities in products written in memory-unsafe languages can be eliminated by a memory-safe language; Android's memory-safety share fell sharply once new code was written in memory-safe languages, without rewriting old code ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).
- A one-time rewrite of critical libraries into Rust beats "whack-a-mole" patching, because a language guarantee holds however smart future models get ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]). [[Armin Ronacher]] makes the same call from the craft side: "More software in memory-safe languages", given what good models now find in security ([[2026-11-22 Build the Workshop Before the Software Factory]]); Rust's strict compiler also helps the agent itself ([[2026-05-27 Why Rust Is the Ideal Language for Vibe-Coding]]).
- AI can write more secure code by default, but "it won't come by default": the agent needs the context-specific rules, applied before the pull request ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]). See [[Code Review Agents]] for security as its own review pass.

## Examples

- CISA's secure-by-design initiative (paper March 2023), which Cable worked on, framed the approach before coding agents existed ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).
- Cable's three recommendations to the US Congress (2026): prevent vulnerabilities in new code, harden the open-source foundation through systemic rewrites, foster American-made open-weight models ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]).
- [[Simon Willison]] (November 2026) quotes Anthropic's Project Glasswing claim that Mythos Preview found "thousands of high-severity vulnerabilities, including some in every major operating system and web browser" (vendor claim) and sees "an enormous uptick in security vulnerabilities in all sorts of software" as goal-driven models crunch through attacks ([[2026-11-17 2026 in LLMs]]).

## Related Ideas

- [[Agent Security]]: the hub; this page covers the code agents write and the bugs models find, the hub covers the agent's own actions.
- [[Code Review Agents]]: where secure-by-default checks run.
- [[Software Atelier]]: spending AI capacity on verified, memory-safe software.

## Open Questions

- Numbers are single-source and partly vendor-framed (Corridor sells review "before the pull request"); BaxBench's 20–40% and the Android 2022 value were not on a kept slide.
- Inference: Cable's view that the defenders' answer is class elimination and Yegge's that it is scanners and repeated security passes are complementary, not conflicting; no source compares their cost.
