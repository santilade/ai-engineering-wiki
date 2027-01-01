---
title: "How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp"
url: https://www.youtube.com/watch?v=nKjPBAw_N_0
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-09
captured: 2027-01-01
duration: 22:01
language: en
transcript_source: auto-captions
frames: 26
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Zach Lloyd, founder and CEO of Warp and former engineering lead on Google Docs, explains why companies are moving from engineers prompting agents on their laptops to sandboxed cloud software factories. He makes the case for treating your factory as infrastructure that's open, works with your existing tools and is defined in code. He demos Warp Factories: visibility into every agent run, LLM-judged scores, a self-improvement loop that proposes fixes to the factory itself, and benchmarks built from your own past tasks to compare cost and quality across models.
>
> Chapters:
> 0:00 Intro
> 1:12 From interactive prompting to automated development
> 2:21 Why local agents hit limits
> 3:08 What a cloud software factory is
> 4:03 Treat your factory as infrastructure
> 5:15 Own your data and compute
> 6:01 Measure on your own data
> 6:55 Product engineers and factory engineers
> 7:51 Demo: Warp Factories
> 10:33 Defining the factory in code
> 12:01 Scoring agent runs
> 13:21 The self-improvement loop
> 14:42 Benchmarks on your own tasks
> 17:15 The factory stack
> 17:57 Q&A
>
> Zach Lloyd
> https://www.warp.dev
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/nKjPBAw_N_0-build-software-factory-that-improves-itself
>
> ---

## Chapters

- 00:00 Intro
- 01:12 From interactive prompting to automated development
- 02:21 Why local agents hit limits
- 03:08 What a cloud software factory is
- 04:03 Treat your factory as infrastructure
- 05:15 Own your data and compute
- 06:01 Measure on your own data
- 06:55 Product engineers and factory engineers
- 07:51 Demo: Warp Factories
- 10:33 Defining the factory in code
- 12:01 Scoring agent runs
- 13:21 The self-improvement loop
- 14:42 Benchmarks on your own tasks
- 17:15 The factory stack
- 17:57 Q&A

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=12s)** >> So, I'm going to be talking today about software factories and uh specifically like an infrastructure approach to software factories. Um a little bit about me though before

**[00:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=24s)** we start. So, I'm Zach. Uh I've been an engineer for I've been for a long time at this point. I was

**[00:30](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=30s)** a principal engineer at Google. I used to lead engineering on the Google Doc Suite, helped scale that up to hundreds of millions and I think maybe now over a billion people who use it. Uh I'm currently the founder and CEO at Warp. Uh Warp is a company in the

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-00-44.jpg]]

**[00:44](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=44s)** agentic development space. Our current focus is on helping companies build their own internal software factories. So, we have a platform called Warp Factories which we do that with. We're also uh pretty well-known for Warp Terminal which is an agentic terminal. It's open source around 65,000 GitHub stars, almost a million active developers. Um our focus as a company has always been helping developers ship better software more quickly.

### 01:12 From interactive prompting to automated development

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-01-12.jpg]]

**[01:12](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=72s)** Just to set some context on where we're at uh in terms of agentic development. So, most companies that I speak with uh are at this like phase of what I think of as interactive prompting. And so, they've deployed tools like Cloud Code or Codex to their engineers. Uh engineers are working on their laptops. They are they might have a bunch of these going, but generally they're like interactively prompting agents to build features and fix bugs.

**[01:39](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=99s)** And where uh most companies I speak with want to get to is something that is more like automated development. So, the reason for that is really there's this um you know, they want to get to a world where they are deploying this transformational technology which is agents and LLMs to get the most possible business value at the lowest possible cost in a way that is governed and secure.

**[02:08](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=128s)** And they're running up against the limits of interactive agents, which are like you you're bottlenecked by a person running them. Um it's hard to control costs if everyone has their own setup, and it's hard to govern.

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-02-20.jpg]]

### 02:21 Why local agents hit limits

