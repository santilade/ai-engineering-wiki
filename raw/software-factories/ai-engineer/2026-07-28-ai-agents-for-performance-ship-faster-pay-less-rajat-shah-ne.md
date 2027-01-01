---
title: "AI Agents for Performance: Ship Faster, Pay Less — Rajat Shah, Netflix"
url: https://www.youtube.com/watch?v=CgsWxRUY5Eo
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-07-28
captured: 2027-01-01
duration: 33:38
language: en
transcript_source: auto-captions
frames: 16
frames_dir: raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne
marks: 0
line: software-factories
generator: video2raw
---

## Description

> An inefficient quadratic-time pattern was hiding inside a tensor merge method on a live Netflix service, quietly wasting CPU on every request - nothing in a code review caught it, but it stood out clearly in a call stack. That's usually how this kind of waste gets missed - the normal process of catching it (profiling, reading a flamegraph, tracing it through the codebase, writing a fix, validating it) takes long enough that inefficiencies sit in production for months before anyone looks at them. AI-assisted coding adds to this, since it produces more code optimized for how fast it's written, not how fast it runs. Rajat Shah's team at Netflix built an agent to handle this loop: it took a call stack, traced the issue to the exact source line, proposed a fix, and validated it against a canary - a real production traffic split, with no regression allowed before it could ship. The result was based on measured outcomes, not the model's own assessment.
>
> The talk covers what it took to get an agent to a point where it could act in production, and walks through this specific case from start to finish - found, fixed, and confirmed by canary without anyone stepping in. It also covers what's next: the same pattern turned up independently in seven other services in one session, which is why it makes sense to build a shared catalog of patterns like this so they aren't rediscovered each time, and which could eventually be used to catch these issues in coding agents before the code ships at all. We'll also share the approach itself - how it was built, what it took to trust it, and what it caught - so other teams can adopt the same loop in their own SDLC rather than starting from scratch.
>
> Speaker info:
> - https://www.linkedin.com/in/rajatsshah/
> - https://github.com/shahrajat
> - https://shahrajat.com/
>
> Timestamps:
> 0:00 - Introduction: performance for ML serving
> 2:24 - The manual profiling loop today
> 4:46 - The experiment: can an LLM read a profile?
> 7:37 - From call stack to the exact method
> 9:07 - How the agent locates and reads the code
> 11:01 - First finding: an O(N) fix, canary confirmed
> 12:41 - The same antipattern across seven services
> 15:31 - Building a shared pattern catalog
> 17:16 - Storing and sharing findings across services
> 19:40 - Feeding the catalog to coding agents
> 20:56 - Human approval and verification
> 22:13 - Canary validation on real traffic
> 24:18 - Reactive vs proactive paths
> 26:54 - Catching waste before production
> 29:32 - Autonomy levels and what is next
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/CgsWxRUY5Eo-ai-agents-for-performance-ship-faster-pay-less
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Introduction: performance for ML serving
- 02:24 The manual profiling loop today
- 04:46 The experiment: can an LLM read a profile?
- 07:37 From call stack to the exact method
- 09:07 How the agent locates and reads the code
- 11:01 First finding: an O(N) fix, canary confirmed
- 12:41 The same antipattern across seven services
- 15:31 Building a shared pattern catalog
- 17:16 Storing and sharing findings across services
- 19:40 Feeding the catalog to coding agents
- 20:56 Human approval and verification
- 22:13 Canary validation on real traffic
- 24:18 Reactive vs proactive paths
- 26:54 Catching waste before production
- 29:32 Autonomy levels and what is next

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Introduction: performance for ML serving

**[00:00](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=0s)** Hi there. Welcome to AI Engineer World's Fair 2026 event. I am Rajat Shah. I'm a staff software engineer at Netflix where I work in the AI platform organization building large-scale distributed systems for machine learning model hosting. In this talk, I'm here to um share how we did uh improve our performance engineering uh throughput by introducing AI agents into the mix. And this is more of a uh playbook or a practitioner's guide uh to help you also replicate similar learnings in your own organizations uh to improve uh the infrastructure cost and uh ship faster.

