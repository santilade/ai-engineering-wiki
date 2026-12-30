---
title: "Software Engineering Is Becoming Factory Engineering — Zach Lloyd, Warp"
url: https://www.youtube.com/watch?v=tUPPVhBBcoM
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-27
captured: 2026-12-29
duration: 20:36
language: en
transcript_source: auto-captions
frames: 24
frames_dir: raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Zach Lloyd, founder and CEO of Warp and a former principal engineer who led engineering on Google Docs, is still shipping all the time, but hasn't written a line of code in six months. His thesis: software engineering is turning into factory engineering. Every serious project will run a software factory, the same way every project now has CI/CD.
>
> Lloyd explains why Warp open-sourced after five years closed (60,000+ GitHub stars and over 800,000 active developers). When software gets cheap to build and clone, a great product isn't enough. Building in the open builds an ecosystem, and automation now handles the usual pain of noisy issues and sloppy PRs. He tours the factory floor: inputs, triage, product and tech specs, implementation, review, verification and monitoring, plus the architecture and data layer underneath. He also covers skill loops that improve the factory itself. He ends with a starter repo for building your own factory agents, and Q&A on build vs. buy, advice for new grads and why human taste still matters.
>
> Speaker info:
> X/Twitter: @zachlloydtweets (https://x.com/zachlloydtweets)
> LinkedIn: https://www.linkedin.com/in/zachlloyd/
>
> Related links:
> Warp: https://www.warp.dev
> Warp's public factory: https://build.warp.dev
>
> Timestamps:
> 0:00 Intro
> 0:55 About Warp
> 1:55 Software engineering becomes factory engineering
> 2:10 From autocomplete to interactive agents to automation
> 2:50 Show of hands
> 3:40 The software factory loop
> 4:50 Why Warp went open source
> 5:25 build.warp.dev: a public factory
> 5:35 Software is cheap to build and to clone
> 6:15 A great product isn't enough
> 7:05 Build in the open
> 7:35 Taming open-source pain with automation
> 8:25 What a factory needs
> 9:05 Every project will have a factory
> 9:25 Touring the factory floor
> 10:25 Triage
> 10:50 Product specs and tech specs
> 11:20 Implementation and review
> 11:55 Verification
> 12:15 Monitoring
> 12:30 Build or buy?
> 13:05 The factory architecture
> 13:50 Measure and improve
> 14:20 Skill-improvement loops
> 15:10 Where this leaves engineers
> 16:35 A starter repo
> 17:20 Q&A: build vs. buy
> 18:15 Q&A: advice for new grads
> 19:30 Q&A: taste and product sense
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/tUPPVhBBcoM-software-engineering-is-becoming-factory
>
> ---

## Chapters

- 00:00 Intro
- 00:55 About Warp
- 01:55 Software engineering becomes factory engineering
- 02:10 From autocomplete to interactive agents to automation
- 02:50 Show of hands
- 03:40 The software factory loop
- 04:50 Why Warp went open source
- 05:25 build.warp.dev: a public factory
- 05:35 Software is cheap to build and to clone
- 06:15 A great product isn't enough
- 07:05 Build in the open
- 07:35 Taming open-source pain with automation
- 08:25 What a factory needs
- 09:05 Every project will have a factory
- 09:25 Touring the factory floor
- 10:25 Triage
- 10:50 Product specs and tech specs
- 11:20 Implementation and review
- 11:55 Verification
- 12:15 Monitoring
- 12:30 Build or buy?
- 13:05 The factory architecture
- 13:50 Measure and improve
- 14:20 Skill-improvement loops
- 15:10 Where this leaves engineers
- 16:35 A starter repo
- 17:20 Q&A: build vs. buy
- 18:15 Q&A: advice for new grads
- 19:30 Q&A: taste and product sense

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1s)** [music] >> Okay. Hello everyone. I'm excited to be here. My name is Zach Lloyd.

**[00:18](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=18s)** Today I'm going to be talking about self-improving software factories, the new open-source model, and basically what I think is happening to development. A little bit about me just to begin. So,

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-00-30.jpg]]

**[00:30](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=30s)** I am a former principal engineer from Google. I used to lead engineering on the Google Docs suite. I've been an engineer now for over 20 years, a long time. I am still shipping frequently, but I haven't written a line of code in the last 6 months. And I'm the founder of a company called Warp. Warp, if you're not familiar, is a

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-00-52.jpg]]

**[00:52](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=52s)** open-source agentic development environment.

