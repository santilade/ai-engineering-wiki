---
title: "Building Self-Improving Agent Software Factories — Suraj Gupta, Warp"
url: https://www.youtube.com/watch?v=TN3mj92oZ8I
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-27
captured: 2026-12-30
duration: 12:52
language: en
transcript_source: auto-captions
frames: 12
frames_dir: raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta
marks: 0
line: software-factories
generator: video2raw
---

## Description

> There's a lot of talk about self-improving agents and about software factories, but much less about how a factory itself gets better over time. Suraj Gupta, who leads harness development at Warp, shows three practical ways to do it, with demos from Warp's own open-source factory.
>
> The first is skills that improve themselves. An outer-loop agent watches the triage agent's runs and feedback, then opens a PR to update its skill, so every change is tracked in Git and reviewed by a human. The second is persistent memory: a versioned, traceable store of facts, so a Sentry agent doesn't have to rediscover a root cause it already found. It works with any harness, including Claude Code and Codex. The third is model routing, so you're not paying Opus prices for triage or simple CI fixes. You can use Warp's auto models or set your own rules, and Warp's internal evals found that UI tasks run well on GLM.
>
> Related links:
> Warp: https://www.warp.dev
>
> Timestamps:
> 0:00 Intro
> 0:50 Self-improving software factories
> 1:50 Three ways factories improve
> 2:05 Skills and outer-loop agents
> 3:15 Demo: Warp's triage skill
> 4:15 The outer-loop agent
> 5:00 Skill updates go through pull requests
> 5:35 Persistent memory
> 6:35 Demo: a Sentry agent's memories
> 8:15 Memory across harnesses
> 8:45 Model routing
> 9:40 Auto models
> 9:50 Demo: custom routing rules
> 10:50 Next: routing evals
> 11:40 How routing works inside Warp
> 12:25 Wrap-up
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/TN3mj92oZ8I-software-factories-improve-themselves
>
> ---

## Chapters

- 00:00 Intro
- 00:50 Self-improving software factories
- 01:50 Three ways factories improve
- 02:05 Skills and outer-loop agents
- 03:15 Demo: Warp's triage skill
- 04:15 The outer-loop agent
- 05:00 Skill updates go through pull requests
- 05:35 Persistent memory
- 06:35 Demo: a Sentry agent's memories
- 08:15 Memory across harnesses
- 08:45 Model routing
- 09:40 Auto models
- 09:50 Demo: custom routing rules
- 10:50 Next: routing evals
- 11:40 How routing works inside Warp
- 12:25 Wrap-up

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:12](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=12s)** Um my name is Siraj Gupta. I lead

**[00:14](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=14s)** Harness development at Warp. Um in case you haven't heard of Warp before, um we started off by building a state-of-the-art agentic development

**[00:22](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=22s)** environment. Um we have about a million active users that use that. Um it was born out of a modern-day terminal. Um and nowadays we're building

**[00:30](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=30s)** a um cloud agent platform to enable teams to build software factories. Um today I'm going

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-00-36.jpg]]

**[00:36](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=36s)** to talk about um self-improving software factories, which I know might sound kind of buzzy, um but I'm going to break it down and hopefully you can walk out of here with something concrete that you can implement yourselves. Um you've probably heard of both

### 00:50 Self-improving software factories

**[00:50](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=50s)** of these terms, self-improvement and software factories, used throughout this conference, but I'm sure you've heard of them independently. Um you've heard about how self-improvement is about agents being able to um improve over time and agents and models um and, you know, phasing out humans from that loop, so that way the the improvement loop can be automatic. Um and I'm sure you've heard about software factories being um the way that like the software development paradigm is shifting from individual coding agents to building out automations that take work from triage up until production.

**[01:26](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=86s)** Um but less has been said about how software factories themselves can self-improve over time, so that the the factory can get better, more efficient, faster. Um and I think this is going to become an extremely important part of our jobs as software engineers as we transition from building products to building factories and and maintaining them. Um so let's dive in. Um self-improvement

### 01:50 Three ways factories improve

**[01:50](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=110s)** is a pretty broad umbrella, but I'm going to focus on three concrete ways that

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-01-54.jpg]]

**[01:54](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=114s)** agents can improve over time, agent factories can improve over time. I'm going to start with um skills, then we'll talk about persistent memory, and then I'll finish off by talking about model routing. Um

### 02:05 Skills and outer-loop agents

**[02:05](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=125s)** so skills are a great way to give your agents procedural memory. I don't think I have to kind of spell that out for you. You describe a a procedure to your agent that you expect it to have to do a task over and over. Um for example, let's say you're building a triage agent, which is a pretty common thing you might build in a software factory. Um and you give it a skill on how you want it to go about reproducing issues. Um those skills get stale over time.

