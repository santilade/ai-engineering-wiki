---
title: "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI"
url: https://www.youtube.com/watch?v=O_zcc6Xl12g
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-14
captured: 2027-01-01
duration: 17:31
language: en
transcript_source: auto-captions
frames: 31
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi
marks: 0
line: software-factories
generator: video2raw
---

## Description

> 11,000 pull requests in one month, with a revert rate around 0.5%. Lauren Tan (poteto) shares how the Grok Bot team at SpaceXSI scales AI coding agents through software architecture, lint rules, automated testing, runtime verification and formal verification with TLA+ and Lean. See how Cursor agents and pstack turn these software engineering foundations into reliable software factories.
>
> Speaker info:
> - https://x.com/poteto
> - https://github.com/poteto
> - https://github.com/cursor/plugins/tree/main/pstack
>
> Timestamps:
> 0:00 - Turning slop into gold
> 2:03 - The trust pyramid and codebase quality
> 5:00 - Dune and enforceable architecture
> 6:56 - Replacing comments with lint rules
> 9:40 - Runtime verification and feature maps
> 10:50 - Formal verification and UI testing
> 11:51 - Spending tokens on verification
> 13:32 - 11,000 PRs and a 0.5% revert rate
> 15:11 - Foundations before software factories
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the full transcript and browse the chapters → https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine
>
> ---

## Chapters

- 00:00 Turning slop into gold
- 02:03 The trust pyramid and codebase quality
- 05:00 Dune and enforceable architecture
- 06:56 Replacing comments with lint rules
- 09:40 Runtime verification and feature maps
- 10:50 Formal verification and UI testing
- 11:51 Spending tokens on verification
- 13:32 11,000 PRs and a 0.5% revert rate
- 15:11 Foundations before software factories

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Turning slop into gold

**[00:01](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1s)** [music] >> All right. Um so again I'm my name is Potato. Uh I work on Grokbot at SpaceX SI. And can I just get a quick show of hands? How

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-00-24.jpg]]

**[00:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=24s)** many of you have ever looked at code that somebody else wrote and you thought that's all slop. Well, I have too. But today I'm going to convince you that you can turn that slop into gold. Uh and so I did something crazy

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-00-44.jpg]]

**[00:44](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=44s)** last month and I shipped 3,000 pull requests to production. Now before agents we never

**[00:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=50s)** really cared about volume uh except for the outliers.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-00-54.jpg]]

**[00:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=54s)** And at my previous company we called these people coding machines.

**[00:58](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=58s)** People like Brett Taylor who famously rewrote all of Google Maps uh in a weekend. Just an insanely productive engineer. Uh and well with agents anyone can now be a coding machine. And my thesis is that the job of the software engineer, the meta of being a software engineer is figuring out how to maintain or even improve the quality of your code while massively increasing your productivity.

**[01:23](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=83s)** To get there some people like to call this a software

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-01-26.jpg]]

**[01:26](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=86s)** factory. Uh but I like to keep it simple and I think of it as all about trust.

**[01:32](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=92s)** Not blind trust but investing in your agents environment so you can trust that your agents are going to do the right thing. Now it takes quite a lot of effort to get there um and it took me six months to

**[01:46](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=106s)** get to a point where I could ship thousands of pull requests, a lot of them in my sleep. But it's certainly possible and it will take you much less time than I did.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-01-56.jpg]]

**[01:56](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=116s)** So let's start by talking about how we move from a low trust to a high-trust one.

### 02:03 The trust pyramid and codebase quality

**[02:03](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=123s)** So, this inverse pyramid is how I think about where to spend

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-02-06.jpg]]

**[02:06](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=126s)** time on your agent's environment. The first two layers are deterministic,

**[02:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=132s)** so using your code itself. So, things like good API design, architecture, refactoring, or using lint rules, type systems, compilers, or you know, different kinds of testing. And you can use both of these layers together to constrain what agents can do and force them to do the right thing by default. Verification, both runtime and formal, are great tools to layer on to find bugs and check properties and the invariance in your system that you want to hold true and also help you check whether or not the agent understood your goals and your intent.