### 00:55 About Warp

**[00:55](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=55s)** You may know us as a terminal. That is how the company started. We're basically a terminal that has agents built in. We open-sourced it a couple months ago, and I'm going to talk a little bit about that experience and the motivation for it. It's a popular open-source project, over 60,000 GitHub stars. We've had a couple hundred people contributing. We have over 800,000 active developers who are using Warp. And increasingly, we are focused not just on the terminal aspect and the interactive aspect of development, but more so on how do you automate development?

**[01:30](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=90s)** I'm going to talk mostly about that. So, the thesis that I have

**[01:36](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=96s)** is that the discipline of software engineering is going to become something more like factory engineering. And I'll explain what I mean by this in a minute, but just keep that in mind. That's That's what

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-01-48.jpg]]

**[01:48](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=108s)** I think is going to happen. If you look at development over the past couple years, it's I

### 01:55 Software engineering becomes factory engineering

**[01:55](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=115s)** mean, it's crazy how it's changed. We've gone from a world of chat and AI auto complete to cursor co-pilot to the phase that we're in now, which I consider to be mostly interactive agents. So, you're sort of sitting

### 02:10 From autocomplete to interactive agents to automation

**[02:10](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=130s)** at your computer and you are telling Claude code to do something, you're telling Warp to do something. And I believe what's going to happen over the next 6 months, a year, hard to predict the pace, is that we're going to move much more towards a world of automation.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-02-24.jpg]]

**[02:25](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=145s)** But, before I get into that, just quick show of hands, how many folks in here are building with agents? Ever Ever 100% makes sense. Uh how many How many folks are building typically with multiple agents at one time? So, again, almost everyone. How many people are running an agent right now? I'm not offended. I would Okay, that's totally cool. I would be doing it, too. Uh how many folks are running agents

### 02:50 Show of hands

**[02:50](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=170s)** in the cloud out of curiosity? So, that looks like less than half, but still significant. Uh and how many folks have have set up a system

**[03:02](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=182s)** internally to automate the whole software development life cycle. So, everything from like triage, specking, implementing, reviewing. So, I see some hands. So, some people are doing this. So, this is what's going to happen. Uh every project of significant size, I believe, is going to have something like

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-03-22.jpg]]

**[03:22](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=202s)** this. Um and it's going to look kind of like this big loop. And everyone is talking about loops. There's nothing that complicated about loops. This loop says a cloud software factory. This loop could literally just say like the software development life cycle.

**[03:36](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=216s)** It's the same thing. Um but just to go through this loop, it's

### 03:40 The software factory loop

**[03:40](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=220s)** like ideas are going to come in at the top. Agents are going to do triage. If something is complicated, they will write a spec. Uh these little blue boxes are where humans step in. Humans will review the spec. Uh agents will do the implementation. A human and agent will review the code. Agents will verify. Human will review the product. You ship, and then you monitor, and round and round you go. Uh and this is what software development for better or worse I think is

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-04-06.jpg]]

**[04:06](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=246s)** going to end up looking like. So, I repeat the thesis which is that if this is what software engineering is going to look like um software engineers are going to be the ones who end up building and managing these factories. >> [snorts] >> Now,

**[04:20](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=260s)** I promised at the beginning and I put in the title of the talk that I was going to talk about open source and so I want to do that for a few minutes. I'm going to take a quick digression. Um I

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-04-30.jpg]]

**[04:30](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=270s)** bring up open source because one of the main reasons that Warp open source was to build uh build a public factory. Um and so this is a picture of this website we've built called build.warp.dev which shows all of the issues that are flowing through our system and what state they're in,

### 04:50 Why Warp went open source

**[04:50](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=290s)** what agents are working on them, what contributors are working on them. And it's kind of like a proto-factory done at scale. It's not working perfectly, but it is working. And one of the reasons we open source was to try to build this. Um

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-05-06.jpg]]

**[05:06](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=306s)** just in general, I think it's interesting to talk about open source in the time of agentic development. This is a really stupid graph, but it's like it's just it it you get it? It's like it's becoming much cheaper to build software. Um a corollary

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-05-22.jpg]]

**[05:22](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=322s)** of that is that it's becoming

### 05:25 build.warp.dev: a public factory

**[05:25](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=325s)** trivial to clone software. And so if you are in the software business, I don't know how many

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-05-32.jpg]]

**[05:32](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=332s)** folks in this room are in the software business per se, but it's

