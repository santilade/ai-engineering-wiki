---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-01-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-01-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-02-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-03-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-05-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-05-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-11-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-12-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-13-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-15-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-16-44.jpg]]"]
related: ["[[Clare Liguori]]", "[[Frontier Development]]", "[[Kiro]]", "[[Factory Metrics]]", "[[Theory of Constraints]]", "[[One-Way and Two-Way Doors]]", "[[Agent Instruction Files]]", "[[Context Engineering]]", "[[Spec-Driven Development]]", "[[Feedback Loops]]", "[[Human-in-the-Loop]]", "[[Long-Running Agents]]", "[[Tool Engineering]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, ai-adoption, metrics, organizational-change, enterprise]
aliases: [From AI-Assisted to AI-Native, Building a Frontier Development Team, Clare Liguori Frontier Development Talk]
---

A 21-minute talk by [[Clare Liguori]], senior principal engineer at AWS who works mostly on [[Kiro]], in the Leadership track ("AI-Native Enterprises") of the AI Engineer World's Fair (30 Jun 2026; posted 28 Aug 2026). From three Amazon experiments she argues that step-function gains (median 4.5x, sometimes past 10x) came from teams that deliberately changed how they work, not from the tool, and names five habits of what Amazon calls [[Frontier Development]]; the new bottleneck is decision speed ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). Video: https://www.youtube.com/watch?v=pqlWNihgdjI

## Key Points

### Phases, and what "frontier" means

- The evolution of AI for development (slide): inline code completion, asking questions about your code, vibe coding ("sometime last year"), and now an early-adopter phase Amazon calls frontier development. Anecdotally the earlier phases made her only "10 to 20%" more productive (00:48–01:11) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
- Slide: "Internal pilot study shows 4.5x median productivity improvement; some teams more than 10x" (01:26) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
- Three behaviours define a frontier developer (01:40, slide) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]):
  1. **Hands-off coding**: they hand-write 1 to 2% of the code they produce; agents write the rest.
  2. **Interact with agents infrequently**: aim for a coding assistant to run on its own for long periods, "often on the order of hours".
  3. **Minimize agent idle time**: keep multiple agents continuously active in parallel on a steady stream of tasks.

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-01-40.jpg]]

### Three Amazon experiments

- **The pathfinder: Amazon Bedrock Mantle**, "a brand-new inference data plane built entirely with Kiro" (02:22, slide). Estimated at 30 people over 18 months, it was built by six people in 76 days. Slide: 86% faster delivery (76 days vs 18-month projection), 80% fewer people (6 vs 30), 20x increase in commits (40 per week, up from two) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
  - The asterisk (03:28, slide "Built with only six people"*): 2 Distinguished Engineers, 1 Senior Principal Engineer, 3 Principal Engineers, experts in distributed systems and LLM architecture, building greenfield. The story "spread like wildfire across Amazon", but seemed unachievable for most teams ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
- **The sprint: Prime Video Financial Systems** (slide), a 10-day experiment with six engineers in one room using Kiro. The project delivery estimate fell from 90 weeks to 24; they also compared commit counts with their history (04:05) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
  - The asterisk (05:02, slide): no on-call duties, limited meetings, and a senior engineer had spent the previous 3 weeks writing small, well-scoped tasks with detailed requirements. "Not necessarily real life" ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
- **The pilot: Amazon Stores** (05:48, slide): a 2025 study of AI adoption across 50 "normal" teams, with a typical spread of experience, on brownfield systems, watched for most of the year. Productivity was measured as production deployment velocity, not commits ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
  - 25 teams saw less than 3x productivity increase: they "sprinkled Kiro and other internal AI tools on their existing way of working" ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
  - 25 teams saw a 4.5x median, some more than 10x: they "intentionally adopted a new way of working with Kiro and other internal AI tools" ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
  - 90% of the teams used Kiro: "it wasn't about the tools, it was about the way that they worked" (07:04). For her this was "the big aha moment" ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-02-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-03-28.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-05-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-05-48.jpg]]

### The five habits

