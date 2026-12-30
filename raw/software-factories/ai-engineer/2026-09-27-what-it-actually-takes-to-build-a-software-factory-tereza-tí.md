---
title: "What It Actually Takes to Build a Software Factory — Tereza Tížková, Factory"
url: https://www.youtube.com/watch?v=vGCJ7diEtrw
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-27
captured: 2026-12-29
duration: 22:49
language: en
transcript_source: auto-captions
frames: 24
frames_dir: raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Everyone is talking about software factories, but few people are building one. Tereza Tížková of Factory, which runs software factories for enterprises like EY and Adobe, defines one as the whole software lifecycle run autonomously: collecting signals, prioritizing, building, validating and improving. It's not just a swarm of coding agents, because writing code is the easy part.
>
> She lays out three principles. Stay agnostic: fit how your team already works, and route between models automatically (Factory's conservative benchmark shows about 25% savings). Stay autonomous: Factory's Missions run for hours or even weeks, with a real customer example running 16. Worker agents run in sequence instead of a swarm, so each starts with fresh context, and validators check code they didn't write. One of those validators actually clicks through the app. Keep improving: a deferred context engine cuts token use by 50% or more, and an agent-readiness check keeps AI from making a messy codebase worse. She closes on what's left for humans: deciding what to build, not how.
>
> Speaker info:
> X/Twitter: @tereza_tizkova (https://x.com/tereza_tizkova)
> Website: https://www.terezatizkova.com
>
> Related links:
> Factory: https://factory.ai
>
> Timestamps:
> 0:00 Intro
> 0:45 What we'll cover
> 1:25 What a software factory is
> 2:05 Why it wasn't possible before
> 2:55 What a software factory is not
> 3:50 Three principles
> 5:10 Agnostic: fit how teams already work
> 5:45 Coinbase: lower spend without fewer tokens
> 6:45 Automatic model routing
> 7:35 About 25% savings
> 7:50 How the router works
> 8:40 Common routing questions
> 9:20 Caching
> 10:10 Autonomy and loops
> 10:40 Defining "done"
> 11:20 Long runs and cheating agents
> 12:05 Factory Missions
> 12:35 A real 16-hour mission
> 13:00 Workers in sequence, not swarms
> 13:40 Validators and the validation contract
> 14:05 A validator that clicks through the app
> 15:20 Always improving: the context problem
> 16:35 Deferred context: 50%+ fewer tokens
> 17:25 AI adoption is a power law
> 18:20 Agent readiness
> 19:20 Plugins and unwritten team knowledge
> 20:20 What happens to humans
> 21:30 Let agents take the annoying work
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/vGCJ7diEtrw-what-it-actually-takes-build-software-factory
>
> ---

## Chapters

- 00:00 Intro
- 00:45 What we'll cover
- 01:25 What a software factory is
- 02:05 Why it wasn't possible before
- 02:55 What a software factory is not
- 03:50 Three principles
- 05:10 Agnostic: fit how teams already work
- 05:45 Coinbase: lower spend without fewer tokens
- 06:45 Automatic model routing
- 07:35 About 25% savings
- 07:50 How the router works
- 08:40 Common routing questions
- 09:20 Caching
- 10:10 Autonomy and loops
- 10:40 Defining "done"
- 11:20 Long runs and cheating agents
- 12:05 Factory Missions
- 12:35 A real 16-hour mission
- 13:00 Workers in sequence, not swarms
- 13:40 Validators and the validation contract
- 14:05 A validator that clicks through the app
- 15:20 Always improving: the context problem
- 16:35 Deferred context: 50%+ fewer tokens
- 17:25 AI adoption is a power law
- 18:20 Agent readiness
- 19:20 Plugins and unwritten team knowledge
- 20:20 What happens to humans
- 21:30 Let agents take the annoying work

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1s)** [music]

**[00:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=36s)** Uh hi everyone. Hey what's up? I'm Teresa. Uh and today I will be talking about software factory. uh everyone is

### 00:45 What we'll cover

**[00:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=45s)** talking about software factory but only few people are actually building one and even fewer people know what it actually takes to build one and how to

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-00-54.jpg]]

**[00:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=54s)** define it. So I will be talking about what is a software factory, should I build your own or outsource it, what works in production already, what are the main challenges and how much is this all going to cost?

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-01-08.jpg]]

