---
title: "What Lies Beneath the API — Benjamin Cowen, Modal"
url: https://www.youtube.com/watch?v=HvZXAOZ3iv8
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-06-02
captured: 2026-12-31
duration: 12:39
language: en
transcript_source: auto-captions
frames: 9
frames_dir: raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> Intercom is beating their frontier API at one tenth the cost. Pinterest claims orders of magnitude. Ben Cowen from Modal argues this pattern is not the exception for maturing AI products. It is the destination. Frontier labs want their models to win at everything. You want to win at your specific business logic. Those are different goals.
>
> He offers three signals it is time to fine tune: paying more for the API than customers pay you, evals that have plateaued, and latency requirements no shared endpoint will meet. His practical case: if you have already built an agent harness and are collecting eval data, you have what you need to start RL training. Supervised fine tuning fits in 300 lines of Python. Modal customers have scaled to 50,000 sandboxes just for RL rollout.
>
> Speaker info:
> - https://www.linkedin.com/in/benjamincowenmath
> - https://github.com/BenCowen
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/HvZXAOZ3iv8-what-lies-beneath-the-api-benjamin-cowen-modal
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 The case for fine-tuning
- 01:45 The model spectrum
- 03:11 Bridging the infrastructure gap
- 04:58 Identifying when to train
- 07:11 Preparing for training
- 09:15 Streamlined training workflows
- 10:53 Serving and conclusion

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 The case for fine-tuning

**[00:07](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=7s)** [music]

**[00:15](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=15s)** >> Yes, so good afternoon and thanks for coming to this session. I know there's a lot to choose from. Uh my name is Ben Cohan. I'm a forward deployed machine learning engineer in Modal. And

**[00:26](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=26s)** uh I want to talk about an interesting pattern that we've been seeing uh in AI application development. I'll give you the punchline now. Um it's about uh as companies mature and their products mature and specialize, we're seeing more and more turn to fine-tuning to get in

**[00:44](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=44s)** increased performance, better costs, and so forth. So this brings up an interesting question of when does your application step over the line into a custom domain? When is fine-tuning worth it? Um so if you're not familiar with Modal, uh

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-01-02.jpg]]

**[01:02](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=62s)** we're a general purpose serverless compute platform. Uh we provide sort of basic building blocks like serverless functions and uh like hardened sandboxes for code execution. And so as an FDE on a general purpose platform, I had the opportunity to work with sort of a extremely wide range of AI applications. So from physics simulations to

**[01:28](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=88s)** uh quantum chemistry, and of course like voice processing, LLMs, and agents. A really interesting um one that's been really blowing up is large-scale reinforcement learning. Um and so we started to think about um

### 01:45 The model spectrum

**[01:45](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=105s)** some of these customers as where where

**[01:48](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=108s)** are they on the model spectrum? So on one side of the spectrum is a frontier API. And

**[01:56](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=116s)** the frontier APIs, uh I think everyone here would agree, has unlocked a completely new era of uh you know, accelerated growth. Um people can build basically anything exceptionally fast. Um they're amazing. Um but uh you can't customize it at all uh beyond prompt engineering. And so um you might I mean uh I love the uh the whole caveman mode thing.

**[02:23](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=143s)** If you tell your LLM to speak like a caveman, you can reduce your tokens by like a lot. But that's not going to scale if your startup, you know, 100 X's or 1,000 X's, right? Um another um kind of interesting thing we see is when uh startups win large enterprise contracts with very specific latency or throughput requirements.

**[02:48](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=168s)** Um there's very little ability to customize for those things. Let alone if you have a custom metric that encapsulates your business logic. Okay, so to get this model differentiation, a lot of companies turn to fine-tuning.

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-03-02.jpg]]

**[03:03](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=183s)** And what that has meant traditionally is this huge jump to the other end of the spectrum, right?

### 03:11 Bridging the infrastructure gap

**[03:11](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=191s)** We training

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-03-12.jpg]]

**[03:12](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=192s)** has a very different like scaling and compute characteristic to most production workloads. So if you want to train and serve a production workload, in the past you have to get a big cluster. Now you have to isolate that those resources from your production resources. Your going to need infrastructure engineers or your AI engineers are going to be working on infrastructure, maybe even your scientists.

**[03:37](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=217s)** So with this kind of extremely customized uh you know, powerful option, you also have this massive responsibility for the entire stack. Um And

**[03:50](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=230s)** so uh you might have a guess who I would recommend for this, but there's sort of a middle ground that's emerging. There's a new type of cloud provider that makes this a lot easier. And um you know, we're we're building this to address uh this problem that we're seeing, right? So leader after leader in the space

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-04-12.jpg]]

**[04:13](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=253s)** are announcing or publishing that they've fine-tuned and gotten incredible results. Okay, so Intercom is beating their frontier API at 1/5 the cost. Um Pentress says orders of magnitude. I wish I knew the exact amount, but I think uh one of our customers, Decagon, has summed this up really well, which is that um basically the frontier labs probably don't have the exact same goal as you, right?

**[04:44](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=284s)** They want their models to win on everything possible. And um we want our models to win at our business logic, right? You want to be the best at what you provide your customer. Um

### 04:58 Identifying when to train

**[04:58](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=298s)** And so yeah, I'm happy to announce

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-05-02.jpg]]

**[05:02](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=302s)** that it's actually a lot easier than you might think to train a model. Um with there's some incredible open-source libraries out there now that make this extremely accessible. They give you uh full control over the algorithm, right? So you get to kind of reach across the spectrum to doing it yourself at the algorithm level without having to also manage the cluster and so forth.

