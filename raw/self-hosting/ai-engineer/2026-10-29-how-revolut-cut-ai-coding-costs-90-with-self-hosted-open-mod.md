---
title: "How Revolut Cut AI Coding Costs 90% With Self-Hosted Open Models - David Abitbol, Revolut"
url: https://www.youtube.com/watch?v=Ok6QdZHCcI8
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-29
captured: 2026-12-30
duration: 11:47
language: en
transcript_source: auto-captions
frames: 5
frames_dir: raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> David Abitbol, who leads AI operations at Revolut, shares data from 2,000 engineers on what AI tools did to coding time and lead time, and why self-hosting open-source GLM models made the biggest difference: about 60-70% faster delivery at roughly a tenth of what they were paying frontier labs. He covers the GPUs needed, the latency targets that keep engineers happy, the tuning that made the same hardware 88% faster, and how an EU-regulated bank keeps it compliant.
>
> Chapters:
> 0:00 Intro
> 0:36 Who Revolut is
> 1:18 What AI did to 2,000 engineers' lead time
> 2:45 Why they started self-hosting
> 3:33 Coding isn't the bottleneck
> 4:24 What it takes to self-host GLM
> 5:46 Tuning: same GPUs, 88% faster
> 7:06 The parameters that matter
> 8:14 Production setup
> 9:23 For the CIO: compliance and safety
>
> David Abitbol
> https://www.revolut.com
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/Ok6QdZHCcI8-revolut-cut-ai-coding-costs-90-self
>
> ---

## Chapters

- 00:00 Intro
- 00:36 Who Revolut is
- 01:18 What AI did to 2,000 engineers' lead time
- 02:45 Why they started self-hosting
- 03:33 Coding isn't the bottleneck
- 04:24 What it takes to self-host GLM
- 05:46 Tuning: same GPUs, 88% faster
- 07:06 The parameters that matter
- 08:14 Production setup
- 09:23 For the CIO: compliance and safety

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=1s)** [music] My name is David. I lead AI operations at a company called Revolut. We have

**[00:20](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=20s)** 50 minutes today together. We'll talk about high-performance engineering and self-hosting open-source model on dedicated GPU. How's that sound? Cool. So, it's going to be a technical one, so bear with me.

### 00:36 Who Revolut is

**[00:36](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=36s)** Um so, maybe to start off

**[00:38](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=38s)** because I know this is the US and you may not know Revolut. Uh quick words about our company. We're a digital bank in Europe. We have 80 million customers. We're live in 45 markets. With the most downloaded financial app in Europe for the last year. And as of July, we're Europe's largest private company. Um So, we're doing okay.

**[01:05](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=65s)** The the emphasis of Revolut is, you know, shipping a lot of product and so there's a high focus on engineering culture and uh excellence on that domain. And so, we'll talk about that.

### 01:18 What AI did to 2,000 engineers' lead time

**[01:18](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=78s)** So, let's talk about some AI. We have a chart here. I going to see two lines. This is a sample

**[01:26](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=86s)** of 2,000 engineers performance over the last year. So, the green line is going to be lead time. So, it's going to be when engineer picks up a feature until a feature is merged and ready to be deployed. The blue line is going to be coding time. So, the green line is in days. The blue line is in hours. Just to reset the timeline in case people forget because AI moves really fast.

**[01:53](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=113s)** Cloud Code came out around February 2025, right? And that's the Cloud Code Sonnet 3.7, the one would delete your prod database, right? Not the safe Cloud and Codex that we have today. So, bear in mind when we talk about adoption. So, what you see here on this chart is January 25th, first introduced AI in the company, right? Gemini. First time people were able to use private data within AI.

**[02:21](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=141s)** Around February, we start playing around with Cloud Code. And then January is when we first launched Cloud Code at scale. What you see is Gemini had 10% improvement in lead time, 20% improvement in coding time, so that's people no longer needed to look Stack Overflow and read documentation. But then Cloud Code

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-02-42.jpg]]

**[02:42](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=162s)** not so much impact at the time.

### 02:45 Why they started self-hosting

**[02:45](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=165s)** So, when we launched it, we were highly skeptical about the cost of AI. We were seeing engineers spend a thousand a month, ten thousand a month with not so much ROI. And so, when we launched it, we launched it with strict budget limits. And so, we're looking at the next thing, right? So, how can we provide unlimited tokens to engineers so they can use AI guilt-free for a fraction of the cost. And so, we looked into open source.

**[03:11](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=191s)** So, around April 26th is when we started self-hosting open source model. We're a big fan of GLM for coding. So, around that time what you see, April 26th, GLM 51. We see 60% improvement in coding time, 70% improvement in lead time. So, dramatic impact.

### 03:33 Coding isn't the bottleneck

**[03:33](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=213s)** What do we learn from this? Well, there's more impact on the lead time than on the coding time, so what we find is the bottleneck for engineering is not necessarily coding. You can save a lot of time not having to dig through your inbox or messing with Jira and Confluence. And so, when you have unlimited token, you're free to do that. You no longer have to save your tokens for end of the quarter or the most difficult task.

**[03:59](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=239s)** So, where do we stand? Well, open source is now a priority at Revolut and yet economics are favorable. The billing is flat, we don't have any bill shock at the end of the month. And the French here is the exception. So, obviously, we keep using CodeX code code. The latest model are fantastic. Uh Jimmy and I are going very well as very good as well. But, um we keep them as exception.

### 04:24 What it takes to self-host GLM

**[04:24](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=264s)** So, how do we get there? Some metrics that matter when you're self-hosting model. So, to serve 2,000 engineers, we

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-04-34.jpg]]

