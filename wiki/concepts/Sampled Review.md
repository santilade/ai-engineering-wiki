---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/no-ai-slop-manifesto]]", "[[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]", "[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]", "[[raw/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo]]", "[[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]", "[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]", "[[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]", "[[raw/software-factories/ai-engineer/2026-09-27-ai-generated-code-is-already-competing-with-human-code-daksh]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]", "[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[Laurie Voss]]", "[[One-Way and Two-Way Doors]]", "[[Dark Factory]]", "[[Progressive Autonomy]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Encode Lessons in Structure]]", "[[Factory Metrics]]", "[[Michelin Kitchen]]", "[[Software Factory]]", "[[poteto]]", "[[pstack]]", "[[StrongDM]]", "[[Steve Yegge]]", "[[OpenAI]]", "[[Codex]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-14 All Code Is Slop Except Mine]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Harness Engineering]]", "[[Gardening Loops]]", "[[Helios vs Warp Factories]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[Anti-Slop Manifesto]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[Multimodal Code Review]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Theory of Constraints]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Charlie Holtz]]", "[[Conductor]]", "[[2026-09-11 Building Ambitious Software]]", "[[Dioxus]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]", "[[2026-12-04 Should This Merge]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]", "[[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]", "[[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]", "[[2026-12-03 From Filesystems to Databases]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[2026-11-25 How 21 People Built a 100M Agent Company]]", "[[Amp]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, product, enterprise]
aliases: [Review by Sampling, Sampling Not Blocking, Post-Merge Review, Self-Merge]
---

Agents merge their own work behind an independent verifier, and a human reviews a sample of PRs after they land, instead of gating every PR on a human read. When the same flaw repeats, the human fixes the environment. Review depth follows blast radius and whether the change can be reverted.

## Explanation

- [[poteto]] does no pre-merge review: poteto reads the commit history each morning and scrutinises a sample of PRs ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- "Did you taste every dish?" With several restaurants you cannot; a quality supervisor samples ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Correction: revert or modify, and add the missing lint rule; fix the kitchen, not the cook. The first night of autopilot was frightening; poteto now "sleeps better" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- It depends on verifiability: where verification is weak, the human gate stays ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Tan: domains not verifiable programmatically (medical, legal, financial) still need humans ([[2026-10-13 Modern AI Engineering Workbook]]).
- poteto's talk: code review "has now really shrunk into looking at verification artifacts instead" (videos, screenshots, diagrams, formal verification) ([[2026-11-14 All Code Is Slop Except Mine]]).

- [[Matt Pocock]] keeps a human gate but sets its depth by merge danger: a two-way door with a localized blast radius gets "a little" review, every one-way door gets a full one; the aim is to make human review "as painless, as simple, and as kind of optional as we need it to" ([[2026-09-26 Fixing the PR Bottleneck]]). Inference: this is pre-merge triage by risk, a step short of sampling after merge.

### Who self-merges

- Pre-merge human review is kept by Stripe, Spotify, Shopify, Microsoft and Faire. Self-merge behind automated verification: OpenAI's internal product, [[StrongDM]], Tan's Cursor setup and [[Steve Yegge]]; all four self-mergers are greenfield-ish or single-team with heavy harness investment ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[OpenAI]] relaxed merge gates and lets [[Codex]] squash-merge its own PRs, noting this would be irresponsible at low throughput ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- [[pstack]] `autopilot-full`: one cloud agent owns each PR; "no owner merges on its own verdict"; a fresh verifier swarm runs at the code-ready head and after every patch-changing push; only a clean verdict on the merging patch (head SHA, base SHA, `git patch-id`) authorises merge ([[2026-10-13 Modern AI Engineering Workbook]]).
- pstack `shipping`: one verifier per PR, verdict from an agent that did not write the code, land only the contiguous verified run from the bottom; `autopilot-stack` keeps merge authority with the operator; `babysit` never authorises merging ([[2026-10-13 Modern AI Engineering Workbook]]).
- Graduated policy (Firecrawl): mechanical and reversible changes auto-merge; a scoped fix gets one review; a non-trivial agent PR gets two (Faire's practice); auth, payments and data deletion need a named domain owner ([[2026-10-13 Modern AI Engineering Workbook]]).
- Cursor Rollouts write a monitoring plan before merge with a revert PR awaiting approval; the Linux kernel uses an `Assisted-by:` trailer ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Dex Horthy]] and the [[Anti-Slop Manifesto]]: people may stop reading most code but still review a plan, a design or a result; the subset depends on the stakes; "there will always be alpha in reviewing something". Horthy also cites a Faros study: 30% of PRs merge without review, with more incidents per PR and more bugs per developer ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Clarification of the Faros figure above: the report says PRs merged with no review (human or agent) are up 31.3% between low and high AI adoption. This is a relative change; the report gives no share of PRs that merge unreviewed. Incidents per PR are up 242.7% and bugs per developer up 54% (correlations in vendor telemetry) ([[2026-12-06 Faros AI Engineering Report 2026]]).
- Faros recommends a gate by risk: human, trusted agent, or both ([[2026-12-06 Faros AI Engineering Report 2026]]).
- Manifesto text: "For now, we still review at least some subset of the outputs. What subset depends on the stakes" ([[2026-12-06 No AI Slop Manifesto]]).
- [[Laurie Voss]] (July 2026): the human checkpoint survives where correctness isn't cheaply checkable, where the blast radius is large (security-conscious teams answer "an immediate no" to dropping human review), and wherever someone has to put their name on the result ([[2026-09-30 The Death of the Code Review]]).
- The opposite tactic, by area rather than by sample: [[Conductor]]'s slop-free zones always get strict human review (the migrations file is gated in CI; docs, CLAUDE.md files and skills get careful work), while other parts of the codebase are handled "very loose" ([[2026-09-27 Orchestras Not Factories]]).
- The opposite end ([[Dioxus]], July 2026): "we still review our code, line by line"; AI review spots bugs first, "but we still do like to read the code that we ship". The project is foundational open source with many PRs from strangers who glue solutions in place, and "the code is the product" ([[2026-09-11 Building Ambitious Software]]).
- Robinhood (Nov 2026) skips human review for about 60% of data-pipeline PRs, chosen by risk score and change class rather than by sampling ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]).
- Three lanes by merge risk (Qodo, Dec 2026; vendor talk): low → auto-approve "only if findings pass too. Unknown never does"; medium → focused human review, "the riskiest parts first. Minutes, not an hour"; high → deep guided review, "a human, even with zero findings", possibly of the spec and plans too. Even a 30% green lane raises throughput a lot ([[2026-12-04 Should This Merge]]).

