---
title: "The Frontier AI Inference Cloud for Agents — Byung-Gon (Gon) Chun, FriendliAI"
url: https://www.youtube.com/watch?v=Hvb2LfMH58c
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-19
captured: 2026-12-30
duration: 14:58
language: en
transcript_source: auto-captions
frames: 19
frames_dir: raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> Byung-Gon Chun's team invented continuous batching, now standard across the industry, and the work that followed inspired one of the most widely used open source serving frameworks. So when he says agents have changed the economics of inference, he knows the tooling from the inside. His demonstration: the same coding agent, the same task of building a tower defense game, run once on a closed frontier model and once on an open weight model. Both finished at a usable level. The open weight run came in roughly five and a half times cheaper. That is the promise of open weights. But the model is only part of the bill, because agentic inference is a different problem from chat.
>
> In chat the unit was the request. In an agent the unit is the task: a loop of plan, act, observe, repeat, often running for minutes or hours, with sub agents fanning out in parallel and every observation appended to a context that only grows. His internal traces show consecutive steps sharing enormous prefixes, and recomputing that prefix on every call is compute spent on work already done. Nobody cares about the latency of one call; they care when the task is done. FriendliAI rebuilt its stack around that metric. Prefix caching so a shared prefix is computed once. A hierarchical KV cache across GPU, host memory and disk. Cache aware routing that sends a request to the replica already holding its prefix, instead of spreading load evenly and destroying locality. And agent aware scheduling that knows a call belongs to a longer program. One customer's split test found it seven times faster with a lower error rate.
>
> Speaker info:
> - https://www.linkedin.com/in/byung-gon-chun
> - https://bgchun.github.io
>
> Timestamps:
> 0:00 - The team that invented continuous batching
> 2:06 - One task, two models, one bill
> 3:18 - The unit is the task, not the request
> 5:25 - Consecutive steps share a huge prefix
> 7:02 - Four pillars of an agentic inference cloud
> 9:19 - Cache aware routing versus a naive load balancer
> 10:04 - Agent aware optimization
> 11:00 - The same task, end to end, on two providers
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/Hvb2LfMH58c-youtube-b7ab90e92405dc50a41f
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 The team that invented continuous batching
- 02:06 One task, two models, one bill
- 03:18 The unit is the task, not the request
- 05:25 Consecutive steps share a huge prefix
- 07:02 Four pillars of an agentic inference cloud
- 09:19 Cache aware routing versus a naive load balancer
- 10:04 Agent aware optimization
- 11:00 The same task, end to end, on two providers

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 The team that invented continuous batching

**[00:13](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=13s)** Let's uh get started. Uh hi everyone. Thank you for coming. Uh this is the late afternoon in the last day.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-00-22.jpg]]

**[00:22](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=22s)** Um so I really appre appreciate it. I'm gone, founder and CEO of friendly AI. Today I want to talk about agentic inference. So I'll first walk through what changed uh why it matters and how we rebuilt the inference cloud for agents.

**[00:40](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=40s)** Before we go deeper let me briefly introduce friendly AI. Friendly AI is the frontier AI inference cloud for agents. So we run inference for agents at scale faster, cheaper and more reliably. We are born from a research team at S National University and those research roots still define us. We are the team that invented continuous batching.

**[01:06](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=66s)** The inference optimization that is now standard across the industry and our orca work inspired 3LM a widely used open source framework. Today we operate globally headquartered in San Francisco with a team in soul to scale frontier inference.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-01-24.jpg]]

**[01:25](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=85s)** As you know 2026 is a year agents go into massive production and it's driven by two trends coming together. First agents are going exponential. AI agents are driving explosive adoption across software operations and knowledge work. Second, open rate motors have reached the frontier and make agents economic.

**[01:51](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=111s)** They now rival closed frontier motors in capability, which means you can run frontier quality agents on open motors with much lower token cost.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-02-02.jpg]]

**[02:02](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=122s)** Let me make the openweight motor part concrete.

### 02:06 One task, two models, one bill

**[02:06](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=126s)** Open weight motors are now strong enough for these types of real agentic workflows. Here we gave the exact same task building a tower defense game with a coding agent to two models. On the left is GLM 5.2 an openw rate motor running on friendly AI. On the right is anthropics opus 4.8. The important point is not that the outputs are identical.