**[00:42](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=42s)** Let's first talk about the problem. Why does performance engineering doesn't scale and uh what does it cost

**[00:48](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=48s)** to actually do it right? The problem is arising arising from the fact is that you are authoring code now at a 10x faster speed. The uh coding agents are getting better and better uh at uh solving problems. And um as more and more uh engineers uh adopt it, it it gets very easy to produce code

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-01-10.jpg]]

**[01:10](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=70s)** in your system. And this is slight exaggeration, but the compute cost also uh is increasing at a similar pace uh because uh it doesn't always uh write the fastest

**[01:22](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=82s)** code. Uh so, this is where the problem arises because of that new wide coding era. Uh the AI agent ships code. Uh it is pretty much tuned to ship code fast. Um and of course, you could say that uh as the uh the coding agents are evolving, newer models are coming into play. Uh they get better and better at uh simply writing performant code. But, that's not always true.

**[01:48](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=108s)** Your um agent doesn't know specific details about your platforms and your frameworks uh and your internal code base patterns. So, it it tends to just produce code based on what it might have already seen other code bases using or inventing new patterns in your code bases that you did not anticipate an engineer to use as a pattern to use your framework.

**[02:16](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=136s)** So, let's look at what a performance engineer typically does. I'm calling this as a human performance engineer,

### 02:24 The manual profiling loop today

**[02:24](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=144s)** which is responsible for identifying bottlenecks in a service and fixing them. Typically, a a human would trigger profiling on a single production instance of a fleet of production instances. You would go and download it, potentially open it in a visualizer. The raw data that you download typically is not great to look at. It It could be, for example, a JSON structure data of the call stack and where the CPU is spent.

**[02:55](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=175s)** So, using a visualizer helps you at least see and visualize the call stack and CPU time of various um method in your services better.

**[03:07](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=187s)** Once you have that visualizer open, you pretty much end up spending a lot of time in uh like just looking at and and finding in this in this treasure hunt on on the path on the potential places where you could improve the code to to make it more performant. This takes a lot of time in order to even learn how to look at it. Um And there's a learning curve to curve curve to it.

**[03:35](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=215s)** And this is where the real bottleneck ends up being. You end up you end up having to spend straight many, many minutes to uh to identify the bottlenecks. Once you've identified some code paths and some packages that that are spending significant CPU cycles, you you would end up searching it in your code bases in your code repos and see if it has a potential to improvement.

**[04:01](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=241s)** Hopefully, you you hit you have luckier and you find a root cause and you produce a code review out. You merge it and you get some performance wins. And then you repeat all of this again. You see the problem, right? This is a very manual effort and very tedious effort to get right and this ends up being a bottleneck if you were to do it across many of your code bases and code paths and that's why this is done very rarely.

**[04:31](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=271s)** People typically end up looking at profiling data only when something is going wrong at 2:00 a.m. and somebody needs to fix a problem because your CPU is unbearable.

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-04-42.jpg]]

**[04:44](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=284s)** So, we asked this question internally. Can we

### 04:46 The experiment: can an LLM read a profile?

**[04:47](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=287s)** Can an LLM read this profiling data? The 20 minutes that I mentioned an engineer spends in identifying hot paths, can an LLM agent which is fed that data also do it much faster? And we tried to answer this question through some live services. So, the next couple of slides will be about this experiment

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-05-08.jpg]]

**[05:08](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=308s)** and how we do it, right? Before we get to it, the the foundation of of our assumption is that every profiler essentially speaks the same language. Even though you would profile and you could have your services written in Java, Python, Go, etc. The profiler's example that I mentioned here do the same same thing. They would run it in your they would run against your production service on a single instance and they would essentially try to capture the call stack, the self CPU and inclusive CPU that is spent on on each of the methods in your call stack, Uh sample data very high frequency.

**[05:52](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=352s)** So, irrespective of which language, which runtime you're using in production, the output of a profiling data is actually very similar and very well-structured for an LLM agent to use. This is one assumption that we had going into the experiment.