**[02:21](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=141s)** And so, just to double-click on that, I think for this audience, like local agents have this security problem where uh if there is a problem or a compromise of a local agent, then it's basically has the ability to take over whatever the user who's signed in on the their laptop is, and so that's not a good thing. Um local agents are also hard to govern. So, right now, we're in this situation where you know, everyone is kind of configuring their own MCPs, their own skills, their own tools, and it's like you can't see what's going on, you can't audit it.

**[02:52](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=172s)** And so, the solution uh to both these problems is to sand box your agents and move them to the cloud. And the product category that is emerging to support this uh

**[03:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=184s)** is what um you know, we call a cloud software factory. >> [snorts] >> And so,

### 03:08 What a cloud software factory is

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-03-08.jpg]]

**[03:08](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=188s)** this this term is kind of overloaded, but what it means to me is basically, every company is going to set up a loop in the cloud where um a combination of humans and agents do work. And so,

**[03:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=204s)** humans are responsible for putting work in, agents will do different parts of the software life cycle. So, triage, they'll work with the human on a spec, they'll do implementation, they will do computer use verification. And as a as a business, what you're going to want to do is set these up internally, define all the rules for how humans and agents [music] interact, and then get to a spot where you can really, really measure and improve over time.

**[03:54](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=234s)** Because getting this concept right is going to be the key driver to how your organization ships

**[04:00](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=240s)** software. Um it

### 04:03 Treat your factory as infrastructure

**[04:03](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=243s)** it warps like

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-04-04.jpg]]

**[04:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=244s)** our belief is that you should think of this as infrastructure. So, not as like a product or an AI teammate, but really like an infrastructure stack that you can build on top of and scale. And the key aspects of this are like it should be open, it should be adaptable, and you should think of your factories as something that you define in code. And so, by open I mean you want a uh factory model that can support different uh different models, whether it's open weight or frontier.

**[04:33](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=273s)** You want one that can support different harnesses. And the reason is just like the best models and harnesses are constantly changing. You want adaptable means like the factory should work with your existing infrastructure. And then finally, defining code means like your factory should be a thing uh that has like a strict definition. And that definition should include like what are the workflows? What are the skills?

**[04:58](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=298s)** What are the MCPs? Where do these run? And when you define it in code and version control it, then you get the ability to like test different versions of your factory. You get the ability for coding agents to update your factory. So, these are some key characteristics. Uh I'll say

### 05:15 Own your data and compute

**[05:15](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=315s)** another thing that I'm hearing from from businesses is like AI sovereignty matters. And so, the concept here is like as you think about factories, you should think about uh owning all the data that goes in and all the data that comes out as well. You should think about how do you have these agents running on your own infrastructure and own compute. Um, this is what most larger enterprises that we work with want.

**[05:41](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=341s)** How do you provide your own inference? And then finally, like I said, any model, any harness. And so, really preserve optionality and treat um treat these software factories as something that's very key to your business and that you want to, you know, mostly take ownership of the core ingredients of.

### 06:01 Measure on your own data

**[06:01](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=361s)** Um, another really important point here is like as you think about building your software factory, like if you were to look on Twitter on any given day, you would probably see different model. Like someone would say like pie is the best or someone say grok or like there's all these different things in the world around like what is best and you might even see benchmarks like sweet bench or terminal bench. But the world that you want to get to um as you automate more development is actually being measurement first on your own data.

**[06:31](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=391s)** And so you should

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-06-32.jpg]]

**[06:32](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=392s)** whatever factory model you approach have the ability to score meaning like eval how your coding agents are doing uh feed those scores into agents

**[06:42](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=402s)** that can improve your factory and then also create your own benchmarks. Meaning like be able to take all of your real coding agent tasks and try them against different models and measure how it goes.

### 06:55 Product engineers and factory engineers

**[06:55](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=415s)** So I'll also talk a little bit about like um how engineering

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-07-00.jpg]]

**[07:00](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=420s)** changes in this factory world. And [snorts] so the way that I I conceive of this and talk about it is you will still have engineers who are very much responsible for building useful things for your customers. And so they'll be be building the features, they'll be fixing bugs, they'll be doing product engineering. And they'll be doing it like through the factory. So they put work into the factory. But there's a second kind of engineering which I call factory engineering which is uh either uh your platform team or just your general engineers will have to get good at like trying to make the factory better.