**[02:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=168s)** And then finally, you want to layer with a little bit of prose. So, things like rules, skills, agents.md, things that require judgment. But let's start with your

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-03-00.jpg]]

**[03:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=180s)** codebase. Agents generate their outputs based on their inputs. And so the the quality of the input really matters, and it just so happens that your codebase is

**[03:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=190s)** one of the largest inputs. So, whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible when it's in code and it lets you trust it more.

**[03:27](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=207s)** And the analogy that I like to use is that your codebase is kind of like a garden. You know, code used to arrive a few pull requests at a time. And uh I remember going into work in 2024 and reviewing the three pull requests that my colleagues wrote colleagues wrote. And today, that number is more like 300. So, you know, every engineer is now a team

**[03:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=230s)** of hundreds or even thousands of agents, and code is arriving so rapidly that it almost feels like a continuous stream, and it almost feels organic, like a living thing. And in this analogy, your codebase, the constraints that you impose, the guardrails that you put up are

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-04-10.jpg]]

**[04:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=250s)** the concrete foundations that the new code that your agents write grow around, just like uh the building in this picture. And so in many ways, the job of being a software engineer is kind of becoming like gardening. Because code is the biggest input for agents, it means that any workarounds, um

**[04:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=270s)** anti-patterns, deprecated code, tech debt, it's now likely to be just copied by the next agent since it looks like the established pattern in your codebase. And uh it's like you have some weeds or pests growing in your garden, and then they spread everywhere before you know it.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-04-50.jpg]]

**[04:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=291s)** So you want to make your codebase as pristine as possible so that agents are always copying the good stuff. All right, let's look at some real examples.

### 05:00 Dune and enforceable architecture

**[05:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=300s)** Uh so Dune is a client framework that we created for Graph Bot

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-05-04.jpg]]

**[05:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=304s)** to implement this idea for organic architecture. It's not really that interesting technically. Uh you can kind of think of Dune as um kind of like Next.js for Electron apps. But the interesting part of Dune is that it has a lot of constraints and lint rules that we've encoded uh a lot of the lessons that we've learned building desktop applications. And one such lesson is that anything that requires nuance to use well often leads to slop.

**[05:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=333s)** Uh you know your classic

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-05-34.jpg]]

**[05:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=334s)** example is uh you know use effect in React, right? It has its use cases, uh but it's often misused. You know some people joke that you need a PhD to use use effect. Um and in in other words, it really requires a lot of nuance to use well. And agents are not good at using it. Um so our solution has been to just ban it in product code, and it's really only allowed in some places inside of Dune APIs.

**[06:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=362s)** And effectively, this problem has now been categorically eliminated, and we never need to catch that during code review again.

**[06:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=370s)** Another interesting pattern that we use is context through directory structure. Uh so one anti-pattern that we saw with Cursor, which is an Electron app, is that agents would often import main thread code into the renderer thread, which would cause long tasks and jank.

**[06:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=388s)** So in uh Gulp bot and in Dunanaps, we've made this very very conventional.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-06-32.jpg]]

**[06:32](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=392s)** Uh we have these two top-level directories literally called Electron renderer and Electron main, and imports between them are forbidden or banned by our dependency graph analyzer and some lint rules. And again, you know, these are simple lint rules to set up, but it means one less thing that we need to review and think about uh you know, during code review.

### 06:56 Replacing comments with lint rules

**[06:56](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=416s)** And then one more surprising thing that I've seen is agents using Markdown. So things like documentation, uh

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-07-04.jpg]]

**[07:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=424s)** code comments, rules or skills, and they use this as a place to write down their justifications for not doing the right thing. Or I don't know if you've ever seen this, but they'll over rotate on some small correction that you made, and they treat it like a hard rule that can never be broken ever again.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-07-22.jpg]]

**[07:22](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=442s)** And here's another example from Cursor. So agents really loved using imperative timers, so things like set timeout, request animation frame, request idle callback. And they were using these as quick fixes because they were really patching over an architecture clash between uh VS Code's imperative style and React's declarative style. So our choice of architecture actually made both the client and the agent performance much worse.

