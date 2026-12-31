---
title: "Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal"
url: https://www.youtube.com/watch?v=3nDMYV-QHLs
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-09
captured: 2026-12-31
duration: 20:51
language: en
transcript_source: auto-captions
frames: 15
frames_dir: raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> Jason Mancuso of Modal argues that treating models as swappable backends is a losing strategy, and that teams with agents in production already have what they need for reinforcement learning: a harness, evals and real traces. He explains why RL generalizes better than fine-tuning on recorded traces, then walks through a stable recipe for asynchronous RL built on GRPO with masked importance sampling, score centering and top-p sampling. He shows how sparse weight updates let Modal spread rollouts across clouds, GPU types and quantization levels while training stays stable and rollouts get 15% cheaper.
>
> Chapters:
> 0:00 Intro
> 0:20 Models aren't static backends
> 1:09 Why teams fine-tune
> 3:35 Why RL instead of SFT
> 4:46 You already have what you need
> 6:51 How reinforcement learning works
> 7:41 Async RL and staleness
> 9:38 A stable RL recipe
> 12:38 Why RL on Modal is different
> 14:55 Sparse weight updates
> 16:21 Mixing GPU types for rollouts
> 17:56 15% cheaper rollouts
> 19:16 Own your stack
>
> Jason Mancuso
> https://modal.com
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Intro
- 00:20 Models aren't static backends
- 01:09 Why teams fine-tune
- 03:35 Why RL instead of SFT
- 04:46 You already have what you need
- 06:51 How reinforcement learning works
- 07:41 Async RL and staleness
- 09:38 A stable RL recipe
- 12:38 Why RL on Modal is different
- 14:55 Sparse weight updates
- 16:21 Mixing GPU types for rollouts
- 17:56 15% cheaper rollouts
- 19:16 Own your stack

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=12s)** >> I'm Jason. I'm from Modal, and today I'm talking about scaling agent RL across the globe.

### 00:20 Models aren't static backends

**[00:21](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=21s)** But first, I think

**[00:23](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=23s)** a lot of AI engineers view models as kind of like static backends that that they kind of swap out like as the new models come out. They'll maybe test the models, run evals, do AV AB tests, and kind of like rebuild their harness around whatever model is cheapest, but also highest quality for for their use cases.

**[00:49](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=49s)** And the claim I want to make for this talk is that this is actually

**[00:54](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=54s)** a losing strategy when you end up having to compete on like not only the agent economics, but also the experience of the agent and like these two competing priorities of like offering differentiated value.

### 01:09 Why teams fine-tune

**[01:09](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=69s)** And I think this is what

**[01:10](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=70s)** we hear from our customers who do fine tuning. It's like the first the first area where I think fine tuning took off is is people who had agent deployments who need reliable SLOs. Like like they they need reliability SLOs. If they if they need those, then they need to own their own inference. And the open source models out of the box were not always capable of supporting their deployments without, you know, degrading in in quality.

**[01:41](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=101s)** And I think fine tuning, especially, you know, after these deployments became more mature, I think was the only path to owning your own inference. But more importantly, kind of like pushing yourself up this curve in terms of latency, quality, [clears throat] and cost all together. Like if you if you do fine tuning, you like own all these yourself kind of. Um, there were other use cases though. I think one we heard which was interesting was proprietary data sets that their agents actually needed to reason about and understand and take action on, but uh these these data sets were like not present in any pre-training set.

**[02:18](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=138s)** And so they're like out of the box, sometimes they would they would build agents on that had to deal with this type of data and Claude GBT just like would not work at all uh for these tasks. And so they actually just had no other alternative but to fine tune open source models.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-02-38.jpg]]

**[02:38](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=158s)** And lastly, I think like there's an emerging attitude around fine tuning, which is um in order to build differentiated value with agents, uh like more and more people are deciding to vertically integrate across all the different levels of the stack. Um, these are this is most common in industries where people are already competing on like some metric of task intelligence per dollar uh like coding.

**[03:05](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=185s)** But I think um what we should see as the industry matures outside of just coding is like we should see this trend kind of continue elsewhere. Um, so I think that's that's why I think a lot of AI engineers have not really been fully bought in because the the latest model comes out and it's better than any model they could fine tune from the last generation, but I think there's like a lot of different reasons people do fine tuning and in the long haul, I think uh yeah, this this is only going to become more common.

### 03:35 Why RL instead of SFT

**[03:35](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=215s)** So you may have heard of fine tuning in the context of RL or SFT and the question is why is this talk about RL and not SFT? Um, I think the idea that I want to communicate here is that uh if you're if you're doing SFT, you're basically training on traces recorded uh during production. Um, but the problem is that agents in particular have this like branching structure uh based on the number of turns that they run.