**[07:36](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=456s)** So improving the skills setting the context, changing the model mix, all of these things are going to become more important as engineers are like building and improving the system that actually builds the software.

### 07:51 Demo: Warp Factories

**[07:51](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=471s)** So I'm going to I'm going to show what some of this looks like in practice

**[07:54](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=474s)** and again this is going to be in the context of our own product warp factories, but these general concepts I think will translate to however you're thinking about building your factories.

**[08:06](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=486s)** I'll try to leave a little bit of time questions at the end if I can. So,

**[08:12](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=492s)** I'm going to start with um the view of the factory that the factory engineer or the manager has. And so, this is like if you are someone who is trying to get better uh productivity across your team, you're going to want some view of like what is happening from a productivity standpoint? Like how automated is my factory?

**[08:38](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=518s)** Uh you're going to want a view of

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-08-40.jpg]]

**[08:40](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=520s)** um what's it what's the cycle time? So, like a DORA metric view. You're going to want a view of

**[08:46](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=526s)** uh spending. This might take a second to load. Um but basically, you want all of this data tracked.

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-08-52.jpg]]

**[08:52](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=532s)** And the way that you get these views is by having a system

**[08:59](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=539s)** where everything that your team is doing I don't know if you all can see this,

**[09:04](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=544s)** but everything that's happening on our team, and this is Warp's internal software development that I'm leaking here, but it's like I can see what I can see what every engineer on our team is doing, and I can see what all the automations that we're running are doing. And not just can I see them, like I can see all the artifacts that they're creating, but all of this is getting stored. And so, all of these

**[09:26](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=566s)** agent traces, you know, I I could actually go in I could see what this this one is doing. I could go in like see the actual conversation that someone is doing. But the important thing here is that um all of this data is getting stored.

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-09-40.jpg]]

**[09:40](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=580s)** And what your coding agents are doing is the raw material for improving that. And so, uh you might be wondering, well, how does how do engineers actually do this work? Like how are they putting stuff in? Um and the answer on this is that

**[09:54](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=594s)** they put it in through the tools that they're already using. So, on our team, they're using Slack uh to do a lot of the work. Um they put in uh agentic work through our task tracker, which we use Linear, but it could be Jira. They They

**[10:08](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=608s)** the same context whether they're uh responding to a GitHub PR comment. And so the the idea here is like the product engineers are using the tools that they're already using, but all the work goes into this centralized location where you get a centralized view and all of this stuff gets recorded over time.

**[10:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=624s)** By recording everything, just to go back to this

**[10:28](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=628s)** dashboard for a second. Actually, let me let me not do that for 1

### 10:33 Defining the factory in code

**[10:33](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=633s)** second. The other thing that's important here that I I talked about earlier is

**[10:36](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=636s)** like the factory workflow itself, defining it as code. And so this is our kind of like default factory workflow where think of it as like workflows

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-10-48.jpg]]

**[10:48](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=648s)** in, we have this orchestrator agent that will figure out, okay, should this next go to a triage step, should it go to a spec step, an implementation step, code review. The actual details of this need to be very very flexible. If you click into one of these, you can see like essentially you are providing

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-11-08.jpg]]

**[11:08](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=668s)** an agent definition. Uh which is like what are all the secrets, the MCPs, the agent prompt, the model, all this stuff. The The cool thing though that I would emphasize that however you're approaching this, you probably want to do is that there's an actual code repo that sits behind this where if you go and like look in that repo, you can see, like I said earlier, a definition of the entire factory at any given point in time.

**[11:36](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=696s)** And so that definition includes Think of it as like everything

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-11-40.jpg]]

**[11:40](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=700s)** that goes into the process of automating development. It's your It's your agent definitions, it's your automations, your benchmarks, it's where these agents run, the skills,

**[11:50](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=710s)** the webhooks, everything. So everything gets stored in in a repo that it allows for automation.

**[11:56](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=716s)** Um And I'll I'll I'll show a little more why that matters in a second.

### 12:01 Scoring agent runs

**[12:01](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=721s)** The other thing, just to return to this view for a second cuz I think it's interesting, you get these metrics around productivity and spend, but you also want to set up something where there are

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-12-12.jpg]]

