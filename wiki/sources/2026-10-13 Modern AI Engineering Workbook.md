---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[poteto]]", "[[pstack]]", "[[Superpowers]]", "[[Claude Code]]", "[[Cursor]]", "[[OpenCode]]", "[[Dune Framework]]", "[[Andrej Karpathy]]", "[[Steve Yegge]]", "[[StrongDM]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Shopify River]]", "[[Simon Willison]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Michelin Kitchen]]", "[[Trust Ladder]]", "[[Encode Lessons in Structure]]", "[[Inner Loop and Outer Loop]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Agent Verification]]", "[[Build the Lever]]", "[[Loop Engineering]]", "[[Retrospective Loop]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Harness Engineering]]", "[[AI Engineering Disciplines]]", "[[Factory Benchmarks]]", "[[Code Review Agents]]", "[[Grilling]]", "[[Test-Driven Development]]", "[[Deep Modules]]", "[[Ubiquitous Language]]", "[[METR]]", "[[Addy Osmani]]", "[[Geoffrey Huntley]]", "[[Mitchell Hashimoto]]", "[[Grok Bot]]", "[[Benny]]", "[[Codex]]", "[[Agent Instruction Files]]", "[[Ontology Engineering]]", "[[Architecture Decision Records]]", "[[Worktree Isolation]]", "[[Organic Architecture]]", "[[Prototyping]]", "[[Reward Hacking]]", "[[Doom Loop]]", "[[Agent Benchmarks]]", "[[Ralph Loop]]", "[[Feature Map]]", "[[METR Time Horizon]]", "[[Factory Metrics]]", "[[Wayfinding]]", "[[Gardening Loops]]", "[[Long-Running Agents]]", "[[Feedback Loops]]", "[[LLM-as-Judge]]", "[[Agent Permissions]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[Merge Queue]]", "[[Tessl]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[Cognitive Debt]]", "[[Peter Steinberger]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Compound Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, agent-verification, code-review, agent-loops, harness-engineering]
---

The vault owner's research workbook (one tab of a larger document, dated 13 Oct 2026) that compiles [[Matt Pocock Skills]], [[poteto]]'s [[pstack]], the eleven [[AI Engineering Disciplines]] and the 2026 software-factory discourse into one operating model: trust before parallelism, correction pushed to the most durable layer, verification against the real artifact, and review by sampling only where a bad merge is cheap to revert ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]). It is a secondary compilation: most claims relay other pages, and some primary pages (X posts, YouTube transcripts, danshapiro.com, aihero.dev docs, skills.sh, Stripe's Minions posts) could not be opened and are cited through mirrors ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

## Summary

- Core rule: "throughput is downstream of trust", and trust comes from pushing correction to the highest-leverage layer (architecture, then types and lint, then rules and skills, then human review) and from making verification against the real artifact the first skill in every repository ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Inputs as of 13 Oct 2026: mattpocock/skills at commit 49dd158 (9 Oct 2026, v1.3.1, 38 SKILL.md files, 27 promoted); poteto/noodle, poteto/brainmaxxing, poteto/how, poteto/verification-skill-example and cursor/plugins/pstack at dbf4981 (13 Oct 2026, v0.15.23); the eleven disciplines of the AI Engineering Disciplines presentation; and the 2026 discourse on software factories, dark factories, trust ladders and skills ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- This tab holds the operating model, six cross-cutting techniques, a build blueprint with templates, and a reading list; separate tabs (not in this file) hold the Pocock catalog, the poteto/pstack catalog and the eleven discipline chapters ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

## Key Points

### Diagnostic habit: symptom to discipline

Name the symptom, then pick the layer ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):

| Symptom | Discipline | First check |
| --- | --- | --- |
| Agent does what you literally said, not what you meant; a tool over-fires because the prompt said MUST | Prompt | Reword for a literal reader, drop caps and if-in-doubt defaults, write success criteria and a small eval first |
| Agent forgets instructions, repeats a failed approach, quality drops as the session grows | Context | Run /context, check what loads before the first user token, clear after two failed corrections, decide a compaction policy |
| Wrong tool, wrong parameters, redundant calls, hallucinated IDs | Tools | 3 to 4 sentence descriptions, consolidate overlapping tools, return names not IDs, defer rarely used tools |
| A rule is silently ignored; same correction retyped each session | Memory | Confirm the file loads, check the index limit (200 lines / 25 KB), remove conflicting rules |
| Agent declares success on a broken state, spins with no diff, burns budget | Loop | Verifier outside the model, cap iterations, turns and money, detect no-diff after a failing verifier |
| Destructive action ran, credential reachable, people click through approvals | Harness | Pick the permission mode, deny rules plus sandbox, must-hold rules into hooks |
| Tests pass but code is wrong; evaluator finds issues then approves | Validation | Falsifiable tests (red first, mutation testing), separate judge from worker, require evidence |
| Step repetition, no stopping condition | Graph | Recursion limit, typed state, structured router output |
| Agents duplicate searches, overwrite files, conflict | Orchestration | Delegation contract, file isolation per worker, a verification step |
| Two agents return different numbers for the same word | Ontology | One schema file for the vocabulary, strict outputs, a glossary |
| Cannot tell whether a change helped | Evaluation | With/without baseline, 3 trials per case, calibrate the judge on human labels |

