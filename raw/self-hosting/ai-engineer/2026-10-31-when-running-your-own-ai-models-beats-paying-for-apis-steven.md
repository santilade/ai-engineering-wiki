---
title: "When Running Your Own AI Models Beats Paying for APIs - Steven Latré, imec"
url: https://www.youtube.com/watch?v=9-Y_oS9OBLc
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-31
captured: 2026-12-31
duration: 18:29
language: en
transcript_source: auto-captions
frames: 13
frames_dir: raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> Steven Latré leads AI at imec, the Belgian semiconductor R&D center, and his team ran thousands of benchmark runs to find out what moving from APIs to your own GPUs really costs for long-running coding agents. Testing open-weight models and three coding harnesses on SWE-Bench Pro, they found that hardware costs jump in steps rather than a smooth curve, that concurrency matters even more than accuracy, that break-even GPU utilization ranges from 89% on small systems to about 15% on 8x B200 machines, and that the right harness can cut GPU time in half for the same result.
>
> Chapters:
> 0:00 Intro
> 0:59 Why a chip lab studies AI workloads
> 1:32 The stages of AI maturity
> 3:28 Owning your stack blows up the design space
> 4:38 The benchmarking study
> 5:28 How the tests were set up
> 7:28 Accuracy by model
> 8:40 Adding the hardware cost
> 10:08 Concurrency: how many users fit
> 12:37 API vs. renting vs. buying GPUs
> 14:35 Harnesses and token use
> 16:20 What's next
>
> Steven Latré
> https://www.imec-int.com
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Intro
- 00:59 Why a chip lab studies AI workloads
- 01:32 The stages of AI maturity
- 03:28 Owning your stack blows up the design space
- 04:38 The benchmarking study
- 05:28 How the tests were set up
- 07:28 Accuracy by model
- 08:40 Adding the hardware cost
- 10:08 Concurrency: how many users fit
- 12:37 API vs. renting vs. buying GPUs
- 14:35 Harnesses and token use
- 16:20 What's next

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:12](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=12s)** So my name is Steven. I'm

**[00:14](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=14s)** leading the AI department at IMEC. For those of you who don't know what IMEC is, we're not that well known actually in the AI space, but we're very well known known in the semiconductor space. Been seen a little bit as the the hidden gem. We exist already for about more than four decades and what we typically do is we have the most advanced R&D clean room in the world and we actually run together with our partners next generation semiconductors in that sense.

**[00:40](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=40s)** And so actually the impact that we've had in that semiconductor space is pretty huge. I think every single transistor technology that was more or less that is deployed now has been invented by us in the last four

**[00:52](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=52s)** four decades in that that sense. So in that sense pretty much a hidden gem in in in Belgium where I'm where I'm from. So

### 00:59 Why a chip lab studies AI workloads

**[00:59](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=59s)** why is a a semiconductor nerd talking about artificial intelligence? Well, we do way more than just transistor technology. We go all the way up to systems. We go all the way up to the workloads as as well. That's where I'm responsible from for where we're trying to connect what AI workloads does to infrastructure in that that sense. On the one hand because we've lived that as as well the last few few years. Of course within IMEC we're also working very much with with AI to kind of realize Agilent flows as as well.

### 01:32 The stages of AI maturity

**[01:32](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=92s)** And what we've experienced I think a lot of you of us have experienced at the last few few years is kind of a different stages

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-01-38.jpg]]

**[01:38](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=98s)** of AI maturity. We we kind of started off in 2024 2025 thinking that we needed the latest and the greatest of every single frontier model and that the best wasn't good enough and that we needed more and more. But of course at the same time what we realized is that prices started evolve. We moved from more subscription based

**[02:00](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=120s)** pricing to more token-based uh pricing. And then like the last year, we moved more and more towards model routing where we try to find the best type of model for the task at at

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-02-14.jpg]]

**[02:14](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=134s)** hand. Things that I think all of us have been have been doing the last year or so as as as well. What we're actually seeing as well with both within the company but also with

**[02:24](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=144s)** the customers that we're that we're talking about is that there's other stages to that as as well. Model routing is in that sense maybe the first just low-hanging fruits in

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-02-34.jpg]]

**[02:34](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=154s)** in getting a good optimization of finding the right model to the right task. We're seeing more and more as as token consumption really really grows that there's a need for doing other things as well and doing other things basically means taking control of your own stack in that that cell. That sense. So we're seeing customers and we're as on that path as well moving from well, first of all, we started with just looking at closed APIs, just grabbing what we could do.

