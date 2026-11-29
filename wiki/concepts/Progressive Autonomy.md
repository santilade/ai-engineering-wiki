---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.14.41.png]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-08-own-your-control-flow]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-11-trigger-from-anywhere]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Agent Verification]]", "[[Project Readiness]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Michelin Kitchen]]", "[[Inner Loop and Outer Loop]]", "[[Agent Loop]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Agent Orchestration Patterns]]", "[[poteto]]", "[[pstack]]", "[[Matt Pocock]]", "[[Addy Osmani]]", "[[Addy Osmani Agent Skills]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[Dune Framework]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]", "[[HumanLayer]]", "[[ai-code-review]]"]
supersedes: []
superseded_by: []
tags: [software-factories, trust, autonomy, review]
aliases: [Trust Ladder, Trust Graph, Trust Pyramid, Build Trust Before Automating]
---
Progressive autonomy is the rule that an agent loop starts with a person checking each result and earns more autonomy step by step (one risk tier, one gate or one project at a time) as its results stay good. All the practitioner sources agree on the order; they differ on where it should end ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]], [[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]]).

## Explanation

- The vault owner's deck (2026-11-25) proposes this for the factory POC: a loop first runs with a person who checks each result; when results stay good for a period, it gets more autonomy, one risk tier at a time. An untrusted loop only makes more MRs to review ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- The deck applies the same rule to the whole programme: each phase (AI-assisted, first automations, factory) starts only when the one before it works ([[2026-11-25 Software Factory Deck#Three phases (slide 3)]]).
- pstack: "A loop you don't trust just produces unchecked work faster". Earn trust first: do the task once by hand, give the agent your own tools and signals, make every stage able to prove its work, and turn repeated failures into tools ([[2026-11-26 pstack Repo#Notable Quotes]], [[2026-11-26 pstack Repo#Overnight runs and loops]]).
- pstack's "fearless parallelism": once one agent can be trusted to write verifiable code, run many in parallel ([[2026-11-26 pstack Repo#Philosophy]]).
- Pocock: "start slow". Add one trigger at a time, throttled, with human review on every PR, and cap every loop at a few tries before a human ([[2026-11-27 Matt Pocock Skills Repo#Software factory vocabulary (in-progress skill)]]).

### poteto's trust ladder

- poteto's 2026 path has six rungs, from micromanaging one agent to agents merging overnight. Rungs 1-2 still routed every result through the person; rung 3, verification, is where the agent first sees its own work, and everything above compounds on it ([[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]]).
- Action checklist by rung: 1-2 sharpen your knives (mine transcripts), 3 verification, 4 constrain the environment, 5 connect the loops, 6 step away (autopilot, morning review) ([[2026-10-13 Michelin Kitchen Not Software Factory#Action checklist (by rung)]]).
- "Trust ladder" is the podcast's phrase; poteto's own word seems to be "trust graph", and one talk transcript says "trust pyramid" ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]).
- The workbook reads the ladder a second way, as correction layers ordered by durability: architecture, then types, lint and CI, then rules, review bots and skills, then style guides and human review; verification is orthogonal ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]). See [[Encode Lessons in Structure]].
- In the talk, poteto frames the whole idea as "trust", "not blind trust", reached after six months of investment in the agents' environment ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]).

### The vault owner's stages and gates

- The kitchen POC operating model (2026-10-16) names three stages by how much agent output a person reviews: AI-assisted development; review every MR; [[Sampled Review]] per risk tier ([[2026-10-16 AI Kitchen Operating Model#Stages and gates]]).
- It uses three gates: plan approval (what gets built; stays human because no verifier exists for intent), dispatch approval (when; the WIP limit, cheapest to automate later), merge approval (whether it ships; the first gate to move to sampled review). In that POC, sampled review is decided per gate and per risk tier, never globally ([[2026-10-16 AI Kitchen Operating Model#Stages and gates]]).
- The Stage 3 design (2026-11-14) proposes for the factory POC: risk tier comes from the real diff; the sample rate depends on how easy a change is to revert and how strong the verification evidence is; hard-to-revert plus weak evidence always gets human review. Trust is granted per project ([[2026-11-14 Stage 3 Factory Design#Policy]]).
- In that design, high [[Project Readiness]] plus good results can earn sampled review first ([[2026-11-14 Stage 3 Factory Design#Policy]]).
- The factory POC's order of work (as of 2026-11-22): cloud runner with review of every MR, then scorers, benchmarks and retrospective, and sampled review last ([[2026-11-22 Factory Project Docs Snapshot#Goal and stages]]).
- Kitchen POC choice (as of 2026-11-01): unattended runs use person-written grant files in `.kitchen/grants/` (scope plus expiry of at most 7 days) that turn guard asks into allow. A grant never waives a block, a plan approval or a grant write, agent roles cannot use grants, and each waived ask is logged for the retro ([[2026-11-28 Confirmed Past Session Conclusions#Scoped Expiring Grants]]). Inference: grants are a scoped, time-limited step up the autonomy ladder that leaves every block in place.
- Kitchen README stages (as of 2026-11-28): Stage 1, people control the agent at each step; Stage 2 (the current stage), loops and skills automate parts while people orchestrate the loops and approve the results; Stage 3, the pipeline runs on its own and people review only critical changes ([[2026-11-28 Kitchen Repo Docs Snapshot#Purpose and Stages]]).
- Factory POC dispatch gate (as of 2026-11-22): it is planned to open from Jira, where a person moves the tickets on the board; the dispatch route to implement is not built (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Dispatch Gate Opens From Jira]]).

## Examples

- Thresholds to earn a tier: the kitchen POC's proposed starting test (2026-10-16) for low-tier sampled review is the last 20 low-tier MRs with no major miss, under 10% of findings overridden and no revert, borrowed from Pulumi's phase gates ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]], [[2026-10-13 Modern AI Engineering Workbook#Loops and review]]).
- Door type: Pocock puts the door type and blast radius in each PR, so a cheap-to-revert change gets less review ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). See [[One-Way and Two-Way Doors]].
- pstack's autonomy rules: reversible work proceeds without asking; pause only for force-push to shared branches, deploys, data deletion and customer messages ([[2026-11-26 pstack Repo#poteto-mode router]]).
- [[Addy Osmani Agent Skills]]: the person is the orchestrator with a checkpoint per phase; `/build auto` is the middle position (one plan approval, then all tasks run test-first and stop on failure or risky steps) ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). The comparison video calls it "the right way to do autonomy" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]).
- Osmani's adoption ratchet: each phase adds a gate that never comes off ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).
- Warp keeps three human touchpoints in its loop: review the spec, the code and the product ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]).
- [[12-Factor Agents]]: pausing between tool selection and tool invocation lets a person approve each high-stakes call; without it the options are holding the task in memory, low-risk tools only, or "yolo". Fast human loop-in is what lets agents get higher-stakes tools ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]). Factor 10 grows agent scope slowly, only while quality holds ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).

## Related Ideas

- [[Sampled Review]]: the main autonomy step for merge.
- [[Agent Verification]]: the rung everything else stands on.
- [[Dark Factory]]: the end of the ladder that poteto and Pocock decline ("dimmer switch").
- [[Inner Loop and Outer Loop]]: the outer loop comes only after the inner loop is trusted.

## Where They Differ

- Where the ladder ends: poteto's agents merge their own PRs after verification, with hundreds of agents under coordinators, while Osmani's pack keeps the person as orchestrator with orchestration depth at most 1 ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Structure: skills, personas, commands]]). The vault owner confirmed (2026-11-28) that poteto and Osmani differ in philosophy here; the sources do not contradict each other.

## Open Questions

- The two senses of "trust ladder" (journey rungs vs correction-layer order) split the middle layers differently in the sources ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]).
- Risk tiers and sample rates are not yet defined in the factory POC (as of 2026-11-14); they are to be set with production data ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]).