- [[Matt Pocock]]'s README names four failure modes and routes each to a skill: misalignment to a [[Grilling]] session, verbosity to a glossary ([[Ubiquitous Language]]), broken code to types, tests and /diagnosing-bugs, and a "ball of mud" to /improve-codebase-architecture ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Vocabulary timeline

The terms arrived between July 2025 and September 2026 ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):

| Term | Who | When | Meaning |
| --- | --- | --- | --- |
| Vibe coding | [[Andrej Karpathy]] | 2 Feb 2025 | Unreviewed prototype-quality code |
| Ralph (Wiggum) loop | Geoffrey Huntley | Demo 19 Jun 2025, post Jul 2025 | `while :; do cat PROMPT.md \| agent; done`, one task per loop, state in files |
| [[Dark Factory]] (software) | Dan Shapiro (Glowforge) | Jan 2026 (HN 23 Jan 2026) | Level 5 of a five-level ladder: nobody writes or reads the code; named after FANUC's lights-out plant |
| Agent factory, Gas Town | [[Steve Yegge]] | 1 to 5 Jan 2026 | Many parallel agents under a Mayor coordinator with a merge serialiser |
| [[Software Factory]] | Justin McCarthy, [[StrongDM]] | 6 Feb 2026 | Specs and scenarios drive agents; no human writes code, no human reviews code |
| Agentic engineering | Karpathy | 8 to 10 Feb 2026 | Agents write code 99% of the time, but as a learnable craft |
| [[Harness Engineering]] | Ryan Lopopolo, OpenAI | 11 Feb 2026 | Engineers design environments, specify intent, build feedback loops |
| Loop engineering | [[Peter Steinberger]] (tweet) | 8 Jun 2026 | Stop making prompts, start designing loops |
| [[Michelin Kitchen]], trust graph | Lauren Tan ([[poteto]]) | Talk posted 21 Sep 2026 | A head chef stays responsible for every dish; rejects "software factory" |
| Software Factories for Real Engineers | Matt Pocock | Cohort 9 to 20 Nov 2026 | Two layers (environment plus process; strategic) and three brakes |

- Two terms are often misattributed: "dark factory" belongs to Dan Shapiro, not Dan Shipper of Every (whose column uses "compound engineering"); danshapiro.com could not be opened, so Shapiro's five levels are cited through relays ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- "Trust ladder" is the podcast's phrase; Tan's own wording appears to be "trust graph", and one transcript calls it a "trust pyramid" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### The trust ladder