**[03:01](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=181s)** Then second phase was for us more, okay, let's see how we can do cost optimization. We're very much ourself now in the the third phase where we're looking at how can we host open weights models and how can we lease our infrastructure in the long run maybe even buy our infrastructure as as well. I particularly want to talk about this third and fourth phase of of all of this and see what it actually would

### 03:28 Owning your stack blows up the design space

**[03:28](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=208s)** would mean because running an API or just having an API for to for token consumption is pretty damn straightforward. It's pretty easy to to do but the moment you move towards this third and fourth phase, suddenly the design space

**[03:42](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=222s)** starts blowing up as as well. In the first phase, we're just worried about what is the right type of model for the right type of model accuracy

**[03:50](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=230s)** or for the right type of task complexity. But the moment you start owning your your infrastructure, you suddenly need to worry about a whole lot of other things as as well. What kind of model am I going

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-04-02.jpg]]

**[04:02](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=242s)** to take? How can I trust this this model? You need to think about harnesses, but you also need to think about a lot of hardware configurations as as as well, such as what is the right hardware architecture that I would would use for for this? What is the CPU to GPU balance? How can I do KB cache optimization and and all of that. And so that's where we want to position ourselves as I am going forward as well, where of course here in a in a world that is very much aware of models and harnesses, but we do see very much also a gap from those models and harnesses to that infrastructure as as as well.

**[04:37](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=277s)** Um,

### 04:38 The benchmarking study

**[04:38](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=278s)** so what we did in the last few months and what I'm here to present today is a kind of benchmarking study that we did in the last few months. We did really thousands of of runs to really really quantify what does that move from going from an API to really infrastructure really give you. And so really from an Agente AI perspective. So if you have an Agente AI task, if you have

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-05-00.jpg]]

**[05:00](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=300s)** a specific Agente AI task performance, what would be the cost for you if you move from an API towards your own infrastructure? So that also means moving from a more token based cost subscription to really kind of total cost of of ownership. And also, um, how should you then configure the infrastructure

**[05:18](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=318s)** really from what kind of harnesses are relevant? What kind of hardware would you need? What is the inference engine of choice for for all of this? So how did we do this?

### 05:28 How the tests were set up

**[05:28](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=328s)** We really wanted to compare at a task level, so we looked at long horizon tasks specifically because long horizon tasks are really the perfect if you really have your own infrastructure that you want to to own. If you do do it very very interactive, it might not be

**[05:44](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=344s)** the economies might not be the same, but for long horizon tasks, we think that that's the first reason or the first

**[05:50](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=350s)** pivot point where taking a hold of your AI stack is really relevant. So we took one specific one being the SWE-bench tasks, which is set of benchmark tasks that exist for coding assistance. And what we did is we kind of validate or kind of very different types of coding harnesses. We took Codex by and and Cloud Code for this, which are more or less the three most

**[06:16](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=376s)** popular harnesses out there for for coding assistance. And then we kind of vary the different types of models that we could use on this as a as well. Starting with a traditional standard API environment [clears throat], but then also looking at a wide range of different open weight models with different types of complexities and and parameter sizes as a as well. But as this is a talk about translate translating this towards your own infrastructure, we of course also map this to the right hardware

**[06:46](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=406s)** architecture at hand as well. Always trying to find the right type architecture that kind of is still sufficient enough to really do this at at at scale and it where you really have where you can have multiple concurrency concurrent users on on this. So in essence, we kind of increased the hardware complexity, increased the model complexity, but at same time also looked at really the application performance of all of this. So what is the kind of the resolve rate of your task?

**[07:12](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=432s)** What is the latency and what is

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-07-14.jpg]]

**[07:14](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=434s)** the cost? All in all in all this was more than a thousands of different runs that we did. We set up a full benchmarking pipeline and I kind of want to run you run you down with the different results we got out of out of this.

### 07:28 Accuracy by model

**[07:28](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=448s)** So let's start maybe with the most obvious one. Kind of different models, different model complexities, different model parameters sizes actually give you different

**[07:39](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=459s)** accuracies of these of these tasks. We could actually really classify three main categories of of models. The more smaller ones and with smaller ones I would say up to a few hundred billion of parameters uh uh where Quen and and Deep Seek are part of, they kind of got a got into a resolve rate of about 30 to 5 to 40% of tasks that really were able to achieve accurately.

**[08:07](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=487s)** Correctly. Second one, like GLM, um, was really at Opus level,

