---
title: "What it takes to set intelligence free — Fabian Hedin, CTO, Lovable"
url: https://www.youtube.com/watch?v=pZWPq_ZAmM4
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-19
captured: 2027-01-01
duration: 22:25
language: en
transcript_source: auto-captions
frames: 22
frames_dir: raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova
marks: 0
line: product
generator: video2raw
---

## Description

> Lovable nearly failed after building a sophisticated multi agent framework, Fabian Hedin says. At CODE Summit 2026, its CTO explains what changed: durable agent runtimes, Git inspired histories and forkable computers that support long running coding agents. Sandbox checkpointing, copy on write memory, a Rust rewrite of Vite and verification feedback loops connect reliable software generation to product and business outcomes.
>
> Speaker info:
> - https://x.com/FabianHedin
> - https://www.linkedin.com/in/fabian-hedin-2377b0144
> - https://github.com/lovablelabs/oj
>
> Timestamps:
> 0:00 - Why Lovable's first agent framework failed
> 3:52 - Building products and business outcomes
> 7:48 - Removing the limits on agent runtime
> 8:51 - Inboxes and agent communication
> 10:06 - Git inspired histories and agent forks
> 11:10 - Separating prompts from task history
> 13:03 - Stateless workers and uninterrupted deployments
> 14:30 - Checkpointing computers and fast resume
> 16:16 - Forking sandboxes and copy on write memory
> 18:02 - Rewriting Vite in Rust
> 19:13 - Inner verification and feedback loops
> 20:07 - Product feedback and business metrics
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/pZWPq_ZAmM4-what-it-takes-set-intelligence-free
>
> ---

## Chapters

- 00:00 Why Lovable's first agent framework failed
- 03:52 Building products and business outcomes
- 07:48 Removing the limits on agent runtime
- 08:51 Inboxes and agent communication
- 10:06 Git inspired histories and agent forks
- 11:10 Separating prompts from task history
- 13:03 Stateless workers and uninterrupted deployments
- 14:30 Checkpointing computers and fast resume
- 16:16 Forking sandboxes and copy on write memory
- 18:02 Rewriting Vite in Rust
- 19:13 Inner verification and feedback loops
- 20:07 Product feedback and business metrics

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Why Lovable's first agent framework failed

**[00:01](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=12s)** >> Welcome everyone. Glad to be here. I'm Fabian, co-founder and CTO of Lovable. And we spent the last few years or so building a platform to let anyone create software and then operate that and deploy that software. And the the topic of today is what it takes to set intelligence free. And really for us this takes us back to when we when we started three years ago.

**[00:42](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=42s)** And I have to say I have a bit of a complicated relationship with agents. And I'll tell you why. We almost failed as a company because we thought back in 2023 that hey, we these agents are the future, so let's build

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-01-00.jpg]]

**[01:00](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=60s)** for them now. I think they we kind of turned out to be true that they were the future, but we were definitely wrong on the now piece in 2023. So this was back in kind of GPT-4 days. And at

**[01:14](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=74s)** the at that time the intelligence was simply not there to have more of these kind of complex agentic systems. But now it is, right? Now now the intelligence is actually at a place where where you can really build out more complicated systems around them. And

**[01:30](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=90s)** so I'll give you kind of a quick background story here of of our journey in in working with intelligence or or these LLMs. And so back in

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-01-44.jpg]]

**[01:44](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=104s)** 2023 we built the first version of our product. We called it GPT Engineer back then. And really the UI was very similar to what it is today where you kind of have a chat and in this preview. But the AI at that point was quite simple. We just had a prompt and a one LLM call per user message. Very simple. It worked fine. But you could kind of build one page apps and and simpler applications with this.

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-02-12.jpg]]

**[02:11](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=131s)** And then

**[02:12](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=132s)** we thought, okay, this intelligence is going to keep on evolving, so we have to be ready for for it as it evolves. And so we thought, let's go out and build this agentic framework. And so we we went and we built this very sophisticated, dare I say, beautiful framework for for agents to work. And we had kind of this one main agent that would talk to the user, and that agent would spawn other agents, like an implementation agent here in the example.

