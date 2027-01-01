---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-12-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-13-32.jpg]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]", "[[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]", "[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Anthropic]]", "[[LangChain]]", "[[OpenAI]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[Agent Conflict Resolution]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Agent Benchmarks]]", "[[2026-09-11 Building Ambitious Software]]", "[[Dioxus]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[Walden Yan]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[Factory Metrics]]", "[[Software Factory]]", "[[Product Engineer]]", "[[Self-Improvement Loop]]", "[[Long-Running Agents]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[Agent Sandboxing]]", "[[Agent Skills]]", "[[Human-in-the-Loop]]", "[[Sandbox Persistence]]", "[[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]", "[[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]", "[[2026-07-24 Everything Is a Rollout]]", "[[DeepSWE]]"]
supersedes: []
superseded_by: ["[[2026-11-30 Orchestration Engineering Research#What changed in 2025-2026]]"]
tags: [software-factories, ai-labs, coding-agents, multi-agent, self-hosting, evals]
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
- Voss's earlier talk (July 2026) names it FrontierCode, launched June 2026: more than 20 maintainers, 150 tasks from their own repositories (each over 40 hours of expert work), graded on behavioural correctness, regression safety, scope discipline, test quality and maintainability. Fable 5: 88% on SWE-bench Pro, 29% on FrontierCode's hardest slice; GPT-5.5 under 6% ([[2026-09-30 The Death of the Code Review]]). Horthy's essay also lists Frontier Code among newer benchmarks ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]).

### Dioxus acquisition

- Cognition acquired Dioxus Labs, makers of the Rust app framework [[Dioxus]]; by the AI Engineer World's Fair (1 July 2026) the slide said "recently acquired by Cognition!" and the Dioxus team had joined Cognition, which was hiring "to work on the tools of the next generation of software" ([[2026-09-11 Building Ambitious Software]]).

### 2026 talk: Cognition's own software factory

- [[Walden Yan]], co-founder and CPO, at the AI Engineer Code Summit (posted 2026-11-18; self-reported): monthly merged PRs grew 40.4x from November 2025 to October 2026 while R&D headcount grew 2.7x; he claims each engineer is "more than 10x more productive" with PRs of equal or higher quality, without quality numbers ([[2026-11-18 40x More Merged PRs at Cognition]]). See [[Factory Metrics]].
- Practices: everything self-driving by default with escalations where judgment is needed (a Devin per stage: triage, build, test, review, deploy, on-call); pods of two or three engineers who own product, QA and on-call for a vertical; bug reports handled in Slack, with Devin replying with a PR and video proof; every service runnable locally with Docker Compose and mocked third parties in one VM, rebuilt hourly; Devin writes its own testing skills ([[2026-11-18 40x More Merged PRs at Cognition]]). See [[Software Factory]], [[Product Engineer]], [[Agent Verification]].
- Devin analysed 1,346 past sessions and changed the factory: tests scoped to the diff (−18% cost), a flaky e2e suite fixed (0 retries), a repeated computer-use login saved as a skill (−31% test time) ([[2026-11-18 40x More Merged PRs at Cognition]]). See [[Self-Improvement Loop]].
- "Jobs, not tasks": a P99 latency goal that Devin turns into KPIs, 14 issues, alerts and reports; a week of autonomous inference tuning on NVIDIA Vera Rubin GPUs; an Android app kept at parity with iOS over 44 days, with 183 messages from one engineer and six merged PRs per message ([[2026-11-18 40x More Merged PRs at Cognition]]). See [[Long-Running Agents]].

- FrontierCode as presented by [[Daniel Han]] (late June 2026): contamination fixed by Cognition's team (national and international Olympiad medallists) checking every question by hand and removing bad ones; more diverse languages than SWE-bench Pro or DeepSWE; Main 100 tasks, Extended 150, Diamond the 50 hardest. Diamond: Opus 4.8 14.5%, GPT-5.5 7.2%. Cognition's trajectory audit gives DeepSWE a 44.9% false-positive rate (SWE-bench Pro 36.0%, FrontierCode 6.9%) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Agent Benchmarks]].
- Devin in Greptile's PR data (June 2026; vendor): fewest P0s per PR (0.038 vs 0.099 for humans), fewest review rounds (2.11), but the highest revert rate (about 3.5 per 1,000 PRs) and about half the human rate of auth bypasses ([[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]).
- Evals on [[Harbor]] (July 2026): per swyx, quoted by Alex Shaw, Cognition migrated all its evals to Harbor and released FrontierCode as a Harbor benchmark ([[2026-07-24 Everything Is a Rollout]]).

## Relationships

- [[Walden Yan]] is a co-founder and its chief product officer ([[2026-11-18 40x More Merged PRs at Cognition]]).
- Its 2025 post and [[Anthropic]]'s multi-agent research post frame the [[Multi-Agent Systems]] debate ([[2025-06-12 Don't Build Multi-Agents]]).
- Devin Review is an example of [[Code Review Agents]] ([[2026-11-30 Orchestration Engineering Research]]).
- Owns [[Dioxus]] after acquiring Dioxus Labs ([[2026-09-11 Building Ambitious Software]]).
- Devin is popular at [[WorkOS]], where engineers point it at the factory's tickets and documentation instead of the in-house agent ([[2026-09-27 No That's Not a Software Factory]]).
- See also: [[Agent Sandboxing]], [[Agent Skills]], [[Human-in-the-Loop]], [[Sandbox Persistence]].
- Customer use: Untangle (Ryan Carson, Oct 2026) runs all engineering on Devin sessions: manager agents, about 20 builders each, built-in review and video tests, a merge-queue manager, and Devin seats for paid hiring trials ([[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]).

## Open Questions

- Its own position changed between 2025 ("only results in fragile systems") and 2026 (works when writes stay single-threaded) ([[2025-06-12 Don't Build Multi-Agents]]; [[2026-11-30 Orchestration Engineering Research]]). The 2025 post already expected the principles to change as cross-agent context passing improves ([[2025-06-12 Don't Build Multi-Agents]]).
- FrontierCode figures differ between Voss's talks: 88% vs 29% (hardest slice) in July ([[2026-09-30 The Death of the Code Review]]), 80% vs 54% in October ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Talk vs post: Walden Yan's November 2026 talk gives each pod "swarms of agents" ([[2026-11-18 40x More Merged PRs at Cognition]]), while the April 2026 post calls agent swarms "mostly a distraction" ([[2026-11-30 Orchestration Engineering Research]]). Inference: the talk means many parallel Devin sessions on separate tasks, which the post does not rule out.
- The 40.4x merged PRs and "more than 10x" per engineer are Cognition's own numbers on its own product, with no quality, revert or cost figures ([[2026-11-18 40x More Merged PRs at Cognition]]); see [[Factory Metrics#Open Questions]].
- DeepSWE claims a 0.3% false-positive rate for itself; Cognition's audit says 44.9% ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Competing benchmark vendors auditing each other; neither audit is ingested.
