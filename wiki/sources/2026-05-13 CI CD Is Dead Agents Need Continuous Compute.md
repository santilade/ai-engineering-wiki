---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: low
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]"]
related: ["[[Merge Queue]]", "[[Inner Loop and Outer Loop]]", "[[Concurrent Delivery]]", "[[Human-in-the-Loop]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Sandbox Persistence]]", "[[Mitchell Hashimoto]]", "[[Theory of Constraints]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]", "[[2026-12-04 Should This Merge]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ci, merge-queue, infrastructure]
---

An 18-minute talk by Madison Faulkner (partner at NEA, a venture firm; formerly a Meta AI researcher) and Hugo Santos (CEO of Namespace, compute infrastructure for builds; formerly led microservices at Google) at AI Engineer Europe (posted 13 May 2026). CI/CD was built for humans sending one or two diffs a week; at agent scale, runners, caches and the merge queue saturate and merging looks like a serialized database lock. Their proposed replacement: no PRs, an intent-and-plan loop with fast stateful inline validation, agents as external validators, and a "pre-merge" queue where humans approve intent plus outcome rather than diffs. The speakers sell CI infrastructure and invest in it; much of it is forecast ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]). Video: https://www.youtube.com/watch?v=VktrqzQgytY

## Key Points

### Why CI/CD breaks at agent scale (Faulkner)

- Agent software is moving from monolithic agents ("LLM as the engine") to microservice agents ("LLM as a tool"), and the development lifecycle is fragmented across plan, build/test, release, operate, IDEs and autonomous agents (01:28–02:25) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).
- Humans send one or two diffs a week with warm local caches; agents with repo permissions send N PRs an hour to N repos, each taking about 10 minutes to verify on GitHub Actions runners, from thousands of short-lived branches; merging them all becomes "really impossible". Slide: GitHub commits and lines added spiking over three months (02:55–04:01) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-03-14.jpg]]

- Step one is acceleration under existing GitHub Actions, where "the cache becomes the orchestration layer for agents", by hardware-software co-design. The slide's layers: intake (ingress shaping, de-dupe code, rate-limit upstream calls, coalesce near-duplicate PRs before they hit GitHub/GitLab), cache (global, content-addressed caches for dependencies, Docker layers, compiled outputs, test results), orchestration (route to the right runners with warm caches; native Intel and Arm instead of emulation), identity (short-lived credentials for agents, "the Okta for agents", pre-flight checks at the edge), retries (parse logs, auto-fix known failure classes such as flaky tests, otherwise surface root-cause hints) (04:05–05:13) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-04-40.jpg]]

- She cites [[Mitchell Hashimoto]]'s post on what he would do if he ran GitHub (serve agentic users first, evolve for inference at scale) as outside support (05:13–06:12) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).

### "Today, the human is the agent" (Santos)

- Before, humans wrote code slowly, packaged it as PRs, ran validation after push, and machine latency hid behind human latency; after, code generation is cheap, work is continuous, validation moves into the inner loop, and "latency becomes a first-class problem". Customers named: fal, Zed, Ramp (06:12–07:23) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]). See [[Inner Loop and Outer Loop]].

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-07-20.jpg]]

- The human loop: intent → code → PR → CI → human review → merge, sent back to the start at each failure (format, tests, API choice, someone merged first); the "opportunity to merge" window matters more as the rate of change rises (07:23–08:43) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).
- "PR as unit of work" was designed for human review, delayed feedback, scarce attention and discrete handoffs. Merging "is starting to look a lot like high-performance database problems": one ledger, serialization, a lock held long by humans and briefly by machines; "serialization is hard; high transaction count leads to high rollbacks". "Time to merge matters" (08:43–10:04) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]). See [[Merge Queue]].

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-09-44.jpg]]

### The new loop

- How Namespace and "forefront" companies work today: no PRs. Intent and plan are written somewhere (a Linear ticket, Slack) and go into an agent harness loop (Claude Code, Amp, Cursor, Factory) that checks out a well-known commit (an invariant), implements, runs internal validation (build and test with the repo's own assets), and asks the human "does it look good?"; "continue is probably the word that we use the most nowadays". Then merge queue, then the repository as ledger. External validation still has a human (10:04–11:58) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-11-58.jpg]]

- Where it is heading, "in the span of weeks to months, not years": internal validation must be very fast ("you cannot go and spend 15 minutes running your tests"); external validation "no longer has humans" but other agents, such as a security-focused LLM or an API-conformance LLM, feeding back inside the loop; the loop must run in a stateful environment because "if you're starting things from scratch all the time, you're just going to delay things"; world signals (plan changed, someone else landed) make the harness adapt its plan (11:59–13:46) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]). See [[Code Review Agents]] and [[Sandbox Persistence]].
- **Pre-merge queue**: finished changes wait in a queue that reconciles parallel changes into a serializable order before the ledger. There the human approves "not the code, but that this was the intent and this was the result", e.g. a video of the feature working or the security LLM's output, possibly over several commits or PRs grouped semantically. Namespace's own PR-equivalent volume is about four times what it was, so "it's impossible for a human reviewer to look at every single PR" (13:46–15:20) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]). See [[Human-in-the-Loop]] and [[Agent Verification]].
- **The multiverse**: if the loop is fast enough, agents may start the same plan from several candidate commits at once, since the tip of the repo is moving; resource use "will blow up", so avoid unnecessary work and work incrementally, like engineers on their own workstations (15:20–16:49) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-16-48.jpg]]

### Did CI go away?

- "CI still matters, but it's just shifted": validation is part of every iteration rather than a separate phase; invariants (start from a well-known, vetted checkout, for compliance) are enforced continuously; coordination moves out of CI into the loop; governance moves into the harness, which steers changes toward what the team has codified (16:51–18:03) ([[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]).

## Entities

- [[Mitchell Hashimoto]]: his GitHub post is cited.
- Namespace, NEA, Madison Faulkner, Hugo Santos; customers fal, Zed, Ramp; Amp: plain mentions (single source).

## Concepts

- [[Merge Queue]] (merging as a database lock; pre-merge queue), [[Inner Loop and Outer Loop]] (validation moves inside), [[Concurrent Delivery]], [[Human-in-the-Loop]] (approve intent plus outcome), [[Agent Verification]] (video of the feature), [[Code Review Agents]] (security and API-conformance LLMs as external validators), [[Sandbox Persistence]] (stateful loops), [[Theory of Constraints]] (time to merge).

## Notable Quotes

- "Up to this point, you as a human, you are the agent" (07:23).
- The human looks at "not the code, but that this was the intent and this was the result" (14:14).
- "Continue is probably the word that we use the most nowadays" (11:25).

## Transcript Corrections

- 00:48 "formally" → "formerly" (context, twice)
- 06:30 "Fall" → "fal" (Inference: the inference company, with Zed and Ramp)
- 10:32 "cloud code" → "Claude Code" (context)
- 10:32 "big amp flat fans" → "big Amp fans" (Inference: Sourcegraph's Amp agent, "in our case it's often Amp")
- 05:13 "the coolest devrel at scale" kept as heard

## Open Questions

- "No PRs": Namespace drops the PR as the unit of work, while Qodo keeps it as the unit to revert and blame and adds the work package on top ([[2026-12-04 Should This Merge]]), and Gitar/Sonar records the exact tested commit per PR for audit ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]). Whether a pre-merge queue preserves those audit properties is not shown.
- "External validation no longer has humans" within "weeks to months" (May 2026) is a forecast; the speakers sell or invest in CI infrastructure.
- No numbers beyond "about four times" the PR-equivalent volume.