**[02:30](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=150s)** Um humans give feedback to the agents. Agents learn things in their own um runs and trajectories. Um and the like the skill that you previously gave it becomes dated. So, how do we fix this and let the agent improve over time using that skill? Well, one way to do it is to deploy an outer loop agent. Um and this is what we've done in our own internal software factory that's been really productive. The idea is that your um your inner loop agent is the thing that's actually applying the skill.

**[02:59](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=179s)** It's like doing the triage. And then you have this other outer loop agent that is observing your inner loop agent's runs and improving its skill over time by looking for um for mistakes it made or looking at feedback that the human has given it. Um so, I'm going to show an

### 03:15 Demo: Warp's triage skill

**[03:15](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=195s)** example of that. Um let me swap

**[03:18](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=198s)** here. Cool. Um so, this is actually a skill that we've used internally at Warp. We've open-sourced our client repository and it's fully run as as a factory. And so, this is an example of an of a of a skill that's that's backing a triage agent that we have today. The idea is that um you you get an issue that comes in on GitHub, and you want to automatically run an agent to figure out like what sorts of um like it what sort of information did the user not provide that is going to help us figure out if this is something that we should build, an existing issue that we might actually just want to dedupe against or something else.

**[03:54](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=234s)** Um and then we have a Sorry, let me just switch over here. And then we have

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-00.jpg]]

**[04:00](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=240s)** a workflow that actually like runs that that triage um agent. Um this is a pretty simple workflow. It just Every time an an an issue gets submitted on the repo, this um this workflow runs. And then here's

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-14.jpg]]

**[04:14](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=254s)** the actual outer loop agent,

### 04:15 The outer-loop agent

**[04:15](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=255s)** which is about looking at the the work that the triage agent has done and improving it over time. So, the idea is that the agent looks at the decisions

**[04:24](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=264s)** that the triage the inner loop triage agent made, and it um collects feedback signals, which might be uh you know, thumbs up or thumbs down on the issues. Um it might be users commenting on the issue. It might be someone

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-36.jpg]]

**[04:36](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=276s)** from Warp um an employee of Warp commenting on the issue, uh giving the agent feedback on what it did. Um and then ultimately

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-44.jpg]]

**[04:44](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=284s)** that leads to like some synthesis of of the of that um iteration. And so, we we end up basically updating our inner loop skill with this outer loop agents. Um and that's what leads to this self-improvement loop with skills. What's really nice about this is that um

### 05:00 Skill updates go through pull requests

**[05:00](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=300s)** the So, in step four, you'll see we we added the triage skill, and then

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-05-04.jpg]]

**[05:04](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=304s)** we open a pull request. So, that means that um all of the improvements to the inner loop skill are going to be tracked through get. So, you get like full observability into like how that skill is transformed over time. And that it also means that um a human is actually going to review those updates to the skill. So, that way, you know, this this outer loop agent doesn't make a mistake and ultimately cause your triage agent to to actually perform worse. Um yeah, so that's that's kind of what what I want to talk about for skills.

**[05:31](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=331s)** Um let me talk about persistent memory now.

### 05:35 Persistent memory

**[05:35](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=335s)** So, I'm going to go back to my deck. Um cool. So, skills are great for remembering procedures, but what about everything else? So, like what what happens when your Sentry agent um looks for an issue and and finds an issue, does some work to like gather context about it, and fixes it, but then now you have you encounter a similar issue in the future.

**[06:00](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=360s)** Your century your agent might get lucky and like be able to figure out the same root cause that it did the first time around, but that's not guaranteed. And and even if it does, you're you've probably wasted a lot of tokens re-gathering context on an issue that you've already fixed before. So, that's where something like persistent memory comes in. You can think of this as a fact store scoped to an agent. Your agent runs and similar to the skill improvement loop, you have an outer loop agent that's going to extract facts, learnings, outcomes from your from your inner loop agent.

**[06:30](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=390s)** So, that way future runs of the agent can lean on what's already been done in the past.

### 06:35 Demo: a Sentry agent's memories

**[06:35](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=395s)** So, I'm going to show an example of this. Come back to the deck here. So, in warp or in Oz rather, like

**[06:42](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=402s)** I mentioned, we built out a a cloud agent platform where you can run agents in the cloud. And for all for all these agents, you can attach memory stores to them. Again, a memory a memory store is a collection of facts. In this case, I have a century agent that has collected some memories over time

**[07:00](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=420s)** about root cause analysis that it's done in the past. What's cool is like you can actually version this memory, you can update it as a human, create new memories or delete them yourselves, but primarily this this memory creation loop is driven by agents. You can also see where these memories were sourced from. So, I can actually like open

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-07-18.jpg]]

