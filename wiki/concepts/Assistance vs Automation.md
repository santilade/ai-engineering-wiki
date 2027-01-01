---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/jev]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]"]
related: ["[[Warp]]", "[[Smart Software]]", "[[Doing the Right Task]]", "[[Software Factory]]", "[[Human-in-the-Loop]]", "[[AI Slop]]", "[[Diogo Almeida]]", "[[TypeSafe AI]]", "[[Insight Helios]]", "[[Warp Factories]]", "[[Claude Code]]", "[[2026-11-15 Where Is All the Automation]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-11-23 Insight Helios Demo]]", "[[Zach Lloyd]]", "[[Helios vs Warp Factories]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Alexander Embiricos]]", "[[2026-10-18 Stop Telling Agents How]]", "[[OpenProse]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]"]
supersedes: []
superseded_by: []
tags: [software-factories, reliability]
aliases: [Human in the Loop vs Machine Only, Interactive Prompting vs Automated Development]
---

The split between AI that helps a human who stays in the loop (assistance) and AI that does work unattended and so must be reliable (automation). [[Diogo Almeida]] of [[TypeSafe AI]] argues current LLMs are built for assistance; [[Warp]] argues companies want to move from assistance to automation.

## Explanation

- TypeSafe slide "The Sane View of AI" has two columns ([[2026-11-15 Where Is All the Automation]]):
  - Assistance, "too good to be true", human in the loop: instruction following, ChatGPT, copilots, coding agents and [[Claude Code]], NotebookLM, DeepResearch, voice agents, customer service without decisions, slop and spam.
  - Automation, "too bad to be useful", ideally machine only: customer service, drive-thrus, accounting and taxes, QA, insurance, data entry, anything requiring reliability.
- [[Diogo Almeida]]: all LLMs are optimised for assistance through RLHF, which puts the human in by design; RLVR models are bad to interact with unless also RLHF-trained ([[2026-11-15 Where Is All the Automation]]).
- Pleasing a human is not the same as doing the task. For automation, make the decision and then return control to code: "code is the language of automation" ([[2026-11-15 Where Is All the Automation]]).
- "Einstein 95% of the time, Mr. Bean 5%": unreliable intelligence cannot automate ([[2026-11-15 Where Is All the Automation]]).
- [[AI Slop]] arises because unreliable AI cannot be trusted with decisions that cost the user, so the costs get pushed onto others ([[2026-11-15 Where Is All the Automation]]).

## Examples

- Warp: most companies are at "interactive prompting" (Claude Code or Codex on laptops) and want "automated development"; interactive local agents bottleneck on a person per agent, are hard to cost-control, can act as the signed-in user if compromised, and cannot be audited ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- [[Insight Helios]] deliberately keeps coding as AI assistance on the developer's laptop, not unattended cloud loops ([[2026-11-23 Insight Helios Demo]]).
- Lloyd's "evolution of agentic development" (Sep 2026): Chat → AI Autocomplete → Interactive Agents ("today") → Automated Agents, with the move to automation expected within six months to a year ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

- [[Alexander Embiricos]] ([[OpenAI]], July 2026): "the goal is squarely not to automate engineers"; Codex should "maximally empower" them, with chat for delegation and a hands-on UI to dig in ([[2026-07-09 The Golden Age of AI Engineering]]).
- [[OpenProse]] (October 2026): "Event-driven · not chat". In chat "the work stops when you stop"; with events a job runs its saved contract and "nobody has to be watching". The team says chat suits one-off and exploratory work, and its contracts suit work that must be frequent, reliable, repeatable and auditable; models RLHF-trained "to be convincing chat partners" are not the best AI for workflows without a human conversation ([[2026-10-18 Stop Telling Agents How]]).

- [[Zach Lloyd]] (Code Summit, Nov 2026) gives three reasons to move off local interactive agents: "Automation increases throughput" ("you cannot automate if every agent needs to be interactively prompted"), "Centralization for measuring and improving quality and cost", and "Security and governance in the cloud". His slide crosses out "Prompt your agents." and "Manage your agents." and keeps "Engineer your agents." ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).

## Related Ideas

- [[Smart Software]] is TypeSafe's answer: put reliable AI at chosen decision points inside code, so automation stays in code.
- [[Doing the Right Task]] explains why models trained for assistance stay assistants: you get what you optimise for.
- [[Software Factory]] is the automation side for software delivery; [[Human-in-the-Loop]] covers where a human stays in.
- Inference: the two talks use "automation" differently. TypeSafe means AI taking business decisions unattended; Warp means coding agents running in the cloud without a person at each prompt, still with human review of specs and PRs.

## Open Questions

- Warp treats cloud coding agents as automation, while TypeSafe lists coding agents under assistance. Whether coding agents can move to the automation column without the reliability TypeSafe asks for is not settled by either source ([[2026-11-15 Where Is All the Automation]]; [[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Code or prose as the language of automation? [[Diogo Almeida]] says "code is the language of automation": make the AI decision, then return control to code ([[2026-11-15 Where Is All the Automation]]). [[OpenProse]] puts the whole workflow, compiler and VM in Markdown ("let everything be in fuzzy land"), yet plans to add TypeSafe's Jev as a cheap verifier at the end of jobs ([[2026-10-18 Stop Telling Agents How]]). Both kept.