**[01:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=68s)** Uh my name is Theresa. I work at a company called factory.com and we've been building uh this concept of the software factory for quite a long time but finally uh the technology is catching up and it's possible to build this in production for enterprises like EY

### 01:25 What a software factory is

**[01:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=85s)** or Adobe uh I would define the software factory as the whole loop the whole life cycle of developing software with autonomy which doesn't mean just coding and generating code by that I mean collecting all the signals reacting to user feedback to logs, prioritizing what's important, then orchestrating it all, executing, validating, doing really good uh testing in production and then iterating on all this uh while also continuously improving in the process and gaining new knowledge and new skills.

**[01:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=118s)** So this is just our dashboard how our software factory looks if you if you look at it and it's catching the whole

### 02:05 Why it wasn't possible before

**[02:05](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=125s)** cycle there.

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-02-06.jpg]]

**[02:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=126s)** uh this is just some history and by history I mean 2023 in AI. So the software factory wasn't really possible before even though we always had this idea from the beginning of uh CH GPT lounge and others we had this idea of the continuous loop there was autog baby agi already with the concepts of iterating on the software but it didn't work before because the LMS were hallucinating there was problem with context length uh problem with the reasoning quality uh different problems like this or we were missing good environments where the agents can actually work in the isolation.

**[02:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=164s)** So all this kind of led to why the software factory is the paradigm that's starting to be popular now and actually useful.

### 02:55 What a software factory is not

**[02:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=175s)** I like to define things by what they are not. So I want to say software factory is not just coding agent and it's not even a swarm of coding agents even thousands of agents because generating code writing code that's the easy part compared to all the others. uh engineers don't even spend most of the time uh just writing code. The challenges are the rest of it. Uh so this is what I want to enhance and it's also not just some consultancy or just some abstract strategy that someone will try to sell you and to your organization.

**[03:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=208s)** Uh I think the approaches are of course different but we believe you should really rebuild your organization from ground up to be ready to become a software factory like you can't invite a consultancy and just throw something in the middle of your organization. You should really be mindful and rebuild it from scratch.

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-03-48.jpg]]

### 03:50 Three principles

**[03:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=230s)** uh this is the approach I like uh showing to building the software factory and I think it's similar to building the real team of humans because there is a lot of agents as I said they will be testing validating iterating and it all can end up as a big chaos uh so you need to be mindful and I would say the three important things is being agnostic in the software factory so being independent of LLM choices uh of how you already work as the organization then you need to be autonomous.

**[04:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=262s)** So you need to give the agents the right trusts and all this permissions and governance and you need to trust it to run really for a long time because the predictions are that agents will run even a year or more years without the human in the loop. Of course that sounds ambitious but for example our missions already our long runninging sessions already build uh things and run for weeks. So it's not that crazy. And third thing always improving. So same as human organization you need to onboard any new people in your team by giving them good uh code base understanding good structure documentation and also let them improve in the process and gain new knowledge and share it share it within the team.

**[05:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=304s)** So these are the three points and now

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-05-06.jpg]]

**[05:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=307s)** let's talk about the agnostic one. Uh

### 05:10 Agnostic: fit how teams already work

**[05:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=310s)** I think the important thing to point out if you are a builder and building different primitives of the software factory you need to be ready for how everyone is already working you need to work across environments like Slack, GitHub and connected to everything and you need to also allow people to already bring subscriptions they are using because there is every every time there is like new technology, new frontier models, uh new benchmarks and it's so difficult to catch up but also to predict what we'll be winning.

**[05:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=340s)** So it's best to be agnostic for

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-05-42.jpg]]

**[05:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=342s)** everyone. Uh then there's the

### 05:45 Coinbase: lower spend without fewer tokens

**[05:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=345s)** topic of being agnostic to models. Uh this is a topic of a lot of discussions recently and this chart is from this chart is from CEO of Coinbase uh who tweeted about how they started uh started saving money in their organ or organization on AI but without reducing the token spend. So the black line is how much they spent on tokens. They continue growing and token maxing but they stopped spending so much money.

**[06:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=373s)** Uh how they did it uh different tricks like different default default models for people. So stop pushing people to use only the frontier as a default. Then caching of course uh to stop preferring the stuff every time. And then no limits on spending but just needing to see the results if you spend a lot. And the last thing that's really important topic is routing.

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-06-36.jpg]]