**[07:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=471s)** And if you've ever done any performance work in JavaScript, you'll know that when you have tons of timers being rapidly created and destroyed, causes a lot of uh major garbage collection, which causes a lot of lag and jank. Uh but the worst part is that agents wrote a a of code comments, like you can see in red here, explaining why this quick fix was justified. And before you know it, we had timers spreading everywhere and the you know the performance of the app really suffered.

**[08:20](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=500s)** Now in Grabot, uh we learned our lesson there and we decided to just ban 99% of comments

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-08-26.jpg]]

**[08:26](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=506s)** uh because they go stale easily. Uh you know humans just really don't bother reading the comment slot anyway. And again it gives an agent the an escape hatch to justify not doing the right thing because it's hard. Um and the worst part about comments though is that they're not enforceable. So what seems well intentioned, you know like I'm going to tell the the next agent not to do something, never ends up actually being anything that you can trust.

**[08:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=534s)** So in Grabot and Dune and in Dune uh we now have lint rules that give uh good and very helpful error messages telling the agent to fix the root cause, the real problem uh rather than just patch around it. And so our general principle is that

**[09:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=552s)** every time we correct our agents, it turns into one of these deterministic checks or we think about how to categorically eliminate that problem in the code through better API design, through better architecture. And if you do this enough times, you'll find that you have just less things to look out for in code review.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-09-30.jpg]]

**[09:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=570s)** And at some point you'll realize there's there's nothing left to review. And you can just let agents merge their most of their own pull requests.

### 09:40 Runtime verification and feature maps

**[09:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=580s)** All right. Uh moving

**[09:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=582s)** on, verification is also a really big part of how we make our agent more autonomous and also increase our confidence and trust in their work. And our code review process

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-09-52.jpg]]

**[09:52](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=592s)** has now really shrunk into looking at verification artifacts instead. So things like videos, screenshots, diagrams, formal verification. Um and the most basic example of this is runtime verification

**[10:06](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=606s)** uh which is just a fancy way of saying giving your agent a way to run the code for itself and use debugging tools that, you know, human developers use as well, like the Chrome DevTools protocol. Um, in our runtime verification skills, we have this thing that we call

**[10:20](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=620s)** a feature map. And that's basically kind of like a site map of all of the features that are available in your application from the user's point of view. And so with this, agents don't need to guess when you say, you know, the thingy in the left sidebar, it gives you some shared vocabulary.

**[10:37](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=637s)** And we also make use of custom CLIs inside these

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-10-40.jpg]]

**[10:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=640s)** skills so that agents can reuse the the CLI and the driver every time, which cuts down on token usage and is also testable.

### 10:50 Formal verification and UI testing

**[10:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=650s)** Um, and then recently we've also

**[10:52](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=652s)** started looking at formal verification. Uh, so we now use TLA Plus to do some model checking of major user flows such as notifications across multiple devices and platforms. Uh, we use a lean as well for proving certain algorithms. Uh, for example, we have our own we wrote our own custom virtualization library and we use lean there to check that we don't have, you know, flickering or jittering problems. Um, and we're still experimenting with this approach overall.

**[11:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=678s)** It seems very promising. Uh, we've already found quite a few bugs with formal verification. Uh, but it's certainly not a silver bullet and we're treating it as another tool, another layer in our agents' environment.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-11-34.jpg]]

**[11:35](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=695s)** Uh, and then this is a very fast video, but another thing that we just started looking at is property-based testing as well for UIs. Uh, so we use this library called Bombadil. Um, and this has also caught a few UI bugs for us already.

### 11:51 Spending tokens on verification

**[11:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=711s)** Okay, so zooming out, I saw this tweet from Cindy

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-11-54.jpg]]

**[11:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=714s)** and 6 months ago she she said that she was oh, she was talking about not being able to trust her agents because of subtle bugs that were getting merged.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-12-04.jpg]]

**[12:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=725s)** And really what was missing for her in being able to trust her agents was the verification process. And now, 6 months later, she says that 70% of her daily tokens go into verification. And I'd say that that tracks with what I see as well, that most of my token usage goes to verification. And if you really look closely at her process,

**[12:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=744s)** none of these things here are new or novel techniques that we've never had before.

**[12:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=750s)** These are just good software engineering tools, but ones that might have been prohibitively expensive to use before as they were hard to understand or write or maintain. But agents drastically cut this cost down. And really,

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-12-44.jpg]]

