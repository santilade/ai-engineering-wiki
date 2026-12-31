---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]", "[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]"]
related: ["[[pstack]]", "[[Software Factory]]", "[[Michelin Kitchen]]", "[[Sampled Review]]", "[[Progressive Autonomy]]", "[[One-Way and Two-Way Doors]]", "[[Agent Verification]]", "[[Factory Metrics]]", "[[StrongDM]]", "[[Simon Willison]]", "[[Grok Bot]]", "[[Benny]]", "[[poteto]]", "[[Matt Pocock]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[Andrej Karpathy]]", "[[Helios vs Warp Factories]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Dex Horthy]]", "[[SlopCodeBench]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-06-15 Factory 2.0]]", "[[HumanLayer]]", "[[Stanislav Zmiev]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Tessl]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[Answerability]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Software Orchestra]]", "[[Charlie Holtz]]", "[[2026-04-17 State of the Claw]]", "[[Peter Steinberger]]", "[[Compound Engineering]]", "[[2026-08-20 The Era of Compound Engineering]]", "[[2026-04-28 Building Your Own Software Factory Cursor]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, code-review]
aliases: [Lights-Out Factory, Dark Software Factory, Dimmer Switch]
---

A dark factory is a software factory that runs "with the lights off": nobody writes or reads the code, and automated validation replaces human review. Practitioners treat it as an end point and argue for a "dimmer switch" where only parts run dark.

## Explanation

- Coined for software by Dan Shapiro (Glowforge) in Jan 2026 (HN 23 Jan 2026), named after FANUC's lights-out plant; it is Level 5 of a five-level ladder of AI-assisted development ([[2026-10-13 Modern AI Engineering Workbook]]).
- The term is often misattributed to Dan Shipper (Every), whose column uses "compound engineering"; Shapiro's site could not be opened, so the five levels are known only through relays (Willison, [[Tessl]], AI Pattern Book, Pulumi, El Kaim) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Lineage: Shapiro, then [[StrongDM]] (no human writes or reviews code), then [[Simon Willison]]; validation replaces review ([[2026-10-13 Modern AI Engineering Workbook]]).
- Willison called "how agents prove code works without humans reviewing every line" the most consequential question in software development ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Matt Pocock]] contrasts it with Karpathy's original vibe coding, where code almost stops existing; in a well-run agent setup code and environment are everything, and garbage in gives garbage out ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Examples

- [[poteto]]'s setup runs "dark" overnight: agents merge their own PRs. Pocock proposes a dimmer switch, some parts dark and some lit; they settle on the kitchen image because a restaurateur still drops by to taste ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- poteto: once enough corrections become deterministic checks, "there's nothing left to review" and agents can merge most of their own PRs ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- [[Grok Bot]] fuzzes every release with a Cursor project, opens fix PRs and auto-merges them, because "most product code that we land no longer really requires deep human review" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- [[pstack]] modes span the range: Babysit never merges; Autopilot-full merges only after a swarm of fresh verifiers proves the code; [[Benny]] opens draft PRs only ([[2026-11-26 pstack Repository Snapshot]]).
- Inference: poteto's talk and pstack never use the term "dark factory"; they are evidence for partial dark operation.

### Gates proposed for running dark

- Pulumi's lights-out infrastructure-as-code adaptation gates phases on over 90% scenario pass, under 5% false positives and under 10% human override across twenty PRs, plus a human audit of the first fifty auto-applied changes ([[2026-10-13 Modern AI Engineering Workbook]]).
- Vinny Carpenter keeps line review for security boundaries, auth flows, data models and API contracts ([[2026-10-13 Modern AI Engineering Workbook]]).
- Chris Parmer's per-PR gates: file at most 400 lines, function at most 100, cognitive complexity 15, nesting 4, coverage over 95%, CI under 5 min, PR under 1,000 LOC, screenshot diff under 5% ([[2026-10-13 Modern AI Engineering Workbook]]).

### Critiques