**[06:10](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=370s)** The second assumption we had going into the experiment is that there are many common patterns that the coding agents have learned through their training sites across all the publicly available code sources that they might have had. So, things like O of N squared loops, loop invariants, things that you're computing every time in your loop which could be computed just once outside it. If you have certain places where you are doing the object allocation very repeatedly and if you could move it out as well.

**[06:41](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=401s)** Um Or there are times when you would be like having some contention and places where you could optimize through better batching. All of these are very common patterns that an agent already knows. Uh it uh I mean, assuming it is trained on very good quality software code. The better the quality, the better agent knows which patterns are not great.

**[07:06](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=426s)** Um and this is a very good point for an LLM agent because it essentially means that it can technically look at the the code base and it can identify those patterns very easily. So, this is more about like pattern recognition, like finding out these code patterns to find some code smells that

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-07-30.jpg]]

**[07:30](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=450s)** that are worth fixing. So, when you have that profiling output that I mentioned and you have

### 07:37 From call stack to the exact method

**[07:37](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=457s)** coding agent that could understand it, you feed it into it. Um The profiling data that it needs to read is actually very well structured in a way that it could see that the in this case uh the um the profiling data is

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-07-54.jpg]]

**[07:54](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=474s)** uh in in the case of row one and row three, they are the same call path and the immutable map copy of that I have in my row three is actually uh used inside uh a tensor merge method that we have. Uh so um don't think too much about the method names here, but the key point that I wanted to call out is that it was able to use these functions.

**[08:20](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=500s)** Uh it knows the meaning of these functions and when it sees it is being used in a a poor way, it can actually identify that this is a quadratic uh um algorithm and not a linear algorithm. So, this is where uh our first aha moment was that okay, if you feed a profiling data, it if it knows the pattern, it assuming the coding agent was trained on a very good quality data, it can actually identify and up and find out that uh find in your code base where that bad uh patterns are actually uh running.

**[08:52](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=532s)** And this is not by looking at the code base. This is purely by looking at the call stack that the profiling uh uh data produced.

**[09:02](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=542s)** And once uh a prof a an AI agent gets this, what

### 09:07 How the agent locates and reads the code

**[09:07](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=547s)** what are the steps that it needs to do in order to get to the potential fix? So, we we we have mentioned that it can identify uh a pattern and say that okay, this is a potential problem to be fixed. What what happens next? Um it could knowing where that method lives, it could do a code search and first of all, before uh I mean, yeah, it could do a code search and find out the code repo where this method is defined uh or this code is defined.

**[09:37](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=577s)** And it it needs to extract out the exact commit that is currently running in production, which is typically easy to get. You know which build is running in your production, and you could point that to the LLM to uh check out the Git repo at that same commit. And then uh once

**[09:52](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=592s)** it has uh find found out uh and has the Git repo cloned, uh it can look for uh that exact code path, uh skip any internal library details, and find out uh the code patterns. And now that it now once it has the uh full uh uh code repo cloned out, the um the methods uh definition and implementation identified, it can trace the entire call call path of that method.

**[10:22](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=622s)** And this uh structured data once it uh has this information, becomes uh like very powerful, and we'll we are going to talk about how uh it leverages

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-10-34.jpg]]

**[10:34](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=634s)** this. So, these were our understanding going into the experiment. We uh we knew it could find uh the patterns. We tested it with with a couple of uh of our services to see if it can actually not just find the pattern, but also take it one step further and uh produce a real fix and provide a real fix that uh an engineer could approve and merge.

### 11:01 First finding: an O(N) fix, canary confirmed

**[11:01](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=661s)** So, first finding uh the the O of N squared um uh example that I just mentioned, it uh once it knew uh that this is a problem, and looking at the profile profiling data, it knows that this is consuming 8.8% of the CPU time during that uh uh period of profiling. So, for us, uh the coding agent not just ended up finding the problem, given enough instructions as a form of let's say skill or prompt, uh you could actually have it uh do those four steps that I just mentioned, which is checking out the Git repo, uh finding where that code is implemented, and actually uh sending a code review out.

