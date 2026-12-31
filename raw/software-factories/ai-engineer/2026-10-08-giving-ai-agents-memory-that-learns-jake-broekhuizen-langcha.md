---
title: "Giving AI Agents Memory That Learns — Jake Broekhuizen, LangChain"
url: https://www.youtube.com/watch?v=KGFyOtl5ktI
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-08
captured: 2026-12-31
duration: 16:38
language: en
transcript_source: auto-captions
frames: 7
frames_dir: raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Most teams are great at watching what their agents did. Far fewer turn that into lessons for the next run.
>
> Jake Broekhuizen from LangChain's Labs team explains how to give agents memory that actually changes their behavior. Using a real financial services agent whose tone kept slipping from advisory to pushy, he shows why traces and logs are only evidence: they become memory only when a lesson turns into durable context the agent reads next time. He breaks memory into semantic, episodic and procedural types, separates working memory from long-term memory, and walks through the read-write cycle: read context, run, filter the evidence for signal, and write it back. He shows how LangSmith and Context Hub capture, analyze and update that context, and shares three hard-won lessons about what to keep, caching, and when a human should review changes.
>
> In this talk:
> • Why observability alone doesn't make an agent improve
> • Semantic, episodic and procedural memory, and which one moves behavior most
> • The read-write cycle: run, filter evidence for signal, update context
> • Lessons: most traces stay history, watch caching, review procedural changes
>
> SPEAKER
> Jake Broekhuizen, LangChain Labs
> LinkedIn: https://www.linkedin.com/in/jake-broekhuizen/
>
> LINKS
> LangChain Labs: https://www.langchain.com/blog/introducing-langchain-labs
> LangChain on X: https://x.com/LangChain
>
> CHAPTERS
> 0:00 Intro
> 0:37 Agents that improve every run
> 1:02 Example: a finance agent's tone slips
> 2:42 Observing isn't learning
> 3:07 Traces are everywhere
> 4:02 From logs to signal
> 4:22 What memory really is
> 4:47 Semantic, episodic and procedural memory
> 5:42 Procedural memory drives behavior
> 6:22 Working vs long-term memory
> 8:12 The read-write cycle
> 9:27 Deciding what's worth keeping
> 10:22 Capture, analyze, update
> 10:52 LangSmith and Context Hub
> 12:02 The finance agent, fixed
> 13:17 Lesson 1: most traces stay history
> 13:42 Lesson 2: caching and the hot path
> 14:47 Lesson 3: human review for key rules
> 15:27 Wrap-up
>
> Recorded at the AI Engineer World's Fair 2026 in San Francisco.
> Subscribe for more talks from the engineers building with AI.
>
> AI Engineer: https://ai.engineer
> YouTube: https://www.youtube.com/@aiDotEngineer
> X: https://x.com/aiDotEngineer
> LinkedIn: https://www.linkedin.com/company/aidotengineer/
>
> #AgentMemory #LangChain #AIEngineer

## Chapters

- 00:00 Intro
- 00:37 Agents that improve every run
- 01:02 Example: a finance agent's tone slips
- 02:42 Observing isn't learning
- 03:07 Traces are everywhere
- 04:02 From logs to signal
- 04:22 What memory really is
- 04:47 Semantic, episodic and procedural memory
- 05:42 Procedural memory drives behavior
- 06:22 Working vs long-term memory
- 08:12 The read-write cycle
- 09:27 Deciding what's worth keeping
- 10:22 Capture, analyze, update
- 10:52 LangSmith and Context Hub
- 12:02 The finance agent, fixed
- 13:17 Lesson 1: most traces stay history
- 13:42 Lesson 2: caching and the hot path
- 14:47 Lesson 3: human review for key rules
- 15:27 Wrap-up

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=1s)** [music] >> Testing. Awesome. Good morning everybody. Uh I know it's the last day of the conference, so super excited to have you here.

**[00:22](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=22s)** Hopefully hopefully I can keep you engaged for the next uh 15 to 18 minutes or so. My name's Jake and I lead our labs team here at LangChain. And today I want to talk to you about a topic that I have uh been speaking a lot about with with our team

### 00:37 Agents that improve every run

**[00:37](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=37s)** and and with a lot of teams that I speak with who are building agents, and that's how to give your agents memory. Whether you're building a coding agent, a support agent, a uh a research agent, most teams arrive at the general same instinct that it should get better from one run to the next. So, let me give you an example to hold onto for the rest of this talk today. Recently my my the the labs team at LangChain