**[02:32](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=152s)** The point is that both complete the task at a level that is clearly usable for many agentic workflows. Open weight models have crossed the quality threshold

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-02-46.jpg]]

**[02:46](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=166s)** but the economics are very different for the same task. Opus 4.8 cost about a $150 GLM 5.2 unfriendly AI cost 27 cents about 5.6 times cheaper. So this is the promise I mentioned earlier. Open rate models give you frontier quality agents at a fraction of cost.

**[03:12](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=192s)** But motor cost is only one part of the story. To make agent actually fast and

### 03:18 The unit is the task, not the request

**[03:18](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=198s)** reliable, the inference stack itself has to change. So let's look at what actually happens inside an agentic workload.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-03-28.jpg]]

**[03:28](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=208s)** So first let's look at changes in the workload. In the past the dominant usage was chat. The basic unit was a request. A person asks a question, the model answers and the person reads it. Latency meant how fast did I get one response. Agents are different. The basic unit is a task. A task may involve many model cores, many tool cores and it may run autonomously for a while.

**[03:58](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=238s)** So the user does not really care about the latency of one individual request. The user cares about when the whole task is completed. That means we have to optimize for tasks, not just individual requests. Let's

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-04-16.jpg]]

**[04:16](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=256s)** look at agent workflows more closely. An agent really runs a session made up of tasks. Each task typically runs in a loop. First, it plans, which usually means an LLM call. Then, it acts maybe by calling a tool. Then it observes the result and adds the that back into the context and it repeats this until the task is done.

**[04:42](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=282s)** So we are constantly alternating between LLM inference and one or more nonLM tool executions. So there is a gap between LLM calls. An agent can also create sub agents and run them in parallel.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-05-00.jpg]]

**[05:01](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=301s)** Agent inputs also look very different from chat. The graph here shows the prompt and completion length distributions of our internal coding agent runs with GLM 5.2 which we use day-to-day. They are much longer. They grow as the task progresses since every observation gets appended back into the context.

### 05:25 Consecutive steps share a huge prefix

**[05:25](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=325s)** There's an important pattern here. Consecutive agent steps usually share a huge prefix. If we recomp compute the same prefix every time, we are burning a lot of compute on work we already did. So this is one of the biggest opportunities in agentic inference.

**[05:46](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=346s)** So how token hungry are agents? Now let's look at a long horizon task example like deep research. We ran explained the spec decoding framework in VLM using code with GLM 5.2 unfriendly AI. There are multiple stages and each stage is composed of sub agents which run multiple inferences and tool cores.

**[06:12](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=372s)** So it might run tens or even hundreds of inference steps sometimes over minutes or hours and the shared context keeps going the whole time. For the user what matters is not the latency of a single token or one core. What matters is when is my test completed.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-06-34.jpg]]

**[06:35](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=395s)** So agent inference is not just chat with more requests. It's a different problem. The context grows over time. Tour work is interled between model cores. The number of model cores depends on the input. So you can't really plan around a fixed request rate plan. And the real metric is end to end test latency, not a single request latency.

### 07:02 Four pillars of an agentic inference cloud

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-07-02.jpg]]

**[07:02](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=422s)** This is where friendly AI comes in. We rebuilt the frontier inference cloud specifically for agentic goal close around the challenges I just walked through and we set one goal optimize end to end test latency the task not just the request. So how do we do that? Let me show you the key engineering behind it.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-07-26.jpg]]

**[07:27](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=447s)** Here's the engineering map for how we think about it. We built the stack layer by layer around agent workflows. There are four big pillars I'm going to cover today. Prefix caching key value in short KB cache management, cash aware routing, agent aware optimization and of course underneath we need model layer optimization like sparse attention for long context techniques to reduce errors, fast corners, resilience serving and more.

**[08:02](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=482s)** In this talk, I'm going to focus on the four pillars.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-08-08.jpg]]

**[08:08](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=488s)** Let's start with prefix caching. Since Asian steps share a large prefix, we compute key value for that prefix once and cache it. Then on later steps, we reuse the cache key value and only process the new suffix. Reading from cache is much cheaper than recmp computing prefill. So this improves time to first token and reduces compute on every step.

**[08:33](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=513s)** And the longer the task runs in agents, the more valuable this becomes.