**[04:05](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=245s)** Um so in production, if you train on this particular trace, uh later on when you deploy that model, it may see like a completely different branch in the kind of like session like the the tree of possible sessions. And uh this is quite bad. SFT is quite brittle in in this regard.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-04-26.jpg]]

**[04:26](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=266s)** So kind of like why RL has emerged as this like dominant paradigm of fine tuning is that um in RL the model actually explores all of these branches uh during training time. At least that's kind of the hope and when people talk about RL like generalizing better, that's often what they mean.

### 04:46 You already have what you need

**[04:46](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=286s)** I think one reason why this tradeoff has been hard for people is that they view like post training and fine tuning in RL as difficult. Um but I think my claim here is actually that if you have an agent deployment in production, you probably already have the ingredients you need. Um so if you're in production, you have an agent harness that that's deployed somewhere and hopefully you have evals of some kind.

**[05:12](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=312s)** Maybe calling it evals is not necessarily required. It could be AB tests, it could be um basically any any way you do change management for this harness, for this deployment. Um but those two together give you the the tools you need to basically build out something that you can consider an environment, an RL environment. Um and why production traces are important for this is that you need to kind of get high quality tasks to train on in this environment from somewhere.

**[05:40](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=340s)** And the best place often to do that is to synthetically generate

**[05:44](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=344s)** these tasks from actual live production traces of things that your users are are doing um with with your product and yeah kind of forming uh finding examples where it's failing, mining those and creating tasks around them so that fine tuning actually gives you some chance of improving your product in those areas. And this is basically all you need to do RL.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-06-08.jpg]]

**[06:10](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=370s)** But then the next part part about it being hard is that okay once just because you have an agent deployment doesn't mean that your team may be capable or maybe that's how you feel. Um and probably because RL has a reputation of just being difficult generally. Um but I think over the last couple of at least over the last year over the last several months uh like we have kind of figured out the science of of RL.

**[06:36](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=396s)** And that's what I'm going to basically talk about today is that uh a particular RL recipe that we've had a lot of success with um that I think simplifies and stabilizes

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-06-46.jpg]]

**[06:46](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=406s)** a lot of what you know was difficult before.

### 06:51 How reinforcement learning works

**[06:51](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=411s)** But first okay just to kind of recap how how does reinforcement learning work? Uh it's it's this loop. Mechanically this is this is what's happening. You have a bunch of uh inference GPUs that are running your sampler aka the model that you're training. Um and those roll outs you you basically generate roll outs in your environment uh with your harness. Those roll outs get collected and fed to a trainer which is consuming all this data and updating the model uh with you know gradient descent.

**[07:22](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=442s)** And then uh that updated model you you broadcast those new weights to all the samplers and um over time you the roll outs you're generating are from this like continuously improving model. Uh so you're you're you're kind of like going back and forth between them and iterating and and that's how the model improves.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-07-40.jpg]]

### 07:41 Async RL and staleness

**[07:41](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=461s)** Uh so it turns out that like the math of RL prefers this to be done sequentially. So first you do your roll outs then you train and update your model then you you take that model update send it back to your roll out side so that the new roll outs you generate are from that new version of the model. Uh but the problem is that this wastes a ton of idle compute. Um there are ways to like share the GPUs between the two but I think uh especially with agents um

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-08-08.jpg]]

**[08:08](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=488s)** what's much better is that if you actually are continuously doing both in parallel, asynchronously. Um this is better because you can like pack your GPUs, get high utilization from them, and uh not waste money. But the downside is that um your rollouts that you generated were very likely from an old copy of the model. And this is what people refer to as staleness in asynchronous RL. Basically uh rollouts were generated generated by V1.

**[08:36](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=516s)** Uh the current model that you're training is V3. Are those rollouts still useful for V3 if the model's gotten better since then? Um and this is like one of the reasons why it was

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-08-46.jpg]]

**[08:46](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=526s)** unstable. Another reason why it was unstable is actually purely at the systems level. There's a lot of details that can show up as differences in between what the trainer thinks it's training and what the samplers think we're training. Uh basically at all these different levels of the stack, there can be these like small differences in behavior. And that means that like in in the math of RL, I think the the idea is that both both sides of this think they're doing the same thing.

**[09:15](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=555s)** They think they're learning from the same data, training like the same distribution. Um but actually it's like slightly different. And so the the solution that I'll present here is accounting for these differences um broadly with like kind of the simplest set of fixes that will correct for this mismatch without drowning out the signal of the the training loop.

### 09:38 A stable RL recipe

**[09:38](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=578s)** So yeah, what's the recipe? Here it is. Uh we start from GRPO. This is uh what DeepSeek introduced for DeepSeek R1 and since then has become kind of a cornerstone of of doing RL on language models. Uh we add something called masked importance sampling. This is correcting for token-wise mismatch. And this mismatch is not just the mismatch from all the systems level stuff that I pointed out. Uh it's also from the staleness as well.