### 01:02 Example: a finance agent's tone slips

**[01:02](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=62s)** have been working with a company in the financial services sector who's building a uh spending, budgeting, and non-investment advice agent. Given the highly regulated nature of the financial

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-01-14.jpg]]

**[01:14](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=74s)** services sector, obviously you would imagine that it would need to follow some strict tone guidelines. And so, the way that it speaks and and the and its vocabulary and the way that it interacts with different users is obviously the the tell on whether or not it's following and abiding by the correct tone. It will derive the way that it generates this tone from the context and from the memories and from the references that it has to its rules and policies.

**[01:42](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=102s)** And you can imagine in some contexts, and actually in some contexts that we experience, its tone would slip. And so, it would move from being advisory and helpful to actually pointed and directive, saying things like users in your similar situation would generally set a cap and it would actually say, "Oh, well, actually it looks like you need to cancel some subscriptions and move some money into savings." The company that we're working with thought that this is a violation of tone and there were similar instances of this, too.

**[02:09](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=129s)** And so, to correct that, the review process is manual. You have to have someone understand the traces and understand where its tone slipped, make those changes to the context that it needs to reference when it's giving its tone, and then make sure that there are no regressions, as well. Obviously, that that doesn't scale, or rather it's challenging to scale. And so, the system should be or or the system around the agent should be a place where it can continuously learn and benefit from its interactions and its experiences.

**[02:38](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=158s)** And that's the version of memory that I want to talk about today.

### 02:42 Observing isn't learning

**[02:43](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=163s)** To get there, I want to start with a tension that I think a lot of teams have run into. I think all of us here today, the reason why we're at this conference is we're curious, we're building agents. I think we've gotten very good at observing them, but observing them and then turning those observations and those agent experiences into lessons for future runs are obviously very different things.

**[03:03](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=183s)** And so, that's where memory And so,

### 03:07 Traces are everywhere

**[03:07](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=187s)** that's where memory comes into play. Agents are producing more signal and more traces than ever before. And this is going to be something that's obviously that will obviously increase as more agents are built. That's fantastic for us because every run produces a trace and that trace is stored somewhere. That's incredibly useful. It means that we can understand the tools that were called, the reasoning that the agent made as it was on its way to making its decision, the artifacts that it referenced.

**[03:34](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=214s)** Observability is obviously a critical foundation for building very reliable very reliable agents. But I think the challenge really is after the trace is stored or after the log or after the transcript of what the agent did is stored. If the future context that that agent references never changes, then a misguided skill or instruction will mean that the agent The mistake that the agent makes today will still persist in future runs.

### 04:02 From logs to signal

**[04:01](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=241s)** The goal

**[04:02](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=242s)** or the system that we want to work towards is where a trace stops just being a log and becomes a source of signal. Memory. Agents that are observable tell you what happened. Agents that are adaptive are able to change are able

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-04-16.jpg]]

**[04:16](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=256s)** to change and guide themselves on the following runs. So, I've mentioned memory. I think it will really help to

### 04:22 What memory really is

**[04:22](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=262s)** sort of define what I mean when I say memory. It's the durable context that an agent references that will guide future runs. A trace, a transcript, or a log is evidence of what happened. It only becomes memory when that lesson is converted into durable context the agent can reference on future runs. Now, you'll see six things on this

### 04:47 Semantic, episodic and procedural memory

**[04:47](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=287s)** slide behind me. Facts, preferences, patterns, previous examples, skills, and instructions. I think that it's helpful to group them into three distinct buckets, a taxonomy that we borrow from cognitive science, and actually that applies a lot when we're talking about agents that are language-based. First, there's what the agent knows. This is often referred to as semantic memory. This includes things like the facts and the preferences that guide the way that it responds.

**[05:19](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=319s)** Oops. Then there's the Then there's what the agent has experienced. This is the episodic memory. This is the learned patterns that it's seen, past interactions, and examples. And finally, there's how the agent should behave. This is also known as procedural memory. And that's the instructions, the skills that you're all probably very familiar with, and the rules that guide how

### 05:42 Procedural memory drives behavior

**[05:42](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=342s)** it should how it should behave. Procedural memory is where actually most of the visible gains come from. So, in that financial assistance that I the example that I gave at the beginning, tone changes that we wanted to to promote to the agent and and make it follow came in the form of updating its procedural memory. We weren't giving it a new fact or we weren't telling it not to use a bad word. We were giving it a rule to follow as it engages with its users.