**[04:34](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=274s)** roughly need 56 B200. And that's to uh host GLM 53. GLM is a big model, right? 800 billion parameters.

**[04:44](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=284s)** What you want to aim for is sub 3 second time to first token. This is empirical evidence. As soon as you exceed 5 second, my Slack inbox starts to blow up and so we know that's the limit. In terms of throughput, it doesn't really matter as much, right? So, we serve in terms of interactivity 200 token per second. People are fine, you don't need to go higher. Um the way people work has changed, we no longer look at the stream of thinking tokens, people run tasks in parallel and check in when the task is done.

**[05:17](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=317s)** But, if you want to have high throughputs, when you're an engineer at Revolut, you just connect after 5:00 p.m. when no one is on GPU and you can get 800 TPS and then, you know, it's a dream. In terms of cost, in terms of impact, uh self-hosting GLM, our blended cost of token is 30 cents per million. And so, our invoice is 1/10 of what we were spending on Anthropic and um OpenAI.

### 05:46 Tuning: same GPUs, 88% faster

**[05:45](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=345s)** So,

**[05:46](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=346s)** there's a lot of tuning that goes into running open source models. If you just get GPUs and upload weights

**[05:56](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=356s)** on a GPU and you start doing some inference, you're going to get terrible performance. It's because your workload is going to be very dependent um on the parameters that you set. So, if you look all the way to the left of that chart, the blue line is

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]

**[06:10](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=370s)** going to be demand, so that's request per second. That's going to be what's going to be the bottleneck for your latency for your GPUs. And the red line is what we're optimizing for, that's the time to first token. So, when we started back in April, you could see request per second around three, which is high but not so high. And time to first token over 10 second, which is very slow.

**[06:35](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=395s)** All of the data that you see is the same number of GPU. We didn't increase GPU count, we're still at 56. And by the end, you see in August request per second, we're about over seven, and time to first token we're around 1.6. So, we've had 88% improvement in performance for 76% increased demand. [snorts] So, the learning from this is there's a lot of parameters that you can improve on, and you really need to really scaling if you're looking to serve for some model.

### 07:06 The parameters that matter

**[07:05](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=425s)** So,

**[07:06](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=426s)** let's talk parameters. There's no secret recipe, but the things to consider are the following. First one, long context is a scam. You really need to be mindful that even though you can serve 1 million token, 256 256 is really what you need. Quantization, if you're running black wall generation GPU, you don't want to run anything higher than FP4.

**[07:32](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=452s)** And VFP4 is best. Roughly going from FP4 to FP8 is a 40% saving in GPU footprint for zero loss in uh, precision. Other parameters to consider, tensor parallelism, even though GLM fits on uh, TP4, you don't have enough KV cache, and so maybe a TP8 works better depending on how large your workload is. And then the more esoteric, check your cache hit.

**[08:00](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=480s)** Coding test needs to be above 90% uh, cache hit. And you can look into optimize spec decoding, uh, sequential pre-fill, PGD zag, all of these. Cool.

### 08:14 Production setup

**[08:14](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=494s)** So, now let's talk about production setup. Gnome obviously is a text-only model, which is a limitation for some people. The trade-off I would say we would make every time is get the smarter model and figure out how to do image recognition another way. You can easily have a local router. Open Codex is one

**[08:34](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=514s)** where you would route any image recognition to Gemini or Luna and keep Gemini for the main task. If you really need some vision model, Gemini 5G Flash works really well. We have our UI designer making great use of it. Turnaround for UI product has gone a really, really long way.

**[09:00](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=540s)** And then the last one is going to be about the harness. So, all of these endpoints are going to be OpenAI compatible API with response API and so you can use them inside Open Code Cloud Codex Codex app as well. Works really well. And so, that's what we we recommend.

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-09-20.jpg]]

### 09:23 For the CIO: compliance and safety

**[09:23](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=563s)** And then last message, this one is for the CIO in the room. There's been a lot of stigma in using Chinese open source model. So, the thing to consider is you're not using the inference dedicated endpoint that goes to China. You're just getting the weights and putting them on a US-based service. So, for data sharing side, this is totally fine.

**[09:50](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=590s)** Revolut in particular, because we're a EU regulated bank, we fall under the most strict regime in terms of compliance. And so, what we find that works is all of these coding tasks are not considered autonomous agents. They're always with a human in the loop. And so, how do you give uh reassurance that you have a human in the loop? You start by creating a sandbox

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-10-16.jpg]]

**[10:16](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=616s)** that guarantees that. And the sandbox means now, if you've used Codex code, it has all of these features of approve for me. You just have to set the rules for the operations that you don't want to allow. So, you can allow grab, but not Gradle, for instance. And that's going to give confidence uh to your regulator that this is not an autonomous agent that needs different uh supervision. The sandbox also protects you from uh rogue use, right?

**[10:42](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=642s)** You may have bad actor inside your company, and you want to shield uh for that. You'd be surprised what you find in the large company. And then, the last one is prompt injection. Not not so much a thing uh now, given how smart models are, but always a thing. In terms of data privacy, we spoke about it. So, as long as the data sits in one of the countries that are in the data equivalency framework, so US, EU, UK, Israel, you're fine.

**[11:09](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=669s)** You can get your data to be used there. All of your inference provider or GTP provider are going to have zero data retention by default. And then, the last thing you need is a very strong uh open telemetry, so that if you ever have an incident, um you need to be able to go deep uh and look at the logs. Also gives you some uh yeah, analytics.

**[11:37](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=697s)** All right. Thanks, everyone. That was all for my talk. [applause]