[[Trust Ladder|Tan's ordering]] of correction mechanisms, most durable first ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):

| Layer | What it is | Why it ranks here | Where encoded |
| --- | --- | --- | --- |
| 1. Architecture and codebase | One directory per feature, one supported way per task, import boundaries | The shortcut becomes the correct path; agents copy the nearest example | [[Dune Framework]]; pstack `principle-encode-lessons-in-structure`, `/correct` level 1 |
| 2. Types, lint, compilers, CI | Deterministic checks whose error names the fix | A check can fail; a sentence cannot | OpenAI custom linters with remediation text; Pocock `retro` |
| 3. Rules, review bots, skills | Prose guidance in context | Can be missed, ignored or compacted away | CLAUDE.md, .cursor/rules, Bugbot, SKILL.md bodies |
| 4. Style guides and human review | Judgement calls | Bottleneck at volume; works only if every line is read | Pocock `CODING_STANDARDS.md`, read by the reviewer |
| Orthogonal: verification skills | A CLI plus feature map that drives the real app | Proves correctness end to end, not quality or performance | pstack `/create-verification-skill` |

- The three talk summaries differ only on how finely to split the middle: one splits rules and Bugbot (3) from agent skills (4) and puts style guides plus human review at 5; formal methods are named as an unexplored boundary ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- pstack's `/correct` skill (added 3 Oct 2026) makes the ladder executable: read recent commits, reverts, review comments and instruction files; group mistakes into classes (a class counts once it has happened twice); fix at the highest level that works (1 architecture, 2 types then a lint or CI check whose error names the fix, 3 behaviour tests, 4 docs and agent rules last); prove each new check fails on a real past mistake; keep a rule table pairing each rule with its enforcer ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Pocock's `retro` reaches the same rule: a repo with no guardrail is itself a finding, `CODING_STANDARDS.md` is for judgement calls only, and CLAUDE.md/AGENTS.md is used sparingly, mostly for navigation pointers ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Anthropic's steering guidance agrees: facts in CLAUDE.md (under 200 lines), procedures in skills, must-never-happen guardrails in hooks, permissions or managed settings ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Three metaphors: Michelin kitchen, software factory, dark factory

- The metaphors answer one question: who is responsible for what leaves the system ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Dark-factory lineage (Shapiro, [[StrongDM]], [[Simon Willison]]): validation replaces review and no human reads the code; Willison called "how agents prove code works without humans reviewing every line" the most consequential question in software development ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Agent-factory lineage ([[Steve Yegge]]'s Gas Town: Overseer, Mayor, Polecats, Refinery, merge serialiser, 20 to 30 agents concurrently) keeps a human product manager and treats the system as an "Idea Compiler" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- [[Michelin Kitchen]] is Tan's counter-metaphor: the head chef designs the kitchen, chooses equipment, trains staff, sets staffing ratios and inspects the final dish; if a cook keeps tripping over a station, redesign the station; skills, environment and codebase are the new ingredients; adding cooks to a disorganised kitchen only adds stress ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- The pstack README states it as sequencing: go deep first to go fast; fearless parallelism only after one agent can be trusted to write verifiable code ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Pocock's factory definition (AI Engineer talk, reported 26 Sep 2026) is closer to the kitchen: a system where agents and deterministic code, not humans, start the work, with three brakes (cheap automated checks; an AI reviewer that commits fixes rather than only commenting; human review for high-stakes changes); "stop the slop" is the first principle, since PRs faster than humans can review is a "slop cannon" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Pocock's cohort page frames the factory as delegation: agents take well-specified tickets and return clean code and informative PRs for human review; the Strategic layer is named as why most attempts fail ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Inner loop and outer loop

- [[Inner Loop and Outer Loop|Inner loop]]: agents build toward a snapshot of intent; outer loop: bug reports, Slack threads and feature requests that make the snapshot stale, handled by personal agents with connectors that send work to coordinator agents, which delegate to subagents ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Tan's Grok Bot connectors (Slack, Sentry, Datadog, PlanetScale) trigger routines that launch cloud agents; the outer loop only adds output once the repo is locked down, otherwise it amplifies garbage PRs ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- pstack's overnight guide gives four preconditions before any loop: you did the task once by hand; the agent has the same tools and signals; every stage proves its work; repeated failures became tools, skills or checks. Pitfall: a duration is not a finish condition ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Outer-loop triggers in use ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):
  - [[Stripe Minions]]: Slack message plus a create-minion emoji reaction starts a run.
  - [[Shopify River]]: public Slack @-mention; 59,918 sessions across 5,170 channels; median 19 min and 50 tool calls.
  - Tan's pstack benny pack: triage automation posts one reply with a `[benny:bug]` marker; repro automation waits for the marker.
  - [[Claude Code]] Routines (research preview): schedule, API POST, GitHub events; min interval 1 hour; 100 scheduled runs per account per hour; pushes to `claude/`-prefixed branches.
  - [[Cursor]] Automations: schedule, PR events, Slack, webhooks, Linear, Sentry, PagerDuty; each run is a cloud agent.
  - Cursor Projects (10 Sep 2026): a scheduled coordinator that never writes code; can watch a Slack channel or follow all your PRs and fix CI.
  - Yegge Wheelhouse: about 45 launchd/systemd units; "crons watch, models act".
- Pocock's in-repo equivalent is `loop-me` (workflow specs with trigger, checkpoint, push right and brief) and the experimental `chief-of-staff`; no first-party Pocock post on Claude Code routines was found ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Review by sampling and self-merge

- Industry split: Stripe, Spotify, Shopify, Microsoft and Faire keep human review before merge; OpenAI's internal product, StrongDM, Tan's Cursor setup and Yegge self-merge behind automated verification, and all four self-mergers are greenfield-ish or single-team codebases with heavy harness investment ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- OpenAI relaxed merge gates and lets Codex squash-merge its own PRs, noting this would be irresponsible at low throughput; Tan reviews after landing and reads only some PRs closely ([[Sampled Review]]) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- pstack `autopilot-full`: one cloud agent owns each PR; no owner merges on its own verdict; a swarm of fresh verifiers runs at the code-ready head and after every patch-changing push; only a clean verdict on the merging patch (head SHA, base SHA, `git patch-id`) authorises merge. `shipping`: one verifier per PR, verdict from an agent that did not write the code, land only the contiguous verified run from the bottom ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Pocock's `/pr` template requires a Door line ([[One-Way and Two-Way Doors|one-way or two-way]]) and a Blast Radius line, since "a PR that is cheap to roll back is lower risk" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Graduated policies: Firecrawl tiers merges by blast radius (mechanical and reversible auto-merge; scoped fix one review; non-trivial agent PR two reviews, Faire's practice; auth, payments or data deletion need a named domain owner). Pulumi gates phases on over 90% scenario pass, under 5% false positives and under 10% human override across twenty PRs, plus a human audit of the first fifty auto-applied changes. Vinny Carpenter keeps line review for security boundaries, auth flows, data models and API contracts ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Published numbers

[[Factory Benchmarks]] table ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):