**[11:41](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=701s)** All of it could be done uh in a very large code base with powerful enough code agents in less than 5 minutes. Um and in this case, uh we also, which I'll talk about a little bit in the later slides, uh were able to identify what is the savings uh if you were to uh reimplement it with a uh with an optimized implementation in terms of both CPU as well as latency savings. Uh I I've shown the numbers here of our real production uh savings that we were able to observe uh through this uh exercise.

**[12:14](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=734s)** So, this was like a first uh proof for us that you could actually indeed introduce an an AI agent into the mix and get uh your productivity wins of not just identifying, but also going all

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-12-28.jpg]]

**[12:28](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=748s)** the way to a code review. Uh the second uh great benefit is that once you have this well set up, um the uh other example that we are able to take it forward to it

### 12:41 The same antipattern across seven services

**[12:41](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=761s)** is, let's say it identifies the uh pattern in one of the services that we profile, um and the learning that we had is that it could actually uh look at all your potential places where that same bad pattern uh is being reused. So, in the previous example, it it just identified one bad implementation. You fix it, you get all the benefits. In this case, it identified not just a bad code, but because that pattern, in this case, which is a counter object uh for our uh spectator metrics, uh that are uh being created on every single uh uh iteration of a hot path in our service stack, um it could essentially see that this is uh a real problem and it could double down and search multiple services where that same pattern is being repeated and uh scale up the effort to fix

**[13:41](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=821s)** it in multiple services. In this case, we found that same bad pattern were actually implemented in seven different services uh through cross repo code searches. And if fixed, it could actually uh if fixed across all of those different code repos, it could have savings between 0.5 to 4.6%

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-13-58.jpg]]

**[13:59](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=839s)** of CPU cycles. Um so we have discussed the problem, our hypothesis, and the experiment which proved out that a uh LLM coding agent could actually help improve uh the uh the finding and fixing of your um suboptimal code. Let's see how we can actually build this into the development cycle. Uh it doesn't have to be a very retrospective uh problem where once a production service is uh having issues, you end up doing all of those exercises.

**[14:32](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=872s)** I'll talk about how you can actually leverage in your end-to-end software development cycle so that you get the benefits uh much early and potentially avoid having that suboptimal code reach production altogether.

**[14:47](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=887s)** Uh the first uh real problem is that LLMs if you invoke them, they do have some memory these days, but it's very compact memory and it will uh it it won't have all the uh information that uh you are uh uh that you potentially as a performance engineer know when you're trying to debug. So, you you when you you if you think of a coding agent and if you want to build it at par uh uh as sufficient as as efficient as a human engineer would typically be, you want to introduce a long-term memory that it could reuse.

**[15:23](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=923s)** So that's our first real problem to solve for and I'll talk about how you solve

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-15-28.jpg]]

**[15:28](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=928s)** that. The simplest way is

### 15:31 Building a shared pattern catalog

**[15:31](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=931s)** to first think of you want to build a catalog. Patterns, anti-patterns. Once you have identified enough of them, you could put it in a catalog that that users uh that is used by an LLM agent which can be stateless of its own. And together a stateful catalog and a state stateless LLM can become a full fleet-wide memory um for for a coding agent to use.

**[15:59](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=959s)** The foundation for this and and to foundation for incorporating in this development cycle is practically just this. You want to keep this very central so that it's not very team-specific, not very product-specific, but rather a central ever-growing catalog. As the catalog patterns get written, if there are certain things that could be generalized. In that example, the first example that I the first finding that I provided around O of N squared implementation is actually very generalizable.

**[16:30](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=990s)** All coding languages will potentially have the same problem if it if the code is written and implemented in that way. So you you can take it a step further in that your catalog can become even more ubiquitous and usable across languages and frameworks as well. And you think of it as a blueprint. As as those as that catalog starts growing, it becomes your building block for future coding agents to actually use for identifying the problem in your development cycle.

**[17:06](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1026s)** And that's the next thing I'm going to talk about.

**[17:08](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1028s)** The solution that I mentioned so far of a memory is not very fancy vector search or or a vector

### 17:16 Storing and sharing findings across services