### 05:35 Software is cheap to build and to clone

**[05:35](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=335s)** very hard to build a software business if it's free to build software. It's hard to capture the value, especially if a competitor can clone. And so my big takeaway or big tip for everyone in here is that the first thing you should do is patent your code. I'm kidding. Don't just It's a complete joke. >> [laughter] >> Don't don't do this.

**[05:54](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=354s)** Uh my my first tip is obviously you need to have a great product. Uh this has always been the case um but I would say a great product probably was never enough, but even now more than ever, if you think that you're going to build a great software business just by building and shipping a great product, you're probably not going to succeed.

### 06:15 A great product isn't enough

**[06:15](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=375s)** Uh, you need advantages beyond the product.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-06-18.jpg]]

**[06:18](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=378s)** And so those advantages could look like distribution, ecosystem, it could be that you have a great brand or a data mode. You might have capital, um, but if you're a startup, again, I'm coming from the startup world here, you just don't have these advantages. And so you you still

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-06-36.jpg]]

**[06:36](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=396s)** want to break through. Uh, and one of the ways that I suggest doing this is by building in the open. And so to be clear, it took Warp 5 years of building closed to sort of make the leap into building in the open, and I'll explain why. But if you build in the open, um, it helps build your ecosystem. It it can take you from being like hated on Hacker News to like tolerated. Uh, it can burnish your brand, it creates community, and so there's all these advantages to it.

### 07:05 Build in the open

**[07:05](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=425s)** Uh, and some of the things that I think have traditionally been a pain, um, can now be managed. And so like the traditional, you know, pain of open source might be something like you get a lot of noisy issues. You get sloppy PR's. You can end up in code review hell. You can end up having to spend a lot of time verifying changes. And so

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-07-28.jpg]]

**[07:28](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=448s)** the solution, so kind of a long-winded way of getting to this, for open source, or at least for Warp in the case of open

### 07:35 Taming open-source pain with automation

**[07:35](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=455s)** source, the thing that made us finally decide to do this was that we built a whole set of automations, really a software factory, around managing the open source project. And so, like I said, this is what I think the future is going to look like.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-07-50.jpg]]

**[07:50](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=470s)** I'm going to drill into it a bit just to get a little bit more technical for folks who want to try to build something like this for their own projects. So what are the components of an effective software factory? Uh, it's really not that complicated to start or at a high level. You need a set of automations. you need a way of providing context and skills, you need a way of bringing humans in at the correct time.

**[08:16](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=496s)** It's sort of like when things get stuck on the factory. And then a really important thing is you need some set of self-improvement capabilities. So think of this as loops.

### 08:25 What a factory needs

**[08:26](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=506s)** And if you do this right in the open source world, you can get

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-08-30.jpg]]

**[08:30](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=510s)** a you know, world where agents are helping contributors contribute. They're helping maintainers maintain. And I want to emphasize there's nothing special about open source here.

**[08:40](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=520s)** I think every sizable project can benefit from this approach and I I predict that every every company every open source project will have at its core a software factory kind of like the way that CI/CD became just like oh of course you have that. Uh maybe I don't

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-08-58.jpg]]

**[08:58](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=538s)** know when that happened 10 years ago. Let's tour the tech the factory

**[09:02](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=542s)** floor for a second here. So you're not going to look

### 09:05 Every project will have a factory

**[09:05](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=545s)** at this. This is too much. Uh the the point of this slide is not to have you read the workflow. It's that the factory floor is basically a graph um of steps where you are defining like okay, how does software get built for my product? And it looks pretty similar for every product. Things come in, they flow through.

### 09:25 Touring the factory floor

**[09:25](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=565s)** Um they get stuck at certain points. Um and you know, broadly speaking just to back out a second. So there's the inputs. The inputs are really ideas. Um the inputs could be coming from your team, they could be coming from your users. Um the inputs themselves tend to come in through certain channels that you should think about as like your task tracker is an obvious one or Slack or Teams like your communication channels.

**[09:53](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=593s)** They could come directly from like your terminal or IDE. They could come from your monitoring systems, but there's some set of inputs that bring work into the factory.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-10-02.jpg]]

**[10:03](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=603s)** There's triage. This is a really important step. So again, I boil it down to something very simple, but like you want an agent that is looking at issues as they come in and just saying, you know, if this is easy and this is unambiguous, just implement it. And this is how you can actually get going with a factory. If an issue is hard, uh I recommend

### 10:25 Triage

