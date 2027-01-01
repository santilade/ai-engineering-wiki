---
title: "How to build an agent that builds the culture — Zach Bruggeman, Ramp"
url: https://www.youtube.com/watch?v=MDI81OaZAD4
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-20
captured: 2027-01-01
duration: 14:28
language: en
transcript_source: auto-captions
frames: 13
frames_dir: raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman
marks: 0
line: enterprise
generator: video2raw
---

## Description

> Zach Bruggeman says Inspect now writes and ships around 75% of Ramp’s code. At CODE Summit 2026, he explains the engineering culture behind that adoption: shared agent tooling, open internal sessions and visible verification. A telemetry bug and the Review Buddy code review agent show how multiplayer AI coding can break information silos, build trust and help teams think bigger together.
>
> Speaker info:
> - https://x.com/zachbruggeman
> - https://github.com/remixz
> - https://inspect.com/aie
>
> Timestamps:
> 0:00 - Inspect, Ramp’s collaborative coding agent
> 2:06 - Shared tooling and information silos
> 4:20 - Learning from open internal sessions
> 5:22 - Building trust through visible verification
> 7:05 - Debugging a telemetry bug together
> 10:09 - Thinking bigger together
> 11:39 - Review Buddy and team innovation
> 12:52 - What will your team build next?

## Chapters

- 00:00 Inspect, Ramp’s collaborative coding agent
- 02:06 Shared tooling and information silos
- 04:20 Learning from open internal sessions
- 05:22 Building trust through visible verification
- 07:05 Debugging a telemetry bug together
- 10:09 Thinking bigger together
- 11:39 Review Buddy and team innovation
- 12:52 What will your team build next?

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Inspect, Ramp’s collaborative coding agent

**[00:12](https://www.youtube.com/watch?v=MDI81OaZAD4&t=12s)** My name is Zach and I'm an engineer at Ramp. I'm just really excited to tell you all a bit about how Ramp has evolved its engineering culture this year through the help of our robotic friend Inspect.

**[00:23](https://www.youtube.com/watch?v=MDI81OaZAD4&t=23s)** As a quick introduction, Inspect is Ramp's collaborative coding agent. About a year ago, we decided to take a bet on building our own coding agent with every session running remotely and being fully multiplayer. Inspect can work alongside you and your team, whether that be an Inspect itself, Slack, Linear, or any other of our integrations. And now it goes far beyond just writing the code

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-00-44.jpg]]

**[00:44](https://www.youtube.com/watch?v=MDI81OaZAD4&t=44s)** with built-in design primitives, review agents, and verification flows that let any builder go from prompt to shipping all inside Inspect.

**[00:52](https://www.youtube.com/watch?v=MDI81OaZAD4&t=52s)** Inspect is also connected with all of our integrations company-wide, so everyone's automatically connected to the to the data and tools that matter most, whether that be telemetry, databases, or any of the other tooling available. Through this, we now see around 75% of all of Ramp's code being being written and shipped by Inspect. When we started sharing Inspect publicly at the start of the year, the technology itself was the more novel part, spinning up sandboxes in under 5 seconds, wiring up all that internal context, having agents work together

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-01-24.jpg]]

**[01:24](https://www.youtube.com/watch?v=MDI81OaZAD4&t=84s)** in a multiplayer setting. People had a lot of questions about the plumbing. But now with much broader adoption of these concepts and Inspect itself now being a product on the market, the technology isn't nearly the barrier that it once was. Instead, I want to talk about the other angle, the lessons we've learned around building a culture around Inspect and what you can take away to inspire the people and teams that you work with. Uh I'm not going to talk as much about those technical aspects of Inspect

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-01-50.jpg]]

**[01:50](https://www.youtube.com/watch?v=MDI81OaZAD4&t=110s)** today, but if you are curious about that, you can read our blog posts or take a look at Pragmatic Engineers deep dive that they did with us a few months ago. You can also follow my boy Dylan Garcia on He's on his social media grind, but he's also been posting a ton of really great Inspect insights

### 02:06 Shared tooling and information silos

**[02:06](https://www.youtube.com/watch?v=MDI81OaZAD4&t=126s)** since we've launched it. So, shout out Dylan. Please go and follow. One thing about working at Ramp is that it really makes you start thinking about everything through the lens of saving time and money. And although

**[02:18](https://www.youtube.com/watch?v=MDI81OaZAD4&t=138s)** I think it is important to understand the systems that you work with and understand how your tooling works, if you're a multi-hundred or multi-thousand person organization and everyone has to go through say 15 minutes of setup, once you start multiplying that across

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-02-32.jpg]]

**[02:32](https://www.youtube.com/watch?v=MDI81OaZAD4&t=152s)** an organization, this is days lost for what is very rote work. Then, if you consider how fast the frontier moves

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-02-40.jpg]]