**[17:16](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1036s)** database that needs to store all the catalog of patterns and anti-patterns. Rather, you can start with just a markdown files in a in a centralized Git repo. Um, as the production findings appear, have the coding agent put more and more patterns and anti-patterns into this. And the benefit is that even if one service finds this, even if one uh, profiling, even if one service did the profiling to find this pattern, multiple services that in the future are going to run profiling, the agent that is doing the profiling of that other service can use the pattern catalog from the first service to find the patterns more optimally and not having to redo all the exercise that the first agent did in order to identify that anti-pattern.

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-18-10.jpg]]

**[18:12](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1092s)** Uh, you might think of like how how do I get started with this? Well, you you don't always have to start fresh, but you could start fresh. There is no harm in having a catalog that is just empty in the beginning and as more and more profiling happens, uh, more uh, powerful the coding agents that are referring it could become. But there are few, many in fact, sources of how you could public sources of how you could improve your coding agents.

**[18:40](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1120s)** If you're into C++ optimizations, Jeff Dean had this wonderful blog post around how to look for certain optimization opportunities in your C++ code. PyTorch has a torch fix code repo where it catalogs several anti-patterns that could help optimize kernels and the model graph of your PyTorch model. And then you might have your own performance playbooks as well.

**[19:08](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1148s)** Typically, as your organization grows and your enterprise software evolves, you end up noting down certain patterns and anti-patterns. Those all could become the bootstrapping point for that uh catalog Git repo that I mentioned that can act as a centralized um place for all uh catalog all patterns and anti-patterns to be noted.

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-19-30.jpg]]

**[19:32](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1172s)** And what would an entry in that catalog look like? Uh the example is right here. Uh as the left-hand side it mentions the

### 19:40 Feeding the catalog to coding agents

**[19:40](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1180s)** uh small hints that an LLM uh coding agent in the future could use to easily query that uh catalog. It can mention a list of symbols, uh the services where it was confirmed. Some confidence level is great here as well because as more and more services confirm this, you want to keep updating this so that uh the future agents get more and more confident that, "Okay, this is worth a human uh uh human review, and I would want to more confidently send out a code review to a human." Uh I'm still keeping the confidence uh bar to just send a code review and not directly uh push it to production.

**[20:16](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1216s)** That's by intent. I uh I'll talk a little bit on why, but I do feel like there is still need for a human approval because you're modifying an existing code that is running just fine in in production in order to optimize it, which is which is very risky. If you don't know the business context, if you don't have enough test coverage, uh you might end up breaking. So, there is a need for human uh to actually be the one responsible for approving that code review.

**[20:41](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1241s)** Um and on the right here, I mentioned what the entry in that pattern-anti-pattern catalog could look like. Uh a anti-pattern and a good pattern so that both the things are well noted here.

**[20:52](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1252s)** Um so, I mentioned a code review and

### 20:56 Human approval and verification

**[20:56](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1256s)** a human uh involvement in order to approve and merge that code review is still needed. So, how do you optimize for noise there? There could be enough signals that the uh AI agent uh could could think of uh improving and it could like arbitrarily send code reviews for them without knowing enough about your system. There are a few tips that I mentioned here could be very powerful in in making sure that the agent first has enough verifications done before looking for an human's attention.

**[21:29](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1289s)** The integration test, unit test, the most basic functional test that your system needs to have should be run ahead of time by the coding agent itself so that it knows that as it is making code changes to optimize it, it is also not causing any production business logic to fail. So, as as you have good coverage and unit test, it gets more confidence that it gets more confidence that your that the change it is going to propose is actually

**[21:58](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1318s)** right. Once it has made that functional correctness check, you still the our code coverage isn't typically ideal. There are still surprises in production and canary deployments could be very powerful in this case. If you

### 22:13 Canary validation on real traffic

**[22:13](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1333s)** provide enough automation around this, the canary deployment could be a prerequisite before the code review requires human attention. What is a canary? You typically have you typically have two machines, one containing your old code, another containing your new code, which could be the performance fixed code. And you send the same traffic to both of them over a period of let's say 10 minutes and try to compare the CPU usage across between them.

