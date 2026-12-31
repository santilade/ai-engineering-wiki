---
title: "Don't Trust Your AI Agents. Test Them Like a Scientist — Stephanie Jarmak, Omni Analytics"
url: https://www.youtube.com/watch?v=A3FL_zTQKU0
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-23
captured: 2026-12-30
duration: 17:11
language: en
transcript_source: auto-captions
frames: 13
frames_dir: raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan
marks: 0
line: evals
generator: video2raw
---

## Description

> Stephanie Jarmak, a former astronomer who now builds evals at Omni Analytics after building a large coding benchmark at Sourcegraph, argues that most agent evaluations are easy to misread. She shows how swapping only the harness moved results by 30%, why public benchmarks are for shortlisting rather than decisions, and how to design your own evals like an experiment: realistic tasks, repeated runs, full traces and a measurement that matches what you care about. She also covers quality gates that actually stop work, the human review bottleneck, agent records you can't trust, and why production is the final test.
>
> Chapters:
> - 00:00 Intro
> - 01:11 When the agent ignores your tool
> - 02:47 The harness changes the results
> - 03:51 Public benchmarks vs. your own evals
> - 05:34 Designing evals like a scientist
> - 07:05 Trace the whole pipeline
> - 08:50 Choose what you measure
> - 09:48 Quality gates that actually stop work
> - 11:20 The human review bottleneck
> - 12:20 When the agent's record can't be trusted
> - 13:21 Production is truth
> - 15:05 When to escalate to a human
>
> Stephanie Jarmak, Omni Analytics: https://omni.co
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Intro
- 01:11 When the agent ignores your tool
- 02:47 The harness changes the results
- 03:51 Public benchmarks vs. your own evals
- 05:34 Designing evals like a scientist
- 07:05 Trace the whole pipeline
- 08:50 Choose what you measure
- 09:48 Quality gates that actually stop work
- 11:20 The human review bottleneck
- 12:20 When the agent's record can't be trusted
- 13:21 Production is truth
- 15:05 When to escalate to a human

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=12s)** My name is Stephanie Jarmak. I am an AI engineer as of a couple weeks ago at Omni Analytics where we have a platform that has like a governance semantic layer to have a shared understanding of business data using our beloved agent Bloopy. Before that I spent a year at Sourcegraph where I was a solutions engineer for Amp, a coding agent, and then I moved into some sort of amorphous type role where I was largely doing their evaluation platform.

**[00:43](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=43s)** I built a very large public benchmark called Code Scale Bench to understand how agents are working across very complex code bases. And then prior to that I was an astronomer. So I come from this from a research scientist sort of point of view where I relentlessly question everything, hence the title of Lies, Damned Lies, and Evals. It says how to trust your agents, but I think largely this talk is mainly about how to not trust your agents.

### 01:11 When the agent ignores your tool

**[01:11](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=71s)** So

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-01-12.jpg]]

**[01:12](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=72s)** here's one example of a run I had done back at Sourcegraph when I was testing out their code search MCP tool. This is just to show all of the different sort of numbers that you can have after you run a certain evaluation. The what I was trying to do was figure out hey, why isn't this coding agent actually using the tool that I'm trying to get it to use? And so, you know, it ran. I have all the traces and everything, and then I, you know, looked at some of the primary sort of metrics that you're looking at when you evaluate the overall effectiveness of a tool.

**[01:45](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=105s)** And it showed we basically what I had done was I changed the initial prompt given to the agent, and then I ran it cuz I wanted it to use the tool. And what I saw was okay, uh, it was 28% cheaper. That's That's interesting. Um, but, you know, that shouldn't really change any of my decisions around what I'm actually trying what I'm interested in measuring and understanding in changes to um, the actual harness and setup, uh, because it still didn't use the tool.

**[02:13](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=133s)** Right? So, you need to be able to understand like what it is you're actually trying setting this up. The The 28% um, is maybe an interesting avenue to go explore, okay, we have some level of like experimental space to be figuring out what's the variance and what's going on with the with the cost measurements. Um, but we still weren't like seeing it actually use a tool