**[02:40](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=160s)** And each agent could have a speciality. This agent would kind of specialize in the first generation of an app, and then you would have like a front-end agent and a back-end agent. And they would all talk to each other, send messages back and forth. And we thought, oh, this is beautiful, and there was papers around this and how well this could work. And in the end it it didn't work at all. We just made the product worse. We we definitely failed [clears throat] [laughter] on this one.

**[03:07](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=187s)** But luckily,

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-03-08.jpg]]

**[03:08](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=188s)** before we ran out of money, we figured out like, hey, let's go back to a simpler system again. So in late 24 we went back to a much simpler system where it was a bit of a shame where we had like some some smaller LLMs doing some knowledge retrieval and then really just one main LLM kind of writing to the user and and writing the code in the same message. And this worked great. It was very responsive for for users in the UI, and it was reliable, and users were kind of in it and in iterating with with the model.

**[03:39](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=219s)** And so close that down.

**[03:42](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=222s)** But now it's time again. We're back. We're so back. Agents this time, they work. And we're running them in production over a billion

### 03:52 Building products and business outcomes

**[03:52](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=232s)** tokens per minute on on on these systems that I'm going to talk about. But first, just looking at, okay, what

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-04-00.jpg]]

**[04:00](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=240s)** is actually lovable? So uh if you simplify the UI, and this was same back in 2023 as it is today, uh to the left we have a chat where humans come in and they kind of describe their their intents to to build or whatever they want to do, and to the right you have a preview, uh which is the output or or the outcomes of of what you're building. Um and this back in 2023 you could do simpler things with, right?

**[04:26](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=266s)** But now we've really seen working at this layer of abstraction you're able to build very complex things, right? And I think we've even seen uh a lot of tooling meant for for developers for example moving to this type of interface where you're not really looking at the code every day and so on and you're getting kind of abstracted and working on on be architecture or looking at some kind of output of of what you're doing. And um this is something that we've always believed in and it's been kind of a core thesis behind Lovable that you won't have to care about the code in in the same way uh that you had had to do before.

**[05:03](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=303s)** And I think today we're kind of in this almost a bit in between I think in the industry where you know some people might say oh you don't have to care about code at all and some people might have different opinions um um I of course like growing up coding and these things you get a bit attached, uh but in the end what matters

**[05:20](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=320s)** is is actually not the code. Um sorry I thought we removed that last part but what what matters is is the outcomes, right? Um

**[05:30](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=330s)** and so um the outcomes what is that? Well for for our users the outcomes is um creating a business and monetizing and creating value for for others in in in some type of way. And I'll kind of quickly go over um what we build as a platform to to enable this before I go in kind of on the uh on the technical side of this talk. So if you if you look at Lovable the

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-05-56.jpg]]

**[05:56](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=356s)** first thing that that you can say about the platform is that we have this agent and like any other agent it can do quite arbitrary things and it's quite specialized at at building software and it has access to a browser so it can verify what it's building and it connects to to GitHub and you know it writes code that and you can do whatever you want with that code. So so that's kind of your basic coding coding agent.

**[06:22](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=382s)** And the the other pieces of the platform is is kind of cloud and and business piece of the platform. And so the cloud part of the platform is is about just giving kind of these hosting primitives just seamlessly to to this agent. And so we we built out databases of authentication, storage, all the types of backend compute and security scanners and like backups and logs for all of these things and all of it can be inspected by by the agent.

**[06:49](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=409s)** And this just makes it seamless to to build things. you don't have to kind of go to different services to set this together. We just kind of provide you these primitives. So that's still around building software and hosting this, right? But then the last piece is around these business capabilities where again the output of what our users are doing on Lovable, we don't see that output as code. The output is is a product or or a business.

**[07:15](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=435s)** And if you want to succeed as a business, you need to do more things than just write code, right? And so we we we we help our users with receiving payments, sending emails, optimizing SEO, doing ads on on Google and Meta, and kind of analyzing what is happening with the product through through analytics and you can look at kind of conversions and and optimize these sort of things. And the agent is in the loop in all of this, right?

