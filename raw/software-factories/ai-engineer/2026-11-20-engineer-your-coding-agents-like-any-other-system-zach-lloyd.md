---
title: "Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp"
url: https://www.youtube.com/watch?v=0LeT996Hz3E
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-20
captured: 2026-12-30
duration: 18:30
language: en
transcript_source: auto-captions
frames: 35
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Most developers still run coding agents locally and prompt them one at a time, which caps throughput and makes cost, security and governance hard to manage. Zach Lloyd, founder and CEO of Warp and former Google Docs engineering lead, defines a software factory as a code-defined, closed-loop system for continuously measuring and improving cloud coding agents. He walks through the stack: factories as code, recorded agent runs, sandboxed compute, swappable models and harnesses, and orchestration. He demos live team views, online evals, self-improvement through PRs and benchmarks on your own data.
>
> Speaker info:
> - https://www.warp.dev
>
> Timestamps:
> 0:00 - From Google Docs to Warp
> 0:57 - Most developers still prompt locally
> 1:42 - Why local agents don't scale
> 3:12 - What a software factory is not
> 3:57 - Factories defined as code
> 4:42 - A continuous closed loop
> 5:27 - Measure everything
> 6:57 - The new tools of factory engineering
> 7:42 - The factory infrastructure stack
> 10:42 - Demo: factories as code
> 11:27 - A live view of every agent
> 12:57 - Throughput, cost and online evals
> 14:27 - Self-improvement as PRs
> 15:57 - Benchmarks on your own data
> 17:27 - Engineer your agents
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/0LeT996Hz3E-engineer-your-coding-agents-like-any-other
>
> ---

## Chapters

- 00:00 From Google Docs to Warp
- 00:57 Most developers still prompt locally
- 01:42 Why local agents don't scale
- 03:12 What a software factory is not
- 03:57 Factories defined as code
- 04:42 A continuous closed loop
- 05:27 Measure everything
- 06:57 The new tools of factory engineering
- 07:42 The factory infrastructure stack
- 10:42 Demo: factories as code
- 11:27 A live view of every agent
- 12:57 Throughput, cost and online evals
- 14:27 Self-improvement as PRs
- 15:57 Benchmarks on your own data
- 17:27 Engineer your agents

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 From Google Docs to Warp

**[00:01](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=12s)** All right. Hi everyone. Uh excited to be here and today I'm going to chat about the evolution of software factoring software engineering and how it's becoming factory engineering. So excited to do this. First, a little bit about me. Uh I've been an engineer for

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-00-28.jpg]]