**[07:18](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=438s)** up the run here to see Oh, well. I think this my IP address here keeps changing and this my our staging platform is gated to an IP address, but anyways, you should like you can see where those memories were sourced from. So, that way you can be like, oh, like maybe that wasn't actually an important memory or that was kind of like a local maxima that I don't want to include in my memory store. Um and then when your agents continue to run, so in this case I have the sentry agent that's um that's done a bunch of runs after it's created those memories, it actually can lean

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-07-50.jpg]]

**[07:50](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=470s)** on those memories in the future um when it's making um when it's triaging new issues. So in this case, you'll notice that um this agent ran, it did a bunch of work to do some root cause analysis, and then it ultimately reported back on which memories it used um uh in this case it it it it was able to use those um five memories that I had in that memory sort to to speed up the work that I did this time around. Um,

### 08:15 Memory across harnesses

**[08:15](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=495s)** cool. Uh let me go back to the deck. So, what's cool in Oz is that persistent memory works across all harnesses, so Warp Zone, proprietary harness, plot code, Kodak, it doesn't really matter what you're running on Oz, um memories will automatically be created for you. Um, but you also have the control to to review those memories, version them, delete them, or edit them as you please. Um, all that being fully traceable.

**[08:42](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=522s)** Um, cool. That's what I wanted to say about memory.

### 08:45 Model routing

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-08-46.jpg]]

**[08:45](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=525s)** Um,

**[08:46](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=526s)** last thing I want to talk about here is model routing. So, um you may be wondering how this plays into self-improvement loops for um factories. Well, first I want to touch on why model routing is important in a factory in the first place. Um, it can become prohibitively expensive to run all of your agents that are doing simple things like triage or fixing simple CI failures with Opus. That's just like going to be really expensive over time, and I'm sure some of you have maybe been burnt by this or have heard stories of of or organizations being burnt by this.

**[09:14](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=554s)** Um, so model like choosing which models you use for which tasks that is actually very important um and something that we're we've been working on at work. Um, so in Warp, you can actually use uh our out-of-the-box model routers, we call them our auto models. Um, over like as new models come out, we're all we're always evaluating like what are the best models when it comes to Pareto efficiency. And so, like if you're a new user and you just want to get started, it's much better than like pinning your model to like Opus or or

### 09:40 Auto models

**[09:40](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=580s)** or Haiku, for example. Um let me show you all um that experience in Warp. So, let me go here.

### 09:50 Demo: custom routing rules

**[09:53](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=593s)** Give me 1 sec. Got to drag this over here. So, here I have my

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-09-58.jpg]]

**[09:58](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=598s)** Warp desktop um and you can see that um alongside being able to define models um being able to use Warp's auto

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-10-06.jpg]]

**[10:06](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=606s)** models is one option, like these models here, but you can also define your own model routed um uh models, which uh basically boil down to like a set of rules that you can give um to us and we will like make decisions about model routing based on those rules. So, here I have an example of a configuration file that I've defined um where I've defined a few different rules about like I want database migrations done with with GLM fire with GLM or I want um you know, uh runbooks and API documentation done with Quen.

**[10:36](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=636s)** Um So, this really allows you to like like to define classes of tasks and be able to say, "Okay, I want this this class of task done by this model because that's kind of what you've seen." At this point though, that's kind of more of an art

### 10:50 Next: routing evals

**[10:50](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=650s)** than a science um and so uh what we're working on next is being able to define evals for um customer-facing evals where you can actually define what sorts of things you care about and what knobs you want to turn on these configurations and actually see, "Okay, is is Haiku better than fi- than GLM than Opus in a specific class of issues?" That's like specific to your workflows and not just some like generic benchmark that um that someone posted online.

**[11:19](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=679s)** Um let me go back here. Give me a sec. Cool. Cool. Um and yeah, so let me uh I'm in my slideshow.

### 11:40 How routing works inside Warp

**[11:42](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=702s)** So, here is kind of like a a high-level overview of how this works in Warp today. So, um internally we have our model routing rules, um but then we have like an eval sidecar that's determining um what sorts of tasks are actually better with which models. And we do this with a simple like best-at-k um approach where when you type a prompt, we run a bunch of agents in Oz uh across a different set of models. Um and we found success in like being able to determine, "Oh, like UI tasks are really well done with GLM.

**[12:10](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=730s)** Um we don't really need to run those with Opus. It's much more efficient to run those with GLM." Um so, that's how we've been using it, but um sooner enough we're going to be building this into our product so that way our our customers can actually use it in their own workflows. Um Yeah, that's uh that's mostly what I

### 12:25 Wrap-up

**[12:25](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=745s)** had today. Um

**[12:26](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=746s)** we're around in a booth around that side. So, if you're interested in this kind of

**[12:30](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=750s)** stuff, come talk to me. I'm always down to talk about this kind of stuff. But yeah, thanks for your time today. That's all I had. >> [music]
