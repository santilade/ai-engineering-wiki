---
title: "40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition"
url: https://www.youtube.com/watch?v=U92J5mCDLMc
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-18
captured: 2026-12-30
duration: 14:07
language: en
transcript_source: auto-captions
frames: 12
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Cognition's merged PRs grew 40x in a year while its engineering team grew 2.7x. Walden Yan explains what changed: self-driving PRs by default, small pods that own everything from bug reports to QA, and a workflow run almost entirely from Slack. He covers running every service locally so agents can test, VMs rebuilt every hour, and agents that optimize the factory itself. Then he shows the next step: giving agents jobs instead of tasks, from tuning inference on new GPUs to an Android app maintained by Devin over 44 days.
>
> Speaker info:
> - https://cognition.ai
>
> Timestamps:
> 0:00 - 40x merged PRs in a year
> 1:42 - Self-driving by default
> 2:31 - Small pods with vertical ownership
> 3:16 - Working entirely from Slack
> 4:46 - Every service runs locally for agents
> 6:20 - iPads and cloud-only security
> 7:05 - Agents that improve the factory
> 7:50 - Give agents jobs, not tasks
> 9:24 - Measure everything, let agents optimize
> 10:09 - Tuning inference on new GPUs
> 10:54 - An Android app in 44 days
> 13:13 - Be ambitious
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/U92J5mCDLMc-40x-more-merged-prs-2-7x-engineers
>
> ---

## Chapters

- 00:00 40x merged PRs in a year
- 01:42 Self-driving by default
- 02:31 Small pods with vertical ownership
- 03:16 Working entirely from Slack
- 04:46 Every service runs locally for agents
- 06:20 iPads and cloud-only security
- 07:05 Agents that improve the factory
- 07:50 Give agents jobs, not tasks
- 09:24 Measure everything, let agents optimize
- 10:09 Tuning inference on new GPUs
- 10:54 An Android app in 44 days
- 13:13 Be ambitious

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 40x merged PRs in a year

**[00:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=12s)** Hello everyone. Um it's a pleasure to be here today. Quick introduction. I'm Walden. I'm one of the co-founders and chief product officer at Cognition. We build a AI product called Devin.

**[00:25](https://www.youtube.com/watch?v=U92J5mCDLMc&t=25s)** I want to spend most of my time here today though kind of abstracting a bit away from that and and focusing on what are we doing internally as an engineering team to move way faster.

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-00-36.jpg]]

**[00:36](https://www.youtube.com/watch?v=U92J5mCDLMc&t=36s)** And so the backdrop I would put for all this is this is what our merged PR throughput looks like at Cognition. The start of this is around 12 months ago. So you're looking at about a snapshot of a year. And over this last year, this blue chart here, this 40x is a 40x in the number of merged PRs we are producing on our engineering team. Now you might also notice there's a small black line along the bottom there.

**[01:01](https://www.youtube.com/watch?v=U92J5mCDLMc&t=61s)** It's easy to miss, but that 2.7x that is our engineering head count growth in the same period. So we have been hiring engineers, but each of our engineers is now more than 10x more productive than they were before. And I would dare to say that these PRs are just as high quality, if not higher quality than they were a year ago. And so really the crux of what I want to talk about today is what did we do to unlock this 40x engineering throughput?

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-01-28.jpg]]