Interviews with the pilot teams and with the Bedrock Mantle and Prime Video teams produced five habits; "habits" because it is about day-to-day work, not one sprint, and habits take time to build (07:49–08:14) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). See [[Frontier Development]].

1. **Invest in agent context** (08:26, slide). What we used to pass on through Slack, onboarding, mentors, code reviews, stand-ups and sprint planning has to be written down. Habit: every time the agent makes a mistake, ask "What am I missing in my skills files?" (or steering files). Second habit: every time a new model is released, ask "Do I still need this in my skills?" Sonnet 3.7 (mid-2025) needed many "do nots" in steering files; Opus 4.5 (November 2025) and later models need far fewer, so old entries may be "just bloating context" (08:57–09:21) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). See [[Agent Instruction Files]], [[Context Engineering]].
2. **Slow down to speed up** (09:39, slide "Plan for intentional engineering work"). In almost every team, productivity went down first while they adopted the new way of working; real work in the codebase comes before the "hockey stick", especially in brownfield code. Slide checklist: build agent context; improve existing tools' error messages (so the model knows what went wrong); build new tools and MCP servers; restructure the codebase so agents can navigate it; change programming language. Teams struggled with Python and JavaScript ("untyped", "no compiler errors", "the model kind of guesses"); some moved to TypeScript, and Rust "has become very popular inside of Amazon" for its compiler errors (10:10–10:57) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). See [[Tool Engineering]].
3. **Feed agents, don't babysit them** (11:09). A back-and-forth conversation all day keeps you in the loop, waiting 30 seconds to a minute per turn, so you cannot run agents in parallel. Instead, feed the agent what it needs to do and how it can self-validate, so it self-corrects and only comes back when it meets a quality bar (runs, compiles, passes tests, high coverage); "the next level is put all of this content into your steering file so it does it every time without you having to prompt it" (11:35–12:03) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). See [[Human-in-the-Loop]], [[Long-Running Agents]]. No frame of this slide was captured.
4. **Make intent explicit** (12:34, slide). Amazon practises behaviour-driven development (see Transcript Corrections). Instead of a high-level prompt, lots of generated code and a back-and-forth ("that's not really what I meant"), engineers write a specification first for ambiguous, complex features; Kiro can generate it. "It's a lot easier to iterate with the model ... about a document than it is about code ... spread across a code base" (12:50–13:23) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). The slide's template, "# Feature Specification": Objective (main purpose), Use Cases (who the users are and how they use the feature), Key Functionality (key elements, style, design approach), Technical Requirements and Design (technical or quality requirements and how the feature should be implemented) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). See [[Spec-Driven Development]].
5. **Shift testing left** (13:54, slide "Give the agent a fast, local feedback loop"): linters, mock services, unit, integration, performance and security tests. Fast feedback "is what lets it go off for hours at a time and self-correct". These are long-known good practices, "but now the ROI is, I think, finally high enough" to invest in them. Teams build mock services that run entirely locally with deterministic responses instead of integration tests against live services, so the agent does everything on the laptop; more fast feedback means more loops (13:58–15:09) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). See [[Feedback Loops]].

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-08-26.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-11-08.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-12-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-13-54.jpg]]

### What is still hard

- "We are still very much in an early adopter phase" (15:35) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
- **Burnout** (15:44, slide): "FOMAT: Fear Of Missing Agent Time", engineers up late chasing the prompt that runs overnight; cognitive load rises with the number of parallel agents ("constantly shifting between terminal tabs"); reviewing AI output is sometimes harder than writing it, especially for early-career engineers, who have not built the reviewing muscle senior engineers have (15:44–16:44) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).
- **Organizational change** (16:44, slide) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]):
  - Accepting slowing down to speed up: leaders (herself included) ask "why are you not going faster?", but a team needs about two months to invest in its codebase, find its practices and change habits, whatever companies on X say about "20 PRs a day" (17:11–17:54).
  - Going too broad, too fast: without the pathfinder, sprint and pilot, Amazon would not have had its learnings; rolled out too quickly, teams "don't know what they're doing". 2026 for Amazon is about scaling from 50 teams to "the next 2,000 teams" (17:54–18:21).
  - New bottlenecks: when code takes one to two months to write, a two-month decision to build and a two-month launch approval become "the long pole"; when a product took 9 to 12 months to build, they did not matter. "Often I find that frontier engineering teams spend more time making decisions than they do writing code", so make fast decisions, especially reversible ones (18:49–19:57) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]). See [[Theory of Constraints]], [[One-Way and Two-Way Doors]].