**[10:25](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=625s)** having uh an agent that produces specs. Folks in here using spec-driven development, show hands. People follow this? Okay. You can do this many different ways, but I think it's very effective.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-10-36.jpg]]

**[10:36](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=636s)** The way that uh we do it at Warp that I recommend is having an agent write what we call a product spec and a tech spec. Product spec describes the product invariants that you're building towards. Tech spec describes the architecture

### 10:50 Product specs and tech specs

**[10:50](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=650s)** and the shape of the code. Then you have an implementation agent. This is basically a coding agent that runs somewhere in the cloud. It makes a diff. You can use all sorts of coding agents for this. You have review. This is in many ways the most painful part. Like I expect that people are a little bit tired of reviewing identical slop. Uh I would have an agent do code review first.

**[11:16](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=676s)** And then it becomes over time

### 11:20 Implementation and review

**[11:20](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=680s)** like a risk management exercise of like when do you bring in humans to do code review, but you want to have a step in here where humans can do it. This is a very important step uh for certain types of apps, the verification step. So, this would be things like computer use. Uh if you're building a a sort of UI, having the computer actually use the code that the agent produced in producing videos and screenshots. CI/CD, still use it, obviously.

**[11:46](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=706s)** Uh and then monitoring. So, our agents don't stop in your factory

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-11-50.jpg]]

**[11:50](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=710s)** when code is shipped. They should observe what's been shipped. Is it

### 11:55 Verification

**[11:55](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=715s)** crashing? Is it being used? And round and round you go cuz you take the output of this monitoring step and you feed it back into the top of the factory. Now, you could try and build this and um I went to a talk earlier that my friend Adam gave where Uber has built an internal version of this. Um and it's pretty cool.

### 12:15 Monitoring

**[12:15](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=735s)** I would say for most

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-12-16.jpg]]

**[12:17](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=737s)** you know, most organizations, it really depends where you are, you'll be able to build a simple version of this easily, but to build a thing that actually scales is probably like you should probably focusing on your own product not building

### 12:30 Build or buy?

**[12:30](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=750s)** this infrastructure because there's a lot of stuff that you end up wanting. You're not again not supposed to read this. It's just a lot of stuff.

**[12:36](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=756s)** If you do build it or if you buy it, you'll end up with something that looks kind of like this which is um you're going to have a bunch of ways of getting work into your factory. That's what's in the top here. You're going to have a sort of control plane for figuring out how work gets distributed across your factory floor. You're going to have the actual place where the work happens and so that's going to be cloud sandboxes.

**[13:02](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=782s)** It's going to be figuring out what agent to run.

### 13:05 The factory architecture

**[13:05](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=785s)** So what's the harness? What's the model? And then finally, I think this is a really important thing. You're going to want to set up some kind of data plane that sits below your factory. And so that's something that lets agents remember what they've done, learn um improve over time.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-13-22.jpg]]

**[13:24](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=804s)** The factory is not just like a product. It's also a mindset and this brings me back to the thesis I had at the beginning. You need to measure and improve. So factory this is where the I don't know, you can stretch this metaphor as far as you want, but like you should be thinking of efficiency and so that means like how much software did you ship? How much did it cost in terms of

### 13:50 Measure and improve

**[13:50](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=830s)** human time and token time and you're going to want to measure this and try to improve it over time. A key

**[13:58](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=838s)** part of this is creating loops. So uh loops are again, they they sound complicated, they're not that complicated. Loops are basically ways of uh having agents improve um by like observing what they're doing, where they're failing. Um and so a common kind of loop that you're going to want to put in your factory is like a skill loop. That means

### 14:20 Skill-improvement loops

**[14:20](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=860s)** you're going to have your factory agents that are running skills, and then you'll have observer agents that are seeing how those skills are being applied, looking for issues, and trying to improve the skills. So, for instance, if you had a code review agent, and it was leaving comments, and a senior engineer engineering team is going and correcting those comments, you'd want an observer agent that would look at that and basically improve the code review agent for

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-14-44.jpg]]

**[14:44](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=884s)** the next run. This is one thought just to leave folks with, like, what is Where does this leave engineers? Um I think you're going to have to get into this mindset. And I'm trying very hard to get our team into this mindset. It's not always easy. That you're not just building the product, but you're building the thing that builds the product. And that's like it's just different.

### 15:10 Where this leaves engineers

**[15:10](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=910s)** It's more like process engineering or manufacturing or something like that. Um

