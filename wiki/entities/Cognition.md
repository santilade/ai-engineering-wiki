---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Anthropic]]", "[[LangChain]]", "[[OpenAI]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-12-06 Why Software Factories Fail]]", "[[Agent Conflict Resolution]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Agent Benchmarks]]", "[[2026-09-11 Building Ambitious Software]]", "[[Dioxus]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]"]
supersedes: []
superseded_by: ["[[2026-11-30 Orchestration Engineering Research#What changed in 2025-2026]]"]
tags: [software-factories, ai-labs, coding-agents, multi-agent]
aliases: [Cognition AI, Devin]
---

Cognition is the AI company that makes the autonomous coding agent Devin ([[2026-11-30 Orchestration Engineering Research]]). Its June 2025 post "Don't Build Multi-Agents" (Walden Yan) argued for single-threaded agents and context engineering; its April 2026 post partly reversed that position ([[2025-06-12 Don't Build Multi-Agents]]; [[2026-11-30 Orchestration Engineering Research]]).

## Details

### 2025 post: Don't Build Multi-Agents

> [!warning] Superseded in part (2026-04-22): see [[2026-11-30 Orchestration Engineering Research#What changed in 2025-2026]] and the 2026 section below. Cognition now says multi-agent setups work when writes stay single-threaded.

- Walden Yan argues that multi-agent architectures, as pushed by libraries such as OpenAI Swarm and Microsoft AutoGen, are the wrong way to build agents ([[2025-06-12 Don't Build Multi-Agents]]).
- Two principles: share full agent traces, not only messages; actions carry implicit decisions, and conflicting decisions carry bad results. The simplest design that follows both is a single-threaded linear agent ([[2025-06-12 Don't Build Multi-Agents]]).
- It calls context engineering effectively the #1 job of engineers building AI agents ([[2025-06-12 Don't Build Multi-Agents]]); [[LangChain]] repeats this ([[2025-07-02 LangChain Context Engineering for Agents]]).
- It fine-tuned a smaller model to compress action and conversation history into key details, events and decisions ([[2025-06-12 Don't Build Multi-Agents]]).

### 2026 post: Multi-Agents, What's Actually Working

- Walden Yan (2026-04-22): the 2025 warning still holds for parallel writers, but "a narrower class" now works, where extra agents add intelligence while "writes stay single-threaded"; agent swarms are "mostly a distraction" ([[2026-11-30 Orchestration Engineering Research]]).
- Reasons given: better models at tool use and self-managed context, and about 8x growth in enterprise Devin usage over six months ([[2026-11-30 Orchestration Engineering Research]]).
- Generator-verifier: "clean context leads to a notable improvement in capabilities when using a generator-verifier loop"; a bridge filters review findings against user instructions ([[2026-11-30 Orchestration Engineering Research]]).
- "Smart friend" escalation (a small primary model asks a stronger one) failed with SWE-1.5 as the primary model; SWE-1.6 narrowed but did not close the gap ([[2026-11-30 Orchestration Engineering Research]]).
- A manager Devin spawns child Devins through an internal MCP; managers tend to over-prescribe and assume shared state ([[2026-11-30 Orchestration Engineering Research]]).
- Devin Review finds about 2 bugs per PR, about 58% of them severe ([[2026-11-30 Orchestration Engineering Research]]).

### Mergeability benchmark and SWE-2

- Per [[Laurie Voss]] (October 2026), Cognition built a benchmark that asks not whether a PR passes the tests but whether the repo's maintainer would merge it; the pass rate falls to 54% from about 80% on tests. Cognition "defined 'mergeable', then shipped SWE-2, a model trained to score on it" (slide) ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Agent Benchmarks]].
- Voss's earlier talk (July 2026) names it FrontierCode, launched June 2026: more than 20 maintainers, 150 tasks from their own repositories (each over 40 hours of expert work), graded on behavioural correctness, regression safety, scope discipline, test quality and maintainability. Fable 5: 88% on SWE-bench Pro, 29% on FrontierCode's hardest slice; GPT-5.5 under 6% ([[2026-09-30 The Death of the Code Review]]). Horthy's essay also lists Frontier Code among newer benchmarks ([[2026-12-06 Why Software Factories Fail]]).

### Dioxus acquisition

- Cognition acquired Dioxus Labs, makers of the Rust app framework [[Dioxus]]; by the AI Engineer World's Fair (1 July 2026) the slide said "recently acquired by Cognition!" and the Dioxus team had joined Cognition, which was hiring "to work on the tools of the next generation of software" ([[2026-09-11 Building Ambitious Software]]).

## Relationships

- Its 2025 post and [[Anthropic]]'s multi-agent research post frame the [[Multi-Agent Systems]] debate ([[2025-06-12 Don't Build Multi-Agents]]).
- Devin Review is an example of [[Code Review Agents]] ([[2026-11-30 Orchestration Engineering Research]]).
- Owns [[Dioxus]] after acquiring Dioxus Labs ([[2026-09-11 Building Ambitious Software]]).
- Devin is popular at [[WorkOS]], where engineers point it at the factory's tickets and documentation instead of the in-house agent ([[2026-09-27 No That's Not a Software Factory]]).

## Open Questions

- Its own position changed between 2025 ("only results in fragile systems") and 2026 (works when writes stay single-threaded) ([[2025-06-12 Don't Build Multi-Agents]]; [[2026-11-30 Orchestration Engineering Research]]). The 2025 post already expected the principles to change as cross-agent context passing improves ([[2025-06-12 Don't Build Multi-Agents]]).
- FrontierCode figures differ between Voss's talks: 88% vs 29% (hardest slice) in July ([[2026-09-30 The Death of the Code Review]]), 80% vs 54% in October ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