**[12:12](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=732s)** like we call them scores. You could think of it as like online evals. And what what you're looking at here is basically we have a set of agents that are looking at all of these runs that are going through our system. So remember I go back here it's like you can see everything that everyone's doing on our team. You then have a scoring mechanism that goes and looks at those runs and sort of figures out by using LLM as a judge whether or not um those runs are good or not.

**[12:45](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=765s)** And so for instance we have a score

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-12-48.jpg]]

**[12:48](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=768s)** here that is looking for agents that are writing redundant tests which is a common failure mode with these coding agents. And so for the most part our our agents seem to be doing pretty well here. But if you look back in time you'll see there's some set

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-13-00.jpg]]

**[13:00](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=780s)** of them where an agent is deciding okay this was this thing wrote tests that didn't need to be written. And so every one of these failures is an opportunity

**[13:10](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=790s)** for improving how your system works. And so as you gather this information and you know you could go look at this as a person and grade it but it's much more efficient to have agents do it.

### 13:21 The self-improvement loop

**[13:21](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=801s)** As you gather this information you can then use it to feed what we call a self-improvement loop.

**[13:28](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=808s)** And so the idea behind a self-improvement loop is that agents will go and they'll look at all these failure modes. They'll aggregate them. They will look

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-13-38.jpg]]

**[13:38](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=818s)** for patterns. And then they will come up with ideas for how do you improve the underlying factory definition so that going forward you don't have this same failure mode. And so you know for instance I don't know I'm going to pick a random one here. Um

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-13-56.jpg]]

**[13:56](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=836s)** This is like read match more positive skills before implementing. The key thing here is like it's saying I saw this fail 37 times. And then it's saying okay we can actually um oops.

**[14:12](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=852s)** We can actually fix this um with a PR to the factory definition. So, this is

**[14:22](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=862s)** like closing the loop where the agent has identified a problem and it's suggesting

**[14:26](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=866s)** a change to actually drive a better result in the factory. So, this is like a a core concept

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-14-32.jpg]]

**[14:32](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=872s)** I think as you think of like how do you really improve development? It's it's about creating these

**[14:38](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=878s)** loops where agents can identify problems and then fix them.

### 14:42 Benchmarks on your own tasks

**[14:42](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=882s)** There's one more thing that I want to show and

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-14-44.jpg]]

**[14:44](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=884s)** then maybe I'll take a couple questions. Um, I mentioned early on like you can't really trust the public benchmarks [clears throat] as like a way of understanding how good a certain model or harness is going to be on your own workflows. And so, what you want to get to a point where you can do is basically take any past run. So, we can do this like with any anything that we've done in our system.

**[15:10](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=910s)** I could go into it here and I have the um, Sorry, I picked a bad example. I um,

**[15:20](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=920s)** Uh, maybe I'm picking a bad example. The The idea here is like you can basically take past runs. I don't know why I can't do this here and say okay, I

**[15:30](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=930s)** want to add this to a benchmark suite. And what this is doing is okay, this is like a representative thing that I did in my factory. They could be useful to measure by testing it with different model configurations. And so, think of like building up a a suite of like front-end tasks.

**[15:46](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=946s)** And the question that you're trying to answer is like what's the best model for me to use for front-end tasks? And like you might look on Twitter, but you might also just be like let me actually test. And so, what you can

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-15-58.jpg]]

**[15:58](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=958s)** do or should try to set up for your own system uh, and this is built into Warp Factory. So, I'll show it here is basically curate one of these benchmarks. And what what it does is it will replay

**[16:13](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=973s)** your real past coding agent tasks and then generate for you what looks like a basically a cost versus quality trade-off graph. And so,

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-16-24.jpg]]

**[16:24](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=984s)** this is something you'll see when uh you know, the public benchmarks come out, but this is on your own data. And so, in in this case, for example, like we could see GLM 53 flash uh was 93% correct on these tasks at a cost of $2. GPT 56 saw was like 95% correct, but it cost three times as much. And so, you can take this information and then build a model routing strategy that you have real confidence is not just a generic one, but for your actual code, your stack, is actually providing value.