**[08:41](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=521s)** But caching only works if the KV cache actually fits and can move around efficiently. So we need strong KV cache management. We use frugal memory management to pack more active context onto each GPU memory. We use KB contigation to reduce the memory footprint. We you we use hierarchical caching across GPU memory, host memory and disks.

**[09:11](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=551s)** So we can go beyond GPU limits. And we also use distributed caching. So one prefix can be served

### 09:19 Cache aware routing versus a naive load balancer

**[09:19](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=559s)** across replicas, not just inside one instance.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-09-26.jpg]]

**[09:26](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=566s)** At global cluster scale, routing becomes really important. A knife load balancer may spread requests evenly across GPU clusters, but it can destroy cache locality. A cache aware router at a global scale does something smarter. It sends a request to part that already has the right prefix cached turning a cord prefill into one cache ship.

**[09:51](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=591s)** At the same time, it still has to balance load. So one part doesn't become a hot spot. In this example, the two requests of task A go to the same part one for cache

### 10:04 Agent aware optimization

**[10:04](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=604s)** locality.

**[10:07](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=607s)** The next piece is agent aware optimization. And this is the next fronture of agentic inference. Today, most systems schedule each LLM core as if it were independent. They don't really understand that this core is part of a longer agent program. But if the optimizer knows the agent level context, we can make better decisions.

**[10:34](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=634s)** For example, preempting the right work, speculatively prefilling context for an unlikely next step or making a better cache eviction decision based on agent level context. So the goal is to reduce ant latency not just make one call look fast.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-10-56.jpg]]

**[10:57](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=657s)** When we put all of this together,

### 11:00 The same task, end to end, on two providers

**[11:00](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=660s)** this is the payoff. We are using the same model GLM 5.2 with kilo code to

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-11-06.jpg]]

**[11:06](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=666s)** create a simple mobile game. We ran the same task with model APIs of friendly AI and another well-known

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-11-14.jpg]]

**[11:14](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=674s)** inference provider. As you can see, friendly completes the same task end to end

**[11:20](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=680s)** tox thanks to our Asenticentric cloud design.

**[11:27](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=687s)** So what does this unlock in practice? a stronger production agent stack. Take an agent you already like. Now plug in openweight frontier models like GLM 5.2, Minimax and Kimi served on friendly AI. The motor gives you frontier quality capability and better economics. Friendly AI gives you the speed, reliability and endtoend test performance needed in production.

**[11:57](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=717s)** That combination, quality, speed, reliability, and cost is what makes agents actually useful and economical in production.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-12-08.jpg]]

**[12:09](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=729s)** Friendly AI is currently powering teams in production from AI native startups to global enterprises. I'd like to highlight a couple here. Hilo is a hugely popular Asantic AI coding tool serving millions of users. LG is a global enterprise whose businesses range from electronics to healthcare to energy.

**[12:35](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=755s)** Very different companies, but they all need the same thing. Fast, reliable, cost effective agentic inference.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-12-44.jpg]]

**[12:45](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=765s)** This testimonial from our client Kilo says it all. Over the past year, Kilo Code has tested several inference providers hosting both open and closed models. In a split test of GLM5 usage compared against other thirdparty providers and direct usage from the model lab G.A.I., Friendly AI was consistently seven times faster with a significantly lower error rate.

**[13:13](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=793s)** Today, friendly AI is a core component of the killer stack.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-13-20.jpg]]

**[13:20](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=800s)** And you can consume this however fits your stack. Model API is the fastest way to start. Core frontier open weight models through our serless API. Dedicated endpoints give you your own isolated deployment with guaranteed SLAs's for production workloads. And BYOG bring your own GPU lets you run friendly inference on your own infrastructure. Same stack, three ways to deploy.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-13-50.jpg]]

**[13:49](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=829s)** To

**[13:50](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=830s)** wrap up, there are three things to remember. First, frontier open weight models make production agents economically scalable. Second, agents are not just chat with more cores. Agentic inference requires optimizing end to end task latency with the challenges I mentioned. Third, friendly AI is built as an inference cloud for that word.

**[14:16](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=856s)** Fast, reliable, cost effective agentic inference.

**[14:23](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=863s)** Thank you for attending my session. If you're building agents, give uh frontier openweight motors a try on friendly today. You can get started at friendly.ai in minutes. And uh thank you. I'll be around after the session. Um thank you. >> [applause] [music]