**[05:29](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=329s)** And the most important thing is that this retains the fast iteration cycles of the frontier end of the spectrum. Um so that's basically our entire mission is to give you algorithm control and fast iteration. >> [clears throat] >> Um so this is

**[05:48](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=348s)** my hot take that it's just a matter of time until your product steps into a being domain specific. Right? So in some sense, like if you have a differentiated product, it is custom, right? So uh when exactly you cross that line, that's a decision you have to make, but it's something we'd love to talk to you about. Um so I I have here a few signals that might indicate that you know, you're getting close to that time.

**[06:20](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=380s)** So if you've uh moved to caveman mode and you're still paying more for your API than your customers are paying you, that might be a signal that your economics aren't scaling, right? And that you you could probably benefit from a customized inference endpoint. Um Same for latency and throughput, right? So if you if you are plateauing on your evals, that is a that's a signal that you might get something out of fine-tuning a model.

**[06:50](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=410s)** Um there's a decades-old adage in training that if you have garbage data, it's garbage in, garbage out. So if you haven't been collecting data and you don't have mature evals, it's probably not time to train. You need to collect

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-07-06.jpg]]

**[07:06](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=426s)** the data. Um that said, uh this is one of the

### 07:11 Preparing for training

**[07:11](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=431s)** main takeaways that I'd love for everyone here to walk out with, is that if you have

**[07:16](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=436s)** built a product, you probably have at least touched all the things you need to train if you haven't already done it. Okay, if you've built an agent harness, then you have what you need

**[07:28](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=448s)** to have a new model, you know, learn through reinforcement learning how to provide your service. Right? So if you're evaluating your products um and collecting that data on what's working and what's not, then you have training data to train your model. Um and with you know, the advent of uh serverless compute platforms and uh these open-source libraries, I don't know like uh a lot of us when we started training models, we were taping the gradient by hand and like implementing the linear algebra.

**[08:04](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=484s)** You don't You don't have to do that anymore unless you have a freaky model. Um which if you do, I'd love to talk to you about it. Um but yeah, you don't need the infrastructure experts um and so forth. So this is an exciting time.

**[08:21](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=501s)** Um I knew the video wouldn't play. Anyway, so uh the next couple of slides are just some snippets of code. I don't expect Oh yeah, you can't even really read it, but I just want to uh kind of

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-08-34.jpg]]

**[08:34](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=514s)** illustrate what it looks like to set up a training algorithm today. It's not uh a gigantic monorepo with thousands of lines of code. You can do supervised fine-tuning in 300 lines of Python. Okay, so once you have your data curated, uh once you have an account on Modal or some other serverless platform, you can get started really fast. And this code is on our examples repository.

**[09:02](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=542s)** Um The The thing in this video, it's just showing how um we can scale containers really fast. And so just to bridge bridge these concepts a little bit, people usually

### 09:15 Streamlined training workflows

**[09:15](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=555s)** associate serverless with uh inference. But with training, it can be really really handy, too, uh for doing something like hyperparameter

**[09:24](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=564s)** tuning, right? You You can You don't have to uh you know, every minute on your cluster isn't sacred anymore. You can fan out to a bunch of containers, get them on demand. As soon as it's not promising, kill it. And you it's kind of uh almost like an a meta-evolutionary algorithm at that point. Um so it's it's a exciting time to be doing that.

**[09:50](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=590s)** And the same goes for reinforcement learning. Um a lot of

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-09-54.jpg]]

**[09:54](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=594s)** us who got our, you know, the graduate degrees in machine learning in the last 10 years uh didn't do reinforcement learning, right? This is relatively I mean, it's actually really old, but the stuff we're using today is kind of new. But they have these libraries, too. You can do it in 300 lines of code. Um and something interesting about Modal in particular is we have sort of unified APIs for sandboxes and GPU containers or clusters.

**[10:24](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=624s)** So what this means in a nutshell, when you're training a model with RL, it needs to sort of practice a lot. And so this is massively embarrassingly parallel kind of evaluation thing called a rollout. And so we have one of the most amazing things in the last quarter has been customer scaling up to 50,000, 100,000 sandboxes just to do RL. Um and you can do it, too.

**[10:51](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=651s)** The code is open source.

### 10:53 Serving and conclusion

![[raw/assets/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal/00-10-54.jpg]]

**[10:55](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=655s)** And then I'd be remiss not to mention what comes after the training. You have to serve the model, right? And this is what the eight the frontier API is doing, you know, under the hood. Um well, they I don't know if they use vLLM, but my point is that you can do it, too, and it's actually not that much code.

**[11:16](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=676s)** vLLM, SG Lang, Triton Inference Server, or a custom inference workflow with just Python. Um on Modal or other, you know, serverless platforms, you can auto scale all of this stuff to match your traffic as it's coming in. So yeah, so just to kind of sum everything up what I'm saying here. I'm not saying go train your model right now.

**[11:41](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=701s)** I'm

**[11:42](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=702s)** saying it's not something that is like, "Oh, I'll do that in 10 years." You might You might want to train your model in 1 year, right? You might want to do it in 6 months. So start thinking about what is when am I going to know, okay, it's time to train my model? And how can I prepare for that moment by collecting data, developing your e-vals?

**[12:06](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=726s)** And yeah, I'd love to, you know, come by our booth. We're like kind of the end over on that side. Love to talk to you more about this, or you can reach out on my email here. That's it. >> [applause]

**[12:33](https://www.youtube.com/watch?v=HvZXAOZ3iv8&t=753s)** [music]