**[00:28](https://www.youtube.com/watch?v=0LeT996Hz3E&t=28s)** a long time. I was a principal engineer at Google. I used to lead engineering on the Google Docs suite. Uh helped scale that product to hundreds of millions of users. I'm currently the founder and CEO of Warp. Uh Warp builds a platform uh for companies to build their own internal software factories. I'm going to show a little bit of that today. Um

**[00:50](https://www.youtube.com/watch?v=0LeT996Hz3E&t=50s)** Warp is also well known for our open source agentic terminal. Has about 65,000 GitHub stars.

### 00:57 Most developers still prompt locally

**[00:57](https://www.youtube.com/watch?v=0LeT996Hz3E&t=57s)** Uh it's used by almost a million developers. Our mission has always been helping developers ship better software more quickly and it's it's it's cool to evolve what we're doing as the world changes around us. Um this is where I think we're still mostly at. Uh most developers that I talk to, most platform teams um they they're working with individuals who are running their own coding agents locally.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-01-24.jpg]]

**[01:23](https://www.youtube.com/watch?v=0LeT996Hz3E&t=83s)** Maybe

**[01:24](https://www.youtube.com/watch?v=0LeT996Hz3E&t=84s)** they're running uh multiple of them at a time. Uh it could be through their terminal. It could be through an agentic development environment. Um just show of hands quickly

**[01:34](https://www.youtube.com/watch?v=0LeT996Hz3E&t=94s)** actually. How many people in here are mostly working in this fashion, local multi-threading? Okay, so still

### 01:42 Why local agents don't scale

**[01:42](https://www.youtube.com/watch?v=0LeT996Hz3E&t=102s)** still most people but actually not everyone. Um I think that this is going to change and it's starting to change already. Uh the the reasons are

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-01-52.jpg]]

**[01:52](https://www.youtube.com/watch?v=0LeT996Hz3E&t=112s)** there's a few of them. So one is like if you are doing local interactive prompting as your main way of working with coding agents um you're kind limited by you know, human throughput really. Like you cannot automate if every agent needs to be interactively prompted. There's a second reason too that I hear a lot from platform teams and from you know, engineering leaders. This mechanism of like everyone choosing their own local setup, their own models, their own skills, it makes it very hard to actually make sure that you're using these agents

**[02:26](https://www.youtube.com/watch?v=0LeT996Hz3E&t=146s)** efficiently from like a cost perspective and a productivity perspective. And then finally there's like a you know, big security problem and governance problem when everyone is setting up and running their own local agents. And so the thing that is coming I loosely call a software factory that means different things to different people. I would I'm curious for people in this room like how many folks are currently trying to build or building or using their own internal software factories?

**[02:57](https://www.youtube.com/watch?v=0LeT996Hz3E&t=177s)** Show of hands. Guys, so I would say that's almost more than the interactive agents at this point. That's super cool. So I'm going to define what I think

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-03-08.jpg]]

**[03:08](https://www.youtube.com/watch?v=0LeT996Hz3E&t=188s)** of as a software factory, but I'll start by saying what I think a software factory

### 03:12 What a software factory is not

**[03:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=192s)** is not. I think it's not just a loose set of automations. I don't think of a software factory as a collection of AI teammates. I don't think it's a shared set of skills and MCPs and I also don't think software factories are personal agent swarms. I think these are all useful primitives, but they're not the end state that we should be shooting for.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-03-38.jpg]]

**[03:38](https://www.youtube.com/watch?v=0LeT996Hz3E&t=218s)** And so to me, the way that I define software factory is very specific. And I'll unpack this, but I define it as a code-defined closed loop system for continuously measuring and improving cloud coding agents. That's a mouthful, but let me unpack it. So

### 03:57 Factories defined as code

**[03:57](https://www.youtube.com/watch?v=0LeT996Hz3E&t=237s)** if you want to build a software factory and really scale it, I believe the first thing you

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-04-02.jpg]]

**[04:02](https://www.youtube.com/watch?v=0LeT996Hz3E&t=242s)** to do is fully encode it in a declarative language. So you need to say, okay, these are all of the coding agents that I want to run. These are how they're triggered. When work comes into this factory, this is the workflow from issue, you know, from triage to spec, whatever your workflow is, you need to specify what MCPs are available, where your agents run. Really as much as you can in a Terraform style declarative uh you know set of code files that define your factory.

**[04:34](https://www.youtube.com/watch?v=0LeT996Hz3E&t=274s)** I'll talk about why this matters in a bit. The second part of it

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-04-38.jpg]]

**[04:38](https://www.youtube.com/watch?v=0LeT996Hz3E&t=278s)** is a continuous closed loop of improvement. And that

### 04:42 A continuous closed loop

**[04:42](https://www.youtube.com/watch?v=0LeT996Hz3E&t=282s)** closed loop can look something like this. This is the typical one. This is just really the SDLC uh where you have ideas that come in from people. Um uh they could come in from automated signals and then your agents do some amount of work um taking that issue through various stages from triage to implementation, verification, monitoring and so on. The important piece here is really this closed loop concept where the more that your agents run, the more efficient you can make this loop.

**[05:14](https://www.youtube.com/watch?v=0LeT996Hz3E&t=314s)** And I'll talk about how you do that in a second.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-05-16.jpg]]

**[05:17](https://www.youtube.com/watch?v=0LeT996Hz3E&t=317s)** The third really key aspect if you're building a software factory is that everything needs to be measurable. Um if if you're just going on vibes in terms of how you deploy

### 05:27 Measure everything

**[05:27](https://www.youtube.com/watch?v=0LeT996Hz3E&t=327s)** coding agents, you can't be confident that you're actually um getting the best highest quality outputs the at the best cost. You can't be confident you're maximizing throughput. So you really need a a measurement mindset and measurement capabilities.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-05-42.jpg]]

**[05:42](https://www.youtube.com/watch?v=0LeT996Hz3E&t=342s)** And so if there's one thing that I'm hoping people walk away from this talk with, it's the idea that the way to work with coding agents and the way to think about them is that there there's a really cool fundamental new engineering problem which is how do you take this magic new primitive that we all have that we've gotten the last year. You have these intelligent agents, and how do you engineer a system around them to use them most effectively?

**[06:13](https://www.youtube.com/watch?v=0LeT996Hz3E&t=373s)** To me, it's not about like growing a garden or following a recipe. We're all engineers. We've spent our careers learning how to solve problems from an engineering mindset. And when you think of coding agents as a new engineering primitive, then you naturally want to you'll you'll naturally start to build a certain way of using them. That's the mindset.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-06-36.jpg]]

**[06:37](https://www.youtube.com/watch?v=0LeT996Hz3E&t=397s)** So yeah, just to unpack that a bit, so there's continual measurement and continual learning, but there's also a new

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-06-44.jpg]]

**[06:44](https://www.youtube.com/watch?v=0LeT996Hz3E&t=404s)** set of tools. And so when I was learning how to become a better engineer at Google, um you know, I really had to get good at using things like debuggers and profilers and Chrome DevTools

### 06:57 The new tools of factory engineering

**[06:57](https://www.youtube.com/watch?v=0LeT996Hz3E&t=417s)** and basically there are all of these tools of the trade for building software by hand that maybe are not as important now, but they really separated the the best engineers from the okay engineers. And in the new world of factory engineering, there's a new set of tools that everyone should be trying to to master. And so those are things like evals. It's can you set up self-improvement loops that work?

**[07:24](https://www.youtube.com/watch?v=0LeT996Hz3E&t=444s)** Can you write benchmarks? Can you AB test your factory? And that's a really important skill set and that mastering that skill set is something that I I think of as like factory engineering. Now, that doesn't mean that that's the only kind of engineering you're going to be doing.

### 07:42 The factory infrastructure stack

**[07:42](https://www.youtube.com/watch?v=0LeT996Hz3E&t=462s)** You're still going to be doing product engineering, meaning you

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-07-46.jpg]]

**[07:46](https://www.youtube.com/watch?v=0LeT996Hz3E&t=466s)** as an engineer should still feel responsible for, you know, does the product you ship actually solve a real user or customer problem? But the best engineers, and I would say like every engineer really is going to need to learn this new tool set of how do you improve the system, not just build the product.

**[08:07](https://www.youtube.com/watch?v=0LeT996Hz3E&t=487s)** And so what does that like? Uh, if you think from first principles about how do you engineer an agentic system, I think you come up with something like this. Doesn't have to be exactly this, but uh, it's kind of an infrastructure stack that uh, that you're going

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-08-22.jpg]]

**[08:22](https://www.youtube.com/watch?v=0LeT996Hz3E&t=502s)** to want to use to engineer your agents. And so, at the bottom of this is what I call factories as code. I talked about this earlier. It's defining all of your coding agent workflows in a in a code format. And the value of that is that you get the ability to branch off it and test different factory configurations. You can roll back. And then, crucially, it opens up the way for self-improvement, which is the ability for coding agents themselves to suggest changes to how your factory works to get that continual loop going.

**[08:56](https://www.youtube.com/watch?v=0LeT996Hz3E&t=536s)** Above that is a layer of data and context. This is also crucial. So, if you are running coding agents at scale in an organization, you really must be recording every everything that those agents are producing. So, all of their conversations, all of their artifacts, the videos that they make, the screenshots. Uh, and the reason for doing that is that's the raw material that you will use to improve the way your factory works over time.

**[09:25](https://www.youtube.com/watch?v=0LeT996Hz3E&t=565s)** On top of that is a compute layer. Um, so you need to have sandboxing. Uh, sandboxing increases security. It makes your factory more repeatable. Your sandboxing should be probably multi-platform. On top of that is the inference layer. The way that I would think about inference and models in a factory is they are a degree of freedom to test. And so, your factory, however you build it, should support multiple models.

**[09:52](https://www.youtube.com/watch?v=0LeT996Hz3E&t=592s)** Um, it should also support multiple coding agents because you know, Claude Code might be better for some things. Codex, Py, Warp. These harnesses all have different properties. You might want to write your own coding agent harness that has some of your organizational context baked in. So, So platform should support that. On top of that, you need an orchestration layer. So this is what actually moves work through the factory. In some ways, the least interesting part, but you need that.

**[10:18](https://www.youtube.com/watch?v=0LeT996Hz3E&t=618s)** And then finally, your factory should be all API and MCP first, so that it can be used not just by uh, you know, people, but can be used by other coding agents. And it can go to where the work is being done. So your factory should integrate into things like Slack, Linear, Jira, GitHub, and so on. I'm going to give a quick demo of what some

### 10:42 Demo: factories as code

**[10:42](https://www.youtube.com/watch?v=0LeT996Hz3E&t=642s)** of these tools look like in the context of Warp factories. But

**[10:46](https://www.youtube.com/watch?v=0LeT996Hz3E&t=646s)** this stuff I'm going to show I think applies also if you're building your own. So

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-10-54.jpg]]

**[10:54](https://www.youtube.com/watch?v=0LeT996Hz3E&t=654s)** let me start here. So the at the foundation,

**[10:58](https://www.youtube.com/watch?v=0LeT996Hz3E&t=658s)** I mentioned earlier, is factories in code. And so

**[11:02](https://www.youtube.com/watch?v=0LeT996Hz3E&t=662s)** I'm going to show some code. It's not going to be that interesting, but if you're familiar with something like Terraform, you will get what's going on here. You basically want

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-12.jpg]]

**[11:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=672s)** a declarative way of saying this is my factory. My factory uh has certain policies, it accesses certain repos, it has certain triggers,

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-22.jpg]]

**[11:22](https://www.youtube.com/watch?v=0LeT996Hz3E&t=682s)** it has a sort of blueprint that defines the workflow of work going through it. And

### 11:27 A live view of every agent

**[11:27](https://www.youtube.com/watch?v=0LeT996Hz3E&t=687s)** then if you zoom

**[11:28](https://www.youtube.com/watch?v=0LeT996Hz3E&t=688s)** out, all of these other things that are part of the factory also have code definitions. The second thing, moving up a layer is um the idea that

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-40.jpg]]

**[11:40](https://www.youtube.com/watch?v=0LeT996Hz3E&t=700s)** uh uh sorry, that everything that you do in the factory um should be

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-48.jpg]]

**[11:49](https://www.youtube.com/watch?v=0LeT996Hz3E&t=709s)** tracked across your entire

**[11:52](https://www.youtube.com/watch?v=0LeT996Hz3E&t=712s)** team. And so this think of think of what I'm showing here is this is a sort of

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-11-56.jpg]]

**[11:56](https://www.youtube.com/watch?v=0LeT996Hz3E&t=716s)** Google Docs style live view of what every coding agent on Warp's team across all of our engineers are doing at all times. And so I could click in and I could see,

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-12-06.jpg]]

**[12:06](https://www.youtube.com/watch?v=0LeT996Hz3E&t=726s)** okay, I don't know what Maggie is working on, but I know I could look at it. She's implementing Opus 55 on the high plan. She's doing it from Slack. It has this artifact. I could look in and see the actual conversation here. I could see what it's generated. And so I could see this in real time, which is cool. But the

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-12-24.jpg]]

**[12:24](https://www.youtube.com/watch?v=0LeT996Hz3E&t=744s)** really important thing is that you gather all this information so that it can be used for um improving the factory. And so that brings me to the third, you know, the

**[12:34](https://www.youtube.com/watch?v=0LeT996Hz3E&t=754s)** third thing moving up the stack here is once you have all of this information that's being stored centrally, you get the ability very easily uh without doing any like install stuff on everybody's laptop, anything like that, to to understand how these coding agents are working. And you can think of that in terms of like traditional

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-12-54.jpg]]

**[12:54](https://www.youtube.com/watch?v=0LeT996Hz3E&t=774s)** output metrics, like your DORA metrics,

### 12:57 Throughput, cost and online evals

**[12:57](https://www.youtube.com/watch?v=0LeT996Hz3E&t=777s)** like okay, cycle time. But you can also think of that in terms of like how automated am I? Like how many human interactions per PR? What's your throughput?

**[13:06](https://www.youtube.com/watch?v=0LeT996Hz3E&t=786s)** You get um you should be able to see data very clearly here on like what's your cost? Again, surfacing this if you if you don't have this data, you

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-13-16.jpg]]

**[13:16](https://www.youtube.com/watch?v=0LeT996Hz3E&t=796s)** you're kind of flying Uh-oh. Uh you're kind of flying blind. Um so this is really important. And then there's this uh next layer of data, which is also really important that I mentioned earlier, which is the ability to set up online evals that run across all your coding agent sessions. And so what I mean by this, an eval is just like as these coding agent sessions are running and they're recording their output, you want uh the ability to to go back and have another agent look at them and score them

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-13-48.jpg]]

**[13:48](https://www.youtube.com/watch?v=0LeT996Hz3E&t=828s)** on some dimension that might indicate how well they're doing. And to make that more concrete, so it's like we have an eval, a score here that we use that is looking for redundant tests. This is a good example.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-14-00.jpg]]

**[14:00](https://www.youtube.com/watch?v=0LeT996Hz3E&t=840s)** And so one common failure mode of coding agents is that sometimes they will write tests that are unnecessary. We want to catch that, and that's what this eval does. We want the ability then to see,

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-14-12.jpg]]

**[14:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=852s)** okay, when it's writing too many tests, why is it doing that? And is there a mechanism that we could change in the factory for improving that? And so again, just to kind of recap here,

### 14:27 Self-improvement as PRs

**[14:26](https://www.youtube.com/watch?v=0LeT996Hz3E&t=866s)** uh you want

**[14:27](https://www.youtube.com/watch?v=0LeT996Hz3E&t=867s)** a way of recording all the runs. When these runs run, I didn't show this, but all of the runs are you know, you want the a way

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-14-36.jpg]]

**[14:36](https://www.youtube.com/watch?v=0LeT996Hz3E&t=876s)** of specifying um what is the sort of like actual loop that they're running through.

**[14:42](https://www.youtube.com/watch?v=0LeT996Hz3E&t=882s)** You want to be able to see where they are in that loop. As the runs uh work, you want to be able to gather their data. Once you gather their data, you want to be able to set up these online evals.

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-14-52.jpg]]

**[14:53](https://www.youtube.com/watch?v=0LeT996Hz3E&t=893s)** And then these online evals give you a sense of like, okay, where are their opportunities for improvement. Once you have that in place,

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-15-00.jpg]]

**[15:00](https://www.youtube.com/watch?v=0LeT996Hz3E&t=900s)** you can do something that we call self-improvement, which is rather than having humans look at the outputs of these scores, you have agents look at the output. And so the way to think about self-improvement is like

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-15-12.jpg]]

**[15:12](https://www.youtube.com/watch?v=0LeT996Hz3E&t=912s)** it looks at the score output. It says, okay, we saw some number of failed runs. Um let's try to look for patterns in those failures and suggest a possible solution. And then the form that that solution takes is uh

**[15:32](https://www.youtube.com/watch?v=0LeT996Hz3E&t=932s)** as a PR against your factory definition. And so this is like

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-15-38.jpg]]

**[15:38](https://www.youtube.com/watch?v=0LeT996Hz3E&t=938s)** the awesome thing about having your factory defined as code and being able to use coding agents is that you can then have the coding agents diagnose problems with how they're working internally and suggest fixes to them. The final tool that I'm going to point out that I mentioned earlier is the ability to create and run benchmarks.

### 15:57 Benchmarks on your own data

**[15:57](https://www.youtube.com/watch?v=0LeT996Hz3E&t=957s)** This is also essential. So if you're following discourse online, you'll often see things like, okay, this is the best model, this is the new best skill,

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-16-06.jpg]]

**[16:06](https://www.youtube.com/watch?v=0LeT996Hz3E&t=966s)** this is the best harness. The only way to answer those questions for real is to test on your own data. And so you should have in place some mechanism where you you basically create a benchmark set out of your real data, um and then uh replay those tasks. Oops, I'm on the wrong one here. And replay those tasks against different configurations to see

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-16-32.jpg]]

**[16:32](https://www.youtube.com/watch?v=0LeT996Hz3E&t=992s)** how they would have done if you had varied some model or varied some harness or varied your factory configuration. So just to make this clearer, this is something

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-16-46.jpg]]

**[16:46](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1006s)** that looks like what you might get uh when uh a new model drops, like in Sweebench or Terminal Bench. It's showing the trade-offs of different models here in terms of cost and quality. You want to be in this upper left-hand quadrant, but it's on your own actual data. And you can you can test not just models, but also you want to be able to test, hey, if I got rid of these skills, does my factory perform better or worse? So these are some of the tools.

**[17:13](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1033s)** Um and just to return to this big concept, like this has worked well for us. We have managed to use these tools to drastically improve our throughput and lower our cost. We we are just constantly

### 17:27 Engineer your agents

**[17:27](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1047s)** doing this cuz this cost really matters to us where we're getting a performance baseline,

![[raw/assets/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd/00-17-32.jpg]]

**[17:32](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1052s)** we're scoring, we're benchmarking, we're testing, and we're doing factory

**[17:36](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1056s)** engineering. And so that brings me back to this last point that I just want to emphasize again. Engineer your agents. It's a new engineering primitive. We're all engineers. Think about how you can get the most out of them and build the system for that. I think this is very exciting. Um I know there's a lot of like angst around what it means to be an engineer right now. I know we're not writing

**[18:00](https://www.youtube.com/watch?v=0LeT996Hz3E&t=1080s)** code, but I'm still using all the engineering skills that I spent my whole career learning. And so to me, it's still a really exciting time. Uh if you're interested in more factories, you can check it out here. Thank you all for coming to the talk.