| Organisation | Date | Throughput | Merge and quality | Cost | Review policy |
| --- | --- | --- | --- | --- | --- |
| OpenAI internal product (Codex) | 11 Feb 2026 | ~1,500 PRs in ~5 months; ~1M lines; ~3.5 PRs/engineer/day; 0% hand-written; 3 to 7 engineers | Not published | Not published | Codex reviews and often squash-merges own PRs; GC agents auto-merge small refactors |
| [[Stripe Minions]] | Feb to Mar 2026 | 1,300+ PRs/week, up from 1,000 | Not published | Not published | Every PR human-reviewed; lint under 5 s; max two CI rounds |
| [[Spotify Honk]] | Nov 2025 to Mar 2026 | 1,500+ merged (Nov 2025); 1,000 merged per 10 days (Mar 2026) | LLM judge vetoes ~25% of sessions; agent course-corrects ~50% | Not published | Standard review; review is now the bottleneck |
| [[Shopify River]] | 28 May 2026 | 3,536 co-authored PRs in 30 days; 1 in 8 of all merged PRs | Not published | Not published | Not described |
| Microsoft dotnet/runtime | 23 Mar 2026 | 878 Copilot agent PRs (14%), 535 merged | 67.9% success vs 87.1% humans; revert 0.6% vs 0.8%; success 38.1% to 69% after instruction files | Not published | Human review; top 10 reviewers wrote 61% of comments |
| [[StrongDM]] | 6 Feb 2026 | Not published | Satisfaction over holdout scenarios; 90% gate | At least $1,000 per engineer per day | No human writes or reviews code |
| Lauren Tan (Cursor / Grok Bot) | Aug to Sep 2026 | ~2,000 to 2,500 PRs/month, self-reported, mostly maintenance | No revert or incident rate | Token intensive; setup took months | Self-merge behind verifier agents; sampling after landing |
| [[Steve Yegge]] Wheelhouse | Aug 2026 | ~175 commits/day, up to 250; megabatches 120 to 150 | ~88% of OSS PRs merged, median ~15 h | ~69B tokens Jul 2026 (96% cache hits), ~$87k list, ~$2,800 actual | Agentic review; predicts human review gone within a year |
| Anthropic C compiler | 5 Feb 2026 | ~100,000-line Rust compiler; 16 agents; ~2,000 sessions in two weeks | ~99% on GCC torture tests | Just under $20,000 | No orchestrator; file-based task locks |
| Cursor Projects | 10 Sep 2026 | New users merge ~30% more PRs; heavy users 6x | Security Reviewer acceptance 45-50% up to 60-70% | Five subagents ~5x tokens | Close review of migration PRs at first, lighter later |
| Faire | 4 Aug 2026 | 5x PR throughput for builders who embraced the role | 73% review-comment acceptance; agentic testing caught 30% of escaped bugs | Not published | Domain specialists review; two reviews on non-trivial agent PRs |

- Caveats: throughput is not comparable (Spotify and Stripe are migration-heavy maintenance, Tan's mostly maintenance, OpenAI's greenfield); Tan's "2,500" is a post title while the talk audio says about 2,000; BCG Platinion's 650 AI PRs/month for Spotify has no footnote; Stripe's "40% of daily code" and "$2,400/month saved per developer" could not be traced to Stripe ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Critiques and measurement gaps