**[02:40](https://www.youtube.com/watch?v=MDI81OaZAD4&t=160s)** here on best practices and new ways to set up an agent, you realize this setup cost isn't just one time. Not to mention, these advancements won't always spread equally. So, now you have an indeterminate

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-02-52.jpg]]

**[02:52](https://www.youtube.com/watch?v=MDI81OaZAD4&t=172s)** amount of time and effort spent on this maintenance without an equal spread of knowledge leading to disparate outcomes across an organization. While you can perceive this as an advantage on an individual level, when you're trying to win, you need everyone on your A-game. So, this was our first lesson. Build tools that kill information silos. When we found patterns that worked well or tools that benefited everyone, we could push it to our entire organization immediately.

**[03:19](https://www.youtube.com/watch?v=MDI81OaZAD4&t=199s)** If you want to spend time tweaking your own setup, that's fine, but Inspect is always available as a very solid baseline. And what we've found is that we've never needed to mandate usage of Inspect because it existing as this baseline reduced the need for people to reach for their own setups all the time. Part of what I think makes this powerful as well is that the reality of this industry is that it's unlikely that you as an individual always know the absolute best way to work with agents across everything.

**[03:48](https://www.youtube.com/watch?v=MDI81OaZAD4&t=228s)** Even if keeping up with this is your full-time job, we all miss things, hold biases, and have blind spots. So, part of the design of Inspect is that there's just one single Inspect for the whole company. When people figure out better ways to use it or have ideas for what would make it better for the work they do, we're able to bring it to the entire company. The best part of this is that for most changes, this is invisible to everyone else. You just keep using Inspect as you normally would and benefit from the improvements that everyone's making over time.

### 04:20 Learning from open internal sessions

**[04:20](https://www.youtube.com/watch?v=MDI81OaZAD4&t=260s)** And what we've found is that we really don't have to run these formal sit down

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-04-24.jpg]]

**[04:24](https://www.youtube.com/watch?v=MDI81OaZAD4&t=264s)** here's how you use AI effectively training sessions for Inspect. With every Inspect session being public within the company by default, it's actually easier to work in public than in private. As such, you default to working in public and you can learn how to use it by watching how your teammates use it in the channels that you're already in, and your teammates can learn from you. You can literally ask Inspect to go through their recent sessions and tell you about how they work, how they structure prompts, or how they break down gnarly problems.

**[04:55](https://www.youtube.com/watch?v=MDI81OaZAD4&t=295s)** I I think this is not just been helpful for the builders at Ramp, but also for the Inspect team itself. We frequently see the way that people use Inspect in ways that we didn't originally imagine. This then informs what we should build towards, whether that should be more native primitives for common patterns or where tools and data are missing. All in all, it creates this self-sustaining loop where we're able to build towards what makes Inspect the most successful by seeing

### 05:22 Building trust through visible verification

**[05:22](https://www.youtube.com/watch?v=MDI81OaZAD4&t=322s)** what people are already achieving with Inspect. This feeds into the second lesson that we've learned. It's all about building trust. I think it's fair to say

**[05:32](https://www.youtube.com/watch?v=MDI81OaZAD4&t=332s)** that adopting agentic driven coding has been a massive trust building exercise for every engineer this year. It's helped that the models have become more competent at writing high quality code, but there's a large part of this that's just learning to trust what an agent builds. So much of building trust in tools comes from learning from other people. After all, that's

**[05:52](https://www.youtube.com/watch?v=MDI81OaZAD4&t=352s)** why most of us are here, right? You wanted to listen to people you respect, or at least I hope you respect, teach you about the things that they learned. But if we limit our corpus of knowledge to just those who find the perverse enjoyment in public speaking, we're still not getting the full picture. This democratization of knowledge sharing is just fascinating to me as a concept. Instead of grouping around a select few leaders, can we build systems that inherently share the knowledge of everyone?

**[06:20](https://www.youtube.com/watch?v=MDI81OaZAD4&t=380s)** This is what Inspect has built towards. Every time someone ships something with Inspect, people can see it right there

**[06:28](https://www.youtube.com/watch?v=MDI81OaZAD4&t=388s)** on the work you've done. The session itself is an easy to share. It's living artifact of how that change came to be. When a pull request goes up, anyone reviewing it doesn't just see the 400 line diff dropped over the wall and hope for the best. They can see the exact conversation that you had, all the tools that Inspect used, before and after screenshots, or even a video recording of the verification agent clicking through the app in the browser to prove its work holds up.

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-06-56.jpg]]

**[06:56](https://www.youtube.com/watch?v=MDI81OaZAD4&t=416s)** It makes it effortless to show not just what changed, but why you can trust it. It also just makes it easier to

**[07:04](https://www.youtube.com/watch?v=MDI81OaZAD4&t=424s)** bring people you don't work

### 07:05 Debugging a telemetry bug together

**[07:05](https://www.youtube.com/watch?v=MDI81OaZAD4&t=425s)** with all the time into the fold. A fun moment on this one, it was back in February, one of our engineers, Andrew, reported a bug in Inspect. So, naturally, I reached for Inspect and asked to investigate. What's funny here is that although Inspect had access to DataDog for a while, we'd only just finished instrumenting Inspect itself. I mean, Inspect was primarily built by front-end product engineers, so tracing is a little bit of a foreign concept for us.

**[07:30](https://www.youtube.com/watch?v=MDI81OaZAD4&t=450s)** But in any case, it was a great time for us to put it to the test for Inspect. And Inspect says

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-07-38.jpg]]

**[07:38](https://www.youtube.com/watch?v=MDI81OaZAD4&t=458s)** the instrumentation was causing the error. Yes, the very instrumentation that was letting us debug this error was actually causing this error. So,

**[07:46](https://www.youtube.com/watch?v=MDI81OaZAD4&t=466s)** Dylan and I were not exactly convinced by the robot here. And Andrew is just like, whatever, I'll use Claude Code. And and while we don't have a mandate to use Inspect, I mean, personally, these were not the words I wanted to hear. So, nobody here is really trusting anybody. Dylan and I don't trust the robot's explanation. Andrew doesn't trust us to build something that works. And Inspect, well, I I I don't know if Inspect trusts anyone, but that's okay.

**[08:14](https://www.youtube.com/watch?v=MDI81OaZAD4&t=494s)** That's okay. But because this is happening together in public, we keep prodding at it. Dylan asks

**[08:22](https://www.youtube.com/watch?v=MDI81OaZAD4&t=502s)** Inspect to look through the code of the telemetry library using and see if this was just something that was happening before without visibility because surely by now coding has been solved and there can't be bugs that we introduced. And this time it comes back with something a bit more specific.

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-08-36.jpg]]

**[08:36](https://www.youtube.com/watch?v=MDI81OaZAD4&t=516s)** The hotel library calls fetch, but it never reads or cancels the response body. This was just a Cloudflare platform limitation at the time, albeit happening in a library specifically made for Cloudflare workers. But that happens. This library was written pre-AGI after all. At

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-08-52.jpg]]

**[08:52](https://www.youtube.com/watch?v=MDI81OaZAD4&t=532s)** this point, we ask Inspect to make a patch. It updates the exporter to explicitly cancel the response body. We grumbled in the thread a bit while it was deploying, but we see after it deployed, there haven't been any errors since. So great. Inspect fixed a bug, which at this point that's nothing special in itself, but

**[09:10](https://www.youtube.com/watch?v=MDI81OaZAD4&t=550s)** there was a much more important story playing out in this thread.

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-09-14.jpg]]

**[09:14](https://www.youtube.com/watch?v=MDI81OaZAD4&t=554s)** Before Inspect, a report like this might have been acknowledged, a ticket filed, and then one of us would have gone away to debug it. Andrew might have received a message later saying it was fixed, but the interesting work would have been done in private. Now though, it's easier to do all of this in public. And as such, Andrew naturally starts becoming engaged, wanting to chime in with his thoughts and experiences. And then in that same thread, this leads to ideas coming up about how Inspect could power other work.

**[09:42](https://www.youtube.com/watch?v=MDI81OaZAD4&t=582s)** And none of this required any prodding or pressure to work together. Instead, it was just like, oh, these guys are doing something cool and we could work on it together.

**[09:53](https://www.youtube.com/watch?v=MDI81OaZAD4&t=593s)** So in the span of an hour, we go from a skeptical user with a broken user experience to an engaged colleague wanting to build together and a more stable Inspect. So once you have a tool that gives everyone the best setup on day one with no information silos

### 10:09 Thinking bigger together

**[10:09](https://www.youtube.com/watch?v=MDI81OaZAD4&t=609s)** and you've built a system of trust that brings innovation together. What happens next? This is the last lesson I want

**[10:16](https://www.youtube.com/watch?v=MDI81OaZAD4&t=616s)** to share. I think the only thing left is to think bigger together. Something that's pained me this year uh is how much reverence has been built for the lone wolf operator. It's great that we can all do more individually with the help of AI, but this can't be the endgame in my opinion. If we don't build outwards, collaborate with other people, and continue to share the progress and learnings we make, I think this is all going to collapse in on itself.

**[10:43](https://www.youtube.com/watch?v=MDI81OaZAD4&t=643s)** We'll only consider ourselves as our target audience, and we won't grow through the consideration of others' perspectives and experiences. This is not to say I'm all doom and gloom about this. The fact we're all here hopefully is a testament to the value of connection. More importantly though, I think we can shape our tools to enable these connections to flourish even stronger than before. That story I told about Andrew has played out so many times within Ramp. It's probably the most inspiring thing about Inspect to me, honestly.

**[11:11](https://www.youtube.com/watch?v=MDI81OaZAD4&t=671s)** Sure, it's a coding agent, but remarkably, it's become part of the culture. Everyone at Ramp knows its face.

**[11:18](https://www.youtube.com/watch?v=MDI81OaZAD4&t=678s)** We dress it up on holidays. We throw in Easter eggs over time, and we evolve it as Ramp itself has evolved. Not all iterations have been perfect, as any Ramp engineer could tell you, but I do think every iteration has been together. Going back to earlier this year, Inspect didn't have nearly the amount of functionality it has today.

### 11:39 Review Buddy and team innovation

**[11:39](https://www.youtube.com/watch?v=MDI81OaZAD4&t=699s)** Uh great example is its code review agent. Before this, we were using various off-the-shelf code review products, frequently rotating between them to find a good fit. At some point though, a couple engineers, Daniel and Pranjal, realized that we could probably build it ourselves, as Inspect already had automation triggers that fired from a variety of sources, including when a pull request was opened. With just what we built already, they got to work building another beloved agent at Ramp, Review Buddy.

**[12:07](https://www.youtube.com/watch?v=MDI81OaZAD4&t=727s)** And what was so cool about this is that, much like Inspect's own origins as a side project, these were working on this. They didn't need to ask for permission to build it. They just challenged themselves to build something better, used Inspect to move faster, and quickly built an agent that was better for all of Ramp. This really did force us working on Inspect to think about Inspect differently. At that point in time, we were pretty okay with Inspect quote unquote just being a coding agent.

**[12:36](https://www.youtube.com/watch?v=MDI81OaZAD4&t=756s)** But once we saw what others were pushing it to do,

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-12-40.jpg]]

**[12:40](https://www.youtube.com/watch?v=MDI81OaZAD4&t=760s)** it got us thinking about how Inspect could become full circle. If this push didn't happen naturally, I think it would have taken the Inspect team a lot longer to get there.

### 12:52 What will your team build next?

**[12:52](https://www.youtube.com/watch?v=MDI81OaZAD4&t=772s)** This is what I mean about thinking bigger together. Especially with the continued improvements in model performance, now's the time to push yourself and the people around you to think bigger. I encourage all of you to take some time in this coming week to ask everyone that you work with, what have we been waiting to do that we haven't done yet? And once you've found those things, try to build them together. There's really not an excuse to not just try anymore.

**[13:18](https://www.youtube.com/watch?v=MDI81OaZAD4&t=798s)** You have access to the same models as everyone else. But you have to start somewhere. And I believe that there is so much potential in unlocking wins, not just for yourself, but for the people around you. Inspect itself was born this way. Not only as something that I wanted to build and Jason wanted to build, but out of a want to build something for a team that I truly love and truly respect that would just make their jobs a little more enjoyable.

**[13:45](https://www.youtube.com/watch?v=MDI81OaZAD4&t=825s)** Now, if you'd like to use

**[13:46](https://www.youtube.com/watch?v=MDI81OaZAD4&t=826s)** a coding agent that has embodied all these lessons that we 've learned, I'm happy to say that Inspect is now available outside of Ramp. If you go to inspect.com/aie, we'll prioritize you and your team on the wait list. We're actually moving through this wait list pretty quickly, so expect to hear from us soon. But otherwise, I hope you've enjoyed hearing about our robotic friend Inspect. If these topics interest you, feel free to reach out here or on X. But otherwise, thanks so much for listening.

