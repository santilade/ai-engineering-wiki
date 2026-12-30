---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]"]
related: ["[[Warp]]", "[[Warp Factories]]", "[[Software Factory]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Assistance vs Automation]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[2026-11-30 Warp Factories Talk]]", "[[Evaluation Engineering]]", "[[Product Engineer]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Ben Holmes]]", "[[Taste]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-11-24 Escape from Trash Mountain]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cloud-agents]
aliases: []
---

Zach Lloyd is the founder and CEO of [[Warp]] and a former principal engineer at Google, where they led engineering on the Google Docs suite. In a talk with a live demo of [[Warp Factories]], they argue for an "infrastructure approach" to software factories ([[2026-11-30 Warp Factories Talk]]). In an earlier World's Fair talk (posted Sep 2026) they argue that software engineering is becoming factory engineering and that every sizable project will run a software factory ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

## Details

- Former Google principal engineer who led engineering on the Google Docs suite as it scaled to hundreds of millions of users; founder and CEO of Warp ([[2026-11-30 Warp Factories Talk]]).
- Most companies are at "interactive prompting" with tools like Claude Code or Codex on laptops; they want "automated development" in a sandboxed cloud factory ([[2026-11-30 Warp Factories Talk]]). See [[Assistance vs Automation]].
- Factories should be treated as infrastructure, "not as like a product or an AI teammate": open to any model and harness, adaptable to existing infrastructure, and defined in code ([[2026-11-30 Warp Factories Talk]]). See [[Factory as Code]].
- Distinguishes product engineering (done through the factory by putting work in) from "factory engineering" (improving the factory itself: skills, context, model mix) ([[2026-11-30 Warp Factories Talk]]).
- Be "measurement first on your own data": public benchmarks do not tell you what works on your workflows; score runs, feed scores to self-improvement agents, and build private benchmarks from real tasks ([[2026-11-30 Warp Factories Talk]]). See [[Self-Improvement Loop]] and [[Factory Benchmarks]].
- Key takeaway: "really set up something that you can measure and improve" in a closed loop ([[2026-11-30 Warp Factories Talk]]).
- On testing, recommends [[Spec-Driven Development]] checks and computer-use verification to keep PRs from piling up ([[2026-11-30 Warp Factories Talk]]).

### World's Fair talk (posted 2026-09-27)

- Says they are still shipping frequently but have not written a line of code in six months ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Thesis: "Software engineering will become factory engineering." Development moved from chat and AI autocomplete to interactive agents ("today") and is heading to automated agents within six months to a year ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Assistance vs Automation]].
- Predicts every company and open-source project will have a software factory at its core, the way CI/CD became standard; "there's nothing special about open source here" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Software Factory]].
- Explains Warp's move to open source after five years closed: when software is cheap to build and clone, a great product is not enough, and building in the open with a factory managing the noise is a startup's way to break through ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Recommends buying rather than building factory infrastructure for most teams, and keeping the engineering effort for tuning the factory to the product ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Engineers will "code less, but ... ship more"; factory engineering is "meta engineering". Human taste and product sense at the touch points that cannot be automated stay "absolutely like essential" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Product Engineer]].

## Relationships

- Leads [[Warp]]; presents [[Warp Factories]].
- Colleague [[Ben Holmes]] presented the self-improvement loop and Skill Doctor in more detail at AI Engineer New York (Oct 2026) ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

## Open Questions

- Biographical details come from the speaker's own introduction in an auto-generated transcript; the demo account confirms the name "Zach Lloyd" ([[2026-11-30 Warp Factories Talk]]).
- Update 2026-12-30: the World's Fair talk's speaker slide and the video description confirm the name and the Google Docs background ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Build or buy: Lloyd says most teams should not build factory infrastructure ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]); [[Uber]], whose talk he referred to, built all of it in-house ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