**[12:44](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=764s)** we are entering a golden age of software testing and verification because agents let us test everything to a much greater degree than used to be economical. And then formal verification

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-12-56.jpg]]

**[12:56](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=776s)** can also help you better reason about how your product should work and whether your agents really understand your intent and goals. Uh I made this new skill called state chart uh in my plugin P stack, potato stack, uh which helps you visualize state machines from uh from the user's point of view. Uh and it's I find this much easier to review alongside the videos and screenshots that we provide. Um and so that's been great. Sorry for the flashback.

**[13:22](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=802s)** Uh okay, now let's look at what the promised land looks like. What do you get in return

**[13:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=808s)** for all of this uh you know investment?

### 13:32 11,000 PRs and a 0.5% revert rate

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-13-32.jpg]]

**[13:32](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=812s)** So on the Growth Bot team, our velocity is uh taking off and rapidly increasing. And last month, our team shipped a ridiculous 11,000 pull requests to production, which is a wild number. And

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-13-46.jpg]]

**[13:46](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=826s)** our pace of releasing the client has also increased. And we cut a new stable version about once a day.

**[13:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=834s)** And then the core team is also shipping much more. And we also have uh a lot more casual or drive-by contributors who don't always have a lot of context, uh but they're also contributing. Um and in October, we had about 227 people

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-10.jpg]]

**[14:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=850s)** who contributed at least one pull request.

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-14.jpg]]

**[14:14](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=854s)** So So this velocity accelerating, you might be thinking to yourself like isn't this going to be chaos? You know, isn't this going to be a bunch of slop? But actually, the number of PRs that get reverted has actually gotten lower on a relative basis and is steady at about half a percent.

**[14:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=870s)** But I think the really interesting thing about this shipping pace and this volume of pull requests

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-36.jpg]]

**[14:36](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=876s)** is that the performance of Graph Bot has stayed not just stable, but has improved on multiple dimensions compared to when we launched. So startup, typing, opening new chats, switching chats, all of this has gotten faster. And keep in mind, Graph Bot is still an Electron app for now. So there is a ceiling, right? But it's already much faster than many other agent UIs out there.

**[15:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=902s)** And for an Electron app with this high velocity and this many people contributing, I'd say that's pretty good.

### 15:11 Foundations before software factories

**[15:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=911s)** So before you jump into building out a software factory and you know, automating everything that you can, whenever you correct your agent, try and do it by improving your codebase first. You know, start with a lint rule to prevent new occurrences of anti-patterns and then clean up those old patterns as well. And then make sure that your verification story is really strong.

**[15:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=933s)** A lot of this work is a prerequisite to automation anyway. And if your inner coding loop

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-15-38.jpg]]

**[15:38](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=938s)** produces slop, then automating that loop just produces more slop and you need to throw more and more and more tokens at the problem, which we all know is very expensive. And once you meet these investments into, you know, code into your codebase, static analysis, runtime informal verification, you'll start to find that many things become possible with these foundations and that you can

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-16-02.jpg]]

**[16:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=962s)** really easily build your own factory on top of these foundations. And when you're ready, Graph Bot is a great way to build that

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-16-10.jpg]]

**[16:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=970s)** outer loop. We have tons of connectors, routines that can kick off cursor, cloud agents, and projects uh which let you orchestrate thousands of

**[16:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=978s)** uh hundreds or even thousands of agents. And as a quick example, you know, whenever we cut a new release now, Grokbot will automatically spin up a new cursor project for us that will fuzz the entire application, the entire build, and it will find bugs uh by running the app and using it like a real user. And then it's going to open fixed PRs for each of those bugs that it finds and it's going to auto merge it as uh crazy as that sounds.

**[16:44](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1004s)** And that's because our codebase is good enough that pull requests tend to just be good by default and most product code that we land no longer really requires deep human review. So when you have solid foundations and good organic architecture, you can turn slop into gold and you can ship with high quality uh high velocity without compromising on quality.

**[17:09](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1029s)** My name is Potato, also known as Lauren. Thanks to you again for listening to my talk. >> [applause]