**[10:05](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=605s)** So if an old version of the model would have sampled a different token here, uh the ratio between the can be can be very different and then uh this is a mismatch that we want to correct for somehow. And and uh I won't go too much into details here about how these mechanisms work, but uh I will you know reference them. Um and then the second is score centering. So even though we're correcting for each token-wise mismatch, what ends up happening is over the course of training whatever mismatch is still remaining accumulates and it kind of accumulates in the the weights themselves.

**[10:39](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=639s)** Like the latest version of the model is slightly different than uh what it should be even though we've like corrected for the most obvious differences. Um and so this score centering approach is it basically removes this drift over the course of training uh not just at each token or at each step. Um it it kind of like builds up a term that accumulates with the drift and removes it. Um and then the last thing is top P sampling uh

**[11:04](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=664s)** with mask replay. So top P is is one of the parameters used when you sample from a language model. Basically says only consider the top P of the of the distribution, P being like 0.98 0.95. Basically only the tokens that have probability mass greater than 95 uh or greater than 5%. Um and so it just removes a bunch of very rare likely bad tokens that can just never be sampled from. And so if your sampler decides to only sample from these tokens, but your trainer decides unluckily to sample one of these rare tokens, this mass mismatch can be basically catastrophic if you don't correct for it.

**[11:40](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=700s)** So we correct for it. Um it turns out actually in the math of score centering that if you're doing top P sampling like this, that actually the the technique we we use to do score centering uh is exact instead of approximate cuz if you don't do top P, it's actually only an approximate correction for drift. So all this is to say that uh

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-11-58.jpg]]

**[11:58](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=718s)** with this recipe uh things get much much better and much more stable. Um and this is a this basically just an ablation that that we did on Qwen 3.6 35B of the MoE. Um it's trained on the code environments with evals on Stable Bench Pro and the hard 51 subset. Um, basically what this shows is an ablation of these different techniques, uh, putting them all together showing like much more stable training, uh, than any of uh, the alternatives that we've tested here.

**[12:32](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=752s)** Um, so yeah, I think the that's all well and good, but I guess the question is like how far can we push this recipe?

### 12:38 Why RL on Modal is different

**[12:38](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=758s)** Does it actually scale? Does it Does it work for broad problems? Uh, before I talk about that, I think I want to talk briefly about why we care about RL at Modal and like some things about doing RL on Modal are different. I kind of want to just like get into that a little bit first. Um, so yeah, first why Modal for agent RL in particular? Well, we do training. We just released uh, clusters as GA uh, last week I think or a week before.

**[13:03](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=783s)** Um, we also do inference really well. We have bunches of endpoints. Uh, we've We've done a a lot of the hard work around doing LLM inference at scale. Um, and the environments you need they run in Modal sandboxes. So like just naively we have all of the kind of infra primitive layers

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-13-18.jpg]]

**[13:18](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=798s)** like or infra primitives that you'd want to be able to compose into like a full production agent RL training system.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-13-26.jpg]]

**[13:26](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=806s)** The problem The only problem actually, uh, cuz all that sounds great, but the only problem is that our capacity model's very different compared to other people. Um, the reason for that is we aggregate tons of capacity across many different providers. Here there's three pictured, but in reality it's like 15 or 20 at this point. Um, we We run on all the hyperscalers, but we also run out a bunch of Neo Clouds. Um, and we handle all of the kind of like GPU health and reliability concerns.

**[13:54](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=834s)** Uh, but this is great, but uh, it's great for reliability. It's great for kind of like fast and flexible scheduling. It gets us around compute shortages. Uh, but it also fragments our compute pool. So if you want to schedule large training clusters, it's actually quite difficult in this like multi-provider multi-region fleet. Uh, we've engineered it so that we can schedule clusters pretty quickly up to like four nodes or eight nodes, uh but once you get past that to 16 nodes or 32 nodes, uh it gets pretty painful.

**[14:25](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=865s)** It takes a really long time to find like a contiguous block of all these nodes. Um and in RL this is particularly bad because in RL we generally have especially for agent RL, we have like two two inference GPUs for every training GPU. So two thirds ish of your cluster is actually just stuck doing inference. Um so if you're scheduling an eight node cluster max you're probably only using two or three of those nodes for for the trainer side and most of it's just spent doing inference.

### 14:55 Sparse weight updates

**[14:54](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=894s)** Um

**[14:55](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=895s)** it would be really great if we could move these inference GPUs out of the cluster.

**[15:01](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=901s)** And one reason why that we think we can do this is because uh during RL

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-15-06.jpg]]

**[15:06](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=906s)** the weight updates the actual like gradients that you're applying to your model end up being incredibly sparse and there's two reasons for that. But um yeah essentially if you if you take the model at step T and subtract the the new model T minus T plus one from it or sorry take the model at T plus one subtract T uh you get this delta and it turns out that even though the full model weights at each step are very dense and very large uh the updates themselves are incredibly sparse.