**[06:09](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=369s)** That's the procedural memory

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-06-10.jpg]]

**[06:10](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=370s)** that guides our agent. Another distinction that that I want to make and I think this is very important when thinking about the general agent agent memory paradigm is

### 06:22 Working vs long-term memory

**[06:22](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=382s)** the separation between working memory or short-term memory and long-term memory. Working memory is what the agent is referencing in its current run. So, these might be things like intermediate scratch pads. It might be tool results. It might be the files retrieved as part of its operation. Everything that it needs to do to perform its current job. Long-term memory is what exists typically in some data structure or some store somewhere else that has instructions and skills and things that it needs to reference as part of future turns and and continuous behavior.

**[06:58](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=418s)** Different agent harnesses will leverage and inject long-term memory in different ways, whether you're building your own SDK or or using a variety of different popular agent frameworks. Some inject it directly into the prompt. Some will use tools to retrieve that. Some will Some will pull it directly from a store. Some load it through files or some change the run time state. The The implementation can vary, but the distinction is really important.

**[07:24](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=444s)** Some of the memory or some of the context that an agent references is temporary while some of it is durable and long-term and is useful to guide future runs. And I think that distinction is really important when we think about traces and logs and artifacts that the agent produces as it runs. A trace isn't just a record of the final output. It's a record of how our working memory changed over the course of the run.

**[07:50](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=470s)** Some part of that should stay as history. Some part of that should become durable long-term context.

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-07-58.jpg]]

**[08:00](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=480s)** And so that's what gives Oh, that's what lends itself to this really helpful mental model that I have or that I and and the team at LangChain and generally I think is is a very useful way

### 08:12 The read-write cycle

**[08:12](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=492s)** to sort of think about the relationship between working or short-term memory and long-term memory. It's a read-write cycle. And so you might have heard of sleep-time compute or dreaming. Those terms refer to the way that memory is updated or pulled from long-term into short-term whilst the agent is doing work or actually in some cases whilst the agent is also not doing work. That's the sleep-time compute. If we start somewhere at the beginning of an agent run, it needs to read relevant context from long-term memory into its short-term memory.

**[08:43](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=523s)** So this is anything This is anything important for the current run that it has It might be skills, it might be instructions. You've probably seen progressive disclosure with agents that actually pull in the relevant skills for a certain task. That's that phase moving from long-term memory into short-term memory. Then when the agent runs, it produces a trace. This evidence is really important to us because now we can understand how it retrieves context, the the tool calls that it made or the decisions or the sub-agents or anything that's part of its working job.

**[09:16](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=556s)** As I mentioned, most evidence should stay as history. If we turned everything that was from a If we turned all of that evidence into long-term memory, then it would make the agent struggle and it would make it harder to reason over future tasks. And so

### 09:27 Deciding what's worth keeping

**[09:27](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=567s)** what I think is really interesting is the filter step. How do you decide How do you decide what is useful signal and what should become durable long-term context and how do you decide what should stay as history. Once you've made that decision and we'll get into that in a moment. Once you've made that decision, that is that signal is then written back into durable long-term context. So, in the case of our financial assistant, that was be measured and not pointed or not directive, so that it can update the way that it behaves on future turns.

**[09:58](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=598s)** And that's the core loop. Memory informs the run. The run makes the evidence. We filter that evidence to make signal, and then we use that signal to update memory. If you can build that flywheel,

**[10:10](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=610s)** then we trend towards a place where we can build very reliable and very powerful powerful agents that just feel like they get better with time. And so, once we have that mental model, I think, you know, an even more simple way to break this down

### 10:22 Capture, analyze, update

**[10:22](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=622s)** or to to abstract this away is is capturing what happened, analyzing what might matter, and then updating the context so that future runs can use this. The implementations around how different how how different people building different frameworks are still evolving, but this three-part shape is a really useful starting point.

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-10-42.jpg]]

**[10:44](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=644s)** One implementation of this, and I won't I won't claim it's the only implementation, but just as just a kind of like put some concrete structure to what I'm talking

### 10:52 LangSmith and Context Hub

**[10:52](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=652s)** about is the way that we do this with LangSmith. The capture step, to be able to understand and see the trajectory and the things that the agent did, is where our observability comes in. You're able to see the tool calls. You're you're able to see the way that the agents called sub-agents. You're you're able to see the context that was retrieved. The analyze step in the middle is something new that I'm really excited about, but basically, it is that intelligent process that's doing the background analysis and doing the background work to extract signal from traces based on the things that matter to you, and then promoting that signal to the memory store or the point of reference that the agent will use for future runs, and that is LangSmith's context hub.