**[08:12](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=492s)** uh, uh, range. And then Kimik 3, that came out a few months ago, um, was, uh, really at it was really crushing it to, in all honesty, also probably because part of it has been probably in the training set as well, but still, the, the, the results were quite, uh, substantial. Had a resolve rate of 86%. Now, all of this is not something that, uh, is is something that you can easily find on artificial analysis as well. This doesn't really give you a lot of, uh, uh, additional insights.

### 08:40 Adding the hardware cost

**[08:40](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=520s)** What I think is really more interesting is if you add the infrastructure and hardware

**[08:44](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=524s)** angle to it as well. And there we do see quite a bit of of of differences. What I think is interesting is if you compare for example Qwen with with DeepSeek that all in all the application performance of it is more or less on the same, uh, level. Although if you then look at what kind of hardware you would need for Qwen and DeepSeek, you're looking at a factor of four and in terms of renting GPUs that are is more expensive. Um, similarly, if you just make the move from, um, a GLM model to, uh, a Kimik 3, uh, model, it gives you a bump of about 20% in in accuracy, but all in all it's just giving you only a 15% increase in cost in renting GPUs as well.

**[09:24](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=564s)** So, what does that tell you? It basically tells you that, if you move this, make this move towards open weight

**[09:30](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=570s)** models, that it's super, super important to kind of look at the hardware constraints of this as well, and also look, look at the actual, um, costs of, uh, of all of this; and there's definitely not a linear curve to be found here. So, often it's just a stepwise function

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-09-48.jpg]]

**[09:48](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=588s)** where you where it might be that you're choosing a specific, uh, model and that just taking a slightly better or slightly, uh, less performant model would have a huge impact on the hardware architecture of choice as as well. So, that's one and that's looking at mainly from an application performance perspective. Um, let's take a different angle

### 10:08 Concurrency: how many users fit

**[10:08](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=608s)** to it and that's concurrency. Um because when you're using an API,

**[10:14](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=614s)** um you can um get a certain performance of of token consumption. You know, you know more or less what your token latency is going to be,

**[10:22](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=622s)** and you know what your token's throughput is going to be. The moment you make the move towards a more infrastructure-based solution, suddenly you need to worry about concurrency as well. In other words, how many users can I reliably uh put on the same uh machine without the system completely deteriorating from a latency perspective in that that sense. There's a a memory size to it, but there's also a latency uh perspective to it. Uh memory means that uh on the one hand, the most systems are memory bound, and it means that on the one hand, your model parameter size need to fit your your your memory, but also your user's KV cache as a as

**[11:00](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=660s)** well. And as you have an increasing number of um of users uh using this the system, your KV cache uh requirement will become bigger and bigger as a as well. So, what we did is we kind of tried to look at the different types of solutions I just already showed you, and look at how many concurrent users we were actually able to fit really comfortably in that uh that system. And the results were pretty um uh surprising, or at least also maybe not that positive for really the bigger models as a as as well.

**[11:31](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=691s)** So, bear in mind, each of these different models have their own hardware architecture that is uh that is

**[11:36](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=696s)** optimal for it. But if you then look at the comfortable concurrency levels that we were able to get, it really really dropped down very significantly, even with bigger hardware architectures as um as well. And in all cases, we were much slower than

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-11-50.jpg]]

**[11:50](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=710s)** uh uh our baseline, which was uh Cloud Code in that that sense. By the way, I think you figured it all out already. Um we actually have a detailed blog post on each of the topics I'm I'm talking about. Every QR code actually leads you to to that as um as as well. So, this kind of shows you that uh concurrency is actually probably even more important than accuracy in the in this sense. Accuracy gives you the kind of baseline, but then even for the really big models and even if, especially if, you look at very long horizon tasks like code assistance running a Kimi K3 model only gives you about four concurrent users that can really run reliably on a, on this, and still, the latency is still a factor three slower.

### 12:37 API vs. renting vs. buying GPUs

**[12:37](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=757s)** So, what we then did is a kind of full sweet spots analysis of okay, in which cases is it really interesting to stick to your API usage? In which cases would it make sense more for you to kind of move to renting out

**[12:52](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=772s)** GPUs with the the various model providers that are out there? And in which case would you really go for would it be more interesting for purchasing and really investing in your own infrastructure and building it out on prem. Of course, there can be a lot of other

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-13-08.jpg]]