**[22:51](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1371s)** The comparison report typically is is what you would want the AI agent to make decision on and judgment on whether it should open a code review for it. In this case, the observability report could contain standard infra things like how how much CPU reduction, how much latency reduced, is there an increase in error rate? If if that's the case, it should see that as a red signal to not proceed because it might have gotten the business logic incorrect in an attempt to optimize the code.

**[23:23](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1403s)** And what I mentioned here is that this is not an AI problem. The observability, canary, verify logic, these are all standard checks that you need need to have in your system.

**[23:32](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1412s)** And then final guardrail that you want to have is an engineer decision, like I mentioned, still very important, critical uh

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-23-40.jpg]]

**[23:40](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1420s)** in the mix. Um Here's a mental model. Profiler gives the estimate, canary gives ground truth. Uh canary is the way you verify and evaluate that your uh suggested fixes actually uh going to improve and have some uh positive impact and no negative impact. An engineer makes the eventual decision.

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-24-00.jpg]]

**[24:01](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1441s)** So, the uh path so far has been about how do you uh improve the efficiency of getting from a profiled uh profiling data to producing a code review fix.

### 24:18 Reactive vs proactive paths

**[24:18](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1458s)** Uh that's the reactive path that I just covered so far, uh which means you have the code already running in production, and now you're trying to improve it. That's a very that's typically too late in the game. Now, anytime you try to change a thing that is running in production in order to improve the performance of it, you have to be very, very careful. So, you want that to shift left. You want that reactive path to be your initial guide to build that initial catalog.

**[24:48](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1488s)** And as your pattern catalog grows, you want to move closer and closer to the proactive path where uh as a human or a coding agent authors new code uh the the reviewer agent could actually look up that catalog and provide an inline uh comment uh by understanding the code change and ensure and providing a suggestion that hey, based on the pattern catalog and the observed uh profiling data that I have, I feel confident that this uh is an anti-pattern to introduce.

**[25:20](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1520s)** Can you uh rewrite this code? That could be a a review comment that a reviewer agent could be uh providing.

**[25:29](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1529s)** And if you shift left all the way, like why even wait until a code review? Uh that that's where you get the most power. Because you know, the anti-patterns are already in a catalog and if you are using a coding agent to write your code, you could actually ask the coding agent and hook that catalog in it so that when it is uh producing newer tokens and producing newer code, it could actually, before writing out the inefficient code, directly reference the catalog up front and uh and write your uh code in an optimal way to start with.

**[26:08](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1568s)** Uh this could sometimes slow down the uh speed of uh newer code uh being written and might end up consuming more tokens. And that's why the pattern catalog needs to be very well uh structured and indexed so that the the way parses and reads the catalog doesn't fill up the agent context too much, but rather it can navigate it in a very hierarchical format and only uh and be able to find out the exact uh places it needs to look for a uh a given pattern or an anti-pattern.

**[26:41](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1601s)** This means that if you can catch this in the code authoring phase itself, you skip all of the unnecessary uh overhead of uh somebody reviewing your code and providing a uh suggestion or

### 26:54 Catching waste before production

**[26:54](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1614s)** even having that code change reach production. So, the sooner you catch it or even sooner you uh uh introduce that pattern catalog into your software development end-to-end life cycle, the easier it gets for you to keep the uh code and service running optimally.

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-27-12.jpg]]

**[27:13](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1633s)** And uh I do want to highlight this that uh it's easier to imagine putting AI agent into every single step of your software development life cycle for performance improvements, but that's not the intent of this uh discussion or the uh the thing uh or or the playbook that I'm mentioning. You still want these foundations very, very right. Your test coverage needs to be rock solid. Uh business logic all needs to be very well encoded in your test.

**[27:39](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1659s)** Your canary automation needs to be amazing. Uh and this is where you don't need AI. You pretty much just want AI agent to know how to invoke canary, where to get the downloaded report from canary canary, so that it can directly read the numbers from the report and uh make a judgment call. And that pattern catalog that I mentioned is also a foundational piece which needs to be gotten uh which which you need to get right. It It is by design a Git repo, so that it's both a human and a coding agent readable and uh authorable, and you could actually have humans also authoring patterns and anti-pattern as they're let's say building new frameworks and new platform components that uh they have enough context on at the