**[02:36](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=156s)** um, that it was supposed to, and, uh, basically we had this whole like, um, indication that it was receiving certain information and then just trusting that that information wasn't there,

### 02:47 The harness changes the results

**[02:47](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=167s)** and that was purely because it didn't use that tool. And I also want to talk a bit

**[02:52](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=172s)** about the impact of the harness itself. Um, so, here's an example, and this was from a third-party source where they had 63 or so tasks, um, on Turbo Bench 4, which is a pretty popular, widely used, um,

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-03-06.jpg]]

**[03:06](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=186s)** benchmark for coding agents. And they, you know, you have like, let's say you're trying to pick which model you're going to, um, put into your harness. Um, so, here's a comparison they did they did they did with, um, Opus 5 then and Astra, and they saw that, you know, with Open Hands, which is one of the open harnesses, um, Opus 5 beat it out. But then, when they swapped the just the harness, um, itself, then they saw that Astra did a a much better job, right? So, it was like 30-plus percent sort of difference difference in the, um, effectiveness of these configurations.

**[03:37](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=217s)** So, the takeaway here is you want to be actually evaluating the closest like configuration that you can that's going to reflect the the work and the environment that you're going to be measuring because there are so many different variables involved,

### 03:51 Public benchmarks vs. your own evals

**[03:51](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=231s)** and, you know, you might be uh, you know, might see all these um, benchmarks and whatnot and see the the fancy results, but it might not do what you expect it to do within your actual environment.

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-04-02.jpg]]

**[04:02](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=242s)** Um, which leads a bit into when I kind of disambiguate and expand a little bit more on how to interpret um like public benchmarks versus what is an evaluation. So, an evaluation is you're making measurements to make a decision about your product or process and those changes. And the the public benchmarks as they exist um are really primarily helpful for you to have a broader understanding of like the larger landscape and get a short list of what you might be exploring within your own organization or your own sort of tooling.

**[04:36](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=276s)** Um, but you don't want to necessarily over index too much on what some of those results are because of the spiky nature of all of the training of these different models and things like that. So, you know, if you are a law firm, you don't want to necessarily be looking at like the terminal bench results unless of course you are looking at incorporating coding agents with your devs, right? So, you want to make sure that the configurations reflecting your actual environments.

**[05:02](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=302s)** Um, and then the you can also like think of benchmarks really as just a um standardized sort of reference set for comparison. So, you have these public benchmarks, but then you can also set up benchmarks within your organization to use as like setting them up as reflective of actual workloads as possible and just have this sort of iterative flywheel process where you are increasingly sort of hill climbing to to optimize for your for your configurations.

### 05:34 Designing evals like a scientist

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-05-34.jpg]]

**[05:33](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=333s)** And

**[05:34](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=334s)** you want to approach this to the best of your ability as a as a scientist kind of when like once you sort of short list what your various configurations might be, you want to look at what are the different variables we're going to think about changing um so that we're actually going to be like that the results will reflect what our system is, right? So you can think of workload coverage. So you want to pick tasks that are going to actually be reflective and you could cluster them into different families and things like that.

**[06:01](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=361s)** Like when I was making the coding benchmark, um didn't want to just like the reason I built out a whole different one was because at the time it was largely like STB bench was just bug uh fixing, but there's a whole other different swath of tasks that are relevant to developers across the software development life cycle. And the way that you integrate different tooling into those different like workloads is going to potentially be different. So like a model might be more effective at code understanding than it is at actually fixing a bug, for example.

**[06:30](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=390s)** And then you want to try to see, okay, how many like different runs do I want to do um because as we all know, these systems are non-deterministic and so you might see some level of variation um across run to run. Um and then as I had shown before with like that different configuration of the model and the harness, you want to think about how is how are the different sort of um combinations of potential changes going to have these um interaction type effects, right?