**[17:01](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1021s)** And so, um this is like I I think a a good example of like closing the loop. And then, just to go back, I'm going to finish up here in a second. The

### 17:15 The factory stack

**[17:15](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1035s)** the sort of like way that we think about this is like at the bottom of your stack, it's defined in code. Think of a data layer, what's the data going in and out. Where do these agents run? You really want to sandbox them. You want inference that's flexible. You want a self-improvement layer that gives you something like benchmark scoring. You want orchestration so you can have multi-step workflows, and then you want access from all these existing tools.

**[17:42](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1062s)** And so, that's like the infrastructure that I think is going to look it's going to look something like this

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-17-48.jpg]]

**[17:48](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1068s)** um no matter how you approach this problem. Uh if you're interested in our approach, obviously we're we're we would love to talk to you, but let me pause

### 17:57 Q&A

**[17:57](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1077s)** there. Hopefully, this was interesting to folks, and I might have time for one question, I don't know, or I might have to go. Yes. >> What uh what advice do you have for testing and verification for the factory in general? >> Awesome question. So, the you know, one thing that could happen if you do this approach is you get like a pile up of PRs, right? And so, you want some way of like getting them through.

**[18:22](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1102s)** The big things that I advise are spec-driven development, so you could actually test um make sure that the changes are adherent to a spec. And the other thing is computer use verification, which I didn't show, but actually um you know, if you can have agents that verify or produce evidence from the user standpoint that the thing works, that can go a long way in terms of like lessening the code review burden. So those are the Those are the two things that I recommend.

**[18:50](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1130s)** Yes. >> So how do you plan um the budgets when we are starting a project? How do you plan this verification cost? >> Yeah, so the the way that we do this is like we give people the tools to measure like what's your cost per PR, and then what percent of the cost is going towards like scoring or benchmarking or stuff like that. Uh and then you can kind of extrapolate out, like are you willing to spend X amount on a project or whatever, but the key the key thing um like that I want people to leave with there's one idea is like really set up something that you can measure and improve.

**[19:26](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1166s)** And once you can truly measure in a closed-loop system, you can you can do all of these things in a way that's just never been possible before. Any other questions? >> Great question in the back. >> Yep. >> Go ahead. >> Can you talk a bit about your data curation process measure cost like that? >> Yeah, so so the question was around uh how do we do cost per PR?

**[19:52](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1192s)** So this is >> data curation. >> the the data curation. Um Are you So I just want to make sure we're talking about the same thing. So you're talking about like when I for the the benchmarking or for like our general >> Yeah, for the benchmarking. >> Okay, yeah. So the way that we we do this is like you can either build up

**[20:14](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1214s)** a benchmark set by hand, which a lot of people will do. They'll you know, and that's kind of what we recommend to start. Uh we will pick like for ours we pick like a set of sort of small medium hard tasks. Whatever you want to be representative. Or you can actually ask the factory to do it cuz the factory is aware of all the past sessions and so and everything is stored in code. So it's possible

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-20-38.jpg]]

**[20:38](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1238s)** to have the factory itself look at prior sessions and identify interesting ones for a benchmark set which is pretty cool. Yep. >> How is correctness evaluated on this chart? >> Yes, everything in this chart is driven by LLM as a judge which we we may I think another way of doing it is human grading which makes total sense. We just haven't added that yet so I would suggest that as well. But basically anything that is defined uh

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-21-06.jpg]]

**[21:06](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1266s)** in the system as a scorer so you define these scores which basically grade how well something is doing can be used as a benchmark evaluation criteria. Yep. >> Is this Warp platform is this source or is this only for enterprise? >> So it is is not

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-to-build-a-software-factory-that-improves-itself-zach-ll/00-21-26.jpg]]

**[21:26](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1286s)** open source. It's it's like very flexible and like like the idea is to make it open so you can bring any existing tools into it. It's not only for enterprise. Like this is for small teams and you can try it out on your personal project. It is best for teams though I will say

**[21:42](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=1302s)** because like if you're if you're an it's just overkill for an individual. Like you're probably going to want to use like your cloud code sub or something. But once you have a team of like maybe 10 or more engineers having a system like this is very valuable.