![[raw/assets/software-factories/ai-engineer/2026-12-04-should-this-merge-itamar-friedman-qodo/00-07-06.jpg]]
- Approval policies (Gitar/[[Sonar]], Oct 2026): docs, non-breaking dependency bumps, security patches and low-risk internal tooling can be auto-approved by plain-English rules; payments or auth need a human; the authoring agent never approves its own change, nor another agent acting for the same author, and the engineer who prompted it counts as an author ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).
- [[Cursor]]'s agentic code owners auto-approve low-risk PRs and send higher-risk ones to the engineer with recent history in that code, which also keeps that person's context fresh (April 2026) ([[2026-04-28 Building Your Own Software Factory Cursor]]).
- StampHog at [[PostHog]] approves simple PRs when the author has a good history in that part of the codebase; after one PR went from scout to merge with no human, PostHog blocked that path at prompt and sandbox level (November 2026) ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- [[Greptile]] (June 2026): almost a fifth of the PRs it reviews merge with no human review or testing, and the company wants that share higher "within the guard rails" ([[2026-09-27 AI-Generated Code Is Already Competing With Human Code]]).
- Outside code (Soal Labs, 2026): extracted fields and entity merges above a high confidence threshold are auto-accepted with sampling or spot checks, the middle band goes to a person ([[2026-12-03 From Filesystems to Databases]]).
- Comprehension, not time (Mike Krieger, Anthropic, 2026): review is bottlenecked on "human ability to even like fully conceptualize" the change; PRs carry an artifact of intent and trade-offs, he has Claude investigate his questions rather than reading every line, and cosmetic changes are fixed forward ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).
- No review at all ([[Amp]], November 2026): "No code review. Push to main." About 130 production deploys a day and about 10 minutes median from push to production (self-reported); the CEO says "the code review process is what creates the risk" and replaces it with tiny pushes, added logging, an hour of agent monitoring between steps, shadow systems and agent-produced proof ([[2026-11-25 How 21 People Built a 100M Agent Company]]).

## Related Ideas

- [[One-Way and Two-Way Doors]]: reversibility is the variable that decides whether sampling is safe.
- [[Dark Factory]] removes the human reader entirely; sampled review keeps a human, after the merge.
- [[Code Review Agents]] and [[Agent Verification]] provide the independent verdict that replaces the pre-merge human.
- [[Encode Lessons in Structure]]: what the sample finds becomes a lint rule or constraint, not a comment.
- [[Progressive Autonomy]]: sampling is the last rung ("step away").
- [[Multimodal Code Review]]: the other answer to too much code, which slices one large PR into several views ([[2026-12-12 How to Review AI-Generated Code]]).

## Open Questions

- Critique: sampling fails on one catastrophic change (Hacker News on OpenAI's post); post-merge review works only where a bad merge is cheap to revert ([[2026-10-13 Modern AI Engineering Workbook]]).
- The workbook says no self-merging team publishes a revert rate, and the best evidence for agent PR safety is Microsoft's revert parity (agent 0.6% vs human 0.8%) under human review. poteto's later talk reports a steady revert rate of about 0.5% for the Grok Bot team, self-reported ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-14 All Code Is Slop Except Mine]]).
- Line-by-line versus sampling: Dioxus reads every PR ([[2026-09-11 Building Ambitious Software]]); poteto samples after merge ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Inference: consistent with Voss's blast-radius rule, since a framework's patch release can break APIs "that millions of people rely on"; but no source measures where the line falls.