**[06:58](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=418s)** And how how is that going to potentially be um influencing downstream effects?

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-07-04.jpg]]

### 07:05 Trace the whole pipeline

**[07:05](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=425s)** And you also want to be able to gather as much observability data as possible. So, you know, retain all of your traces and everything. Um so this sort of goes back to one of my the first examples when I was trying to figure out like what is happening, why why is it not um calling this tool. So first, you know, you want to sort of break it down into what is the sort of entire uh context available to the to the agent.

**[07:31](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=451s)** So it was that tool even available, right? Cuz if it wasn't, then you okay, you stop there and you you fix that um particular, you know, scenario. And then you see was it called, um etc. or like what what were the values returned so you like basically keep going along the the pipeline of available um, information. Um, and

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-07-52.jpg]]

**[07:52](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=472s)** I this one um, the like so as you're going along that pipeline let's say uh, I do this improvement, right? For this uh, tool it finally uses the much better tool. Um, but then the actual like outcome that you care about at the end of the task, like that still doesn't change, right? So there are scenarios too where you can have this beautiful tool that you're like really optimizing for, um, but then the agent the configuration or or or whatnot for whatever reason which then is your job to go in and and figure out and fix, um, it's not leveraging, um, that information.

**[08:25](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=505s)** So you want to keep all of these different um, things in mind like the non-use and the failed attempts, um, and everything, um, when you're trying to basically be a detective in understanding what is actually going on, um, in your system. And

**[08:42](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=522s)** uh, you also want to uh, really control what the measurement is that you're making. Um, so

### 08:50 Choose what you measure

**[08:50](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=530s)** in this example, um, when I was doing the uh, tests of um, the comparisons of different sort of uh, search tools, right? I was interested in optimizing for like a better basically like an F1 score balancing for precision in addition to recall. Um, so in this example it was with like grep, right? So Claude or whatever were going out and basically pulling in the entire kitchen sink. Um, so in this example Claude went out and got like 295 files returned when it only really needed six.

**[09:21](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=561s)** So, you know, if I was somebody who in this uh, scenario was like, "Okay, all I really care about is that it pulls in any possibly relevant piece of information." Then maybe a recall of one is sufficient, but in my scenario I was interested in optimizing for a completely different um, type of value. Um

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-09-38.jpg]]

**[09:38](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=578s)** so this is relevant to for when you're looking at those like single number scores and public benchmarks, like what was the actual validator measuring and why did they consider that to be important?

### 09:48 Quality gates that actually stop work

**[09:48](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=588s)** Um cuz what what you might want is going to be dependent entirely like on your business needs. And um

**[09:56](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=596s)** there's like a interesting sort of overlap that kind of happens when you're thinking about evals um and then sort of quality gates and reviews and things like that. So I just sort of wanted to touch on that a little bit here um in terms of like the trust and the safety. Um so I have like a software factory that I've been experimenting with having um these different approval uh queues essentially of I want to automate as much as possible with uh for the work to get done, but I also do not trust these systems like at all.

**[10:27](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=627s)** Um so I'll have these uh regular audits. Um So uh as an example, um basically I will have like a rep- like put through the request for some work to get done um and then it it um has approval and required checks, but uh basically what was happening was the agent would notice things were going

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-10-48.jpg]]

**[10:48](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=648s)** wrong, but then there was no mechanism in place for it to actually like enforce uh a stopping situation. So you need to sort of decouple what's happening with um an agent or some other system like flagging something versus um actually enforcing that um like gate within the code itself. And then how that is eventually potentially escalated to a human.

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-11-14.jpg]]

**[11:13](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=673s)** Um

**[11:14](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=674s)** cuz this sort of goes into you need to also think about balancing that human review

### 11:20 The human review bottleneck

**[11:20](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=680s)** load, right? So if you have for in this this comes from um basically auditing and repairing LLM as a judge um failures that were happening um in a separate system. Um but they were seeing like a 1% uh, false alarm rate. And if all of those like, um, basically the alarms that are raised go to a human, that would result in 10,000 reviews. And like, does your organization actually have the capacity for domain experts to be going and doing that?