**[07:41](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=461s)** So that's kind of our capability offering, you could say. And again, the core

### 07:48 Removing the limits on agent runtime

**[07:48](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=468s)** part of this is an agent that all of these capabilities are built for.

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-07-52.jpg]]

**[07:52](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=472s)** And at some point in Lovable's history, we used to limit our agents to work for only 30 minutes because we thought they weren't reliable to to work for a longer amount of time. But now we've changed this to really be without any any sort of bound in terms of the length an agent can work. And so you can imagine agents working for for 10 hours plus. Um, and so I'll I'll go into some of the things that we've done in our architecture to to enable

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-08-20.jpg]]

**[08:20](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=500s)** this. And so the first piece is really around the agent runtime itself and how how we enable that to to run for a longer amount of time. And the second piece is the computer where each of these agents are actually doing their work, running a dev server, and actually verifying what it's doing. And so so the last piece then is the verification itself where if you want an agent to to work for a long amount of time, you need to make sure that you have these feedback loops in place so that it's not kind of going off in in in the

### 08:51 Inboxes and agent communication

**[08:51](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=531s)** wrong direction. Um, and so

**[08:54](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=534s)** if we start by looking at the agent runtime itself, you can imagine that you have really three different sources that can interact with an agent. So it can be yourself kind of prompting this or a human. It could be other agents and it could also be just a system on on a schedule waking up. And the way we chose to architect this is that for for each agent we have a separate inbox where any of these sources would kind of send in messages.

**[09:24](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=564s)** And so you might have a message here like what's the status. And you can imagine you have this agent and this agent is kind of an always on agent that that might be working, right? And so you can imagine it has done like three actions here, a request, a tool call, and it got some some result. And then at this point the agent is ready to actually receive messages. So since anyone can drop a message into this inbox, the agent then can copy that itself

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-09-50.jpg]]

**[09:50](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=590s)** into its own what we call a trajectory. Basically it's a task history. And this is the type of interaction that I think you're familiar with if if you're using agents overall. So that's kind of the the first design principle behind this agent runtime.

### 10:06 Git inspired histories and agent forks

**[10:06](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=606s)** I'll go through a few more here. And so um the the trajectory in which the

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-10-12.jpg]]

**[10:12](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=612s)** the agent is working in, which is kind of the history of what has happened so far, um and really the basis for any sort of of memory for for for the agent, right? Um and we designed this trajectory with really Git as inspiration. And so the trajectory, what is it? It's an append-only log where each event points towards a parent, the previous event.

**[10:37](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=637s)** Um and because of this, you get a nice capability just like in Git where you can fork things, right? So you can have two events pointing to the same parent, which essentially creates a fork. Um and because of that, you can kind of spin up parallel agents at at any point of time in the history without having to duplicate all of the kind of the shared history. Um and semantically, it's a bit unclear what would happen if you merge this.

**[11:05](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=665s)** So unlike Git, we cannot merge agent directories, but we can kind of spawn them

### 11:10 Separating prompts from task history

**[11:10](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=670s)** out, right? And these agents can can talk to each other. Um the other thing

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-11-14.jpg]]

**[11:14](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=674s)** that we made sure to design for is that this agent trajectory, it includes kind of the full history and everything that happens with the agent. And so every tool call, a bunch of other things happening on the platform, if a tool call like failed or succeeded, um a bunch of things that might not be fully relevant for a prompt. But then what we've done is make sure that we have this append-only log.

**[11:39](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=699s)** And and from that, we can actually build a prompt that we would feed into into the actual LLM. And you might ask, why why why would you want to do this? Well, one one reason is that when you build a prompt, you if you have a long history, you probably want to do some sort of compaction and you want to summarize part of that history in in the earlier steps, for example. But this summarization would differ. For example, if you use different models with different context lengths, you would probably think differently about when you should summarize and not.

**[12:11](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=731s)** And so by separating the the prompt from the actual task history, we're able to render prompts for for any type of model or or any type of task that that we can kind of find the best and optimal prompt for. So to show this event history in in progress, we have this debug tool here.

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-12-30.jpg]]