**[15:16](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=916s)** and you could think like, okay, maybe that's a bummer. Like, is that a bummer? Or is that uh you know, and it depends. Like, it depends what joy you get out of software engineering. If your joy is in writing the code, I think you're everyone in in here who is a software engineer is going to be writing less code. But if your joy is in shipping product, like, it's never been a better time, and this is actually where I find my joy. It's like I like building and shipping the thing.

**[15:43](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=943s)** So, everyone in here is going to code less, but they're going to ship more, and that's going to be a trade-off. But if you approach it like you're a a factory engineer,

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-15-54.jpg]]

**[15:54](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=954s)** I think you can see like that there's still a really cool set of engineering challenges. Um you can almost think of it as like meta engineering. Like, how do you engineer your system of agents to be the best possible engineering? But I think it's a very compelling and interesting set of challenges to solve. So, that's it. Um uh for folks who were interested, uh this If you follow the link on this QR code, I've set up

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-16-20.jpg]]

**[16:20](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=980s)** um a open source GitHub repo where anyone who wants to try building their own factory agents can do it. This uses Warps agent platform as part of it, but you honestly you don't have to use it. I'm not trying to like push into our product,

### 16:35 A starter repo

**[16:35](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=995s)** but this should give you a good sense of like, okay, if you want to set up an agent that does triage or an agent that does spec writing, how do you actually do that? How do you get from like the theory of working with a factory to actually putting it into practice? I don't know if we have the capability to do questions in here. I saved a few minutes for questions if anyone has questions, otherwise I will I will wrap up.

**[17:01](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1021s)** Yes. >> Yeah, I have a question. So, there's a bit of a tension in what you said where it's like, you don't want to build this cuz this is a lot of work. >> Yes. >> But you are also a factory builder. Like, where do you stand >> It's a great question. So, I said something that's almost contradictory. I think you should The way you should think of it is like, everyone's going to deploy some sort

### 17:20 Q&A: build vs. buy

**[17:20](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1040s)** of factory, but then the tuning of the factory, the like, are these the right skills for my domain? Is this factory building my product in the right way? I still think there's a bunch of interesting engineering challenges. And for some places you can build this, but again, I think I think that the you should probably be focusing on building the core product for your company for the most part, but there's a bunch of like tuning and like figuring out how to make the factory work for your product that matters.

**[17:49](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1069s)** It's a great question. Yes. >> Hey Tom, thank you so much.

**[17:52](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1072s)** Um, I had a question. So, if you were a college student right now >> Yes. >> graduating and entering the workforce, where would you be spending your time? >> Yeah, it's So, the the question in case people couldn't hear was like, if I was a college student graduating and entering the workforce right now. So, I think that the most important skills in this new world are adaptability. I think that that's critical thinking. It's

### 18:15 Q&A: advice for new grads

**[18:15](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1095s)** like the the speed at which you can learn. I do think, I don't know if you're a computer science student, but I still think there's a ton of value in understanding like the underlying systems and architecture and being able to reason and understand the code, understand the specs that agents are written sorry I writing. So, I would focus on on those skills and like I don't know we're hiring more people than we've ever hired.

**[18:42](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1122s)** There's a lot of kind of like misdirection around like you know, people not being hired because of AI that's not the experience we've had so far and what I'm looking for are like really adaptable product focused thinkers who can like basically be great problem solving problem solvers even as the underlying technology changes. Yeah, I think I've time for one more question. Yes.

**[19:12](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1152s)** What about the like so the question was what about the the product taste in like the how do you actually build something useful? I think it's probably the right like maybe the framing and like uh where do the ideas come from? And so I think that um the problem with the factory metaphor even though I'm like leaning into it because

### 19:30 Q&A: taste and product sense

**[19:30](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1170s)** I think that's like there's something to it is that it can kind of sound like uh mechanizing or dehumanizing um and I still think underlying all of this the only thing that matters is like are you building something useful? And if you have like a a factory that is like turning out that no one cares about it's like what's the point? And I think that human taste, human input, human product sense, um humans like guiding at those touch points where you can't automate stuff is absolutely like essential and like that's like what I do all like I'm trying to figure out what do what do customers want?

**[20:06](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1206s)** What do people want? What's going to be valuable to them? So, I think that's an absolutely key point to it. I think I'm at time. So, I have to go. I hope folks enjoyed this chat. I'm really grateful for being invited to speak. So, thank you all very much.

**[20:34](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1234s)** >> [music] >> Hey.