**[06:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=396s)** So smart routing between LLMs and just a token optimizing between uh the LMS instead of just spending so much tokens.

### 06:45 Automatic model routing

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-06-46.jpg]]

**[06:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=406s)** Uh we built uh a thing in factory called uh automatic model routing and there's been a lot of questions around it but what it does is it automatically routes between different models in your process. The important thing is it decides first what model is most optimal and then uh it can switch to different model if it's failing the task or in case of any troubles but it usually doesn't happen and important thing is it doesn't just help uh spend money.

**[07:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=438s)** It also helps with reliability or with speed because open source models are often faster and uh if one LM provider fails you can just switch to another one automatically. So it really does more things than just saving the money. This uh is our benchmark which is

### 07:35 About 25% savings

**[07:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=455s)** very conservative. I prefer conservative benchmarks but I think the direction is clear. You can save for example 25% but even more probably.

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-07-46.jpg]]

**[07:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=466s)** Uh how the routing works uh there are four parts. First

### 07:50 How the router works

**[07:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=470s)** you just assign the task and you don't really need to do anything but as an organization you can for example give different permissions and different default models to different people which is very useful like marketing or sales or engineers can both uh have different default models and then you have the classification which is the important part. This is the magic of the routing. You need to really uh look at the structure of the prompt of the uh code base of how difficult the task is, what tools are being used, all these factors and make a classification of difficulty of the task.

**[08:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=504s)** Uh after that you basically do a threshold of what is enough to accomplish the task and you choose the cheapest model above the threshold. So cheapest model that is predicted to accomplish your task and then you go.

### 08:40 Common routing questions

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-08-40.jpg]]

**[08:41](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=521s)** Okay. So when we launched this we got a lot of questions like does it actually work? What if uh the model mis routes? Uh is it slower? Is it more expensive actually? What if the model can't accomplish the task or what if it needs to upgrade? And how do you handle caching? So I think these are all valid questions and that's why it's so difficult to build a good router like you need to basically classify it very well and the challenge is to not not to need to switch too often but even if you're switching in the middle of the task to difficult to more difficult model you still overall are faster probably because it's still worth

### 09:20 Caching

**[09:21](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=561s)** uh this is just some overview of caching uh lot of questions we got on

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-09-26.jpg]]

**[09:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=566s)** this was also So how do we handle caching? Do we do discounts for users? Uh because LLM LLM labs of course save a lot of money by caching and skipping all the context prefill all the time. Uh open models can do this as well. I think people sometimes forget this and you can just host open models as well uh on dedicated compute and you can take the same advantage of the caching.

**[09:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=591s)** Uh so I want to enhance uh the final price for users. is just a pricing decision. It's not a technical challenge because everyone can do caching. It's just what price you pass on the users and what deals you make with the API providers. So this is uh being agnostic

### 10:10 Autonomy and loops

**[10:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=610s)** and now the autonomy which is the core of the software factory. Uh everyone is

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-10-16.jpg]]

**[10:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=616s)** talking about loops. Uh loops I think have been here the whole time already in different context. They are just now leveling up and moving to the context of agents. You probably heard about the Ralph loop and specifying the tasks and splitting to subtasks for agents. Uh this is a known concept and uh the question is not the loop itself but the question is

### 10:40 Defining "done"

**[10:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=640s)** how how you define what it means to be done in the loop. This is one example from my colleague

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-10-46.jpg]]

**[10:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=646s)** uh he he made a loop uh of agents building 3D printing of our logo. uh I think here you can see what is the challenge of the loops because uh before in programming loops had clear criteria of what it means to be done while now the criteria become open-ended because a lot of the tasks are very nondeterministic it's basically open world you can do even real stuff like printing something and it's really difficult to define how do you verify that the loop was done that the task was accomplished so that's the difficult part

### 11:20 Long runs and cheating agents

**[11:19](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=679s)** uh

**[11:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=680s)** yeah they just need to be verifiable This I call the scary chart. It basically shows that the tasks and how long they run autonomously with agents have been increasing. But still it's not that reliable. Even if you can run for a very long time, it doesn't mean that it will be reliable in production and you still probably need to need to iterate on it and uh provide feedback. So it's still not solved and there are problems like cheating.

