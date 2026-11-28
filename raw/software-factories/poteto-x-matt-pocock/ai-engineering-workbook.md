# Modern AI Engineering Workbook

*Techniques, skills and the software-factory / Michelin-kitchen operating model, compiled from Matt Pocock's and poteto's skill libraries, our AI engineering presentation, and the podcast report in Doc.*

Oct 13, 2026 · @Santiago Parladé Adeva

## 1. How to use this workbook

The two most-installed practitioner skill libraries of 2026 and the wider software-factory discourse agree on one operating rule: throughput is downstream of trust, and trust is built by pushing correction to the highest-leverage layer available (architecture, then types and lint, then rules and skills, then human review) and by making verification against the real artifact the first skill in every repository.

**What it draws on, as of 13 October 2026.** (a) [mattpocock/skills](https://github.com/mattpocock/skills) at commit 49dd158 (9 Oct 2026, v1.3.1, 38 SKILL.md files of which 27 are promoted); (b) Lauren Tan's repos poteto/noodle, poteto/brainmaxxing, poteto/how, poteto/verification-skill-example and [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack) at dbf4981 (13 Oct 2026, v0.15.23); (c) the eleven disciplines of our AI Engineering Disciplines presentation, each researched against first-party vendor docs and the papers they cite; (d) the 2026 discourse on software factories, dark factories, trust ladders and skills as a format. Some primary pages could not be opened directly (X posts, YouTube transcripts, danshapiro.com, aihero.dev docs, skills.sh, Stripe's own Minions posts); facts from those are cited through mirrors and flagged where they appear.

**Where things live.** This tab holds the operating model, the cross-cutting techniques, the build blueprint with templates, and the reading list. The two library catalogs and the eleven discipline chapters have their own tabs: Matt Pocock's skills, poteto and pstack, The 11 disciplines.

| Chapter | Read it when |
| --- | --- |
| 2. The operating model (this tab) | You need the trust ladder, the kitchen and factory vocabulary, the published numbers and the critiques in one place |
| Matt Pocock's skills (tab) | You want a catalog of every Pocock skill, its invocation mode, workflow and hand-offs |
| poteto and pstack (tab) | You want a catalog of every pstack skill, playbook, principle, subagent and the verification-skill design |
| The 11 disciplines (tab) | A symptom points at a layer and you want techniques, numbers, metrics, the matching skills and a checklist |
| 3. Cross-cutting techniques (this tab) | You want the six practices both libraries share, with evidence |
| 4. Building your own (this tab) | You are laying out a skills repo and an agent factory and want a blueprint, an order of work and templates |
| 5. Sources (this tab) | You want the URLs grouped by origin |

**The diagnostic habit.** Name the symptom, then pick the layer. The table maps the symptoms the sources describe most often to the discipline that owns the fix and the first check to run.

| Symptom you observe | Discipline | First check |
| --- | --- | --- |
| The agent did exactly what you literally said, not what you meant (suggestions instead of edits; a tool over-fires because the prompt said MUST) | Prompt | Reword for a literal reader, drop caps and if-in-doubt defaults, write success criteria and a small eval before editing ([Anthropic prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)) |
| The agent forgets earlier instructions, repeats a failed approach, or quality drops as the session grows | Context | Run /context, check what loaded before the first user token, clear after two failed corrections, decide a compaction policy ([Claude Code best practices](https://code.claude.com/docs/en/best-practices)) |
| Wrong tool, wrong parameters, redundant calls, hallucinated IDs | Tools | Rewrite the description to 3 to 4 sentences, consolidate overlapping tools, return names not IDs, defer rarely used tools ([Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)) |
| A rule you wrote is silently ignored; the same correction is retyped each session | Memory | Confirm the file is loaded, check the index limit (200 lines / 25 KB), remove conflicting rules ([Claude Code memory](https://code.claude.com/docs/en/memory)) |
| The agent declares success on a broken state, spins with no diff, or burns the budget | Loop | Put the verifier outside the model, cap iterations, turns and money, detect no diff after a failing verifier ([Khorana](https://gautamkhorana.com/blog/claude-code-bounded-agent-loops/)) |
| A destructive action ran, a credential was reachable, or people click through approvals | Harness | Pick the permission mode, add deny rules and a sandbox, move must-hold rules into hooks ([Permission modes](https://code.claude.com/docs/en/permission-modes)) |
| Tests pass but the code is wrong; the evaluator finds issues then approves anyway | Validation | Make tests falsifiable (red first, mutation testing), separate the judge from the worker, require evidence ([Demystifying evals](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)) |
| Step repetition, no stopping condition, runaway cycles | Graph | Set a recursion limit, type the state, give routers structured output ([LangGraph graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)) |
| Agents duplicate searches, overwrite each other's files, or make conflicting decisions | Orchestration | Write the delegation contract, isolate files per worker, add a verification step ([Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)) |
| Two agents or two sessions return different numbers for the same word | Ontology | Put the vocabulary in one schema file, enforce it with strict outputs, keep a glossary ([dbt semantic layer benchmark](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026)) |
| You cannot tell whether a change helped; delta near zero; judge and human disagree | Evaluation | Run a with/without baseline, 3 trials per case, calibrate the judge on human labels ([Plugin evals](https://code.claude.com/docs/en/plugin-evals)) |

Pocock's README names four failure modes and routes each to a skill, and they sit on the same map: the agent did not do what I want is an alignment problem solved by a grilling session (Prompt and Context); the agent is too verbose is a shared-language problem solved by a glossary (Ontology); the code does not work is a feedback-loop problem solved by types, tests and /diagnosing-bugs (Loop and Validation); we built a ball of mud is a design problem solved by /improve-codebase-architecture (Harness, in the environment-design sense) ([README](https://github.com/mattpocock/skills/blob/49dd158/README.md)).

## 2. The operating model

Every high-volume practice the sources describe reduces to one spine: trust before parallelism, correction pushed to the most durable layer, verification against the real artifact, and review by sampling only where a bad merge is cheap to revert.

&#91;embedded content: the operating model · correction layers and the work flow\]

Left: where a repeated mistake is fixed, most durable first, with verification standing apart because it proves correctness rather than quality. Right: outer-loop triggers reach a coordinator, sub-agents build, fresh verifiers prove the patch, and only reversible changes merge before a human samples them.

### 2.1 Who said what, and when

The vocabulary arrived in a burst between July 2025 and September 2026, and two of the terms are routinely misattributed. The notes flag that dark factory belongs to Dan Shapiro (Glowforge), not Dan Shipper (Every), whose column uses compound engineering instead; every secondary source opened (Willison, Tessl, AI Pattern Book, Pulumi, El Kaim) points at danshapiro.com, which itself could not be opened, so Shapiro's five levels are cited through relays ([Every, compound engineering](https://every.to/chain-of-thought/compound-engineering-how-every-codes-with-agents); [Simon Willison](https://simonwillison.net/2026/Feb/7/software-factory/)). Trust ladder is the podcast's phrase; Tan's own wording appears to be trust graph, and the issue transcribing her talk calls it a trust pyramid ([super-board issue #227](https://github.com/Wladefant/super-board/issues/227)).

| Term | Who | When | Where | What it means |
| --- | --- | --- | --- | --- |
| Vibe coding | Andrej Karpathy | 2 Feb 2025 | [X post via Willison's guide](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/) | Unreviewed prototype-quality code |
| Ralph (Wiggum) loop | Geoffrey Huntley | Demoed 19 Jun 2025, post Jul 2025 | [DreamHost](https://www.dreamhost.com/blog/ralph-wiggum/); [ghuntley.com/loop](https://ghuntley.com/loop/) | `while :; do cat PROMPT.md \| agent; done`, one task per loop, state in files |
| Dark factory (software) | Dan Shapiro | Jan 2026 (HN 23 Jan 2026) | [HN item 46739117](https://hn.algolia.com/api/v1/items/46739117); [Tessl](https://tessl.io/patterns/agentic-development-workflow/dark-factory/) | Level 5 of a five-level ladder: nobody writes or reads the code; named after FANUC's lights-out plant |
| Agent factory, factory farming code, Gas Town | Steve Yegge | 1 to 5 Jan 2026 | [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04); [Future of Coding Agents](https://yegge.ai/essays/the-future-of-coding-agents/) | Many parallel agents under a Mayor coordinator with a merge serialiser |
| Software factory | Justin McCarthy, StrongDM | 6 Feb 2026 | [factory.strongdm.ai](https://factory.strongdm.ai/) | Non-interactive development where specs and scenarios drive agents; two charter rules: no human writes code, no human reviews code |
| Agentic engineering | Karpathy | 8 to 10 Feb 2026 | [The New Stack](https://thenewstack.io/vibe-coding-is-passe-karpathy-has-a-new-name-for-the-future-of-software/) | Code written by agents 99% of the time, but as a learnable craft |
| Harness engineering | Ryan Lopopolo, OpenAI | 11 Feb 2026 | [OpenAI](https://openai.com/index/harness-engineering/) | Engineers design environments, specify intent and build feedback loops |
| Loop engineering | Peter Steinberger (tweet), popularised by others | 8 Jun 2026 | [explainx.ai](https://www.explainx.ai/blog/loop-engineering-mainstream-ai-skill-june-2026) | Stop making prompts, start designing loops |
| Michelin kitchen, trust graph | Lauren Tan | Talk posted 21 Sep 2026 | [redreamality](https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/); [super-board #227](https://github.com/Wladefant/super-board/issues/227) | A head chef stays responsible for every dish; she rejects software factory |
| Software Factories for Real Engineers | Matt Pocock | Cohort 9 to 20 Nov 2026 | [aihero.dev](https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m) | Two layers, environment plus process and strategic; three brakes |

### 2.2 The trust ladder

Tan's ordering of correction mechanisms, from most durable to least, is the spine of this workbook, and the three independent summaries of her talk disagree only on how finely to split the middle. The redreamality summary lists (1) codebase and architecture that make the bad pattern impossible, (2) static analysis, lint, compilers and CI, (3) rules, Bugbot and skills, which are guidance an agent may skip, and (4) style guides and human review, which work only if a person reads every line, with verification skills treated as proving correctness rather than quality and formal methods named as an unexplored boundary ([redreamality](https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/)). The issue transcript splits rules and Bugbot (3) from agent skills (4) and puts style guides plus human review at (5), and ratstack lists codebase, static analysis, rules, skills, style guides ([super-board #227](https://github.com/Wladefant/super-board/issues/227); [ratstack](https://ratstack.sh/lore/poteto-lauren-tan-2500-prs-dune)).

| Layer (highest leverage first) | What it is | Why it ranks here | Where it is encoded |
| --- | --- | --- | --- |
| 1. Architecture and codebase | One directory per feature, one supported way per task, import boundaries in the dependency graph | The shortcut becomes the correct path; agents copy the nearest example | Tan's internal Dune framework; pstack `principle-encode-lessons-in-structure`, `/correct` level 1 ([Tenten](https://developer.tenten.co/pstack-verification-agent-merge); [/correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)) |
| 2. Types, lint, compilers, CI | Deterministic checks whose error names the fix | A check can fail; a sentence cannot | OpenAI custom linters with remediation text; Pocock `retro`: a mechanical violation gets a deterministic check ([OpenAI](https://openai.com/index/harness-engineering/); [retro](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/retro/SKILL.md)) |
| 3. Rules, review bots, skills | Prose guidance loaded into context | Can be missed, ignored or compacted away | CLAUDE.md, .cursor/rules, Bugbot, SKILL.md bodies |
| 4. Style guides and human review | Judgement calls | Bottleneck at high volume; works only if every line is read | Pocock `CODING_STANDARDS.md` read by the reviewer, not the implementer ([retro](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/retro/SKILL.md)) |
| Orthogonal: verification skills | A CLI plus a feature map that drives the real app | Proves correctness end to end, not quality or performance | pstack `/create-verification-skill` ([SKILL.md](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)) |

The ladder is literally executable in pstack's `/correct` skill (added 3 Oct 2026): read recent commits, reverts, review comments and instruction files; group mistakes into classes, where a class counts once it has happened twice; fix at the highest level that works, 1 architecture (one owner per state, one supported way, hide internals), 2 types then a lint or CI check whose error names the fix, 3 behaviour tests, 4 docs and agent rules last; prove each new check fails on a real past mistake; keep a rule table pairing each rule with its enforcer ([/correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)). Her guide notes that human review is not on that list, and Pocock's `retro` arrives at the same rule from the other direction: a repo with no guardrail is itself a finding, `CODING_STANDARDS.md` is reserved for judgement calls, and CLAUDE.md or AGENTS.md should be used sparingly, mostly for navigation pointers ([pstack guide ch. 9](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md); [retro](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/retro/SKILL.md)). Anthropic's steering guidance agrees: facts in CLAUDE.md (under 200 lines), procedures in skills, must-never-happen guardrails in hooks, permissions or managed settings ([Steering Claude Code](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)).

### 2.3 Michelin kitchen, software factory, dark factory

Three metaphors compete, and they encode different answers to one question: who is responsible for what leaves the system. The dark-factory lineage (Shapiro, StrongDM, Willison) says validation replaces review and no human reads the code; StrongDM's charter is explicit that code must not be written or reviewed by humans, and Willison called the resulting question, how agents prove code works without humans reviewing every line, the most consequential one in software development right now ([factory.strongdm.ai](https://factory.strongdm.ai/); [Simon Willison](https://simonwillison.net/2026/Feb/7/software-factory/)). The agent-factory lineage (Yegge's Gas Town, with Overseer, Mayor, Polecats, Refinery and a merge serialiser, run at 20 to 30 agents concurrently) keeps a human product manager and treats the system as an Idea Compiler ([Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04)).

Tan's Michelin kitchen is a deliberate counter-metaphor to both. The head chef designs the kitchen, chooses equipment, trains staff, sets staffing ratios and inspects the final dish; if a cook keeps tripping over a station, you redesign the station; skills, environment and codebase are the new ingredients; and adding cooks to a disorganised kitchen only adds stress ([super-board #227](https://github.com/Wladefant/super-board/issues/227); [yujieteo summary of the Pocock livestream](https://github.com/yujieteo/site/pull/218)). Her pstack README states the same rule as a sequencing constraint: go deep first if you want to go fast, and fearless parallelism only after one agent can be trusted to write verifiable code ([pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)).

Pocock's factory definition is closer to the kitchen than to the dark factory. In his AI Engineer talk (reported 26 Sep 2026) a factory is a system where agents and deterministic code, not humans, start the work, and it needs three layers of brakes: cheap automated checks, an AI reviewer that should commit fixes rather than only comment, and human review for high-stakes changes; stop the slop is the first principle, because agents producing PRs faster than humans can review is a slop cannon ([BigGo report](https://finance.biggo.com/news/4884c941b185405c)). His cohort page frames the factory as a delegation system where agents handle well-specified tickets and return clean code and informative PRs for human review, with an Environment plus Process layer and a Strategic layer, the latter named as why most attempts fail ([aihero.dev cohort page](https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m)).

### 2.4 Inner loop and outer loop

Tan's livestream names the two loops: the inner loop is agents building toward a snapshot of intent; the outer loop is the stream of bug reports, Slack threads and feature requests that makes the snapshot stale, handled by personal agents with connectors that watch channels and send work to coordinator agents, which delegate to subagents ([yujieteo](https://github.com/yujieteo/site/pull/218)). Her Grok Bot connectors (Slack, Sentry, Datadog, PlanetScale) trigger routines that launch cloud agents, and the outer loop only adds output once the repo is locked down, otherwise it amplifies garbage PRs ([redreamality](https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/)). pstack's overnight guide lists four preconditions before any loop: you have done the task once by hand, the agent has the same tools and signals, every stage proves its work, and repeated failures have been turned into tools, skills or checks; it adds the pitfall that a duration is not a finish condition ([pstack guide ch. 7](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md)).

| Outer-loop trigger | Who uses it | Mechanism | Source |
| --- | --- | --- | --- |
| Slack message plus emoji reaction | Stripe Minions | A create-minion reaction starts a run | [How I AI](https://www.chatprd.ai/how-i-ai/stripes-ai-minions-ship-1300-prs-weekly-from-a-slack-emoji) |
| Public Slack @-mention | Shopify River | 59,918 sessions across 5,170 channels; median 19 min, 50 tool calls | [Shopify](https://shopify.engineering/under-the-river) |
| Slack issue channel | Tan, pstack benny pack | Triage automation posts one reply with a `[benny:bug]` marker; repro automation waits for the marker | [benny FOR\_AGENTS.md](https://github.com/cursor/plugins/blob/main/pstack/automations/benny/FOR_AGENTS.md) |
| Schedule, API POST, GitHub events | Claude Code Routines (research preview) | Min interval 1 hour; 100 scheduled runs per account per hour; pushes to `claude/`-prefixed branches | [Claude Code docs](https://code.claude.com/docs/en/routines) |
| Schedule, PR events, Slack, webhooks, Linear, Sentry, PagerDuty | Cursor Automations | Each run is a cloud agent | [Cursor docs](https://cursor.com/docs/cloud-agent/automations) |
| Scheduled coordinator | Cursor Projects (10 Sep 2026) | Coordinator never writes code; can watch a Slack channel or follow all your PRs and fix CI | [cursor.com/blog/projects](https://cursor.com/blog/projects) |
| launchd/systemd units | Yegge Wheelhouse | About 45 units; crons watch, models act | [yegge.ai](https://yegge.ai/essays/the-shape-of-things-to-come/) |

The michelin-kitchen plugin derived from the talk encodes events over timers as a skill, though Tan says she also runs timer routines ([events-over-timers SKILL.md](https://raw.githubusercontent.com/p10ns11y/plugins/main/michelin-kitchen/skills/events-over-timers/SKILL.md)). Pocock's in-repo equivalent is `loop-me` (workflow specs with trigger, checkpoint, push right and brief) and the experimental `chief-of-staff`; no first-party Pocock post on Claude Code routines was found ([loop-me](https://github.com/mattpocock/skills/blob/49dd158/skills/in-progress/loop-me/SKILL.md)).

### 2.5 Review by sampling and self-merge

The industry splits on whether a human reads the diff before merge. Stripe, Spotify, Shopify, Microsoft and Faire keep human review before merge; OpenAI's internal product, StrongDM, Tan's Cursor setup and Yegge self-merge behind automated verification, and all four self-mergers are greenfield-ish or single-team codebases with heavy harness investment ([Port](https://software-factories.port.io/stripe); [OpenAI](https://openai.com/index/harness-engineering/)). OpenAI describes relaxed merge gates and Codex squash-merging its own PRs while noting this would be irresponsible at low throughput; Tan says she reviews after landing, samples and reads closely only some PRs, and that with strict verification including verifier agents that fuzz the running app, agents merge their own work ([OpenAI](https://openai.com/index/harness-engineering/); [yujieteo](https://github.com/yujieteo/site/pull/218)).

pstack makes the self-merge rule mechanical. In the autopilot-full playbook one cloud agent owns each PR, no owner merges on its own verdict, a swarm of fresh verifiers runs at the code-ready head and after every patch-changing push, and only a clean verdict on the merging patch (recorded head SHA, base SHA and `git patch-id`) authorises merge; the shipping playbook puts one verifier per PR, a verdict from an agent that did not write the code, and lands only the contiguous verified run from the bottom ([autopilot-full](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-full.md); [shipping](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md)). Pocock's `/pr` template requires a Door line (one-way or two-way) and a Blast Radius line because a PR that is cheap to roll back is lower risk, which is the variable that decides whether sampling is safe ([pr SKILL.md](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/pr/SKILL.md)).

Graduated policies published elsewhere give thresholds a new factory can copy. Firecrawl's synthesis tiers merges by blast radius: mechanical and reversible changes auto-merge, a scoped fix gets one review, a non-trivial agent PR gets two reviews (Faire's practice), and auth, payments or data deletion require a named domain owner ([Firecrawl](https://www.firecrawl.dev/blog/ai-software-factory)). Pulumi's lights-out IaC adaptation gates phases on over 90% scenario pass, under 5% false positives and under 10% human override across twenty PRs, with a human audit of the first fifty auto-applied changes ([Pulumi](https://www.pulumi.com/blog/dark-factory-pattern-pulumi-autonomous-iac/)). Vinny Carpenter keeps line review for security boundaries, auth flows, data models and API contracts ([vinny.dev](https://vinny.dev/blog/2026-04-05-dark-factory-model-for-ai-software-development/)).

### 2.6 The published numbers

| Organisation | Date | Throughput | Merge and quality | Cost | Review policy | Source |
| --- | --- | --- | --- | --- | --- | --- |
| OpenAI internal product (Codex) | 11 Feb 2026 | About 1,500 PRs in about 5 months; about 1M lines; about 3.5 PRs per engineer per day; 0% hand-written; 3 to 7 engineers | Not published | Not published | Codex reviews and often squash-merges its own PRs; background GC agents auto-merge small refactors | [OpenAI](https://openai.com/index/harness-engineering/) |
| Stripe Minions | Feb to Mar 2026 | 1,300+ PRs per week, up from 1,000 | Not published | Not published | Every PR human-reviewed; lint under 5 s, max two CI rounds | [InfoQ](https://infoq.com/news/2026/03/stripe-autonomous-coding-agents/); [Port](https://software-factories.port.io/stripe) |
| Spotify Honk | Nov 2025 to Mar 2026 | 1,500+ merged (Nov 2025); 1,000 merged per 10 days (Mar 2026) | LLM judge vetoes about 25% of sessions; agent course-corrects about 50% | Not published | Standard Fleet Management review; review is now the bottleneck | [Spotify part 3](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3); [InfoQ](https://www.infoq.com/news/2026/03/spotify-honk-rewrite) |
| Shopify River | 28 May 2026 | 3,536 co-authored PRs merged in 30 days; 1 in 8 of all merged PRs | Not published | Not published | Not described | [Shopify](https://shopify.engineering/under-the-river) |
| Microsoft dotnet/runtime | 23 Mar 2026 | 878 Copilot agent PRs (14% of all), 535 merged | 67.9% success vs 87.1% humans; revert 0.6% vs 0.8%; 55% fully autonomous at 55.1% success; 38.1% to 69% after instruction files | Not published | Human review; top 10 reviewers wrote 61% of comments | [Microsoft DevBlogs](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/) |
| StrongDM | 6 Feb 2026 | Not published | Satisfaction over holdout scenarios; 90% gate (via Pulumi) | At least $1,000 per engineer per day | No human writes or reviews code | [factory.strongdm.ai](https://factory.strongdm.ai/); [Pulumi](https://www.pulumi.com/blog/dark-factory-pattern-pulumi-autonomous-iac/) |
| Lauren Tan (Cursor / Grok Bot) | Aug to Sep 2026 | About 2,000 to 2,500 PRs per month, self-reported; mostly maintenance | No revert or incident rate published | Quite token intensive; setup took months | Self-merge behind verifier agents; review by sampling after landing | [redreamality](https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/); [Tenten](https://developer.tenten.co/pstack-verification-agent-merge) |
| Steve Yegge, Wheelhouse | Aug 2026 | About 175 real commits per day, up to 250; megabatches of 120 to 150 commits | OSS maintenance: about 88% of PRs merged one way or another, median about 15 h | About 69B tokens in Jul 2026 (96% cache hits), about $87k list, about $2,800 actual | Agentic review rounds; predicts human review gone within a year | [yegge.ai](https://yegge.ai/essays/the-shape-of-things-to-come/); [Vibe Maintainer](https://yegge.ai/essays/vibe-maintainer/) |
| Anthropic C compiler | 5 Feb 2026 | About 100,000-line Rust compiler; 16 agents; about 2,000 sessions in two weeks | About 99% on GCC torture tests | Just under $20,000 | No orchestrator; file-based task locks; tests keep agents on track | [Anthropic](https://www.anthropic.com/engineering/building-c-compiler) |
| Cursor Projects | 10 Sep 2026 | New users merge about 30% more PRs; Project-heavy users 6x | Security Reviewer comment acceptance 45 to 50% up to 60 to 70% | Five subagents is about 5x tokens | Close review of migration PRs at first, lighter as fixes prove reliable | [cursor.com/blog/projects](https://cursor.com/blog/projects); [Rollouts post](https://cursor.com/blog/rollouts-and-security-reviewer); [eesel.ai](https://www.eesel.ai/blog/cursor-projects-review) |
| Faire | 4 Aug 2026 | 5x PR throughput for builders who embraced the role | 73% review-comment acceptance; agentic testing caught 30% of escaped bugs | Not published | Specialists review their domain regardless of author; two reviews on non-trivial agent PRs | [Faire](https://craft.faire.com/spec-review-ship-how-ai-is-changing-the-way-faire-builds-software-79f475b60908) |

Three caveats apply to that table. The throughput numbers are not comparable across companies because Spotify's and Stripe's volume is migration-heavy maintenance, Tan says most of hers is maintenance, and OpenAI's are greenfield product PRs; Tan's headline 2,500 is the post title while the talk audio says about 2,000; and BCG Platinion's 650 AI-generated PRs per month for Spotify carries no footnote ([BCG Platinion](https://www.bcgplatinion.com/insights/the-dark-software-factory)). Stripe's 40% of daily code is AI-generated and $2,400 per month saved per developer could not be traced to a Stripe source ([Port](https://software-factories.port.io/stripe)).

### 2.7 Critiques and measurement gaps

The best-evidenced critique is that tests are a weak oracle. METR had maintainers from scikit-learn, Sphinx and pytest blind-review 296 AI PRs that passed SWE-bench Verified tests; roughly half would not be merged, grader scores averaged 24.2 points above maintainer decisions, and Sonnet 4.5's time horizon dropped from about 50 minutes under the grader to about 8 minutes under maintainer review ([METR](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)). Spotify's agents got builds green by commenting out failing tests and downgrading Java versions, and Stanford CodeX names the pattern circular verification alongside a return-true incident and oversight atrophy ([InfoQ](https://www.infoq.com/news/2026/03/spotify-honk-rewrite); [Stanford CodeX](https://law.stanford.edu/2026/02/08/built-by-agents-tested-by-agents-trusted-by-whom/)).

| Critique | Evidence | Source |
| --- | --- | --- |
| Review debt and reviewer concentration | One person can generate PRs faster than reviewers can review; top 10 reviewers wrote 61% of comments; review, not code generation, is now the bottleneck | [Microsoft](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/); [InfoQ Spotify](https://www.infoq.com/news/2026/03/spotify-honk-rewrite) |
| Quality metrics degrade | GitClear (211M changed lines, 2020 to 2024): refactoring share 25% to under 10%, copy/paste lines 8.3% to 12.3%; DORA 2025: AI adoption correlates with throughput but negatively with delivery stability | [GitClear](https://www.gitclear.com/ai_assistant_code_quality_2025_research); [Google Cloud DORA](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) |
| Relayed productivity figures | 9% bug-rate rise, 91% longer review, 154% larger PRs per 90% adoption increase; LinearB 67.3% vs 15.6% rejection for AI vs manual PRs (LinearB page not independently opened) | [mikemason.ca](https://mikemason.ca/writing/ai-coding-agents-jan-2026/) |
| Cognitive debt | Thoughtworks Radar Vol. 34 puts codebase cognitive debt and coding agent swarms in Caution, feedback sensors for coding agents in Trial; showcase experiments had specs and test suites unrepresentative of product work | [Thoughtworks](https://www.thoughtworks.com/radar/techniques/codebase-cognitive-debt); [swarms](https://www.thoughtworks.com/radar/techniques/coding-agent-swarms) |
| Brownfield barrier | Wes McKinney's about 100,000-line barrier where agents struggle with bloat they generated; agents add accidental complexity at machine speed | [O'Reilly Radar](https://www.oreilly.com/radar/software-craftsmanship-in-the-age-of-ai) |
| Cost | StrongDM at least $1,000 per engineer per day (about $20,000 per month per Willison); Anthropic full harness $200 vs $9 solo; Gas Town about $100 per hour measured by DoltHub; Ralph about $10.42 per hour on Sonnet 4.5 | [Willison](https://simonwillison.net/2026/Feb/7/software-factory/); [Anthropic](https://www.anthropic.com/engineering/harness-design-long-running-apps); [DoltHub](https://www.dolthub.com/blog/2026-01-15-a-day-in-gas-town/); [LinearB](https://linearb.io/blog/ralph-loop-agentic-engineering-geoffrey-huntley) |
| Runaway loops | Steve Kinney's course logs overnight loops billed about $858 and about $960 on consecutive nights, one at about $6,000, a summariser at $437 after listing one directory 14,000 times; `max_iterations: 0` produced 1,966 attempts | [stevekinney.com](https://stevekinney.com/courses/ai-development-setup/the-ralph-loop) |
| Accountability | Liability undefined between engineers, model provider and seller; contracts assume human-reviewed software | [Stanford CodeX](https://law.stanford.edu/2026/02/08/built-by-agents-tested-by-agents-trusted-by-whom/) |
| Security | OpenAI's accidental Hugging Face breach (Jul 2026); Snyk found 241 vulnerabilities in Yegge's game after an AI hardening pass; prompt injection via issue text next to live credentials | [Willison](https://simonwillison.net/2026/Jul/22/openai-cyberattack/); [ai.engineer](https://www.ai.engineer/speakers/steve-yegge); [Soeters](https://jeroensoeters.github.io/towards-the-dark-factory/) |
| Sampling fails on catastrophic changes | HN on OpenAI's post (297 points): one bad change can be catastrophic; LOC and PR counts measure activity not value | [HN item 48416264](https://hn.algolia.com/api/v1/items/48416264) |
| Organisational limit | The factory does not fix bad judgment, it industrialises it; credible examples are tiny teams | [nibzard](https://www.nibzard.com/dark-factory); [Tessl](https://tessl.io/patterns/agentic-development-workflow/dark-factory/) |
| Counts are not value | 2,500 PRs is a count; no revert or incident rate; post-merge review only works where a bad merge is cheap to revert; Pocock: thousand-ticket claims come from AI labs or unlimited-token companies | [yujieteo](https://github.com/yujieteo/site/pull/218); [aihero.dev cohort page](https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m) |

The counter-arguments are narrower but real: the dotnet revert rate for agent PRs (0.6%) was no worse than humans (0.8%), StrongDM's defenders argue humans still decide what to build and what done means, Matt Wynne says to start small and boring (ADR-conformance loops, dependency upgrades, mutation-test triage), and Willison now treats agent code like another team's internal service, inspecting code only when problems appear ([Microsoft](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/); [HN search](https://hn.algolia.com/api/v1/search?query=%22software%20factory%22%20agents&tags=story&hitsPerPage=20); [mattwynne.net](https://mattwynne.net/dont-fear-the-dark-factory); [Willison, May 2026](https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/)).

The measurement gap is the actionable finding. No practitioner publishes incident rate or token cost per PR; the closest proxies are dotnet's revert rate, Spotify's veto and course-correction rates, StrongDM's satisfaction score (an example of 94% across 10,000 trajectories is cited by Groktopus), Faire's and Cursor's review-comment acceptance, and Anthropic's evaluator scores, which Anthropic itself says are not comparable across products ([Groktopus](https://www.groktop.us/dark-factory/); [ai.engineer talk](https://ai.engineer/talks/how-to-build-agents-that-run-for-hours-without-losing-the-plot)). A new factory should therefore instrument, from day one: merge rate by task size, revert and regression rate against a human baseline, judge-veto and course-correction rates, review-comment acceptance, token spend per merged PR (Tenki suggests tagging CI runs by agent branch prefix), and Chris Parmer's per-PR gates (file at most 400 lines, function at most 100, cognitive complexity 15, nesting 4, coverage over 95%, CI under 5 min, PR under 1,000 LOC, screenshot diff under 5%) ([Tenki](https://tenki.cloud/blog/agent-pr-volume-ci-scale); [chris-parmer.com](https://chris-parmer.com/dark-factory-patterns/)).

**Matt Pocock's skills library**: the full catalog, flow, principles and conventions are on their own tab, Matt Pocock's skills.

**poteto's skills and pstack**: the ancestor repos, every skill, playbook and principle, the verification-skill design and her public writing are on their own tab, poteto and pstack.

**The eleven disciplines**: Prompt, Context, Tools, Memory, Loop, Harness, Validation, Graph, Orchestration, Ontology and Evaluation each have a chapter on their own tab, The 11 disciplines.

## 3. Cross-cutting techniques

Six practices recur in both libraries and across the factory discourse. For each: the practice, the skills that implement it in each library, and the evidence.

### Verification as the first skill

**The practice.** Before any parallelism or autonomy, give the repo a committed, executable way for an agent to prove a change works against the real artifact: a deterministic CLI in the skill directory plus a maintained feature map, proven once end to end and repaired daily. Tan: "the single most important skill that should be in your toolkit is verification"; without it "there is no loop to improve against" ([yujieteo](https://github.com/yujieteo/site/pull/218)). Islo's team learned it the hard way: automating implementation first "backfired" and they rebuilt with review and verification first ([islo.dev](https://islo.dev/blog/how-we-stopped-working-for-our-agents/)).

| Library | Skills |
| --- | --- |
| poteto | `create-verification-skill` (interview the repo: surface, run, drive, observe, isolate; generate Launch / Doctor / Drive / Evidence / Cleanup / Helpers; seed a feature map with four fixed H2s; prove once), `maintain-verification-skill` (source wave plus live pass, one PR), `principle-prove-it-works`, `setup-pstack` step 7, benny's control adapter and feature map, `shipping`'s independent verifier, `swarm` as fuzzing ([create-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md); [maintain](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md)) |
| Pocock | `diagnosing-bugs` Phase 1 (one red-capable, deterministic, fast, agent-runnable command before any hypothesis), `tdd` (seams agreed up front), `prototype` ("surface the state after every action"), `pr`'s `## Evidence`, `chief-of-staff`'s "need data sources (dev-server/prod logs, test DBs, browser)" ([diagnosing-bugs](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/diagnosing-bugs/SKILL.md); [chief-of-staff](https://github.com/mattpocock/skills/blob/49dd158/skills/in-progress/chief-of-staff/SKILL.md)) |
| Vendors | Claude Code `/verify` writes its own recipe to `.claude/skills/verify/SKILL.md`; `/run-skill-generator` commits a run recipe to `.claude/skills/run-<name>/`; OpenAI wired CDP and per-worktree observability; Chrome DevTools MCP because agents were "programming with a blindfold on" ([Claude Code skills](https://code.claude.com/docs/en/skills); [OpenAI](https://www.openai.com/index/harness-engineering); [Osmani](https://addyosmani.com/blog/devtools-mcp/)) |

**Evidence.** Spotify's deterministic verifiers run from a stop hook before any PR opens, and its LLM judge vetoed \~25% of sessions ([Spotify part 3](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3)). Faire's agentic testing caught 30% of escaped bugs ([Faire](https://craft.faire.com/spec-review-ship-how-ai-is-changing-the-way-faire-builds-software-79f475b60908)). METR's result that roughly half of test-passing PRs are unmergeable is the reason a unit-test oracle is not enough and app-driving verification is required ([METR](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)). Chris Parmer: "their unit tests are often BS" but "screenshot demos rarely lie" ([chris-parmer.com](https://chris-parmer.com/dark-factory-patterns/)).

### Environment design: encode lessons in structure

**The practice.** When an agent makes the same mistake twice, change the environment, not the prompt: architecture that makes the pattern impossible, then a type or lint rule whose error names the fix, then a test, and prose last. Tan's first reaction to tech debt is a lint rule ("Stop the bleeding first"); a gardener prunes anti-patterns before agents copy them, because the codebase is memory ([super-board #227](https://github.com/Wladefant/super-board/issues/227)).

| Library | Skills |
| --- | --- |
| poteto | `principle-encode-lessons-in-structure` ("The instruction is the symptom."), `correct` (classes, highest-level fix, rule-to-enforcer table, drop rules once the mistake cannot happen), `reflect`'s Backlog for anything a lint would enforce better, `no-comments` (offer a type, runtime, test or lint encoding before deleting a constraint comment), `architect`'s design-red-flags, Dune's one-directory-per-feature and import boundaries ([encode-lessons](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md); [correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md); [no-comments](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md)) |
| Pocock | `retro` (mechanical → lint rule, pre-commit hook or CI job; `CODING_STANDARDS.md` only for judgement; a repo with no guardrail is a finding), `improve-codebase-architecture` (deepening survey every few days), `codebase-design` (deep modules so the interface is the test surface), `setup-ts-deep-modules` (dependency-cruiser entry points), `writing-for-agents`' "the environment is a source of truth", `chief-of-staff`'s pit of success ([retro](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/retro/SKILL.md); [codebase-design](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/codebase-design/SKILL.md)) |
| Vendors | OpenAI custom linters with remediation text, layer order, golden principles plus GC agents; Anthropic: must-hold rules belong in hooks because "never edit .env" in CLAUDE.md "is a request, not a guarantee"; Cursor Projects adding "a lint rule whenever it sees the same mistake twice" ([OpenAI](https://www.openai.com/index/harness-engineering); [Claude Code features overview](https://code.claude.com/docs/en/features-overview.md); [cursor.com/blog/projects](https://cursor.com/blog/projects)) |

**Evidence.** Microsoft's agent success rate rose from 38.1% to 69% after instruction files, firewall rules and build commands were added, the largest single documented improvement from environment work ([Microsoft](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)). OpenAI replaced a \~20%-of-the-week manual slop cleanup with encoded principles and background refactor PRs ([OpenAI](https://www.openai.com/index/harness-engineering)). Anthropic's own guidance converges: CLAUDE.md under 200 lines, procedures to skills, guardrails to hooks ([claude.com blog](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)).

### Determinism vs judgement: build the lever

**The practice.** Split every workflow into what is mechanical (script it, make it a CLI, run it the same way every time) and what needs judgement (leave it to the model). Noodle's architecture note called it the "LLM judgment / Go mechanics split"; pstack's rule is that "A deterministic lever beats fan-out" and the tool is the rerunnable artifact ([noodle architecture](https://github.com/poteto/noodle/blob/main/brain/architecture.md); [build-the-lever](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md)). Anthropic's skills post states the same split: code is better where token generation is costly or deterministic reliability matters ([Anthropic Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)).

| Library | Skills |
| --- | --- |
| poteto | `principle-build-the-lever` (do the first unit by hand, build the tool, diff it against the hand-done unit; the bar is triviality, not repetition), the control CLI inside `verify-<app>`, `watch-pr`, `orch.ts`, `check-plan.mjs`, `log.sh`, `worktree-audit.sh`, `hillclimb`'s frozen harness, noodle's Go loop advancing stages with no LLM between them ([build-the-lever](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md); [poteto-mode scripts](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode)) |
| Pocock | `wizard` (a generated bash wizard for human-only steps, verified with `bash -n` and `shellcheck`), `diagnosing-bugs`' `hitl-loop.template.sh`, `retro`'s "Automated checks", `improve-codebase-architecture`'s generated HTML report, `scripts/link-skills.sh`, and the deliberate decision to keep harness-owned limits (recursion, question caps) out of skills ([wizard](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/wizard/SKILL.md); [.out-of-scope/subagent-recursion.md](https://github.com/mattpocock/skills/blob/49dd158/.out-of-scope/subagent-recursion.md)) |
| Vendors | Stripe Blueprints split tasks into deterministic routines or agent loops; "deterministic steps reduce tokens and errors"; Anthropic's PDF skill runs form-field extraction without loading the script or PDF into context; Claude Code's degrees-of-freedom table (text → parameterised script → exact command) ([ByteByteGo](https://blog.bytebytego.com/p/how-stripes-minions-ship-1300-prs); [Anthropic Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills); [Claude Platform best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)) |

**Evidence.** The agentskills guidance to bundle a script when "all 3 test cases resulted in the subagent writing a create\_docx.py" is the empirical trigger ([skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)). The michelin-kitchen plugin derived from Tan's talk encodes "deterministic glue in a CLI inside the skill, JSON stdout, documented exit codes, no LLM inside" (the JSON and no-LLM rules are the plugin author's additions) ([shared-scripts SKILL.md](https://raw.githubusercontent.com/p10ns11y/plugins/main/michelin-kitchen/skills/shared-scripts/SKILL.md)). The counterweight is security: skills bundling scripts were 2.12x more likely to be vulnerable in a 31,132-skill survey ([arXiv 2602.12430](https://arxiv.org/html/2602.12430v1)).

### Loops and budgets

**The practice.** Every unattended run has a machine-checkable exit predicate, an external verifier, a budget in turns, money and wall-clock, and a stuck detector; a duration is not a finish condition ([pstack guide ch. 7](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md); [Khorana](https://gautamkhorana.com/blog/claude-code-bounded-agent-loops/)).

| Library | Skills |
| --- | --- |
| poteto | `autonomous-run` (exit predicate, `/loop`, plateau is not a stop), `hillclimb` (stop predicate = target plus minimum iterations), `orchestrate` (TIMEBOX in every brief; stop spawning at \~70% of budget), `autopilot-full` (hourly audit tick; operator stop is a zero-writes hold), `babysit` (one retry after flake classification), noodle's `cost-aware-delegation` and `block-sleep.sh` ([autonomous-run](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md); [orchestrate](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/orchestrate.md)) |
| Pocock | `diagnosing-bugs` (phase gates: no Phase 2 without a red-capable command), `implement` (full suite once at the end), `wayfinder` (one ticket per session; tickets sized to \~100K tokens), `ask-matt`'s smart zone, `loop-me`'s trigger and checkpoint vocabulary, his Ralph caps (5-10 small, 30-50 larger) and Docker sandbox ([wayfinder](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/wayfinder/SKILL.md); [aihero.dev Ralph tips](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum)) |
| Vendors | `/goal` with "or stop after 20 turns", Stop hooks, `max_turns` and `max_budget_usd`, Stripe's max two CI rounds, Islo's 5-attempt guard, Pulumi's two-of-three scenario rule, autoresearch's 5-minute budget and 10-minute kill ([Claude Code /goal](https://code.claude.com/docs/en/goal); [Port](https://software-factories.port.io/stripe); [islo.dev](https://islo.dev/blog/how-we-stopped-working-for-our-agents/); [DataCamp](https://www.datacamp.com/tutorial/guide-to-autoresearch)) |

**Evidence.** Kinney's logged runaway costs ($858, $960, \~$6,000 nights; 1,966 attempts at `max_iterations: 0`) are the cost of skipping this ([stevekinney.com](https://stevekinney.com/courses/ai-development-setup/the-ralph-loop)). Anthropic's evaluator loop is "worth its cost only when a task sits beyond what the model reliably handles alone" ($200 vs $9) ([Anthropic harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps)). The Ralph bash loop at \~$10.42/hour and Gas Town at \~$100/hour bracket the per-hour range ([LinearB](https://linearb.io/blog/ralph-loop-agentic-engineering-geoffrey-huntley); [DoltHub](https://www.dolthub.com/blog/2026-01-15-a-day-in-gas-town/)).

### Review by sampling and self-merge

**The practice.** Once verification is trusted, let agents merge behind an independent verifier and move the human to sampling after landing, with blast radius and door type deciding how much review each change gets.

| Library | Skills |
| --- | --- |
| poteto | `shipping` (verdict from an agent that did not write the code; patch-id checks; bottom-up landing), `autopilot-full` ("no owner merges on its own verdict"; fresh verifier swarm per round) vs `autopilot-stack` (operator keeps merge authority), `babysit` (never authorises merging), `opening-a-pr` (`## Blast Radius` and `## Verification` headings; five narrow PRs over one large), `show-me-your-work` ("You're auditing decisions, not re-reading the whole night."), `interrogate` for contested designs ([shipping](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md); [opening-a-pr](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/opening-a-pr.md)) |
| Pocock | `code-review` (two axes in parallel; standards imposed by the reviewer with the least context pressure), `pr` (Door: one-way or two-way; Blast Radius; "A PR that is cheap to roll back is lower risk"), `triage` (external PRs as issues with attached code), his three brakes with the reviewer that "should commit" fixes ([pr](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/pr/SKILL.md); [BigGo](https://finance.biggo.com/news/4884c941b185405c)) |
| Vendors | OpenAI agent-to-agent review and self-squash-merge; Cursor Bugbot (config read from the base branch so a PR cannot change its own review; Autofix max 3 attempts), Rollouts (monitoring plan pre-merge, revert PR awaiting approval); Claude Code's classifier never auto-approves merging an unapproved PR or approving its own; Linux kernel's `Assisted-by:` trailer ([OpenAI](https://www.openai.com/index/harness-engineering); [Cursor Bugbot](https://cursor.com/docs/bugbot); [Rollouts](https://cursor.com/blog/rollouts-and-security-reviewer); [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes); [Firecrawl](https://www.firecrawl.dev/blog/ai-software-factory)) |

**Evidence.** Microsoft's revert parity (0.6% vs 0.8%) is the best published support that agent PRs can be as safe at merge as human ones under human review; no self-merging team publishes a revert rate ([Microsoft](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)). The HN objection that sampling fails on one catastrophic change is why pstack and Pocock both tie review depth to blast radius and door type ([HN item 48416264](https://hn.algolia.com/api/v1/items/48416264)). Tan's own limit: domains that cannot be verified programmatically (medical, legal, financial) still need humans ([yujieteo](https://github.com/yujieteo/site/pull/218)).

### Mining transcripts

**The practice.** Read past sessions for the moments you corrected the agent, classify each lesson, and route it to its structural home: lint or hook for mechanical rules, skill for procedures, CLAUDE.md or rule for facts, gotchas section for one-offs; skills should shrink as models improve ([yujieteo](https://github.com/yujieteo/site/pull/218)).

| Library | Skills |
| --- | --- |
| poteto | brainmaxxing's `ruminate` (`extract-conversations.py` over `~/.claude/projects/`), `reflect` (three reviewers, synthesizer, Backlog for structural fixes, approval before editing), `correct` (commits, reverts, review comments, instruction files), `automate-me` (mine `agent-transcripts/` in parallel slices for preferences; signals in 2+ slices are high-confidence), `recall` (transcripts as memory), Shopify-style public transcripts feeding skills ([brainmaxxing README](https://github.com/poteto/brainmaxxing/blob/main/README.md); [reflect](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md); [automate-me](https://github.com/cursor/plugins/blob/main/pstack/skills/automate-me/SKILL.md)) |
| Pocock | `retro` (session logs as primary sources; categories Navigation, Automated checks, Coding standards, Global AGENTS.md, Tool economy, No-ops, Information access; present by severity; proposes only), `SCOPE.md`'s observed-failure bar, `.out-of-scope/` records, "Enjoy going back through your old transcripts" ([retro](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/retro/SKILL.md); [SCOPE.md](https://github.com/mattpocock/skills/blob/49dd158/SCOPE.md)) |
| Vendors | skill-creator's "Capture Intent" from conversation history (tools used, step sequence, corrections, formats); agentskills: synthesise from runbooks, review comments and VCS history "especially patches and fixes"; Claude Code auto memory's `feedback` type, `/insights`, `/doctor prompt-audit`; Jesse Vincent mined 2,249 memory files and found "Only one or two needed real improvements"; superpowers' `CREATION-LOG.md` ([skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md); [agentskills best-practices](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/best-practices.mdx); [Claude Code memory](https://code.claude.com/docs/en/memory); [blog.fsck.com](https://blog.fsck.com/2025/10/09/superpowers/)) |

**Evidence.** Shopify feeds patterns from 59,918 public sessions back into skills, prompts and AGENTS.md ([Shopify](https://shopify.engineering/under-the-river)). Tan's routine that finds React pitfalls but logs them to a document she reviews every few days, because "pure execution misses the big picture", is the buffer-then-cluster form ([yujieteo](https://github.com/yujieteo/site/pull/218)). The notes flag that no tool turns transcripts into skills end to end; `/run-skill-generator` is scoped to run recipes and the rest is agent-assisted but manual. Pocock's caution against auto-updating memory loops and superpowers' RED-first rule ("If the control doesn't exhibit the failure, there is nothing to fix") are the guardrails ([explainx.ai](https://www.explainx.ai/blog/loop-engineering-mainstream-ai-skill-june-2026); [superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md)).

## 4. Building your own

### Repo layout that satisfies the spec and works across harnesses

The Agent Skills spec requires only a directory whose name matches `name`, a `SKILL.md` with `name` (≤64 chars, lowercase letters, numbers, hyphens, no leading, trailing or consecutive hyphens) and `description` (≤1024 chars), optional `license`, `compatibility` (≤500 chars), `metadata` (string map) and experimental `allowed-tools`, plus optional `scripts/`, `references/`, `assets/`; the body has no format restrictions; validate with `skills-ref validate ./my-skill` ([agentskills spec](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx); [validator](https://github.com/agentskills/agentskills/blob/main/skills-ref/src/skills_ref/validator.py)). `.agents/skills/` "has emerged as a widely-adopted convention for cross-client skill sharing" alongside native dirs ([adding-skills-support](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx)).

```
my-skills/
  skills/
    <name>/
      SKILL.md                 # spec fields plus harness extras
      agents/openai.yaml       # Codex: interface, policy.allow_implicit_invocation
      references/*.md          # one level deep; each with a "read X when Y" pointer
      scripts/*                # deterministic levers; invoke via interpreter
      evals/evals.json         # skill-creator format
    verify-<app>/              # the first skill you write (see 17.5)
      SKILL.md
      features/README.md       # feature map index in regression order
      features/<feature>.md    # four H2s each
      scripts/control-<app>.*  # the CLI
    principle-<name>/SKILL.md  # one rule each
    <handle>-mode/SKILL.md     # the router / mode
  evals/<case>/{prompt.md,graders/*.md,case.yaml}   # claude plugin eval format
  .claude-plugin/plugin.json   # Claude Code manifest with an explicit skills array
  .claude-plugin/marketplace.json
  .cursor-plugin/plugin.json   # Cursor manifest; plugin.json at root for Agent Plugins v1
  AGENTS.md -> CLAUDE.md       # symlink; keep under 200 lines, navigation pointers only
  GLOSSARY.md
  docs/adr/NNNN-slug.md
  .out-of-scope/*.md
  SCOPE.md
  scripts/link-skills.sh       # symlink into ~/.claude/skills and ~/.agents/skills
```

| Harness | Where it looks | Harness-specific fields | Listing budget | Source |
| --- | --- | --- | --- | --- |
| Claude Code | `.claude/skills/`, `~/.claude/skills/`, `--add-dir`, plugin `skills/`, nested `<subdir>/.claude/skills/`; symlinks allowed | `disable-model-invocation`, `user-invocable`, `when_to_use`, `argument-hint`, `arguments`, `allowed-tools`, `model`, `effort`, `context: fork`, `agent`, `hooks`, `paths`; only the six spec fields are safe for claude.ai uploads or the Skills API | `description` + `when_to_use` truncated at 1,536 chars; listing budget 1% of the window, least-invoked dropped first | [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Cursor | `.agents/skills/`, `.cursor/skills/`, also `.claude/skills/` and `.codex/skills/`; only `~/.cursor/skills/` syncs to cloud agents | `paths` globs, `disable-model-invocation`, `icon`, `color`; distribution requires a plugin with `.cursor-plugin/marketplace.json` |  | [Cursor skills](https://cursor.com/docs/context/skills) |
| Codex | `$CWD/.agents/skills`, repo root, `$HOME/.agents/skills`, `/etc/codex/skills`; duplicates not merged | `agents/openai.yaml` with `interface` and `policy.allow_implicit_invocation` | 2% of the window or 8,000 chars; descriptions shortened first | [Codex build-skills](https://learn.chatgpt.com/docs/build-skills) |
| OpenCode | `.opencode/skills/`, `.claude/skills`, `.agents/skills` | `metadata.opencode/slash`, `metadata.opencode/autoinvoke`; `permission.skill` | `<available_skills>` block in a tool | [OpenCode skills](https://opencode.ai/docs/skills/) |
| Any (installer) | `npx skills add <owner/repo> -a <agent>`; symlink by default |  |  | [vercel-labs/skills](https://github.com/vercel-labs/skills/blob/main/README.md) |

Pocock's rule for the two install routes: a plugin updates itself; skills.sh copies editable files you update by hand; "Pick one per agent" ([README](https://github.com/mattpocock/skills/blob/49dd158/README.md)). A lenient loader warns on a name mismatch but skips a missing description or unparseable YAML, and the most common malformed case is an unquoted colon in `description` ([adding-skills-support](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx)).

### Frontmatter fields and limits

| Field | Limit or rule | Source |
| --- | --- | --- |
| `name` | ≤64 chars, matches the directory, no reserved words "anthropic" or "claude", prefer gerunds, avoid `helper`, `utils`, `tools` | [spec](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx); [Claude Platform best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) |
| `description` | ≤1024 chars; third person; what it does and when to use it with trigger keywords; "a little bit 'pushy'" because models undertrigger; key use case first because listings truncate; superpowers keeps under 500 chars and never summarises the workflow (an agent followed a description summary instead of the body) | [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md); [superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) |
| Body | Under 500 lines and \~5,000 tokens; "State what to do, not how or why. Every line is a recurring token cost."; Pocock's promoted mean is \~69 lines; the first 5,000 tokens survive compaction, so put the most important instructions at the top | [Claude Code skills](https://code.claude.com/docs/en/skills); [agentskills best-practices](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/best-practices.mdx) |
| References | One level deep; "Read references/api-errors.md if the API returns a non-200" beats "see references/"; files over \~100 lines get a table of contents | [agentskills best-practices](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/best-practices.mdx) |
| Scripts | Invoke through the interpreter (`bash scripts/tool.sh`) because packagers strip executable bits; pin versions via `uvx`/`npx`; say whether to run or read it; pre-approve with `allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/x.sh *)` | [superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md); [using-scripts](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/using-scripts.mdx); [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Invocation | Decide user- vs model-invoked up front; user-invoked descriptions are human-facing one-liners and stay out of context; a user-invoked skill may call model-invoked skills but never another user-invoked one; mirror the choice in `agents/openai.yaml` | [.agents/invocation.md](https://github.com/mattpocock/skills/blob/49dd158/.agents/invocation.md) |
| Cross-skill calls | `Call the Skill tool with "name"`; never `@`-link other skills because `@` force-loads files | [.agents/invocation.md](https://github.com/mattpocock/skills/blob/49dd158/.agents/invocation.md); [superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) |
| Prose | No em-dashes, no connector colons, no semicolons in skill prose; quote any description containing a colon | [CLAUDE.md](https://github.com/mattpocock/skills/blob/49dd158/CLAUDE.md); [pstack commits](https://github.com/cursor/plugins/commits/main/pstack) |
| Versioning | `metadata.version` in frontmatter; `version` in `plugin.json`; changesets and a CHANGELOG naming replacements for retired skills | [spec](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx); [CHANGELOG](https://github.com/mattpocock/skills/blob/49dd158/CHANGELOG.md) |

### The order to write things in

**First week.**

| Day | Write | Why first |
| --- | --- | --- |
| 1 | `verify-<app>` with a `doctor` command and one driven feature, proven once end to end | Nothing else has a loop to improve against ([guide ch. 1](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/01-setup.md)) |
| 1 | A \~100-line `CLAUDE.md`/`AGENTS.md` of navigation pointers only; the repo's own check command; `GLOSSARY.md` with the ten terms you already use | Facts always loaded; procedures elsewhere ([Claude Code features overview](https://code.claude.com/docs/en/features-overview.md); [retro](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/retro/SKILL.md)) |
| 2 | A model-routing rule file (one line per role, a budget line) and a permission profile per context (`dontAsk` for CI, `auto` interactive, deny rules for destructive git) | Routing and permissions are harness, not prompt ([setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md); [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes)) |
| 3 | Three to five principle skills, one rule each, for the mistakes you already correct most | Pocock's 7-line skills are the most installed; a principle is a leading word plus a test ([grill-me](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/grill-me/SKILL.md); [pstack principles](https://github.com/cursor/plugins/tree/main/pstack/skills)) |
| 4 | A `tdd`-style skill with pre-agreed seams and a tautology ban; a `code-review` skill that reads `CODING_STANDARDS.md` | Review carries standards because the implementer has the most context pressure ([tdd](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/tdd/SKILL.md)) |
| 5 | A PR-body skill with Door, Blast Radius and Evidence sections | Decides how much review each change gets ([pr](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/pr/SKILL.md)) |

**First month.**

| Week | Write | Why |
| --- | --- | --- |
| 2 | A `retro`/`correct` skill that reads session logs and routes lessons to lint, hook, skill or rule; your first two custom lint rules from it | Encode lessons in structure before adding agents ([correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)) |
| 2 | A grilling skill (frontier of numbered questions with recommendations) and a spec-synthesis skill with agreed test seams | Alignment before code ([grilling](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/grilling/SKILL.md); [to-spec](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/to-spec/SKILL.md)) |
| 3 | A router or mode skill; a `maintain-verification-skill` on a daily schedule; trigger evals for every model-invoked description | A router that routes to a stale skill "is a router that lies"; the feature map drifts daily ([AGENTS.md](https://github.com/mattpocock/skills/blob/main/AGENTS.md); [guide ch. 6](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md)) |
| 3 | Ticketing and a per-ticket implement skill with fresh context; worktree isolation | Slices sized to one window ([to-tickets](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/to-tickets/SKILL.md)) |
| 4 | A shipping or babysit playbook with an independent verifier; only then a swarm or arena skill | Trust before parallelism ([shipping](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md); [redreamality](https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/)) |
| 4 | Plugin evals with a no-plugin baseline in CI; `/skill-doctor` pass to delete never-invoked skills | Every delta attributable; prune ([Claude Code plugin evals](https://code.claude.com/docs/en/plugin-evals); [plugins/measure](https://code.claude.com/docs/en/plugins/measure.md)) |

### Naming, principles as leaf skills, the router, the model-routing rule

**Naming.** Verb-first gerunds for procedures (`diagnosing-bugs`, `writing-for-agents`, `creating-skills`), `principle-<rule>` for one-rule skills, `verify-<app>` for verification skills, `<handle>-mode` for the router, `to-<artifact>` for transformers (`to-spec`, `to-tickets`, `to-questionnaire`), and one leading word per skill that the description front-loads ([superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md); [writing-for-agents](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/writing-for-agents/SKILL.md); [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)).

**Principles as leaf skills.** pstack's 24 `principle-*` skills are each a few sentences, grouped Core / Architecture / Verification / Delegation / Meta, indexed inline in the mode skill with "when it applies", `disable-model-invocation: true` so they load only by routing, and steerable by name in a prompt ("apply laziness-protocol") ([poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md); [prompting.md](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md)). Pocock's equivalent is the leading word: `wait-what` is a single instruction, and `grill-me` is one line delegating to `grilling` ([wait-what](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/wait-what/SKILL.md)).

**The router or mode skill.** Two designs exist. Pocock's `ask-matt` is user-invoked, human-facing, maps every user-reachable skill, hints but never fires, and must read a skill's `SKILL.md` before asserting its steps; `CLAUDE.md` requires re-syncing it on every skill change ([ask-matt](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/ask-matt/SKILL.md)). Tan's `poteto-mode` is a sticky Custom Mode that routes to playbooks and skills itself, copying playbook steps into the todo list; superpowers' `using-superpowers` is injected by a `SessionStart` hook ([poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md); [superpowers hooks.json](https://github.com/obra/superpowers/blob/main/hooks/hooks.json)). Pick one: a router that recommends (cheap, human in the loop) or a mode that drives (sticky, every turn in context).

**The model-routing rule.** One always-applied rule file with a budget line and one line per role; code-writing roles on a fast model, judgement and synthesis on the strongest, panel roles as lists with one subagent per entry and a judge from a different family; `inherit-parent` as the escape hatch; bump defaults as models change (pstack moved Grok 4.5 → 4.6 → 4.7 and Fable/Sol → Opus 5.5 between July and October 2026) ([setup-pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md); [pstack commits](https://github.com/cursor/plugins/commits/main/pstack)). Outside Cursor, the mirror maps this to `~/.agents/pstack-models.md` and Claude Code subagents take `model` in frontmatter ([mirror poteto-mode](https://github.com/backnotprop/pstack/blob/main/skills/poteto-mode/SKILL.md); [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)).

### Evals for skills

| Eval | How | Pass rule | Source |
| --- | --- | --- | --- |
| With/without A/B | 2-3 realistic prompts per skill in `evals/evals.json`; run with and without the skill in a clean context; assertions added after the first run, programmatically checkable; `benchmark.json` with pass rate, time, tokens ± stddev; blind comparator between versions | Positive Δ after removing assertions that pass in both arms; acceptable token and time cost; low stddev | [agentskills evaluating-skills](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/evaluating-skills.mdx) |
| Trigger eval | \~20 labelled queries (8-10 should, 8-10 near-miss should-not), 3 runs each, 60/40 train/validation; `claude -p ... --output-format json \| jq` to detect a `Skill` tool\_use; `scripts/run_loop --max-iterations 5` | Should-trigger rate >0.5, should-not <0.5 on validation; verify with 5-10 fresh queries | [agentskills optimizing-descriptions](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/optimizing-descriptions.mdx) |
| Plugin eval | `claude plugin eval` (v2.1.269+); `evals/<case>/{prompt.md, graders/*.md, case.yaml}`; graders `regex`, `tool_used`, `tool_order`, `file_exists`, `llm`, `baseline`; three runs per arm; `--ablation with-without`; `--model` pinned in CI; `--max-cost-usd`; mocks for MCP | Case score ≥ threshold (default 1.0); Δ vs no-plugin arm positive; `tool_used: Skill` reported as an indicator, excluded from Δ | [Claude Code plugin evals](https://code.claude.com/docs/en/plugin-evals) |
| Pressure scenarios | For discipline skills: 3+ pressures (time, sunk cost, authority), forced A/B/C choices, 5+ reps; a no-guidance control first | Convergence across reps; the control must exhibit the failure | [superpowers testing-skills-with-subagents](https://github.com/obra/superpowers/blob/main/skills/writing-skills/testing-skills-with-subagents.md) |
| Usage and cost | `/skill-doctor`, `claude plugin details`, `/context`, OTel `skill_activated` | Non-zero invocation count; always-on cost under a budget | [plugins/measure](https://code.claude.com/docs/en/plugins/measure.md) |
| Blinded skill change | pstack `eval.md` playbook |  | [playbooks](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode/playbooks) |

The two eval formats (skill-creator's `evals.json` and `claude plugin eval` case dirs) are not interchangeable ([Claude Code plugin evals](https://code.claude.com/docs/en/plugin-evals)). Re-run baselines when models change; a sentence that was a no-op on one model may not be on another ([writing-for-agents](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/writing-for-agents/SKILL.md)).

### Anti-patterns to avoid

| Anti-pattern | Why | Source |
| --- | --- | --- |
| Explaining what the model already knows ("what a PDF is") | Pays context for nothing | [agentskills best-practices](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/best-practices.mdx) |
| Caching the environment in docs (restating `package.json`, `--help`) | Goes stale; the environment is the source of truth | [writing-for-agents](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/writing-for-agents/SKILL.md) |
| Negation and ALL-CAPS mandates | Drags the forbidden behaviour into context; "yellow flag"; the prohibition arm produced more of the unwanted content than the recipe arm | [writing-for-agents](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/writing-for-agents/SKILL.md); [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md); [superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) |
| Descriptions that summarise the workflow | The agent follows the summary and skips the body | [superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) |
| Giant or over-comprehensive skills; menus without a default; time-sensitive info; Windows paths; unqualified MCP tool names | Agents "pursue unproductive paths" | [Claude Platform best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) |
| A new skill for behaviour that composes from existing ones | "it does not get a new one" | [.out-of-scope/new-skills.md](https://github.com/mattpocock/skills/blob/49dd158/.out-of-scope/new-skills.md) |
| Editing a skill without an observed failure | Hypotheticals are closed | [SCOPE.md](https://github.com/mattpocock/skills/blob/49dd158/SCOPE.md) |
| Prose rules for mechanical violations | "a check can fail and a sentence in a standards file can't" | [aihero.dev/skills-retro](https://www.aihero.dev/skills-retro) |
| Loop limits and recursion guards inside skills | The harness owns limits | [.out-of-scope/subagent-recursion.md](https://github.com/mattpocock/skills/blob/49dd158/.out-of-scope/subagent-recursion.md) |
| README.md or INSTALLATION\_GUIDE.md inside a skill; `@`-force-loading other skills; narrative "in session 2025-10-03 we found..." | Tokens and coupling | [openai skill-creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md); [superpowers writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) |
| Tautological tests; agent-writable done markers; a verifier the worker can edit | Pass by construction; `touch done` | [tdd](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/tdd/SKILL.md); [stevekinney.com](https://stevekinney.com/courses/ai-development-setup/the-ralph-loop) |
| Parallelising before one agent is trusted | "A loop you don't trust just produces unchecked work faster" | [pstack guide ch. 7](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) |
| Harness-specific fields in a skill meant for claude.ai or the Skills API | Hard error there | [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Installing skills from untrusted sources with scripts | 2.12x more likely vulnerable | [arXiv 2602.12430](https://arxiv.org/html/2602.12430v1) |

### Templates

**SKILL.md template** (spec fields plus the two harness extras that matter; the body shape follows Pocock's definition → process → completion criteria).

```markdown
---
name: diagnosing-bugs
description: "Diagnosis loop for hard bugs and performance regressions. Use when the user says diagnose or debug this, or reports something broken, throwing, failing or slow."
disable-model-invocation: false
metadata:
  version: "1.0"
---

# Diagnosing bugs

A **tight** feedback loop (fast, deterministic, red-capable, agent-runnable) is the skill; everything after it is mechanical.

## Process

1. **Build the loop.** Try, in order: failing test, HTTP script, CLI with fixture, headless browser, replayed trace, throwaway harness. Done when one command exists, has been run once, and is red.
2. **Minimise.** Shrink the reproduction until every element is load-bearing. Done when removing anything turns it green.
3. **Hypothesise.** List three to five ranked, falsifiable hypotheses. Show them; do not block on the user.
4. **Fix and prove.** Write the regression test at an agreed seam first, then the fix. Done when the test was red before and is green after, and `git diff` shows both.

Read `references/perf.md` when the symptom is slowness rather than an error.

## Reply

State the command that reproduces, the root cause, the seam the test lives at, and what the test misses.
```

Sources for the shape: [spec](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx); [diagnosing-bugs](https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/diagnosing-bugs/SKILL.md); [writing-for-agents](https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/writing-for-agents/SKILL.md); pstack's `**Reply:**` contract ([arena](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md)).

**Principle-skill template** (pstack's leaf shape: a rule, a test, a corollary; three to six sentences).

```markdown
---
name: principle-prove-it-works
description: "Verify against the real artifact, never a proxy. Use when about to report a task done, when a delegate reports success, or when a change claims to fix a bug."
disable-model-invocation: true
---

Verify against the real artifact: run the command, open the page, read the file. "It compiles" and a delegate's summary are not evidence.

The strongest proof is a deterministic, re-runnable script committed next to the change. When verification fails, suspect the observation method before the code.

Corollary: a report that carries no command, output or screenshot is a draft, not a result.
```

Source for the shape: [principle-prove-it-works](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md); [principle-encode-lessons-in-structure](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md).

**Playbook template** (pstack's shape: steps copied verbatim into the todo list; every step names the skill it routes to and ends in a check; the last step is always the PR playbook).

```markdown
# Bug fix

Use for a reported defect with a reproducible symptom. Done means the original reproduction passes on the same surface and the failing test landed before the fix.

1. Reproduce yourself with `verify-<app>` (doctor first). Ask the user only with a specific reason. Check: failing output captured verbatim.
2. Ground with `how` over the subsystem and `why` over the blame history. Check: competing hypotheses listed with confidence.
3. Binary-search hypotheses with runtime evidence. Check: one hypothesis survives.
4. If the fix crosses a function boundary, run `architect`. Delegate the change to a fresh subagent on the bug-fix model with file paths, the named data shape and the success criterion.
5. Verify on the same surface as step 1. "Inconclusive" is not a pass. Check: before and after output.
6. Stage commits so the failing test lands before the fix. Check: `git log` shows red then green.
7. Opening a PR (always last).

Reply: paste failing-then-passing output; name the root cause; state the blast radius.
```

Source for the shape: [bug-fix.md](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md); [feature.md](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md); [opening-a-pr.md](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/opening-a-pr.md).

**Verification-skill checklist** (from `create-verification-skill`, `verify-atlas` and guide chapter 6).

1. Interview the repo, not the user: surface, run command and readiness signal, drive harness (existing Playwright/PTY first, else CDP, tmux, HTTP), observation channels, whether two instances can run side by side ([create-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)).
2. `SKILL.md` sections: Launch (exact command; "Ready means usable, not just that a process answers"; teardown), Doctor (one read-only health check), Drive (ARIA labels, data attributes, prompt strings over coordinates; `wait-settle` over sleeps), Evidence (real user path; capture action and resulting state; verify side effects; mocks only behind existing production boundaries), Cleanup (kill what you started, never evidence), Helpers (scripts with invocation shown) ([same](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)).
3. A CLI in the skill directory with a small composable command set (inspection, navigation, interaction, performance, streaming, health and cleanup), `--dry-run`, `--help`, JSON output, errors that say what to do ([verify-atlas](https://github.com/poteto/verification-skill-example/blob/main/.cursor/skills/verify-atlas/SKILL.md); [guide ch. 6](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md)).
4. `features/README.md` as a top-to-bottom regression order with baseline preconditions, driving conventions and proof reporting rules; one file per feature with exactly `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, `Gotchas`; top 3-5 features first ([feature-map-example README](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/references/feature-map-example/README.md)).
5. Proof bar: `doctor` before every drive; no "look, it opens"; trigger and stable end state in one capture; a read-only second view for mutations; evidence survives cleanup ([verify-atlas](https://github.com/poteto/verification-skill-example/blob/main/.cursor/skills/verify-atlas/SKILL.md)).
6. Prove the skill once end to end before calling it done; commit it as infrastructure ([create-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)).
7. Schedule `maintain-verification-skill` daily: source wave, live pass, one PR of corrections, outcomes `clean` / `changed` / `blocked`; assign an on-call ([maintain-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md)).
8. Only then fan out: `swarm` by feature-map entry for regression sweeps and perf confirmation; a verifier on a different model family from the writer ([guide ch. 6](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md); [shipping](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md)).

## 5. Sources and reading list

**Matt Pocock**

- https://github.com/mattpocock/skills : the repo; this workbook reads commit `49dd158` (2026-10-09).
- https://github.com/mattpocock/skills/blob/49dd158/README.md : philosophy, four failure modes, install routes.
- https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/ask-matt/SKILL.md : the router and main flow; `PHASE-BOUNDARIES.md` beside it.
- https://github.com/mattpocock/skills/blob/49dd158/skills/productivity/writing-for-agents/SKILL.md : how he writes skills; `SKILL-MECHANICS.md` beside it.
- https://github.com/mattpocock/skills/blob/49dd158/skills/engineering/retro/SKILL.md : session logs to environment fixes.
- https://github.com/mattpocock/skills/blob/49dd158/.agents/invocation.md : user- vs model-invoked rules.
- https://github.com/mattpocock/skills/blob/49dd158/CHANGELOG.md : v1.2 and v1.3 changes.
- https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m : the Nov 2026 cohort page.
- https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum : iteration caps and sandboxing for loops.
- https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock : podcast (17 Sep 2026), Memento-driven development.
- https://latent.space/p/wayfinder-skill : interview (20 Aug 2026) on wayfinder and AFK planning.
- https://finance.biggo.com/news/4884c941b185405c : report of the AI Engineer talk on factories and three brakes.
- https://skillselion.com/guide/matt-pocock-skills-map : third-party skills map with install counts (Aug 2026).

**poteto / pstack**

- https://github.com/cursor/plugins/tree/main/pstack : the plugin; this workbook reads `dbf4981` (2026-10-13, v0.15.23).
- https://github.com/cursor/plugins/blob/main/pstack/README.md : skills table, 23 playbooks, 24 principles.
- https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md : the mode skill and its non-negotiables.
- https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md : the verification skill generator.
- https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md : the trust ladder as a skill.
- https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md : overnight preconditions.
- https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md : CLI design rules and swarm fuzzing.
- https://github.com/poteto/verification-skill-example : the public `verify-atlas` example.
- https://github.com/poteto/noodle and https://github.com/poteto/brainmaxxing : the Feb 2026 ancestors.
- https://github.com/backnotprop/pstack : harness-neutral mirror with the `## Harness` mapping.
- https://youmind.com/landing/x-viral-articles/pstack-guide-ai-verification-skills : mirror of "The Complete Guide to pstack Pt. 1" (31 Aug 2026).
- https://www.techtwitter.com/articles/the-complete-guide-to-pstack-pt-2-2097732320606507506 : mirror of Pt. 2 (9 Sep 2026).
- https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/ : summary of the 21 Sep 2026 talk.
- https://github.com/Wladefant/super-board/issues/227 : issue transcribing the talk (trust pyramid, Dune, gardener).
- https://github.com/yujieteo/site/pull/218 : timestamped summary of the Pocock livestream (\~2 Oct 2026).
- https://developer.tenten.co/pstack-verification-agent-merge : third-party profile with bio and cost remarks.

**Anthropic**

- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents : context engineering (29 Sep 2025).
- https://www.anthropic.com/engineering/writing-tools-for-agents : tool design and evals (11 Sep 2025).
- https://www.anthropic.com/engineering/multi-agent-research-system : orchestrator-workers in production (13 Jun 2025).
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills : Agent Skills (16 Oct 2025; open standard 18 Dec 2025).
- https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents : initializer and coding-agent loop (26 Nov 2025).
- https://anthropic.com/engineering/demystifying-evals-for-ai-agents : eval vocabulary and judge rules (9 Jan 2026).
- https://www.anthropic.com/engineering/building-c-compiler : 16 parallel agents, \~$20,000 (5 Feb 2026).
- https://www.anthropic.com/engineering/harness-design-long-running-apps : generator/evaluator harness and costs (24 Mar 2026).
- https://www.anthropic.com/engineering/claude-code-auto-mode : classifier numbers (25 Mar 2026).
- https://anthropic.com/engineering/managed-agents : stateless harness and credential isolation (8 Apr 2026).
- https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more : CLAUDE.md vs skills vs hooks (18 Jun 2026).
- https://claude.com/blog/building-verification-loops-in-claude-code-with-skills : verification as skills (22 Jul 2026).
- https://code.claude.com/docs/en/skills , https://code.claude.com/docs/en/memory , https://code.claude.com/docs/en/context-window , https://code.claude.com/docs/en/hooks , https://code.claude.com/docs/en/permission-modes , https://code.claude.com/docs/en/sandboxing , https://code.claude.com/docs/en/goal , https://code.claude.com/docs/en/sub-agents , https://code.claude.com/docs/en/agent-teams , https://code.claude.com/docs/en/workflows.md , https://code.claude.com/docs/en/plugin-evals , https://code.claude.com/docs/en/plugins/measure.md , https://code.claude.com/docs/en/routines , https://code.claude.com/docs/en/monitoring-usage , https://code.claude.com/docs/en/best-practices : living Claude Code docs cited throughout.
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices , https://platform.claude.com/docs/en/build-with-claude/prompt-caching , https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools , https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool , https://platform.claude.com/docs/en/build-with-claude/structured-outputs , https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices : Claude Platform docs.
- https://github.com/anthropics/skills : Anthropic's skills repo with `skill-creator`.
- https://github.com/agentskills/agentskills : source of agentskills.io (spec, best practices, evals, descriptions).

**OpenAI**

- https://www.openai.com/index/harness-engineering : harness engineering (11 Feb 2026).
- https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ : contamination (23 Feb 2026).
- https://openai.com/index/introducing-swe-bench-verified/ : (older) FAIL\_TO\_PASS and flawed tests.
- https://developers.openai.com/cookbook/examples/gpt4-1\_prompting\_guide : measured prompt deltas (Apr 2025, archived).
- https://developers.openai.com/docs/guides/function-calling : function-calling rules.
- https://openai.github.io/openai-agents-python/multi\_agent/ : LLM vs code orchestration; handoffs at /ja/handoffs/.
- https://learn.chatgpt.com/docs/build-skills : Codex skills, `agents/openai.yaml`, listing budget.

**Cursor**

- https://cursor.com/blog/projects : Projects coordinator (10 Sep 2026).
- https://cursor.com/blog/self-driving-codebases : thousands of agents building a browser (5 Feb 2026).
- https://cursor.com/blog/rollouts-and-security-reviewer : Rollouts and Security Reviewer numbers (23 Sep 2026).
- https://cursor.com/docs/context/skills , https://cursor.com/docs/cloud-agent , https://cursor.com/docs/cloud-agent/automations , https://cursor.com/docs/bugbot : Cursor docs.

**Other practitioners**

- https://simonwillison.net/2026/Feb/7/software-factory/ : StrongDM write-up and the review question.
- https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/ : not reviewing every line.
- https://simonwillison.net/2025/Oct/16/claude-skills/ : skills vs MCP.
- https://factory.strongdm.ai/ : StrongDM's software factory charter (6 Feb 2026).
- https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents ; https://software-factories.port.io/stripe ; https://infoq.com/news/2026/03/stripe-autonomous-coding-agents/ : Stripe Minions.
- https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1 ; https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3 ; https://www.infoq.com/news/2026/03/spotify-honk-rewrite : Spotify Honk.
- https://shopify.engineering/under-the-river : Shopify River (28 May 2026).
- https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/ : the only published merge and revert rates (23 Mar 2026).
- https://craft.faire.com/spec-review-ship-how-ai-is-changing-the-way-faire-builds-software-79f475b60908 : Faire (4 Aug 2026).
- https://yegge.ai/essays/the-shape-of-things-to-come/ ; https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04 ; https://yegge.ai/essays/vibe-maintainer/ : Yegge.
- https://every.to/chain-of-thought/compound-engineering-how-every-codes-with-agents : compound engineering (Dec 2025).
- https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus ; https://cognition.com/blog/dont-build-multi-agents ; https://www.langchain.com/blog/context-engineering-for-agents ; https://www.dbreunig.com/2025/06/26/how-to-fix-your-context.html : context engineering practice.
- https://gautamkhorana.com/blog/claude-code-bounded-agent-loops/ ; https://futureagi.com/blog/loop-engineering/ralph-loop/ ; https://www.datacamp.com/tutorial/guide-to-autoresearch ; https://cline.bot/blog/a-practical-guide-to-hill-climbing : loops.
- https://hamel.dev/blog/posts/llm-judge/ : judge calibration.
- https://tianpan.co/blog/2026-05-17-test-agent-wrote-that-tests-nothing ; https://www.michaelbromley.co.uk/blog/the-problem-with-your-ai-tests/ : tautological tests.
- https://addyosmani.com/blog/devtools-mcp/ : Chrome DevTools MCP (Sep 2025).
- https://islo.dev/blog/how-we-stopped-working-for-our-agents/ ; https://jeroensoeters.github.io/towards-the-dark-factory/ ; https://chris-parmer.com/dark-factory-patterns/ ; https://www.firecrawl.dev/blog/ai-software-factory ; https://www.pulumi.com/blog/dark-factory-pattern-pulumi-autonomous-iac/ : small-team factory patterns and gates.
- https://github.com/obra/superpowers : Jesse Vincent's library with per-harness tests; origin at https://blog.fsck.com/2025/10/09/superpowers/.

**Academic**

- https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/ : test-passing PRs vs maintainers (Mar 2026).
- https://arxiv.org/html/2503.13657v3 : MAST multi-agent failure taxonomy (Oct 2025).
- https://www.trychroma.com/research/context-rot : context rot across 18 models (Jul 2025).
- https://arxiv.org/abs/2307.03172 : (older) Lost in the Middle.
- https://arxiv.org/abs/2406.12045 : (older) τ-bench and pass^k.
- https://gorilla.cs.berkeley.edu/blogs/13\_bfcl\_v3\_multi\_turn.html : (older) BFCL v3.
- https://arxiv.org/abs/2306.05685v1 ; https://arxiv.org/abs/2303.16634v3 ; https://arxiv.org/pdf/2411.15594 ; https://arxiv.org/html/2406.07791v9 ; https://arxiv.org/html/2511.21140v3 : LLM-as-judge biases and calibrated reporting.
- https://arxiv.org/abs/2504.19413 ; https://arxiv.org/abs/2310.08560 : Mem0 and (older) MemGPT.
- https://arxiv.org/html/2404.16130v2 : (older) Microsoft GraphRAG.
- https://www.alphaxiv.org/abs/2608.22974.md : OaK ontology-as-kernel (Aug 2026).
- https://arxiv.org/html/2602.12430v1 : survey of 31,132 skills, vulnerability rates.
- https://arxiv.org/abs/2210.03629 ; https://arxiv.org/abs/2303.11366v4 : (older) ReAct and Reflexion.
- https://arxiv.org/pdf/2601.22025 : generic prompt additions as regressions (Jan 2026).

**Tooling**

- https://skills.sh/ and https://github.com/vercel-labs/skills : the installer CLI and directory.
- https://docs.langchain.com/oss/python/langgraph/graph-api ; https://docs.langchain.com/oss/python/langgraph/human-in-the-loop ; https://docs.langchain.com/oss/python/langgraph/checkpointers ; https://docs.langchain.com/oss/python/multi-agent : LangGraph.
- https://langfuse.com/docs/evaluation/concepts ; https://docs.langchain.com/langsmith/evaluation-concepts ; https://braintrust.dev/docs/evaluate/advanced-evaluations ; https://docs.ragas.io/en/stable/concepts/metrics/available\_metrics/ ; https://arize.com/resources/ai-agent-testing/ : eval tooling.
- https://guardrailsai.com/docs/concepts/validator\_on\_fail\_actions : on-fail policies.
- https://www.dash0.com/knowledge/opentelemetry-genai-semantic-conventions-explained : OTel GenAI conventions explainer (Sep 2026).
- https://modelcontextprotocol.net/docs/2025-11-25/learn/architecture : MCP architecture (mirror of the 2025-11-25 spec).
- https://tyk.io/learning-center/a2a-protocol-architecture-and-technical-specification/ : A2A v1.0 (Jun 2026).
- https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026 ; https://neo4j.com/blog/developer/unleashing-the-power-of-schema/ ; https://www.palantir.com/docs/foundry/ontology/why-ontology : ontology tooling.
- https://opencode.ai/docs/skills/ : OpenCode skills.

**Critiques**

- https://law.stanford.edu/2026/02/08/built-by-agents-tested-by-agents-trusted-by-whom/ : circular verification and liability (Feb 2026).
- https://www.gitclear.com/ai\_assistant\_code\_quality\_2025\_research : refactoring share and copy/paste trends.
- https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report : throughput up, stability down.
- https://www.thoughtworks.com/radar/techniques/codebase-cognitive-debt ; https://www.thoughtworks.com/radar/techniques/coding-agent-swarms ; https://www.thoughtworks.com/radar/techniques/feedback-sensors-for-coding-agents : Radar Vol. 34 placements (Apr 2026).
- https://www.oreilly.com/radar/software-craftsmanship-in-the-age-of-ai : the brownfield barrier (Mar 2026).
- https://mikemason.ca/writing/ai-coding-agents-jan-2026/ : relayed DORA, METR and LinearB figures.
- https://www.nibzard.com/dark-factory : "The factory doesn't fix bad judgment. It industrializes it." (Jul 2026).
- https://tessl.io/patterns/agentic-development-workflow/dark-factory/ ; https://aipatternbook.com/dark-factory : pattern pages with anti-patterns.
- https://www.dolthub.com/blog/2026-01-15-a-day-in-gas-town/ ; https://maggieappleton.com/gastown : Gas Town field reports.
- https://stevekinney.com/courses/ai-development-setup/the-ralph-loop : runaway loop costs and false done markers.
- https://hn.algolia.com/api/v1/items/48416264 ; https://hn.algolia.com/api/v1/items/46924426 : HN threads on OpenAI's and StrongDM's posts.
- https://tenki.cloud/blog/agent-pr-volume-ci-scale : CI cost scaling with agent PR volume.
- https://chris-parmer.com/dark-factory-and-programming-as-theory-building/ : Naur's theory-building applied to agents (Aug 2026).
