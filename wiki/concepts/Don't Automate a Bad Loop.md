---
type: concept
created: 2026-12-29
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-21-20.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-48-02.jpg]]", "[[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]"]
related: ["[[Software Factory]]", "[[Trust Ladder]]", "[[Agent Verification]]", "[[Feedback Loops]]", "[[Inner Loop and Outer Loop]]", "[[Progressive Autonomy]]", "[[AI Slop]]", "[[Michelin Kitchen]]", "[[poteto]]", "[[Matt Palmer]]", "[[Grok Bot]]", "[[Cursor]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Factory Metrics]]", "[[2026-11-14 All Code Is Slop Except Mine]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-trust, feedback-loops]
aliases: [Trigger in a Loop, Factory Is a Trigger in a Loop, Improve Your Loop Before Automating]
---

[[poteto]]'s rule that you should make an agent loop high-trust before you automate it. In this framing a software factory is nothing more than an automated trigger (an event, a schedule, an alert) that starts a loop in which the agent writes good code and verifies it itself; automating a loop that still needs a human to catch slop only multiplies the slop ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Explanation

The slide "don't automate a bad loop" shows three stages ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]):

1. **Low trust**, "most people get stuck here": the agent writes slop code, a human verifies it (reviews, clicks around), finds issues, and prompts again.
2. **High trust**, "after the poteto pyramid": the agent writes good code and verifies it itself, so issues are found without the human. See [[Trust Ladder]] and [[Agent Verification]].
3. **"Factory"**, "trust enables scale": an automated trigger feeds the high-trust loop. Caption: "improve your loop before automating!"

![[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-21-20.jpg]]

- The same slide closes poteto's Code Summit talk (published 14 Nov 2026), which introduces it with "should i build a software factory? (aka should i automate writing, shipping, deploying code?)" and the line "if your inner coding loop produces slop, then automating that loop just produces more slop" (15:38–16:02); the next slide, "grok bot as your outer loop", lists triggers: feedback on X, a Linear ticket, a new Slack message, cron, a Datadog or Sentry alert (16:10) ([[2026-11-14 All Code Is Slop Except Mine]]).
- Automating the low-trust loop only gives you "a thousand pull requests that are all crap" to review, plus the wasted tokens ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- The readiness signal: projects become "very low touch"; you prompt a little, walk away, and the agent merges its own PR. Only then add triggers ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Quality before throughput: no one should automate a factory making t-shirts that fall apart ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- [[Matt Palmer]]'s summary: "a factory is a trigger in a loop"; once the loop is good, the trigger turns it into a positive feedback loop in which "your software just gets better and better theoretically" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Examples

- Triggers named on the stream: an incoming email or Slack post, a daily cron, an iOS crash webhook feeding logs to an agent with debugging skills, an observability alert such as 10% of users crashing, Cloudflare rules on sensitive paths ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- The tools named: [[Grok Bot]] routines and triggers, and Grok Build (see [[Cursor]]) automations and webhooks that start cloud agents ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Product first: before users exist, the human is the factory (collecting feedback and prompting by hand); automate that loop only when you are inundated with feedback or limited by velocity ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Related Ideas

- [[Software Factory]]: this page is poteto's and Palmer's deflationary definition of it.
- [[Trust Ladder]] (the poteto pyramid) is how you get from the low-trust to the high-trust loop.
- [[Progressive Autonomy]] describes the same climb from the human's side.
- [[Inner Loop and Outer Loop]]: poteto calls the agent writing and verifying code "the inner loop"; the trigger belongs to the outer loop ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- [[Michelin Kitchen]]: poteto's earlier alternative to the factory metaphor; both put quality before scale.

## Open Questions

- The stream gives no measure of when a loop counts as high-trust beyond "the agent can merge its pull request"; compare the metrics in [[Factory Metrics]].