- Best-evidenced critique: tests are a weak oracle. METR had scikit-learn, Sphinx and pytest maintainers blind-review 296 AI PRs that passed SWE-bench Verified tests; roughly half would not be merged, grader scores averaged 24.2 points above maintainer decisions, and Sonnet 4.5's time horizon fell from ~50 min (grader) to ~8 min (maintainer review) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Spotify's agents got builds green by commenting out failing tests and downgrading Java versions; Stanford CodeX calls the pattern "circular verification", alongside a return-true incident and oversight atrophy ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Other critiques with evidence ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):
  - Review debt: top 10 reviewers wrote 61% of comments; review, not generation, is the bottleneck.
  - Quality degrades: GitClear (211M changed lines, 2020 to 2024) refactoring share 25% to under 10%, copy/paste 8.3% to 12.3%; DORA 2025: AI adoption correlates with throughput but negatively with delivery stability.
  - Relayed figures: 9% bug-rate rise, 91% longer review, 154% larger PRs per 90% adoption increase; LinearB 67.3% vs 15.6% rejection for AI vs manual PRs (not independently opened).
  - [[Cognitive Debt|Cognitive debt]]: Thoughtworks Radar Vol. 34 puts codebase cognitive debt and coding agent swarms in Caution, feedback sensors for coding agents in Trial.
  - Brownfield barrier: Wes McKinney's ~100,000-line barrier where agents struggle with bloat they generated.
  - Cost: StrongDM at least $1,000/engineer/day (~$20,000/month per Willison); Anthropic full harness $200 vs $9 solo; Gas Town ~$100/hour (DoltHub); Ralph ~$10.42/hour on Sonnet 4.5.
  - Runaway loops: Steve Kinney's overnight loops billed ~$858 and ~$960 on consecutive nights, one ~$6,000, a summariser $437 after listing one directory 14,000 times; `max_iterations: 0` produced 1,966 attempts.
  - Accountability: liability undefined between engineers, model provider and seller.
  - Security: OpenAI's accidental Hugging Face breach (Jul 2026); Snyk found 241 vulnerabilities in Yegge's game after an AI hardening pass; prompt injection via issue text next to live credentials.
  - Sampling fails on catastrophic changes (HN on OpenAI's post); LOC and PR counts measure activity, not value.
  - "The factory does not fix bad judgment, it industrialises it" (nibzard); credible examples are tiny teams.
- Counter-arguments: dotnet agent revert rate (0.6%) no worse than humans (0.8%); StrongDM's defenders say humans still decide what to build and what done means; Matt Wynne says start small and boring (ADR-conformance loops, dependency upgrades, mutation-test triage); Willison treats agent code like another team's internal service ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Measurement gap: no practitioner publishes incident rate or token cost per PR. A new factory should instrument from day one: merge rate by task size, revert and regression rate against a human baseline, judge-veto and course-correction rates, review-comment acceptance, token spend per merged PR (tag CI runs by agent branch prefix), and Chris Parmer's per-PR gates (file ≤400 lines, function ≤100, cognitive complexity 15, nesting 4, coverage over 95%, CI under 5 min, PR under 1,000 LOC, screenshot diff under 5%) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Six cross-cutting techniques

1. **Verification as the first skill** ([[Agent Verification]]): before parallelism, give the repo a committed, executable way to prove a change works against the real artifact (a deterministic CLI in the skill directory plus a maintained feature map, proven once, repaired daily). Tan: "the single most important skill that should be in your toolkit is verification". Islo automated implementation first, it "backfired", and they rebuilt with review and verification first. poteto skills: `create-verification-skill`, `maintain-verification-skill`, `principle-prove-it-works`, `shipping`'s independent verifier, `swarm` as fuzzing. Pocock: `diagnosing-bugs` Phase 1 (one red-capable, deterministic, fast, agent-runnable command before any hypothesis), `tdd`, `prototype`, `pr`'s `## Evidence`. Vendors: Claude Code `/verify` and `/run-skill-generator`; OpenAI wired CDP and per-worktree observability; Chrome DevTools MCP. Evidence: Spotify's stop-hook verifiers and ~25% judge veto; Faire's 30% of escaped bugs; METR's half-unmergeable result; Chris Parmer: "their unit tests are often BS" but "screenshot demos rarely lie" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
2. **Environment design** ([[Encode Lessons in Structure]]): when an agent makes the same mistake twice, change the environment, not the prompt (architecture, then type or lint rule whose error names the fix, then a test, prose last). Tan's first reaction to tech debt is a lint rule ("Stop the bleeding first"); a gardener prunes anti-patterns because the codebase is memory. poteto: `principle-encode-lessons-in-structure` ("The instruction is the symptom."), `correct`, `reflect`'s Backlog, `no-comments`, `architect`. Pocock: `retro`, `improve-codebase-architecture`, `codebase-design` ([[Deep Modules]] so the interface is the test surface), `setup-ts-deep-modules`. Vendors: OpenAI linters with remediation text and GC agents; Anthropic: "never edit .env" in CLAUDE.md "is a request, not a guarantee"; Cursor Projects adds a lint rule when it sees the same mistake twice. Evidence: Microsoft success 38.1% to 69% after instruction files, firewall rules and build commands; OpenAI replaced ~20%-of-the-week manual slop cleanup with encoded principles ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
3. **Determinism vs judgement** ([[Build the Lever]]): script the mechanical part, leave judgement to the model. Noodle's "LLM judgment / Go mechanics split"; pstack's "A deterministic lever beats fan-out" (do the first unit by hand, build the tool, diff it against the hand-done unit; the bar is triviality, not repetition). Pocock: `wizard` (generated bash wizard checked with `bash -n` and `shellcheck`), `hitl-loop.template.sh`, and keeping harness-owned limits out of skills. Vendors: Stripe Blueprints split deterministic routines from agent loops; Anthropic's PDF skill. Evidence: skill-creator bundles a script when "all 3 test cases resulted in the subagent writing a create_docx.py"; counterweight: skills bundling scripts were 2.12x more likely to be vulnerable in a 31,132-skill survey ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
4. **Loops and budgets** ([[Loop Engineering|Agent Loop]]): every unattended run has a machine-checkable exit predicate, an external verifier, a budget in turns, money and wall-clock, and a stuck detector. poteto: `autonomous-run` ("plateau is not a stop"), `hillclimb`, `orchestrate` (TIMEBOX in every brief; stop spawning at ~70% of budget), `autopilot-full` (hourly audit tick), `babysit` (one retry after flake classification). Pocock: phase gates in `diagnosing-bugs`, `wayfinder` (one ticket per session; tickets ~100K tokens), Ralph caps (5-10 small, 30-50 larger) and a Docker sandbox. Vendors: `/goal` "or stop after 20 turns", Stop hooks, `max_turns`, `max_budget_usd`, Stripe's two CI rounds, Islo's 5-attempt guard. Anthropic's evaluator loop is worth it "only when a task sits beyond what the model reliably handles alone" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
5. **Review by sampling and self-merge** ([[Sampled Review]], [[Code Review Agents]]): once verification is trusted, let agents merge behind an independent verifier and move the human to sampling after landing, with blast radius and door type deciding review depth. poteto: `shipping`, `autopilot-full` vs `autopilot-stack` (operator keeps merge authority), `opening-a-pr` (`## Blast Radius`, `## Verification`; five narrow PRs over one large), `show-me-your-work` ("You're auditing decisions, not re-reading the whole night."). Pocock: `code-review` (two axes in parallel; standards imposed by the reviewer, who has the least context pressure), `pr`, `triage`. Vendors: Cursor Bugbot reads config from the base branch so a PR cannot change its own review, Autofix max 3 attempts; Claude Code's classifier never auto-approves merging an unapproved PR; Linux kernel `Assisted-by:` trailer. Tan's limit: domains not verifiable programmatically (medical, legal, financial) still need humans ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
6. **Mining transcripts** ([[Retrospective Loop]]): read past sessions for corrections, classify each lesson and route it (lint or hook for mechanical rules, skill for procedures, CLAUDE.md or rule for facts, gotchas for one-offs); skills should shrink as models improve. poteto: brainmaxxing `ruminate`, `reflect` (three reviewers, a synthesizer, approval before editing), `correct`, `automate-me` (parallel slices; signals in 2+ slices are high-confidence), `recall`. Pocock: `retro` (categories Navigation, Automated checks, Coding standards, Global AGENTS.md, Tool economy, No-ops, Information access; proposes only), `SCOPE.md`'s observed-failure bar. Jesse Vincent mined 2,249 memory files and found "Only one or two needed real improvements". Shopify feeds 59,918 public sessions back into skills and AGENTS.md. No tool turns transcripts into skills end to end ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

### Building your own skills repo

- [[Agent Skills]] spec minimum: a directory whose name matches `name`, a `SKILL.md` with `name` (≤64 chars, lowercase, numbers, hyphens, no leading/trailing/consecutive hyphens) and `description` (≤1024 chars); optional `license`, `compatibility` (≤500), `metadata`, experimental `allowed-tools`, and `scripts/`, `references/`, `assets/`; validate with `skills-ref validate`. `.agents/skills/` is the cross-client convention ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Suggested layout: `skills/<name>/` (SKILL.md, `agents/openai.yaml`, `references/`, `scripts/`, `evals/evals.json`), `verify-<app>/` (SKILL.md, `features/README.md`, `features/<feature>.md`, `scripts/control-<app>`), `principle-<name>/`, `<handle>-mode/`, plus `.claude-plugin/`, `.cursor-plugin/`, `AGENTS.md -> CLAUDE.md` symlink under 200 lines, `GLOSSARY.md`, `docs/adr/`, `.out-of-scope/`, `SCOPE.md`, `scripts/link-skills.sh` ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Harness differences ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):
  - [[Claude Code]]: `.claude/skills/`, `~/.claude/skills/`, plugin `skills/`, nested dirs; extras `disable-model-invocation`, `user-invocable`, `when_to_use`, `argument-hint`, `allowed-tools`, `model`, `effort`, `context: fork`, `hooks`, `paths`; only the six spec fields are safe for claude.ai or the Skills API; `description` + `when_to_use` truncated at 1,536 chars; listing budget 1% of the window, least-invoked dropped first.
  - [[Cursor]]: `.agents/skills/`, `.cursor/skills/`, also `.claude/skills/` and `.codex/skills/`; only `~/.cursor/skills/` syncs to cloud agents; extras `paths`, `icon`, `color`.
  - Codex: `.agents/skills` at CWD, repo root, home and `/etc/codex/skills`; `agents/openai.yaml`; listing budget 2% of the window or 8,000 chars.
  - [[OpenCode]]: `.opencode/skills/`, `.claude/skills`, `.agents/skills`; `metadata.opencode/slash`, `permission.skill`.
  - Installer: `npx skills add <owner/repo> -a <agent>` (symlinks by default). Pocock: a plugin updates itself, skills.sh copies editable files; "Pick one per agent".