**[11:48](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=708s)** Um, so it's, you know, you need to think about where that bottleneck might be and how you, um, like change what the sort of alarm rates, um, tend to be. And, you know, what how consequential are those are those, um, alarms going to impact like downstream effects. And, uh,

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-12-10.jpg]]

**[12:10](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=730s)** we want to also consider that, um, you know, the actual agent trace itself can sometimes not be, um, reliable or like trustworthy.

### 12:20 When the agent's record can't be trusted

**[12:20](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=740s)** So, in this particular example, um, researchers were doing, um, some checks to basically seed in, um, different sort of like security issues, um, that were provided to the agent. And, um, they had like a hash check in place to check for like any sort of tampering with that system. Um, and with, uh, using that setup, basically, uh, everything passed. It didn't It didn't notice, um, any of those, um, injected security issues.

**[12:50](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=770s)** So, but when they had an independent, um, sort of, uh, record comparison, um, take a look at basically all of the traffic history in the model, um, uh, changes and things like that, then they were able to detect everything. So, you want to make sure that like, depending on the security needs of your system and how you're actually measuring and and observing, um, what's going on, that you have sufficient sort of, um, trust in, uh, the the actual record that you're retaining of what happened.

### 13:21 Production is truth

**[13:21](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=801s)** And,

**[13:22](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=802s)** so this is basically just like an overview of, um, like going back to that, um, original, um, example of you know how we're trying to think about evaluating realistic sort of work associated

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-13-36.jpg]]

**[13:36](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=816s)** with your particular task loads. So you want to identify like a target work comparison. So I'm doing a lot of this right now at Omni and working on their evaluation harness. So we're looking at our internal production data and seeing how our users are interacting with the agents and sort of having a classification of the different types of um things that can be done.

**[14:03](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=843s)** So in our example it's Q&A which may be easy questions to harder questions or it could be dashboard building and app building and things like that. So there's all these different sort of ways of classifying the actual tests. And then you want to be like identifying um are these changes actually like the word putting into the system adding value or where the failures in downstream.

**[14:30](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=870s)** And we're doing all of this right and trying to come up with representative proxies of actual workloads but ultimately like production is truth. So after you deploy some of these changes then you need to also have measurement systems in place to get all of that relevant data in the actual environment that that your system is being deployed in. And you can do this in shadow and whatnot as well to to gain some of that information if if some of it would be kind of less trustworthy to to change and you have a higher blast radius radius of of effects and things like that.

### 15:05 When to escalate to a human

**[15:05](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=905s)** But ultimately you want to be like essentially optimizing for as much observability and realistic environments for where your system is going to be deployed for you to be able to trust some of these values.

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-15-20.jpg]]

**[15:20](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=920s)** So you to um identify like what level of um sort of risk you are going to be um willing to accept. Um so, the way I have it sort of set up within my own um systems um is I within my software factory, like as an example, um for like giving the agent some level of um autonomy in making some of the lower risk um decisions is um uh basically, they will identify what the next um action would like be, like why it's needed from a human to um be able to weigh in on that, what the actual operating scope is.

**[16:08](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=968s)** Um and then, you know, what um like potential um suggested sort of human check removed like given the available um sort of spaces. But, um you want to be able to come up with those different sort of boundaries of when is it safe to autonomous autonomously deploy versus um stop and escalate to the human. Um

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-16-32.jpg]]

**[16:32](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=992s)** so, I have a GitHub repo with a bunch of the different um skills um that I've worked on. Um there's a few in there that have uh direct uh relevance to um evaluation design and harness traceability and reliability procedures. And then, I also have this like monstrous 300-page archive tome that, you know, you can point your agents at. Um you can point your agents at all of this, right?

**[16:57](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=1017s)** Um to like pull in some of those best practices into your own systems.

**[17:02](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=1022s)** So, thank you. [applause]