**[12:30](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=750s)** So here it's just recording of me dragging this slider in our UI and you can see on the right that the UI is kind of updating as I'm as I'm dragging this along and you have 156 events here and one each of those is an event in this event history. And you can see how how the UI can render kind of any point in history and this is just showcasing that at any point in time we have full control of of say the UI or or anything else happening on the this platform thanks to this history kind of detailing everything that has happened.

### 13:03 Stateless workers and uninterrupted deployments

**[13:04](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=784s)** Then the last piece I'll go over here on the on the on the runtime itself is that the

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-13-10.jpg]]

**[13:10](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=790s)** process that is running these agents, they're separate from from the actual task history. And so the process is almost entirely stateless in that between each each call, each tool call, each turn, it will actually just persist into the task history. And so you can have a process come and go. And and then the question is why why do we care about this? Well, at Labbable this system we deploy to it 700 times per day.

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-13-40.jpg]]

**[13:39](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=819s)** So that's about

**[13:40](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=820s)** once every two minutes. And you can imagine if you have a agent working for for 10 hours, you want to not disrupt that agent when it's working, right? This this agent is doing something for for a customer. But at the same time we want to make sure that this agent is running on the latest deploy. And it might be a new feature or something like that, but it might also be like a security vulnerability in in the Linux kernel. And it's like okay, we need to update this ASAP.

**[14:07](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=847s)** And and so to do that thanks to this separation between the actual history and and the processes, we can actually make sure that we have one one agent that is working on one task, but we can have different processes taking up and actually doing the compute behind that work. So so this task can keep on working while we have different deploys

### 14:30 Checkpointing computers and fast resume

**[14:30](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=870s)** working on it, be it for 10 hours or or even longer, right? So that's the agent runtime. The second

**[14:38](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=878s)** piece of of this platform, right, is the is the computer. So this is where the work is actually happening. And we've been through a lot of iterations and a lot of vendors kind of working with providing these sandboxes for for the computer for for the agent to work in. And we've landed in in the system that we've worked really hard now to develop, which is

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-15-00.jpg]]

**[15:01](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=901s)** checkpointing a computer. And so you can imagine you come to you start a new project. We have this common what we call a golden checkpoint, which contains the OS and the system services. It has common tools installed and a dev server that is ready to start. And this checkpoint it includes everything on disk, memory, and also running processes. And and so when you start a new project, you get all of that for free.

**[15:27](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=927s)** And all of that is copied over in about 230 milliseconds. And so once you start a project, you you might have some specific code and and some dependencies within that project. And that is also checkpointed as you go. And and so each time the the agent is running and it finishes

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-15-48.jpg]]

**[15:48](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=948s)** a turn, we will actually save a checkpoint of that computer. And and from that we're able to again like very quickly subsecond spin that computer up whenever you need it. That means we can save on on resources by kind of spinning this down if you leave for say 10 minutes or or so and come back, we can just spin it up extremely quickly so you don't even notice this. And even kind of requests in transit will will not even be dropped in in this setup.

### 16:16 Forking sandboxes and copy on write memory

**[16:16](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=976s)** The other thing we can do thanks to this checkpointing

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-16-20.jpg]]

**[16:20](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=980s)** is that just like the trajectory itself in the aided runtime, we can also fork the computer. And when we do this, we have for example we have a feature in in level that is called drafts where you kind of work in different environments of what you're doing and and to support that we need to fork the computer that you're working in. And here we have kind of the example of doing two at the same time and you can imagine doing hundreds of these, right?

**[16:50](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1010s)** And so

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-16-52.jpg]]

**[16:52](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1012s)** we've we've had to do some optimizations to make this feasible to to actually run. So one of these optimizations is copy on write on the RAM itself. And so creating one of these forks of our computer is is basically free in terms of of the RAM that it's using. But as soon as you start writing in in a process to to RAM, we will kind of copy that page over and only then will you start having to allocate new memory.

**[17:21](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1041s)** And and there's another optimization here also which is that

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-17-24.jpg]]