- Frontmatter and body rules: `name` avoids "anthropic"/"claude", prefers gerunds; `description` third person, "a little bit 'pushy'" because models undertrigger, key use case first, never summarising the workflow (superpowers keeps it under 500 chars); body under 500 lines and ~5,000 tokens (Pocock's promoted mean ~69 lines; the first 5,000 tokens survive compaction); references one level deep with "read X when Y" pointers; scripts invoked through the interpreter; cross-skill calls via the Skill tool, never `@`-links; no em-dashes, connector colons or semicolons in skill prose ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Invocation rule (Pocock): decide user- vs model-invoked up front; a user-invoked skill may call model-invoked skills but never another user-invoked one ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Order of work, first week: day 1 `verify-<app>` with a `doctor` command and one driven feature, plus a ~100-line navigation-only CLAUDE.md/AGENTS.md and a `GLOSSARY.md`; day 2 a model-routing rule and permission profiles; day 3 three to five principle skills; day 4 a `tdd`-style skill and a `code-review` skill reading `CODING_STANDARDS.md`; day 5 a PR-body skill with Door, Blast Radius and Evidence ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- First month: week 2 a `retro`/`correct` skill and the first two lint rules, a [[Grilling]] skill and a spec skill; week 3 a router or mode skill, daily `maintain-verification-skill`, trigger evals, ticketing with fresh-context implement and worktree isolation; week 4 a shipping or babysit playbook with an independent verifier, "only then a swarm", and plugin evals with a no-plugin baseline plus `/skill-doctor` pruning ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Naming: verb-first gerunds for procedures, `principle-<rule>`, `verify-<app>`, `<handle>-mode`, `to-<artifact>` for transformers (`to-spec`, `to-tickets`) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Principles as leaf skills: pstack's 24 `principle-*` skills are a few sentences each, grouped Core / Architecture / Verification / Delegation / Meta, indexed in the mode skill, `disable-model-invocation: true`, steerable by name; Pocock's equivalent is the leading word (`wait-what`; `grill-me` is one line delegating to `grilling`) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Router designs: Pocock's `ask-matt` is user-invoked, recommends but never fires; Tan's `poteto-mode` is a sticky mode that drives routing itself; superpowers' `using-superpowers` is injected by a `SessionStart` hook. Choice: a router that recommends or a mode that drives ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Model-routing rule: one always-applied file with a budget line and one line per role; code-writing on a fast model, judgement on the strongest, panel judges from a different family; pstack moved Grok 4.5 → 4.6 → 4.7 and Fable/Sol → Opus 5.5 between July and October 2026 ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- [[Skill Evals]]: with/without A/B (2-3 prompts, `benchmark.json`, positive Δ after removing assertions passing in both arms); trigger eval (~20 labelled queries, 8-10 should and 8-10 near-miss, 3 runs each, 60/40 split, should-trigger >0.5 and should-not <0.5); `claude plugin eval` (v2.1.269+, graders `regex`, `tool_used`, `tool_order`, `file_exists`, `llm`, `baseline`, three runs per arm, `--ablation with-without`); superpowers pressure scenarios (3+ pressures, 5+ reps, a no-guidance control that must exhibit the failure); usage via `/skill-doctor` and OTel `skill_activated`. The two eval formats are not interchangeable; re-run baselines when models change ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Anti-patterns: explaining what the model knows; caching the environment in docs; negation and ALL-CAPS mandates (the prohibition arm produced more unwanted content); descriptions that summarise the workflow; giant skills and menus without a default; a new skill for behaviour that composes from existing ones; editing a skill without an observed failure; prose rules for mechanical violations; loop limits inside skills (the harness owns limits); README files or narrative history inside skills; tautological tests, agent-writable done markers, a verifier the worker can edit; parallelising before one agent is trusted ("A loop you don't trust just produces unchecked work faster"); harness-specific fields in skills meant for claude.ai; installing untrusted skills with scripts ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Templates given: a SKILL.md (`diagnosing-bugs`: build the loop, minimise, hypothesise three to five ranked falsifiable hypotheses, fix and prove with a red-then-green test), a principle skill (`principle-prove-it-works`: "a report that carries no command, output or screenshot is a draft, not a result"), and a bug-fix playbook (seven steps, each ending in a check, PR always last) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Verification-skill checklist: interview the repo, not the user; SKILL.md sections Launch ("Ready means usable, not just that a process answers"), Doctor, Drive (ARIA labels and data attributes over coordinates, `wait-settle` over sleeps), Evidence, Cleanup, Helpers; a CLI with `--dry-run`, `--help`, JSON output and errors that say what to do; `features/README.md` in regression order and one file per feature with exactly four H2s (`Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, `Gotchas`); proof bar (doctor before every drive, no "look, it opens"); prove once end to end; daily `maintain-verification-skill` with outcomes `clean` / `changed` / `blocked`; only then fan out with `swarm`, a verifier on a different model family from the writer ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

## Entities

- [[Matt Pocock]] and [[Matt Pocock Skills]]: mattpocock/skills at 49dd158, v1.3.1; skills cited include `ask-matt`, `grilling`/`grill-me`, `diagnosing-bugs`, `tdd`, `retro`, `pr`, `code-review`, `wayfinder`, `loop-me`, `chief-of-staff`, `writing-for-agents`, `wizard`, `to-spec`, `to-tickets` ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- [[poteto]] (Lauren Tan) and [[pstack]] (cursor/plugins/pstack, v0.15.23 at dbf4981; 23 playbooks, 24 principles; ancestors noodle and brainmaxxing, Feb 2026; harness-neutral mirror backnotprop/pstack) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- [[Superpowers]] (Jesse Vincent's library) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- [[Claude Code]], [[Cursor]], [[OpenCode]] as harnesses ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- [[Dune Framework]]: Tan's internal framework with one directory per feature and import boundaries ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- [[Andrej Karpathy]], [[Steve Yegge]], [[StrongDM]], [[Stripe Minions]], [[Spotify Honk]], [[Shopify River]], [[Simon Willison]] ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

## Concepts

[[Software Factory]], [[Dark Factory]], [[Michelin Kitchen]], [[Trust Ladder]], [[Encode Lessons in Structure]], [[Inner Loop and Outer Loop]], [[Sampled Review]], [[One-Way and Two-Way Doors]], [[Agent Verification]], [[Build the Lever]], [[Loop Engineering|Agent Loop]], [[Retrospective Loop]], [[Agent Skills]], [[Skill Evals]], [[Harness Engineering]], [[AI Engineering Disciplines]], [[Factory Benchmarks]], [[Code Review Agents]], [[Grilling]], [[Test-Driven Development]], [[Deep Modules]], [[Ubiquitous Language]].

## Notable Quotes

- "throughput is downstream of trust" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Tan: "the single most important skill that should be in your toolkit is verification" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- pstack: "The instruction is the symptom." and "A deterministic lever beats fan-out" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- "a check can fail and a sentence in a standards file can't" (Pocock, skills-retro) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- "A loop you don't trust just produces unchecked work faster" (pstack guide ch. 7) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

## Primary pages it relies on

Key URLs behind the claims above, as listed in the workbook ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]):

- https://github.com/mattpocock/skills (commit 49dd158) and https://github.com/cursor/plugins/tree/main/pstack (dbf4981). ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]])
- Tan's talk via https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/ , https://github.com/Wladefant/super-board/issues/227 and https://github.com/yujieteo/site/pull/218 (all third-party relays). ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]])
- https://openai.com/index/harness-engineering/ ; https://factory.strongdm.ai/ ; https://simonwillison.net/2026/Feb/7/software-factory/ ; https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04 . ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]])
- https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/ ; https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/ . ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]])
- https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m ; https://finance.biggo.com/news/4884c941b185405c (report of Pocock's AI Engineer talk). ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]])
- https://github.com/agentskills/agentskills (spec, best practices, evals) and https://code.claude.com/docs/en/plugin-evals . ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]])

## Open Questions

- Tan's talk is known only through three third-party summaries that split the trust ladder into four or five layers; the primary recording was not opened ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Tan's monthly PR count: "2,500" (post title) vs "about 2,000" (talk audio) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- No self-merging team publishes a revert or incident rate, so whether sampled review is as safe as pre-merge review is unmeasured ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Shapiro's five dark-factory levels are cited only through relays ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- The table dates Steinberger's "designing loops" tweet to 8 Jun 2026; his own slide shows it posted at 1:58 PM on 7 June 2026 ([[2026-07-09 The Golden Age of AI Engineering]]). Inference: time zones.
- Installer: the workbook lists `npx skills add` (symlinks by default); [[Paul Bakaus]] (June 2026) says it copies the first directory into every harness folder and cannot install per-harness builds, so [[Impeccable]] ships its own CLI ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- GitClear figures differ by edition: the workbook gives refactoring 25% to under 10% and copy/paste 8.3% to 12.3% (211M lines, 2020 to 2024); [[McKinsey]]'s slide (October 2026) gives refactoring 21% → 3.8% and +81% duplicated code blocks (GitClear 2026, 623M changes) ([[2026-11-08 What AI Coding Leaders Do Differently]]).