- Stanford CodeX names "circular verification", a return-true incident and oversight atrophy; liability is undefined between engineers, model provider and seller ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Dex Horthy]] names "the dark factory thing" as a possible way for a factory to fail: a team that only pushes features into the machine, hands-off, may not find that the codebase gets better over time. Agent reviewers, linters and verifiers are "not sufficient", so people still review a subset chosen by the stakes ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[SlopCodeBench]].
- HumanLayer ran lights-off from July 2025 and rewrote from scratch in November 2025. Horthy: "the lights off factory does not work"; what the team kept was agent self-test, sandboxes, automated review, monitoring, rollout and user feedback, with human review back in ([[2026-12-06 Why Software Factories Fail]]).
- Faros: "What is not acceptable under any policy is no review at all" ([[2026-12-06 Faros AI Engineering Report 2026]]).
- [[Addy Osmani]] (World's Fair, July 2026) draws "the software factory, with the lights on": agents run the inner loop and emit evidence (tests, diff summary, risk notes) to a "human verdict" (ship / block / redirect) before production, with a red box "lights off fails here". "The win is not removing people from the loop. The win is moving human judgment to the highest leverage checkpoint." His close: "build the factories, keep the lights on, own the verdict" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Answerability]].
- [[Addy Osmani]] (October 2026) frames lights-on and dark as two ends of a spectrum: in a lights-on factory agents plan, build, check and ship while "you as a person still apply your judgment and taste"; in a dark one "you as the person move down further to thinking about intent" and are pulled in only for exceptions. "The more that the agents are able to generate verification and give you confidence, the more that you can get to that place where you go dark." His forecast for most teams by the end of 2027: "light factories with some dark corners" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- [[Sonar]]'s survey preview (October 2026): 5% of organizations run software factories with agents working autonomously, 34% expect to in a year, 39% in financial services ("Light factories want to go dark"); its takeaway: "Autonomy is earned. Put independent, automated verification inside the loops before the factory goes dark" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- [[Patrick Debois]]: when people talk about the dark factory, "they very much have the goal fully automated by kind of agents going production. That could be suicide for your business." He routes by risk instead: low-risk changes ship, medium go to canary, high get more verification, critical wait for a person ([[2026-12-14 Multiplayer Software Factories]]). See [[One-Way and Two-Way Doors]].
- [[Charlie Holtz]] ([[Conductor]], June 2026) shows a Yu-Gi-Oh! card "Dark Factory of Mass Production": "I don't want to be in my dark factory. I don't want to be a line manager." His alternative keeps a human at the centre, conducting people and agents ([[Software Orchestra]]) ([[2026-09-27 Orchestras Not Factories]]).

- [[Peter Steinberger]] (April 2026): skipping review is "more and more doable", but a dark factory "also means I come up with everything I want to build in the beginning and I just don't think you can build good software in that way. The way to the mountain is usually never a straight line"; it would be "the waterfall model again". "You can definitely build pipelines for certain things", but not one that merges contributors' PRs, since the AI "will very unlikely know what's the right direction" even with a vision document; "the bottleneck is still [thinking] and like having taste" ([[2026-04-17 State of the Claw]]).
- Kieran Klaassen (Every, June 2026) contrasts [[Compound Engineering]] with dark-factory hype: implementation "kind of works" there, "but the thing that doesn't work is our judgment and our taste" ([[2026-08-20 The Era of Compound Engineering]]).
- Shapiro's ladder as shown on a [[Cursor]] slide (Eric Zakariasson, April 2026): Spicy Autocomplete (Level 0), Coding Intern (1), Junior Developer (2), Developer (3), Senior Developer (4), Software Factory (5), "six different stages"; most adopters are at 2–3, he is at 4 for most projects ([[2026-04-28 Building Your Own Software Factory Cursor]]).

## Related Ideas

- [[Software Factory]] is the general term; the dark factory is its no-human-review end. [[Michelin Kitchen]] is poteto's counter-metaphor that keeps a responsible chef tasting dishes.
- [[Sampled Review]] is the practical middle: agents self-merge and a human samples after landing.
- [[One-Way and Two-Way Doors]] decide where dark operation is safe; [[Agent Verification]] is what replaces the human reader.
- [[Progressive Autonomy]] describes the climb toward it.

## Open Questions

- Lights on or off? [[Addy Osmani]] says "lights off fails here" and keeps a human verdict before production ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]); poteto's setup runs dark overnight and agents merge their own PRs ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Both kept. Inference: Osmani also says agents "can merge ... operate inside policy", so a person answering for the policy may count as his verdict.
- Osmani, July vs October 2026: "lights off fails here" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]) against a spectrum that teams move along toward dark as verification improves, with "light factories with some dark corners" by the end of 2027 ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). Both kept. Inference: he may reject a fully dark factory while accepting dark parts, close to Pocock's dimmer switch.
- Shapiro's five levels are cited only through relays ([[2026-10-13 Modern AI Engineering Workbook]]).
- No self-merging team publishes an incident rate, so whether dark operation is as safe as review is unmeasured ([[2026-10-13 Modern AI Engineering Workbook]]). poteto's talk reports a steady revert rate of about 0.5% for the Grok Bot team, which is a partial counter-example ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- [[Stanislav Zmiev]] dates the end of software and dark factories to Claude Opus 5.5 and says factories needlessly constrain frontier models ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). The other sources here treat the dark factory as a current goal.
- Holtz rejects the dark factory as a goal on grounds of how the work should feel ("I want to feel like a human at the center of it all"), not on measured quality ([[2026-09-27 Orchestras Not Factories]]), against poteto's overnight self-merging and Osmani's forecast of dark corners ([[2026-10-13 Michelin Kitchen Not Software Factory]]; [[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). Both kept.
- Steinberger's objection (April 2026) is about discovery, not quality: iterative products need a person who changes direction while building ([[2026-04-17 State of the Claw]]). Inference: this does not cut against dark operation for well-specified work such as poteto's overnight runs or Debois's low-risk changes, which he also allows ("pipelines for certain things").
- Five or six levels? The relays in the workbook speak of a five-level ladder; Zakariasson's slide shows Levels 0–5 ([[2026-04-28 Building Your Own Software Factory Cursor]]). Both put the factory at Level 5, so the difference is whether Level 0 counts.