- Takeaway: "frontier engineering is about intentionally changing the way that you work", for engineers and for the organization, and about freeing yourself from being in the loop (19:57) ([[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-15-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-16-44.jpg]]

## Entities

- [[Clare Liguori]] (speaker), [[Kiro]] (AWS's agentic coding assistant, used by 90% of the pilot teams).
- Passing mentions: AWS, Amazon Bedrock (model hosting for LLMs "like Claude and GPT"), Prime Video, Amazon Stores, Amazon Q, Sonnet 3.7, Opus 4.5, MCP, TypeScript, Rust, X.

## Concepts

- [[Frontier Development]], [[Agent Instruction Files]], [[Context Engineering]], [[Tool Engineering]], [[Human-in-the-Loop]], [[Long-Running Agents]], [[Spec-Driven Development]], [[Feedback Loops]], [[Theory of Constraints]], [[One-Way and Two-Way Doors]], [[Factory Metrics]].

## Notable Quotes

- "It wasn't about the tools, it was about the way that they worked." (07:04)
- "Every time the agent makes a mistake ... what am I missing in my skills files?" (08:26)
- "Do I still need this in my steering files or is this just bloating context?" (09:21)
- "If you are having a back-and-forth conversation with your agent all day long, of course you're not going to see four to five x productivity improvements because you are in the loop the entire time." (11:09)
- "These are all things we all know we should have been doing all along ... But now the ROI is, I think, finally high enough." (14:26)
- "[FOMAT] is real." (15:44)
- "Often I find that frontier engineering teams spend more time making decisions than they do writing code." (19:41)

## Transcript Corrections

- 00:01 "Claire La Gory" → "Clare Liguori" (title slide, video title, description)
- 00:01 "Kuro" → "Kiro" (slides, wiki page [[Kiro]])
- 00:01 "agent encoding assistant" → "agentic coding assistant" (Inference: context)
- 07:49 "Bedrock mantel" → "Bedrock Mantle" (slide)
- 12:50 "live coding" → "vibe coding" (Inference: context; she contrasts it with frontier engineering and named vibe coding at 00:48)
- 15:44 "flow mat" → "FOMAT" (slide "FOMAT: Fear Of Missing Agent Time")

## Open Questions

- "We've built that into the Q product ... adopt it in Q" [?] (12:34): Amazon Q (Developer) or Kiro? The heard "Q" may be right; the passage is about behaviour-driven development and specs, which the slide frames with Kiro.
- The numbers are internal and self-reported, with no baseline data shown: 4.5x median and 20x commits ([[Factory Metrics]]). Only the Stores pilot measured production deployment velocity; the pathfinder and sprint counted commits and estimates. Compare the [[2026-12-06 Faros AI Engineering Report 2026]] (22,000 developers: throughput up, but review time, incidents and bugs up more) and METR's July 2025 RCT (experienced developers about 19% slower), recorded on [[Evaluation Engineering]]. Liguori shows no quality, incident or revert numbers.
- The 50/50 split may be by construction (two halves of 50 teams) rather than a natural break; the slide shows only the two medians.
- Tension with [[Laurie Voss]]: he reports Amazon (March 2026) requiring senior sign-off on AI-assisted changes by junior and mid-level engineers after outages ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]); Liguori (June 2026) notes that reviewing AI output is harder for early-career engineers, but does not mention the rule.
- Spec first versus code first: Liguori recommends a spec for ambiguous, complex features (June 2026); [[Stanislav Zmiev]] (October 2026) argues frontier models made spec-driven development unnecessary. Recorded on [[Spec-Driven Development]].
