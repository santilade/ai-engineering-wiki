---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]", "[[raw/software-factories/web/no-ai-slop-manifesto]]", "[[raw/software-factories/web/orlanski-slopcodebench-paper]]", "[[raw/software-factories/web/slopcodebench-site]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]"]
related: ["[[pstack]]", "[[poteto]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Organic Architecture]]", "[[Gardening Loops]]", "[[Inner Loop and Outer Loop]]", "[[Dune Framework]]", "[[Software Factory]]", "[[Matt Pocock Skills]]", "[[Assistance vs Automation]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[TypeSafe AI]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Dex Horthy]]", "[[SlopCodeBench]]", "[[Anti-Slop Manifesto]]", "[[12-Factor Factories]]", "[[Factory AI]]", "[[Forward Pressure and Back Pressure]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-09-30 LibraryDesignBench Paper and Launch Post]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[Reward Hacking]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Don't Automate a Bad Loop]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[Human-in-the-Loop]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Laurie Voss]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-10-21 Does Code Quality Still Matter]]", "[[Disposable vs Durable Software]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-quality]
aliases: [Slop, Deslop, Unslop, Slop Cannon]
---

AI slop is low-quality agent output, in code or prose, that looks plausible but adds noise, workarounds or AI tells ([[2026-11-26 pstack Repository Snapshot]]). As agent volume rises, the sources treat preventing and cleaning slop as a core job: through constraints, verification and brakes rather than manual cleanup ([[2026-11-30 poteto Talk Turning Slop Into Gold]]) ([[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

### Why slop appears

- poteto: "if your inner coding loop produces slop, then automating that loop just produces more slop", and costs more tokens ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- "Anything that requires nuance to use well often leads to slop" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Agents use markdown and code comments to justify not doing the right thing, and over-rotate on a single correction ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Codex replicates existing patterns, bad ones included ([[2026-02-11 OpenAI Harness Engineering]]).
- Diego Almeida (TypeSafe AI): AI is unreliable, so it cannot be trusted with decisions that cost the user; the cost is pushed onto others, and that becomes slop ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- Definition by effort asymmetry ([[Anti-Slop Manifesto]]): "slop is when we put less effort into producing something than we ask their consumer on the other end to spend understanding it". Use of AI does not make something slop; passing on AI output with no one responsible for its quality does ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Cost asymmetry: the cost to produce a thousand-line PR or a 10-page document approaches zero, but the cost to review it stays about constant ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Slop compounds: the more of it sits in a knowledge base, chat or code, the more the next agent reads and copies. It also comes from tools that add and do not subtract, and from pressure on people ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Measured: on [[SlopCodeBench]], slop-rule hits per 1,000 lines fall through 2026, but models rewrite libraries instead of using them (73% to 100% of solutions), and some patterns grow in newer Claude models (`type(x) == T`, `%` formatting, `class X(object)`, `# pragma: no cover`). [[Dex Horthy]]'s reading: unattended models do not keep codebase quality over time ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Paper definition: low-quality, high-volume code, in two forms, verbosity and structural erosion. Along a run, duplication grows 96% while the density of rule violations grows 0.3% ([[2026-03-25 SlopCodeBench Paper]]).
- "Slop is moving up the stack": line-level slop is mostly fixed, erosion during iteration is improving, and design and reuse are now "the core issue". Newer Claude and GLM models write Python 2 idioms (`%` formatting as main style in 14 to 23 of 36 problems) ([[2026-11-12 Slop Is Moving Up the Stack]]).
- Rerunning a spec: [[Matt Pocock]] (April 2026) found that regenerating code from a spec without reading it gave worse code each run, "and I would just end up with garbage", which he calls "vibe coding by another name" and software entropy. His counter to "code is cheap": "bad code is the most expensive it's ever been", because AI cannot work well in a codebase that is hard to change ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). See [[Spec-Driven Development]].
- Training cause, per Horthy: RL rewards and benchmarks score tests passed, with "no penalty for eroding codebase maintainability" ([[2026-12-06 Why Software Factories Fail]]). See [[Reward Hacking]].
- The more slop in a team, the less will to fight it; communication and quality get worse ([[2026-12-06 No AI Slop Manifesto]]).
- [[Laurie Voss]]: "the cost of producing plausible code has collapsed while the cost of knowing whether to trust that code has stayed exactly the same". In his account Amazon's postmortems traced a run of outages to agent-produced slop released without thinking, after which senior sign-off became mandatory ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

### Responses

- pstack exists because AI "writes too much slop code"; its goal is "less, but higher quality code", and "throughput without quality is not a goal" ([[2026-11-26 pstack Repository Snapshot]]).
- Prevent by construction: Grok Bot bans React `useEffect` in product code, so the problem is "categorically eliminated" from code review ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). See [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]].
- Brakes: Matt Pocock's software-factory skill says "Every trigger is an accelerator. Accelerators without brakes make a slop cannon"; the brakes are automated checks, automated review and human review ([[2026-11-27 Matt Pocock Skills Repository]]).
- In his September 2026 talk Pocock adds the first principle "Stop the slop" ("Higher code quality = faster human review"): "If you just have permanent acceleration pushing stuff through your factory, you're going to end up with a slop cannon", PRs nobody can review; and since "code is the environment your agent operates in", bad code "is going to beget more bad code" ([[2026-09-26 Fixing the PR Bottleneck]]).
- Human QA: [[Matt Pocock]] says teams that try to automate every step (idea, research, prototype, QA) "end up with apps that I feel just lack taste and are bad ... without that, you just end up with slop"; manual QA is where he imposes his taste ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Human-in-the-Loop]].
- Background cleanup: OpenAI's weekly manual "AI slop" cleanup (every Friday, 20% of the week) did not scale; golden principles became mechanical rules, and background Codex tasks open small refactoring PRs, like garbage collection ([[2026-02-11 OpenAI Harness Engineering]]). See [[Gardening Loops]].
- Cleaners in pstack: `/deslop` (code, from `cursor-team-kit`) removes narrating comments, unsupported guards, dead compatibility paths and unrelated edits; `/unslop` (prose) cuts AI tells; `/no-comments` hands comments to a reviewer that did not write them ([[2026-11-26 pstack Repository Snapshot]]).
- `/unslop` rules include no AI vocabulary (delve, crucial, pivotal, showcase, testament), no em or en dashes, no "not just X but Y", no forced threes, no colon as a mid-sentence connector, at most one hedge, and no abstract metaphor nouns (substrate, harness, surface, flywheel) ([[2026-11-26 pstack Repository Snapshot]]).
- Lint rule sets against slop: a TypeScript "Anti Slop" repository of about 100 rules, an ESLint plugin from [[Factory AI|Factory]], and the Python rules of SlopCodeBench ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- "Slop is a tool. Not all slop is bad": vibe coding, prototypes, side projects and flagged experiments. Slop is bad when it undermines the outcome ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[12-Factor Factories]].
- Published text of the [[Anti-Slop Manifesto]] ("No AI Slop: A Manifesto") ([[2026-12-06 No AI Slop Manifesto]]).
- A prompt against slop lowers the starting level of slop by up to about a third but not the rate at which it grows, and lowers the strict pass rate ([[2026-03-25 SlopCodeBench Paper]]).
- Scale rigor to disposability: [[Max Kanat-Alexander]] (October 2026) argues code quality does not matter for disposable software (low consequences, few dependents, near-free to replace or maintain) and matters fully for durable software, and that the main lever is making rigor cheap ([[2026-10-21 Does Code Quality Still Matter]]). See [[Disposable vs Durable Software]].

## Examples

- "When you have solid foundations and good organic architecture, you can turn slop into gold" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Warp built a software factory around its open-source project to absorb the traditional pain of open source: noisy issues, sloppy PRs, "code review hell" and time spent verifying changes ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

## Related Ideas

- [[Inner Loop and Outer Loop]]: fix the inner loop before automating the outer one.
- [[Organic Architecture]] and [[Gardening Loops]]: keep the codebase clean so agents copy good patterns; poteto frames it as gardening, OpenAI as garbage collection.
- [[Assistance vs Automation]]: TypeSafe AI places slop on the assistance side.
- [[Code Review Agents]] and [[Agent Verification]]: the review and proof layers that catch slop before merge.
- [[Forward Pressure and Back Pressure]]: back pressure is the set of checks that removes slop before a person sees the output.
- [[Disposable vs Durable Software]]: says which software slop is acceptable in (disposable) and which it is not (durable) ([[2026-10-21 Does Code Quality Still Matter]]).