**[11:32](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=692s)** So, you can imagine now if there is a place where this analysis can be done, signal can be in track extracted, a remote store where you can now go and update what's in that so that the agent can pull that down the next time it runs. That is what LangChain's context hub does. And the abstract loop it maps cleanly. You capture the experience, you extract the signal, and then you store that durable context for future runs.

**[11:58](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=718s)** To kind of put that in some more detail and and also

### 12:02 The finance agent, fixed

**[12:02](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=722s)** to frame it in the in the the context of the financial assistant that I was speaking about at the beginning and and sort of the way that we we built this loop. When that agent runs, its context is loaded from the context hub and so that might include its instructions, its skills, relevant markdown files that matter to it, policies, and rules. When it functions or when we invoke that agent, then the a trace is produced that shows us the the uh failed tool calls or user corrections or in this case it flagged where our tone strayed from what we wanted it to be.

**[12:34](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=754s)** Engine then looks for patterns and then identifies where different static skill markdown files that are based in context hub need to be changed or promoted, and it'll make that change. And then the next time our agent runs, we're able to actually go and and understand and see that its tone changes when it interacts with engages with users.

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-12-56.jpg]]

**[12:59](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=779s)** So, some things that I and my team have currently uh or kind of always think about when when designing memory and and this should also as well ideally guide the the way that you design and build some of these abstractions is that agents produce so much we call it exhaust or we call it kind of like feedback. Not everything

### 13:17 Lesson 1: most traces stay history

**[13:17](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=797s)** should become a memory update. And actually the devil is in the details around what should become one as as we've sort of discussed over the course of this presentation. It's understanding and deciding what matters to you. You know, most trace data actually should stay as history as referencable history. Some some might become data sets to do offline evaluations and things like that. A small a small segment of that or or subset should end up becoming

### 13:42 Lesson 2: caching and the hot path

**[13:42](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=822s)** what changes your agent's memory. Now, this second one is sort of like a gotcha that I I ran into a lot and I think that you sort of tread the fine line of trying to build a system that's optimized, but then also one that has a memory store or updates available to it in the hot path. And what I found was uh for particularly for long-running background agents, right? Imagine if you have an agent that's running over long time horizons and you make some memory updates in the beginning of its operation, but because of the run time state and because of the way that it's accessing memory, you don't actually access that or that's not available to it for future runs.

**[14:16](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=856s)** And so, you know, understanding what you can cache, what you can't cache to be able to make sure that memory updates are available for future runs, very important uh and sort of I was I was banging my head on a wall for a while while while I was trying to sort of understand why my behavior wasn't changing and I needed to recognize and think about that second principle. And then the third one as well. I think that uh open core and uh you know, Hermes agent and and a lot of agents that are uh becoming widely popular that sort of do this self-update process,

### 14:47 Lesson 3: human review for key rules

**[14:47](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=887s)** right? I think that it's another really important consideration of like what do you make self-updateable as opposed to what do you make something that needs human review? And so, if we're talking about procedural memory with instructions and policies and tone guidelines, those are probably going to drive about 75% of the behavior of my agent. And so, that actually probably should have some level of human in the loop and human interaction. You should have somewhere to surface it. The changes that you make to the parts of the agent's memory that are procedural before actually committing those and and putting those in the in the in the agent's sort of like hot reload path.

**[15:21](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=921s)** So, protecting important behavior with the is, I guess, another really important third third kind of like level

### 15:27 Wrap-up

**[15:27](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=927s)** to this that I find really important. So, I'm going to come back to this initial refrain. The next run should be better. Memory allows us to do this. The word memory is thrown around a lot. I think in the context of building agents and working with harnesses and working with like providing context to your agent, memory really does give us the ability to do this. And it's more than just a place to store information. It's how experience becomes context.

**[15:54](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=954s)** And then that context is how our next runs get the chance

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-15-58.jpg]]

**[15:58](https://www.youtube.com/watch?v=KGFyOtl5ktI&t=958s)** to improve. If you're curious about an actual implementation of this, by the way, that QR code has a video of me walking through how I built an agent that does exactly what I've just described. Uh hopefully that'll kind of like make it tangible and and will sort of connect some of those dots. Uh and if you want to have any further discussions about this, please come and see me. We're at booth Eugene 19. Uh I'd love to