**[01:29](https://www.youtube.com/watch?v=U92J5mCDLMc&t=89s)** And there's a lot of things we did from both the code base to the way we structure engineering teams that I think are very practical steps you can take if you want to reproduce the same results. Many of you are probably familiar

### 01:42 Self-driving by default

**[01:42](https://www.youtube.com/watch?v=U92J5mCDLMc&t=102s)** with the software factory. How many of you guys have heard of software factory? Let's see a raise of hands. Cool. So I'll start with the basics and then I'll work my way up to the more advanced stuff. The basic idea of a software factory is yeah, by default everything should be self-driving. We have PRs that go from initial bug report to final merge and monitoring and maintenance without a single human involved. Often time, human judgment is needed, though, and that's where we have escalations.

**[02:07](https://www.youtube.com/watch?v=U92J5mCDLMc&t=127s)** But by

**[02:08](https://www.youtube.com/watch?v=U92J5mCDLMc&t=128s)** default, our entire development process is just run by Devon

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-02-12.jpg]]

**[02:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=132s)** from end to end. One of the things this means is that the role of the software engineer has to change quite a bit. Around March of this year, we had this conversation with the engineering team, and we said, "Look, if you are right now just picking off tickets off a linear board and then sending that to an agent and implementing

### 02:31 Small pods with vertical ownership

**[02:31](https://www.youtube.com/watch?v=U92J5mCDLMc&t=151s)** it, you're not going to

**[02:32](https://www.youtube.com/watch?v=U92J5mCDLMc&t=152s)** really be set up for success in the age of AI, cuz anything that is described and can be implemented will be able to send to Devon." So really, everyone has to change the way that they're developing. And the way we've enforced this is we've taken our larger teams and we've broken them up into smaller pods. And these smaller pods not only are given swarms of agents to do work for them, they are given more vertical responsibility. So instead, you might have only two or three engineers on a team at a time, but they're responsible for everything beyond the engineering as well.

**[03:03](https://www.youtube.com/watch?v=U92J5mCDLMc&t=183s)** They're responsible for listening to customer bug reports. They're responsible for doing QA testing. They're responsible for doing the PMing and product management and basically every engineer manages their entire own linear board of things to do

### 03:16 Working entirely from Slack

**[03:16](https://www.youtube.com/watch?v=U92J5mCDLMc&t=196s)** and they send that to an agent to implement for them. So it's really a fundamental change in the way that our engineers do work. This has been one of the things that

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-03-24.jpg]]

**[03:24](https://www.youtube.com/watch?v=U92J5mCDLMc&t=204s)** we've implemented over the last year and we've been helping a lot of large organizations implement for themselves as well.

**[03:31](https://www.youtube.com/watch?v=U92J5mCDLMc&t=211s)** Another thing I'd really like to highlight is we work from

**[03:34](https://www.youtube.com/watch?v=U92J5mCDLMc&t=214s)** Slack everywhere. So this is an example of what a customer bug report might look like. They send me a video on Slack and we just forward

**[03:42](https://www.youtube.com/watch?v=U92J5mCDLMc&t=222s)** bug reports straight into our internal channel and we tag Devon and say, hey, please fix this. Devon immediately comes up, shows up a PR, but then also sends back a video

**[03:54](https://www.youtube.com/watch?v=U92J5mCDLMc&t=234s)** with the fix and proof. And this makes our lives so much easier because I literally don't have to leave Slack for most of my

**[04:02](https://www.youtube.com/watch?v=U92J5mCDLMc&t=242s)** We've abstracted away all the development to be based on evidence,

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-04-06.jpg]]

**[04:06](https://www.youtube.com/watch?v=U92J5mCDLMc&t=246s)** videos, and just send the proof that the fix is ready right back to the customer without having to open an IDE or even GitHub most of the time.

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-04-16.jpg]]

**[04:16](https://www.youtube.com/watch?v=U92J5mCDLMc&t=256s)** So this is kind of the end goal you want to reach, which is a point where you can do your entire development lifecycle without opening up an IDE or without opening up a single coding agent.

**[04:28](https://www.youtube.com/watch?v=U92J5mCDLMc&t=268s)** But to get to this point, there was a lot of infrastructure we had to change underneath. And so this is the hard part that really every engineering team has to do if they want to get to that point. It's not just you purchase a coding agent, you got to go change the way you build. So before when we tested our applications, we'd be testing them against cloud deployments. We'd have a staging

### 04:46 Every service runs locally for agents

**[04:46](https://www.youtube.com/watch?v=U92J5mCDLMc&t=286s)** environment, connect to a staging database, connect to live servers, and then we'd have our engineers manually go click through and verify that the flows work end to end. We did a big migration to move every service to be able to run locally with Docker Compose. We've made it so every third-party service we have mocked versions to be able to run locally. And these could all run inside a single virtual machine that every dev in has access to. And every coding agent in our company now does not need to touch any live services at all to test their changes.

**[05:17](https://www.youtube.com/watch?v=U92J5mCDLMc&t=317s)** They In fact, these VMs, we rebuild them every hour at the company. Every hour we pull the latest version of the code, we rebuild the entire codebase from scratch to be able to run very quickly and easily from scratch. Um and if these builds ever fail because your codebase is rapidly changing, uh we also have dev in be the first response there. And they're always immediately fixing these VM snapshots. So every time we spin up an agent from Slack, it goes to a fresh machine on a fresh version of the codebase with the latest updates.

**[05:46](https://www.youtube.com/watch?v=U92J5mCDLMc&t=346s)** Um and by the way, these agents you need to teach them how to test your codebase as well. But the benefit of using cloud coding agents is that they can self-maintain their training loops. So that last section there on testing, dev in will write its own skills for how to test our codebase. The codebase will change over time, so the way you test it will change, but Devon can keep on updating these skills so that test it over and over again. So the end result of this is literally people do not need to open their laptops anymore to test any code changes.

**[06:15](https://www.youtube.com/watch?v=U92J5mCDLMc&t=375s)** In fact, several engineers at Cognition have already moved to using iPads for their development

### 06:20 iPads and cloud-only security

**[06:20](https://www.youtube.com/watch?v=U92J5mCDLMc&t=380s)** process. By the way, iPads are also more secure. You know, a lot of you see a lot of these hacks recently, a lot of it is because of DevOps and and people leaking keys. Who knows what's on your developer machine? You might have secrets all over the place. Uh when everything is in the cloud with in these controlled VMs, you're actually in a much more secure spot. Um I've shown some basic versions of things you can test. We've also tested advanced multiplayer setups, which is

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-06-42.jpg]]

**[06:42](https://www.youtube.com/watch?v=U92J5mCDLMc&t=402s)** really cool. We've often times when we were developing Devon's ability to join voice and Zoom calls, we actually had Devon when it tests create multiple accounts, have them join the same Zoom call all from within their one VM and send voice memos back and forth to make sure that the functionality is working. So you can do quite advanced setups if you really push the limits of your code base.

### 07:05 Agents that improve the factory

**[07:05](https://www.youtube.com/watch?v=U92J5mCDLMc&t=425s)** Um and it actually on top of all of this, you know, you obviously want recursive self-improvement. I think people think about this from the model sense quite a lot. But actually, if you think about it, every single line of code that's being written, every single PR that's being generated, every decision, if you have a cloud agent setup, that's all tracked across your entire code base. So there's no reason why you shouldn't also

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-07-26.jpg]]

**[07:26](https://www.youtube.com/watch?v=U92J5mCDLMc&t=446s)** be able to run agents on top of that, do the data analysis and figure out where are we wasting time, where are we wasting tokens, what you know, things can be turned into scripts, what tests can we be adding to improve this process. And so we have a channel where Devon every day posts ideas about, hey, if we change our node setup, we can shave like a minute off of our CI. If we change this lint script, we can like catch 20%

### 07:50 Give agents jobs, not tasks

**[07:50](https://www.youtube.com/watch?v=U92J5mCDLMc&t=470s)** more of these bugs before they ever hit AI code review. Um and this is actually been a huge unlock and where you can just set up these systems and the agents will go and optimize your software factory for you. Um this has been really exciting. One of the things that I don't hear people talking about a lot, but I think it's really where things are going next is moving from the world where you're giving tasks

**[08:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=492s)** to your agents to giving jobs to your agents. And this is a bit of a paradigm shift. You you really have to start treating these things like co-workers. So what is giving a job to an agent look like?

**[08:23](https://www.youtube.com/watch?v=U92J5mCDLMc&t=503s)** Imagine I care about back-end performance. Really this is what the development flow of the future should look like. You should send to your agent, hey, I want to improve P99 latency of my application. Instead of you telling it what to do to do that, it should say, okay, P99 latency, let me add the telemetry

**[08:40](https://www.youtube.com/watch?v=U92J5mCDLMc&t=520s)** to figure out where our P99 latency is today. Let me set up alerts so I can figure out where we need to be in the future. Let me go break down every single task we need to do to be able to move this latency. Let me create DataDog alerts. Let me create weekly reports in Slack and let me send you updates on your phone every day on here's where a P99 latency is and here's how much it's improved. This is fundamentally the type of systems that we encourage all of our engineers to be building at Cognition.

**[09:06](https://www.youtube.com/watch?v=U92J5mCDLMc&t=546s)** We don't even we don't even want you to be prompting your agents most of the time. We want you to just be giving your agent goals that they can work toward over long durations of time. And anything in your company that you think isn't measurable, find a way to measure it. You know, do you care about your application performance? Go measure, you know, the latency

### 09:24 Measure everything, let agents optimize

**[09:24](https://www.youtube.com/watch?v=U92J5mCDLMc&t=564s)** of clicks on your application. If your application has a lot of weird layout shifts, go measure the bounding boxes and try to figure out how you can minimize layout shifts across your application. There's obviously P9 9 latency, but there's also things like, you know, onboarding retention. How much of what you guys do as engineers is things you can boil down to a single number or metric? And I encourage you that if you can do that, you should just set up an agent to go optimize that number 24/7.

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-09-48.jpg]]

**[09:49](https://www.youtube.com/watch?v=U92J5mCDLMc&t=589s)** So a great example of this is inference latency. At Cognition, we're lucky to be the first receivers of Nvidia's new class of Vera Rubin GPUs. Kernels were not built for these GPUs when we received them. So we had to from scratch figure out how do we build our own inference stack on top of this this new hardware that's coming out.

### 10:09 Tuning inference on new GPUs

**[10:09](https://www.youtube.com/watch?v=U92J5mCDLMc&t=609s)** And agents have allowed us to do this in a way that is much more efficient than before. So, we just tell it, hey, we care about the throughput, our TPM of these GPUs. Go figure out how to push that to its limits. And over the course of what is about, I guess here like a week, um the agent was able to go We We allocated it a permanent set of GPUs to work on. It was able to go find different strategies, test them.

**[10:34](https://www.youtube.com/watch?v=U92J5mCDLMc&t=634s)** Uh the strategies that it found worked best it was sent to a human engineer for final approval. But basically, there's eight or nine different things that were roughly discovered via just giving these agents these high-level goals. And we were able to push uh the throughput on these new Ruben GPUs from what

### 10:54 An Android app in 44 days

**[10:54](https://www.youtube.com/watch?v=U92J5mCDLMc&t=654s)** was worse than the new GB 300s to what is now significantly better than the previous class of GB 300 GPUs. Um and again, this is all done by just giving a end goal to your agents. Another example that I like to

**[11:10](https://www.youtube.com/watch?v=U92J5mCDLMc&t=670s)** uh share with folks. We We are a fairly small engineering team. It means we do not have often times the bandwidth to fully staff things that we might want to do like an Android application. But the other day, one of our engineers on our team, Samuel, he had this brilliant idea. Is He said, okay, look, we have a team of people working on building a great iOS application. Can't we just use that as a blueprint for our Android application and tell Devin, hey, go maintain parity with from our iOS application to our Android application end-to-end.

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-11-42.jpg]]

**[11:43](https://www.youtube.com/watch?v=U92J5mCDLMc&t=703s)** And that is exactly what he did. But it wasn't just, hey, one Devin session to go do all this. He said, set up permanent hooks against our codebase to monitor the iOS application. Uh you know, go listen to the Slack channels for user feedback about our applications. And then go recursively improve our application. Go do live QA testing of every detail and making sure it all works. Um sinking these things live has been really cool.

**[12:10](https://www.youtube.com/watch?v=U92J5mCDLMc&t=730s)** Uh and I think the the final results here are actually quite sick. So we really just gave our agent this one high-level prompt, which is, hey, go manage the entire Android application.

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-12-26.jpg]]

**[12:26](https://www.youtube.com/watch?v=U92J5mCDLMc&t=746s)** Um and over the course of 44 days, uh we have a working application which we'll be putting out soon. But as a time lapse, most days there's not a single human message going to this agent working on it. And on those days, you know, it's merging upward of like 40 50 PRs a day. All of this is being live QA tested against the iOS application, pixel for pixel, uh testing whether, you know, escalating only the most important decisions to a human at the end of the day.

**[12:58](https://www.youtube.com/watch?v=U92J5mCDLMc&t=778s)** And most of the time, our engineers don't even need to look open dev and they're just from Slack looking at the recordings that it sends back to them. So in the end, the human is barely doing anything in this loop. This is how many

### 13:13 Be ambitious

**[13:13](https://www.youtube.com/watch?v=U92J5mCDLMc&t=793s)** messages the human actually

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-13-14.jpg]]

**[13:14](https://www.youtube.com/watch?v=U92J5mCDLMc&t=794s)** had to send to our agent in this entire process. Um yeah, and it's not a it's not a slop application. Uh this is actually something

**[13:24](https://www.youtube.com/watch?v=U92J5mCDLMc&t=804s)** that we will be going live with very soon.

**[13:31](https://www.youtube.com/watch?v=U92J5mCDLMc&t=811s)** So cool. Uh that's actually all I had. Um I think the end message from all of this is if you set up the loops for your agents correctly, you can do some pretty incredible stuff. So

**[13:42](https://www.youtube.com/watch?v=U92J5mCDLMc&t=822s)** I think really most teams are limited by the amount of ambition they have. So it's time to be ambitious. Thank you.