**[28:18](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1698s)** time of building. The takeaways

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-28-22.jpg]]

**[28:22](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1702s)** uh that I do want to mention, first build your code foundations. Uh think of uh all of the uh automation that you could do, uh but before introducing an LLM, try to see if there are good uh uh integration points that an agent could uh use such as how can it automatically trigger profiling on an instance on a uh CPU new that you have? Can it download the profiling data effectively, uh then feed it into uh an LLM uh uh model.

**[28:54](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1734s)** And can it, once it has identified the fixes by cloning the Git repo, etc., can it actually validate that through a real production canary through shadow traffic or real traffic? All of those integration and foundation pieces needs to be really good in order for this entire life to life and this entire uh life cycle improvement that I'm mentioning. Otherwise, it will just cause more friction and more bugs in the production. So, you have to make these uh foundation pieces investment a lot uh more important.

**[29:25](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1765s)** And start from here. Don't think of uh the reactive path as a bad approach. Uh reactive path is where you want to start with and then gradually

### 29:32 Autonomy levels and what is next

**[29:32](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1772s)** move towards uh towards the left and uh into the proactive

**[29:36](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1776s)** path. >> [clears throat] >> And the other takeaway, like I mentioned, uh is important is that as you build this uh memory of or essentially a catalog, the um the sooner you catch it, the better it gets for your uh end-to-end software development life cycle to have optimus optimal code running in production.

**[29:59](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1799s)** Um This is a I'll uh this is a great mental model for how you step-by-step proceed in automating um or improving your uh efficiency of software development life cycle. The current state, uh which is typically the norm, uh you spend hours finding the problems. It's all very manual, no LLM in the mix. Start with introducing an LLM into the mix just for the um the identification of um uh of a potential fix.

**[30:27](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1827s)** It might be okay if you are still having to trigger a profiler uh and produce output and feed it into an AI agent and then having to manually run canary, but it still gives you a lot of uh leeway to spend time on the other parts of the workflow as opposed to just staring at those flame graphs to get the um hot parts identified.

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-30-48.jpg]]

**[30:48](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1848s)** And then this talk mainly covered the uh level two orchestration, which is um our level two automation in an agentic spectrum, which is more about the tools, the integrations, the the key harnesses, and the hooks that our AI agent needs to have in order to uh have full power in order to have like good uh uh uh capability to identify a problem and give you in various development life cycle areas of uh opportunities to uh improve your code base.

**[31:20](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1880s)** And uh once you have this in place, once you have this standard step-by-step workflow, which could be very static, right? In this case, the workflow that I mentioned is is very uh well-defined, predefined. There is no uh uh LLM to reason and plan and uh do the further level of automations. All it has to do is uh you provide it a uh fixed workflow, which is download the profile uh from certain place, um or rather trigger the profile, download the profile, um and then uh analyze it, uh run the canary, and provide a suggested fix.

**[31:55](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1915s)** Uh you could once you have that in place, you could essentially have a scheduled run on your services every week, so that it can keep continuously identifying newer problems uh that might have not been uh uh uh or that might have been introduced in the last one week, for example, and keep uh the the identification of the problem closer to when you wrote that code. And if you were to think of uh more automation uh in this place, you could uh um imagine a a a level where the workflow is not very fixed, and rather the AI agent has capabilities to even uh plan, reason, act, uh but you have to invest a lot more in evaluation sandboxing.

**[32:41](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1961s)** You can't simply run AI agents without the right level of security guardrails so that prompt injection and other security attacks that a typical agent infrastructure currently cannot always solve for. Those things need to be heavily invested in if you were to go with level three autonomy. So, start with level one. Try to move to level two and you get maximum benefits.

**[33:08](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1988s)** If you need more automation, you could think of the next step as needed.

**[33:16](https://www.youtube.com/watch?v=CgsWxRUY5Eo&t=1996s)** Thank you so much. I hope you got some learnings out of this small talk that I had. If if you want to connect more and connect further, I might end up putting a more detailed blog post on this on my shaharrajat.com personal website. I'll be happy to connect with you and provide more information. Take care. Thank you.
