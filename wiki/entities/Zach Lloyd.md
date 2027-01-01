---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll]]"]
related: ["[[Warp]]", "[[Warp Factories]]", "[[Software Factory]]", "[[Factory as Code]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Assistance vs Automation]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[Evaluation Engineering]]", "[[Product Engineer]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Ben Holmes]]", "[[Taste]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Suraj Gupta]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[Steve Yegge]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cloud-agents]
aliases: []
---

Zach Lloyd is the founder and CEO of [[Warp]] and a former principal engineer at Google, where they led engineering on the Google Docs suite. In a talk with a live demo of [[Warp Factories]] (AI Engineer New York, 14 Oct 2026), they argue for an "infrastructure approach" to software factories ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). In an earlier World's Fair talk (posted Sep 2026) they argue that software engineering is becoming factory engineering and that every sizable project will run a software factory ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

## Details

- Former Google principal engineer who led engineering on the Google Docs suite as it scaled to hundreds of millions of users; founder and CEO of Warp ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Most companies are at "interactive prompting" with tools like Claude Code or Codex on laptops; they want "automated development" in a sandboxed cloud factory ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Assistance vs Automation]].
- Factories should be treated as infrastructure, "not as like a product or an AI teammate": open to any model and harness, adaptable to existing infrastructure, and defined in code ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Factory as Code]].
- Distinguishes product engineering (done through the factory by putting work in) from "factory engineering" (improving the factory itself: skills, context, model mix) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Be "measurement first on your own data": public benchmarks do not tell you what works on your workflows; score runs, feed scores to self-improvement agents, and build private benchmarks from real tasks ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Self-Improvement Loop]] and [[Factory Benchmarks]].
- Key takeaway: "really set up something that you can measure and improve" in a closed loop ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- On testing, recommends [[Spec-Driven Development]] checks and computer-use verification to keep PRs from piling up ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

### World's Fair talk (posted 2026-09-27)

- Says they are still shipping frequently but have not written a line of code in six months ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Thesis: "Software engineering will become factory engineering." Development moved from chat and AI autocomplete to interactive agents ("today") and is heading to automated agents within six months to a year ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Assistance vs Automation]].
- Predicts every company and open-source project will have a software factory at its core, the way CI/CD became standard; "there's nothing special about open source here" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Software Factory]].
- Explains Warp's move to open source after five years closed: when software is cheap to build and clone, a great product is not enough, and building in the open with a factory managing the noise is a startup's way to break through ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Recommends buying rather than building factory infrastructure for most teams, and keeping the engineering effort for tuning the factory to the product ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Engineers will "code less, but ... ship more"; factory engineering is "meta engineering". Human taste and product sense at the touch points that cannot be automated stay "absolutely like essential" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Product Engineer]].

### Code Summit keynote (posted 2026-11-20)

- Defines a software factory as "a code-defined, closed-loop system for continuously measuring and improving cloud coding agents". It is not a loose set of automations, a collection of AI teammates, a shared skills and MCP setup, or a personal agent swarm ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Software Factory]].
- Main message: "Engineer your agents." He crosses out prompting and managing them. Coding agents are "a new engineering primitive". The factory engineer's new tools are evals, self-improvement loops, benchmarks and A/B tests of the factory, the way debuggers and profilers were for hand-built software. "It's not about like growing a garden or following a recipe" ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).
- Warp's own improvement recipe: get a baseline, add focused scorers, benchmark orchestration patterns and models, build custom model routers, and feed the results into the factory code ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). See [[Factory Benchmarks]].

## Relationships

- Leads [[Warp]]; presents [[Warp Factories]].
- Colleague [[Ben Holmes]] presented the self-improvement loop and Skill Doctor in more detail at AI Engineer New York (Oct 2026) ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

- Co-authored (with oz-agent) the commit behind the `issue-triage-loop` demo repo that his colleague [[Suraj Gupta]] presented at the same World's Fair ([[2026-09-27 Building Self-Improving Agent Software Factories]]).
- See also: [[Steve Yegge]].

## Open Questions

- Biographical details come from the speaker's own introduction in an auto-generated transcript; the demo account confirms the name "Zach Lloyd" ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Update 2026-12-30: the World's Fair talk's speaker slide and the video description confirm the name and the Google Docs background ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Build or buy: Lloyd says most teams should not build factory infrastructure ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]); [[Uber]], whose talk he referred to, built all of it in-house ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Resolved (2027-01-01): the two demo talks are a month apart, not the same week. The Warp Factories demo talk was given at AI Engineer New York on 14 Oct 2026 (dashboards 8–14 Oct; [[2026-11-09 How to Build a Software Factory That Improves Itself]]), and the Code Summit keynote's dashboards cover 6–12 Nov 2026 ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). They share the stack slide and the WarpBench run of 2 Sep 2026, demo different factories (wilson and eng-factory-slim), and the transcripts differ.
- Monzo ([[2026-10-20 A Bank Built Its Own Coding Agent]]) and [[Harvey]] ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]) also built cloud agent platforms in-house; Monzo cites regulatory control, composability and provider independence.