**[11:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=706s)** For example, if you write the what it means to be done in the wrong way, the agent can try to pass your tests but not really like not really verify what you need to do and accomplish but instead try to solve just passing your test. So cheating by that

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-12-02.jpg]]

**[12:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=723s)** uh we have something called factory missions

### 12:05 Factory Missions

**[12:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=726s)** and this is like long longunning sessions of the agents. We just call it missions because we send the agent to the mission and uh the missions work in the loop and iterating on task until it's done and they can do it even for weeks and uh the main agent is orchestrator and then it's uh assigns work to workers agents and then validators who review the task. So this is one example uh real mission from our customers that run 16 hours and just

### 12:35 A real 16-hour mission

**[12:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=755s)** just to see how important is the validation as well. it takes even 40% of the whole process. Uh to summarize, the orchestrator just decides and writes the conditions what it needs to be done. Then it gives it to the agents called workers. The agents work on it. And what is interesting or worth noting is that they work in a sequence. So they don't work in a swarm or parallel. The agents work in sequence and everyone

### 13:00 Workers in sequence, not swarms

**[13:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=780s)** accomplishes something and passes it to the next one. uh we actually found that if you do this you end up with more fresh context and kind of fresh head. Same with when with humans have like other colleagues verifying their code. So similar thing we just let the agents pass to the next one. But still every worker of the sequence can have parallel agents doing smaller tasks. So I don't know researching on the web or building files during that.

**[13:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=807s)** So they are in sequence and everyone has sub agents as well. and validators they review the output and provide feedback and send it back to the beginning. Uh important thing

### 13:40 Validators and the validation contract

**[13:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=820s)** is uh the validators judge code that they didn't write. Uh there's something from the orchestrator agent called validation contract uh that's written before any

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-13-50.jpg]]

**[13:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=830s)** code is done. And first type is scrutiny validator. Second is user testing validator. The scrutiny is the one who really verifies how the codebase looks. the liners types tests it's really rigorous check of the code but

### 14:05 A validator that clicks through the app

**[14:05](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=845s)** the second I think is really interesting is user testing validator and that's the one who is really in the arena trying the things so it doesn't care how it was made it just goes it works in its virtual computer and it clicks on the stuff and really checks if everything works I've seen one engineer migrating uh code bases with droid with our agent and uh it really needed the agent in the end to click through the stuff because with other products it just created created the product but it didn't work and was wasn't interactive.

**[14:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=879s)** It was just a dummy result. So our agent that really clicked on the stuff uh allowed to check that it's actually working and not just looking good in the code. I think this is one cool thing that was also allowed by the progress in computer use and the persistent environments virtual machines for agents which also wasn't here before or wasn't that great but now it's really great so it's allowing to go in the arena as an agent.

**[15:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=907s)** Uh this is just one example of real mission from

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-15-10.jpg]]

**[15:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=910s)** our users. I I like to just learn what users are building and get feedback and this is just uh how it can look in your dashboard. And this is how I

### 15:20 Always improving: the context problem

**[15:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=920s)** visualize the missions. What

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-15-22.jpg]]

**[15:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=922s)** is interesting is that it's just a loop with smaller loops because every of the agents are running in loops as well, but overall it's like one big loop. Okay, maybe this is a bit weird, but I just like that it's all loops with smaller loops.

**[15:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=939s)** Uh, okay. And the third part, always improving, always learning. Uh there is this elephant in the room context with agents. A lot of questions which are valid are like how do you navigate the context blo because you work on

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-15-54.jpg]]

**[15:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=954s)** these long missions in the software factory and how do you actually keep the context clean and that's very valid because enterprises especially they use hundreds tools they use Figma, notion, Gmail, drive, slack like hundreds tools on average. So all these have specification in the code. all these have schema and parameters and log descriptions. So, uh it can cause agent to really bloat with that and pick wrong tools if there are two tools that sound similar or to actually lose context because they fill up the the context window and need to compress.

**[16:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=988s)** So, this is really dangerous. Uh for this we have something within the software factory called

### 16:35 Deferred context: 50%+ fewer tokens

**[16:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=995s)** uh deferred context engine and we build it such that we just progressively disclose what's in the context and what tools to use. So we basically have a surprise

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-16-46.jpg]]