**[15:34](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=934s)** 100 X or 1,000 X uh as sparse. So you can actually just feed this to off the shelf compression and it turns out that the amount of data you need to communicate from the yeah from the trainer to the rollout engines goes down by a factor of 1,000. This means that you can actually move

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-15-52.jpg]]

**[15:52](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=952s)** your inference GPUs outside of the cluster. And so actually for the for the run that I mentioned uh of Clean 3.6 we ran the training cluster. I think it it landed somewhere in GCP but the inference GPUs actually ran all across our fleet and all the different hyperscalers and Neo Clouds that we run across. Um and it turns out with this like sparse delta compression technique you can do this. Uh it works well and it does not introduce like bad performance.

**[16:19](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=979s)** Um.

### 16:21 Mixing GPU types for rollouts

**[16:21](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=981s)** Not only that, we we actually fragment our roll out fleet across different GPU types. So again, because the we have fragmentation due to all the different providers we run on, uh but we also have fragmentation because we have a lot of different GPUs that different customers want to use. Uh it'd be really great if we could leverage as many of them as possible for our RL runs and that's that's what we've done. Um. Each of these GPU types they they increase the mismatch potentially.

**[16:46](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1006s)** So if the trainer is running in V 200 uh but your roll outs are running in H 100 or A 100, there are hardware level differences in the the kernels, the math you can run that implement the model and so this like increases more and more mismatch which traditionally should cause your training runs to destabilize.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-17-04.jpg]]

**[17:04](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1024s)** Um. This is just kind of like a graph to show uh how many requests are being processed by each GPU type in the run we did over the course of training. So actually the recipe that I mentioned uh is capable of handling this amount of mismatch that we throw at it, which uh yeah, I think is like kind of unprecedented. I think this just goes to show how much we've figured out the science of RL over the past year or two.

**[17:33](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1053s)** Um. Basically this shows that you have up to like four or five times as much mismatch uh but the training reward and gradient norm everything is is training as stably as it was uh in the homogeneous case which is basically running training on B 200s and inference on B 200s.

### 17:56 15% cheaper rollouts

**[17:56](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1076s)** And kind of a bonus like a side effect of this is that uh the roll outs that we run for this full training run are actually 15% cheaper. And that's because the the demand for the high end GPUs like B 300s uh means that the price is just generally higher. But if you can actually run your roll outs cheaply on on cheaper hardware that there's less demand for, like the overall cost of doing this run is is significantly lower. This is actually without any inference tuning for each GPU type.

**[18:22](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1102s)** We're just doing like the basic off-the-shelf inference recipe for each GPU. If you actually decided to uh you know optimize each individual deployment for each GPU type with for example different levels of quantization in the model

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-18-36.jpg]]

**[18:36](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1116s)** um you could actually probably make this significantly more cheap. We just uh this is not the focus of this work but uh but yeah. Oh, I did also maybe I forgot to mention

![[raw/assets/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso/00-18-46.jpg]]

**[18:46](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1126s)** but in this case there are cases where like for example H200 we have two different pools of H200s. That's because we run two different uh quantizations of the model uh on H200s. So we have one H200 pool doing it at BF16 which is like the the safest way to do it but we have another running at FP8 uh and again like the the correction that we do can like drown out the mismatch that's introduced by even excessive quantization of the model and still learn from these quantized rollouts.

### 19:16 Own your stack

**[19:15](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1155s)** Um

**[19:17](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1157s)** so yeah, I think the the point I'm trying to make here is that um like we've released this. There's a blog post that where we go into like all of the technical detail. Uh we'll be releasing the source code for it very soon. Uh it's based on Miles and SGLang the the reinforcement learning framework and the inference engine. And um I think the the the takeaway is that um I do believe that if you want to be competitive in a world where a bunch of different competitors are running agent stacks you do need to to some degree own the full stack yourself or at least like build competency in every area of the stack.

**[19:51](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1191s)** Um I think a lot of work traditionally ends at this agent harness but actually um the vertical integration across all of this is just extremely important in a in a hyper competitive uh industry. We see this again in certain industries like coding um but I think uh we we also see it in other industries and it's only going to keep growing I think. Um and of course like if you're building agent deployments you own everything up the stack as well and vertically integrating across all of this is is important uh for maintaining kind of competency and and competitive edge.

**[20:27](https://www.youtube.com/watch?v=3nDMYV-QHLs&t=1227s)** Um, yeah, you should own your own agent in RL. And it's actually possible now because the science has been figured out and there are very good tools and very good infrastructure that lets you do that. Um, that's all I got. So, thanks. We're We're working on hard problems. Come visit our booth and and talk to us.

