---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai]]"]
related: ["[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[LangChain]]", "[[Reducto]]", "[[LLM-as-Judge]]", "[[Harness Engineering]]", "[[Merge Queue]]", "[[Stripe Minions]]", "[[Uber]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]", "[[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[Z.ai]]", "[[2026-12-03 From Filesystems to Databases]]", "[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evals, retrieval, legal-ai, agent-platform]
aliases: [Spectre, Harvey AI]
---

Harvey is a legal AI company. In the wiki it appears as the builder of Spectre, an internal cloud agent platform that runs Claude Code, Codex and Cursor and has merged 10,000+ agent-written PRs ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]); as the owner of the LAB legal benchmark used in LangChain's trace-judge experiments ([[2026-08-12 Improving Agents Is a Data Mining Problem]]); and as a customer of [[Reducto]] ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

## Details

### Spectre, the cloud agent platform

- Spectre runs other vendors' coding agents rather than competing with them, and owns what happens after the code: secrets, the real stack, triggers, one review policy, fair capacity, a follow-up loop that fixes CI, and auto-merge after approval. 10,000+ agent-written PRs merged across seven app repos; about 45,000 tasks in October 2026; about 460 users a month (Harvey-reported) ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).
- Failures came from around the agents: an alert storm that started about 2,000 tasks in a day, one engineer's 950 CLI tasks filling the cluster (fixed by a fair launch queue), slow git checkouts (fixed by clone-by-reference), and a merge queue that couldn't keep up with a 60% jump in PRs ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).
- Joey Wang, engineering lead, presented it at the AI Engineer Code Summit 2026; Harvey's blog post "Building Spectre" is dated 7 April 2026 ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).

### LAB benchmark

- [[LangChain]] (Vivek Trivedy) ran open-model trace judges on Harvey's LAB legal benchmark and reported near-Opus label agreement at one to two orders of magnitude lower cost (vendor-reported) ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). See [[LLM-as-Judge]].

### Document parsing customer

- Listed on [[Reducto]]'s customer slide ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

- Fine-tunes open GLM models for legal work, per Z.ai's Zixuan Li ("Harvey is fine-tuning GLM 4.1"; version unclear), and may move to GLM-5.2 (2026) ([[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]).

## Relationships

- Spectre is an example in [[Harness Engineering]] (the harness as the product) and [[Merge Queue]] (a queue that had to be switched off).
- Compare [[Stripe Minions]] and [[Uber]]'s Minion, other in-house cloud agent platforms.
- See also: [[Claude Code]], [[Codex]], [[Cursor]], [[Software Factory]].