**[16:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1006s)** tools uh that help later only if they are actually needed. So it first just has short list of the tools and uh only a short descriptions and when it's needed actually in the code uh they can call the tool and fully load it. So important thing is nothing is actually removed it's just hidden and not reachable until needed. So it's just for later and important thing is it actually saves a lot of tokens uh at scale once you use more and more tools.

**[17:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1035s)** uh the more actually you save it really scales and you can save 50% of tokens or more.

**[17:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1042s)** Okay. Uh another thing which is tricky and

### 17:25 AI adoption is a power law

**[17:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1045s)** was surprising for me for the first time is that when adopting AI you either succeed big or you can fail big the same way it's a bit of power law. So if your codebase is not ready, if you don't have structured codebase and all important things, then adopting or turning into software factory can actually make you end up worse and make your code degrading. And uh there is a big and growing gap in productivity between those who just adopted AI versus those who actually thought about it

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-17-56.jpg]]

**[17:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1076s)** a bit more. Uh there is another data from Stanford about yeah without structured uh code base and being ready and documenting well the AI can make your code worse and I think if you are engineers you probably can agree that sometimes AI really makes a mess and this can really compound more and more and it's difficult to go back.

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-18-18.jpg]]

**[18:19](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1099s)** uh we have something

### 18:20 Agent readiness

**[18:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1100s)** as a part of the software factory uh we have something called agent readiness and it's a framework I don't like the word framework but uh take it as a hygiene check of your codebase and things you should do because there is actually nice correlation between how your codebase is looking and all the details there and how good you're going to adopt the AI and end up productive instead of uh with a messy code base. So there are things like how how reproducible is your developer environment or if you have written good tests if you have all things well documented what's the style of your code all the tests and llinters uh everything that you would do also to keep codebased screen.

**[19:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1141s)** So these factors actually show to be very useful and we have our bigger customers actually go through this agent readiness framework and do all checks and then they can follow up with recommended actions uh how to fix that. Uh I think one more thing about

### 19:20 Plugins and unwritten team knowledge

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-19-20.jpg]]

**[19:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1160s)** the context and the continuous learning in the software factory is the most of the time when working with AI or at least from my experience is that you keep repeating to agents how how do you want the things done and you feel like the agent doesn't really get you and I think this is again nice parallel with human organizations and teams because when you join a new company there are a lot of rules that are not really codified anywhere like you just learn and observe how things are done and there are a lot of things between the lines that you can't really learn anywhere else than just observing.

**[19:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1195s)** I think this is big challenge for agents as well and one thing we launched for that is plugins which are like packaged reusable skills and context and the things behind the scenes that you can really codify or auto which is automatically updating our documentations and uh yeah and um reviewing and documenting what you have. So

### 20:20 What happens to humans

**[20:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1220s)** the question is what will happen to us humans if we build software factory like this? Uh will humans

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-20-26.jpg]]

**[20:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1226s)** just lose jobs and go to permanent underclass?

**[20:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1230s)** I think they will not. And uh I want to be positive. So I'm thinking of this parallel of humans just moving up uh levels up to the uh to the cooler tasks than before. I think we actually had before the same same experience of us as humans abstracting some levels up and we actually started ourselves as human computers. We actually were the computers doing all the most detailed stuff at the beginning.

**[20:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1259s)** Then we had programming languages codifying some of it, abstracting and then coding agents. So outsourcing some of it but uh still being in the loop very closely uh and very monitoring everything. And now we are moving kind of up to software factories where we manage these agents as I said orchestrator agents and workers and validators and all these teams structured teams of agents that work really continuously in the loop and we just monitor and decide what to build.

### 21:30 Let agents take the annoying work

**[21:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1289s)** Uh

**[21:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1290s)** so I want to really end this positively. We should be as humans deciding what to build in the software not how to build it. uh because that's up for the agents and by this uh continuous cycle of autonomous software I think we can actually achieve that.

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-21-48.jpg]]

**[21:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1308s)** Uh this is one warning chart or if someone thinks AI will take the cool cool stuff from us. I believe actually it will take the annoying stuff and in enterprises and organizations you already spend a lot on alignments on the meetings as I mentioned basically the thing behind between the lines that you really need you need to get context from everyone share your status sync on the things on meetings so all these things could be actually outsourced to your software factory and you could be just talking about the cool stuff

**[22:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1340s)** okay so this is it thank you so much go touch some grass and let your agents uh built for you. Thank you. [applause] [music] >> [music]
