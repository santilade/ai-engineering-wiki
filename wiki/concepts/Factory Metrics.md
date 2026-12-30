---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/web/factory-inside-the-software-factory]]", "[[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]", "[[raw/software-factories/web/no-ai-slop-manifesto]]", "[[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]"]
related: ["[[Factory Benchmarks]]", "[[Software Factory]]", "[[Sampled Review]]", "[[Dark Factory]]", "[[Agent Benchmarks]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Shopify River]]", "[[StrongDM]]", "[[Steve Yegge]]", "[[poteto]]", "[[OpenAI]]", "[[Anthropic]]", "[[Cursor]]", "[[METR]]", "[[Warp Factories]]", "[[Harness Engineering]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-30 Validation Engineering Research]]", "[[Grok Bot]]", "[[Codex]]", "[[Warp]]", "[[Factory as Code]]", "[[Gardening Loops]]", "[[Evaluation Engineering]]", "[[Helios vs Warp Factories]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Don't Automate a Bad Loop]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Laurie Voss]]", "[[Theory of Constraints]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, metrics]
aliases: [Published Factory Numbers, Software Factory Metrics]
---

The throughput, quality, cost and review-policy numbers that organisations running agent coding at scale have published, and how to read them. Most numbers are self-reported throughput; almost none report incident rate or cost per merged PR.

## Explanation

### Published numbers

All rows below are relayed by the workbook unless another source is cited ([[2026-10-13 Modern AI Engineering Workbook]]):

| Organisation | Date | Throughput | Quality | Cost | Review policy |
| --- | --- | --- | --- | --- | --- |
| [[OpenAI]] internal product (Codex) | 11 Feb 2026 | ~1,500 PRs in ~5 months; ~1M lines; ~3.5 PRs per engineer per day; 3 to 7 engineers; 0% hand-written | Not published | Not published | Codex often squash-merges its own PRs |
| [[Stripe Minions]] | Feb to Mar 2026 | 1,300+ PRs per week, up from 1,000 | Not published | Not published | Every PR human-reviewed |
| [[Spotify Honk]] | Nov 2025 to Mar 2026 | 1,500+ merged (Nov 2025); 1,000 merged per 10 days (Mar 2026) | LLM judge vetoes ~25% of sessions; agent course-corrects ~50% | Not published | Standard review; review is the bottleneck |
| [[Shopify River]] | 28 May 2026 | 3,536 co-authored PRs in 30 days; 1 in 8 of all merged PRs | Not published | Not published | Not described |
| Microsoft dotnet/runtime | 23 Mar 2026 | 878 Copilot agent PRs (14%), 535 merged | 67.9% success vs 87.1% for humans; revert 0.6% vs 0.8%; success 38.1% to 69% after instruction files | Not published | Human review; top 10 reviewers wrote 61% of comments |
| [[StrongDM]] | 6 Feb 2026 | Not published | Satisfaction over holdout scenarios; 90% gate | At least $1,000 per engineer per day | No human writes or reviews code |
| [[poteto]] (Cursor, Grok Bot) | Aug to Sep 2026 | ~2,000 to 2,500 PRs per month, self-reported, mostly maintenance | No revert or incident rate | Setup took months | Self-merge behind verifier agents; sampling after landing |
| [[Steve Yegge]] Wheelhouse | Aug 2026 | ~175 commits per day, up to 250 | ~88% of OSS PRs merged, median ~15 h | ~69B tokens in Jul 2026 (96% cache hits), ~$87k list, ~$2,800 actual | Agentic review |
| [[Anthropic]] C compiler | 5 Feb 2026 | ~100,000-line Rust compiler; 16 agents; ~2,000 sessions in two weeks | ~99% on GCC torture tests | Just under $20,000 | No orchestrator; file-based task locks |
| [[Cursor]] Projects | 10 Sep 2026 | New users merge ~30% more PRs; heavy users 6x | Security Reviewer acceptance 45-50% up to 60-70% | Five subagents ~5x tokens | Close review at first, lighter later |
| Faire | 4 Aug 2026 | 5x PR throughput | 73% review-comment acceptance; agentic testing caught 30% of escaped bugs | Not published | Two reviews on non-trivial agent PRs |

### Other primary numbers

- poteto's talk: poteto shipped 3,000 PRs to production in the previous month, after six months of work; the Grok Bot team shipped 11,000 PRs last month, about 227 people contributed in October, a stable release ships about once a day, and the relative revert rate is steady at about 0.5% ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- poteto reviewed about three colleague PRs a day in 2024 and about 300 now ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Warp's internal factory, last 7 days: 310 PRs opened, 175 merged; 16.6 human interactions per PR; median cycle time kickoff to merge 13h; cost per PR $17.63 ($5,466.13 total) split into compute, platform and inference ([[2026-11-30 Warp Factories Talk]]).
- Warp's improvement layer tracks autonomy, cost and cycle time as metrics ([[2026-11-30 Warp Factories Talk]]).
- Spotify (QCon London, Mar 2026): 1,000 merged PRs every 10 days ([[2026-11-30 Validation Engineering Research]]).
- Faros AI Engineering Report 2026 (22,000 developers, more than 4,000 teams, about 2 years of telemetry; change per team between its lowest and highest AI-adoption quarters; vendor data, correlations): tasks per developer +33.7%, PR size +51.3%, median time in PR review +441.5%, code churn +861%, incidents per PR +242.7%, bugs per developer +54%, PRs merged with no review +31.3%; 25% of PRs reviewed by AI agents ([[2026-12-06 Faros AI Engineering Report 2026]]).
- Horthy's essay: Ramp, Stripe, WorkOS and Brex say agent factories ship about 75% of their code (as cited by the author) ([[2026-12-06 Why Software Factories Fail]]).
- SlopCodeBench October 2026: a full campaign costs $178.51 to $1,550.07 per model setup ([[2026-10-15 SlopCodeBench Update October 2026]]).
- Relayed on [[Patrick Debois]]'s slides (Nov 2026): merged changes a day at [[Anthropic]] went from 2,500 to 30,000+ between May and September 2026 (cited to anthropic.com/engineering/redesigning-source-control); agents wait on a person for about 80% of interactive session time (Anthropic); agent incidents include "50+ review rounds overnight on one PR" ([[2026-12-14 Multiplayer Software Factories]]).
- [[Lydia Hallie]] ([[Anthropic]], November 2026) gives the Anthropic figure first-hand: "about 2,500 changes a day in May to more than 30,000 a day in September", citing an Anthropic blog post from October; she does not say whether "changes" are merged PRs ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Anthropic's August 2026 study (1,053 paid testers, one dangerous command swapped in per session): about 14% of people caught it, auto mode blocked 89% ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Relayed on [[Laurie Voss]]'s slides (AI Engineer New York, Oct 2026; citations one line each, not checked): NBER, 100,000+ GitHub developers: agents mean +741% code, +30% releases; LinearB, 8M PRs: agent PRs wait 4.6x longer for a reviewer; Cisco / SmartBear: review accuracy collapses past ~450 lines an hour; Faros, 22,000 developers: time in review +440%, incidents per PR +240%, merged with no review +31% (matches the Faros report's +441.5%, +242.7% and +31.3%); Anthropic: 80%+ of merged production code written by Claude; GitHub Copilot does more than 1 in 5 code reviews on GitHub; four AI reviewers on 146 PRs flagged 617 lines, none flagged by all four ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

### How to read them

- Throughput is not comparable: Spotify and Stripe are migration-heavy maintenance, poteto's is mostly maintenance, OpenAI's is greenfield ([[2026-10-13 Modern AI Engineering Workbook]]).
- Some figures are untraceable: BCG Platinion's 650 AI PRs per month for Spotify has no footnote; Stripe's "40% of daily code" and "$2,400/month saved per developer" could not be traced to Stripe ([[2026-10-13 Modern AI Engineering Workbook]]).
- Quality critiques: [[METR]] found about half of SWE-bench-passing PRs would not be merged by maintainers; GitClear saw refactoring fall from 25% to under 10% and copy/paste rise from 8.3% to 12.3%; DORA 2025 found AI adoption negatively correlated with delivery stability ([[2026-10-13 Modern AI Engineering Workbook]]).
- LOC and PR counts measure activity, not value ([[2026-10-13 Modern AI Engineering Workbook]]).
- 2,500 PRs are not 2,500 features: most of poteto's are gardening (bug fixes, performance work, banned-pattern removal, migrations) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Manifesto: what shipped and who uses it matters more than lines of code, PRs merged, tokens spent or parallel agents ([[2026-12-06 No AI Slop Manifesto]]). Factory: measure repair and review time against patch time, not completed sessions ([[2026-07-18 Inside the Software Factory]]).
- Voss: "741% more code was never the point". "Measure what ships, not what's written": not lines of code or PRs opened, but what ships, what reviewers accept (how often review comments get acted on) and the gap between "tests pass" and "would merge"; "the last reviewer is production", and watching it there with a model grading it is an eval ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

### What to instrument

- No practitioner publishes incident rate or token cost per PR. A new factory should measure from day one: merge rate by task size, revert and regression rate against a human baseline, judge-veto and course-correction rates, review-comment acceptance, and token spend per merged PR (tag CI runs by agent branch prefix) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Warp: measure cost per PR and the share spent on scoring and benchmarking, then extrapolate; "really set up something that you can measure and improve" ([[2026-11-30 Warp Factories Talk]]).
- Lloyd (Sep 2026): measure factory efficiency as how much software shipped against its cost "in terms of human time and token time", and improve it over time ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

## Related Ideas

- [[Factory Benchmarks]] replay fixed tasks while changing one variable; factory metrics are live production numbers that mix many variables.
- [[Agent Benchmarks]] are public model benchmarks; the METR result shows why they overstate mergeability.
- [[Sampled Review]] and [[Dark Factory]] are the review policies the numbers are meant to justify.

## Open Questions

- The workbook says no self-merging team publishes a revert rate; poteto's talk (November 2026, after the workbook) gives about 0.5% for the Grok Bot team. The talk number is self-reported, without a human baseline ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- poteto's monthly PR count differs by source: "2,500" (post title), "about 2,000" (talk audio) and 3,000 (a later talk, for a different month) ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Spotify's LLM judge veto rate is listed as current in the workbook, but the validation research says the March 2026 rewrite removed the judge ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Validation Engineering Research]]).