**[13:08](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=788s)** reasons as well to make that that switch but we looked at it from a total cost of ownership perspective. So, without going into too much details, what we saw there is that the lower your hardware architecture system actually is, the worse it is to move from API to your own infrastructure. We saw that if you really are at the lower tiers of of of models and, as a result, also at the lower tiers of the hardware architecture that you would need, you actually need an GPU utilization of about 89%.

**[13:38](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=818s)** So, that means that your GPU needs to run at capacity at 89% of the of the time. Um, similarly, if you actually move to more bigger hardware systems and I made a mistake there, it should be a higher hardware systems. So, for example, an 8 * B200s, you're okay with just 15% of of GPU utilization and that's really realistic and 89% is just completely infeasible in that that sense.

**[14:05](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=845s)** If you then kind of average it out and if you look at for example, GLM class applications, what we do see is that that's really the sweet spot or the threshold of when moving from API to infrastructure makes it more interesting as a as well. And in the full total cost of ownership analysis that we did specifically for this application being coding assistance, we really saw that you get into a kind of 24 5% of of cost saving.

**[14:33](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=873s)** So, that's really infrastructure

**[14:34](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=874s)** perspective. Let's

### 14:35 Harnesses and token use

**[14:35](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=875s)** kind of switch it over to harnesses. We also varied the amount the harnesses as a as as well and looked at what the application performance was for those

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-14-44.jpg]]

**[14:44](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=884s)** three different harnesses. And on the first glance, the application performance actually didn't really change that much, which was maybe kind of surprising. Every single task we we gave every single harness we gave you more or less got it and every single for different kind of models, we kind of got into the same kind of application accuracy on this on this benchmark. So, at the first glance, you could say, well, the harness actually doesn't have an impact whatsoever on that because it gets the job done.

**[15:11](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=911s)** Well, that might be the case if you're going for an API only usage, but it's completely different

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-15-16.jpg]]

**[15:16](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=916s)** if you're moving towards your own infrastructure and you actually pay for the GPU usage because then the wall time of your GPU really is is relevant. And what we saw there is that different kinds of harnesses actually had a huge impact on the amount of token consumption we had in in this and then specifically in the case of of Codex, we had for a GLM only half of the of uh tokens that were actually being being generated.

**[15:44](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=944s)** And as a result, also the wall time of using these GPUs

**[15:48](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=948s)** actually was half of that as well. So, that means that although the harnesses actually gave you the right type of application performance or more or less a similar level of application performance, the GPU

**[16:00](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=960s)** bill you would in the end have would be half of of the other harnesses as well. So, it really shows very clearly that in that case also the right harness to model choice might not have an impact on application performance,

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-16-14.jpg]]

**[16:14](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=974s)** but it has really an impact on your total cost of ownership for your GPUs as a as well.

### 16:20 What's next

**[16:20](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=980s)** So, this is just the first study that we're that we did in the last few few months on this.

**[16:27](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=987s)** Where are we going with this? I think there's a lot to unpack. It's very clear that moving this from API

**[16:34](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=994s)** to infrastructure that is just not very simple or very linear choice. And I have showed this now for one single application being coding assistance, but a real enterprise mix would often have a combination of a lot of difference of applications as as as well. And that actually complicates things even even further. We also saw that there's a very complex relationship between harnesses, between the models, between the infrastructure.

**[16:59](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=1019s)** And I haven't touched upon other things like what do we do in terms of quantization? What are is the impact of specific optimizations like speculative

![[raw/assets/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven/00-17-08.jpg]]

**[17:08](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=1028s)** decoding that we applied as well, but that we haven't configured into to detail. And the third dimension is of course that it's very much a constantly moving target as well. New models are being being launched. New hardware architecture choices are there as as well. So, we're actually building out a kind of benchmarking pipeline that we already have. We're building this out to a full benchmarking data set as well that we're going to share publicly for for everyone and trying to keep track of this moving target moving moving forward.

**[17:42](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=1062s)** But at the same time we cannot do this alone. We're a research organization. We're a non-profit research organization and the biggest important part for us is trying to bring that ecosystem together. And I think that the software world and the hardware world deserves to be much closer together as well. So, we're actually launching a kind of alliance to bring people who are interested

**[18:04](https://www.youtube.com/watch?v=9-Y_oS9OBLc&t=1084s)** in this part, software people from the software who are interested in hardware optimization. We're bringing this together with our existing customer portfolio of new and existing chip providers and infrastructure providers as well. And if you would be interested in this, uh free to reach out, uh after this uh this talk. Thanks a lot.