**[17:24](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1044s)** each of these sandboxes they require a few hundreds of megabytes of memory. But and that would take a few seconds to stream in if you have it in like cold object storage and then it has to go to disk and then then into memory of this this VM. But thanks to being able to stream the memory, we can actually boot up the the machine before all of the memory is is actually ready on it.

**[17:51](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1071s)** So the the memory the OS uses comes first and then like some processes and so on will will start to work as soon as the memory gets here. And this also shapes off some some extra startup time.

### 18:02 Rewriting Vite in Rust

**[18:02](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1082s)** And then we started asking ourselves, how can we make this even more efficient and even more

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-18-06.jpg]]

**[18:06](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1086s)** faster for our users? And so you might be familiar with V8. This is great dev server that most of the meta frameworks out there in the JavaScript ecosystem is using. And so we we took that and we forked it and we rewrote it in in Rust. And that made our code starts two times faster, and we went from getting this preview from 40 seconds to three seconds. And the main kind of thing that we made faster is that V2 uses Node.js, and we're able to like drop that dependency of V itself and just have this Rust binary.

**[18:35](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1115s)** So that made the memory footprint be 6.5 times less in these machines. And by taking control of the applications that we're running in these computers, we're also able to control kind of how we write

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-18-48.jpg]]

**[18:48](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1128s)** to memory. And so when we control how we write to memory, we're even more optimizing, if you remember back to the kind of the copy-on-write solution when we're drafting different different computers. And so we're able to run this extremely efficiently so that we can run lots and lots of agents in in parallel and kind of have agents explore different solutions to solving a bug or improving the performance of of your applications

### 19:13 Inner verification and feedback loops

**[19:13](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1153s)** and and so on. And so this has been fun. [laughter] But the last piece now

**[19:20](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1160s)** is is about verification. And of course this kind of computer and this dev service a big piece of being able to verify what an agent is doing. And if you look at verification, you can think of these feedback loops, right? That the agent needs to get information. It took an action.

**[19:36](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1176s)** Was this a good action or was it a bad action? And you can think of it as this inner loop and this outer loop. So this inner loop is during the turn of the agent. And you have kind of obvious things such as like the is the build working? Do we have lint errors or type errors in the code that we're running? And then you can check for runtime errors in in the preview that you're running. You can also have within this computer a headless browser where the agent can go in and kind of explore the the web app it's it's building or whatever it's building, right?

**[20:05](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1205s)** And and a bunch of other

### 20:07 Product feedback and business metrics

**[20:07](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1207s)** things that we're using to help verify within the turn of an agent. But then you also have this outer loop which is kind of between each turn. And a turn you can think of like when the agent is yielding to you as a user. And

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-20-20.jpg]]

**[20:20](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1220s)** between each turn you might get some info on on the product itself from production from your users, right? And so you can look at how your visitors are behavior behaving, what users are telling you online. You can do automatic A B tests and actually see change some copy and see if it's improving conversion and so on. And then you can also take these business metrics and remember this goes back to kind of the capabilities I showed you. By having control over these things we can make sure that we can optimize how the agent is is getting this outer feedback loop so we can make sure that if you're running payments we can actually track those transactions and conversions and make sure that the agent can actually help you optimize not only the the code, right?

**[21:02](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1262s)** But the business strategy around around your product. And so those are really

**[21:10](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1270s)** the the three things that that we've been working for and we'll continue to kind of build out these these capabilities and these architecture around really orchestrating these LLMs into into agents. And so this agentic system that we're building it's running billions of tokens per minute and these computers, right? We can spawn up with each agent and we can have multiple agents use one computer and now we're kind of back to this quite beautiful setup where you have agents talking to agents and they're orchestrating and and this time it's it's actually working and it's working at scale thanks to some of these optimizations.

**[21:50](https://www.youtube.com/watch?v=pZWPq_ZAmM4&t=1310s)** And so if you're curious to try this out you can head to lab.dev and you'll you'll see our preview spinning up and so on but you'll get a very simple and a nice interface and you won't have to care about all of this stuff. Thank you so much. It's been pleasure and yeah hope you hope you learned something. Thanks so much.

