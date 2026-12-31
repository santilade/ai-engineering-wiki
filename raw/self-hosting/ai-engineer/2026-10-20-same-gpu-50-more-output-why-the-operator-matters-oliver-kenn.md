---
title: "Same GPU, 50% More Output: Why the Operator Matters — Oliver Kennon, SemiAnalysis"
url: https://www.youtube.com/watch?v=3axY1wz2OvA
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-20
captured: 2026-12-31
duration: 17:42
language: en
transcript_source: auto-captions
frames: 12
frames_dir: raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> Buying GPUs gives you potential. The operator decides how much useful work you actually get out of them. Oliver Kennon looks at compute as a commodity market: on the same B200 chip, the serving stack alone can deliver about 50% more output. Cluster security is part of whether intelligence is "useful". SemiAnalysis's ClusterMAX rates operators, and rental price and production cost are different numbers. Your spot on the cost curve depends on your competitors, not just you. He closes on what it takes to build credible compute grades and futures.
>
> Chapters:
> - 00:00 Intro
> - 01:05 Compute is a commodity market
> - 02:21 GPU hours are the input, intelligence is the output
> - 03:23 Same B200, ~50% more output
> - 04:45 What counts as useful intelligence
> - 06:33 Rating operators with ClusterMAX
> - 07:48 Rental price vs. production cost
> - 10:01 Your cost position is relative
> - 12:41 Grading comparable compute
> - 14:13 What compute futures can hedge
> - 15:54 Takeaways
>
> Oliver Kennon, SemiAnalysis: https://semianalysis.com
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Intro
- 01:05 Compute is a commodity market
- 02:21 GPU hours are the input, intelligence is the output
- 03:23 Same B200, ~50% more output
- 04:45 What counts as useful intelligence
- 06:33 Rating operators with ClusterMAX
- 07:48 Rental price vs. production cost
- 10:01 Your cost position is relative
- 12:41 Grading comparable compute
- 14:13 What compute futures can hedge
- 15:54 Takeaways

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=3axY1wz2OvA&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=3axY1wz2OvA&t=12s)** Thank you everyone for taking the time to be here today. My name is Oliver Cannon. I'm a research analyst at SemiAnalysis. Um time and attention are the most valuable things any of us have. Uh unless of course you're an early stage investor in OpenAI or Anthropic. Um with that, uh let's get into it. Uh not all GPUs are deployed the same. A GPU falls to the level of the operator. Um buying hardware gives you potential.

**[00:38](https://www.youtube.com/watch?v=3axY1wz2OvA&t=38s)** Uh operating capability is what determines how much useful work you actually are able to deliver. Uh that leads us to the question I will attempt to answer with all of you today. Who can produce the intelligence you need at the lowest cost? Cost matters. Uh who uh in today's presentation I want to show you guys why and how operating capability changes that cost and why it matters in the commodity market that is compute.

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-01-04.jpg]]

### 01:05 Compute is a commodity market

**[01:05](https://www.youtube.com/watch?v=3axY1wz2OvA&t=65s)** What matters in a commodity market? Um a lot of tech investors or technologists may not be familiar with this framework. Um so a little crash course. Uh in a commodity market producers compete to deliver comparable output. Uh a lower production cost gives more room to compete when prices fall. Uh that's what a cost curve shows. Producers lined up by what they spend to deliver the same usable work. If two producers earn the same price, the one spending less to deliver the work gets to keep more of it.

**[01:36](https://www.youtube.com/watch?v=3axY1wz2OvA&t=96s)** Pretty simple, right? For us, intelligence is the economic output we care about. Eventually, our North Star metric will be price per successfully completed task at the required quality. Uh unfortunately, we're not quite there yet. That's a pretty hard thing to standardize. Um today price per token is a useful practical proxy, especially for comparable workloads and quality requirements and gets us closer to delivered output, much closer than the often quoted uh all you finance bros out here will have heard this uh GPU uh dollar per hour price.

**[02:13](https://www.youtube.com/watch?v=3axY1wz2OvA&t=133s)** Um or as we view it, a cost. Um we view GPU hours as a measure of input, not

### 02:21 GPU hours are the input, intelligence is the output

**[02:21](https://www.youtube.com/watch?v=3axY1wz2OvA&t=141s)** output, the cost versus price distinction. Customer prices are different from the producer's cost of doing the work.

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-02-30.jpg]]

**[02:31](https://www.youtube.com/watch?v=3axY1wz2OvA&t=151s)** GPU hours are the input, intelligence is the output. Uh on this slide, we can visualize the inputs needed to create useful intelligence. Uh we start with hardware and electricity, GPUs uh for the the this presentation. Software and operations can be thought of as a multiplier on those first two inputs, with the end product being useful intelligence. The operator is who chooses and implements the software that serves the model and keeps requests moving through the system.

**[03:03](https://www.youtube.com/watch?v=3axY1wz2OvA&t=183s)** The machines might be available, but you still need someone to make them deliver responses customers can actually use. What matters is how much useful work you get and whether it meets your requirements for the specified task. The conversion can differ with the same kind of chip. Let's look at that in the measured example.

### 03:23 Same B200, ~50% more output

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-03-24.jpg]]

**[03:23](https://www.youtube.com/watch?v=3axY1wz2OvA&t=203s)** Here's a

**[03:24](https://www.youtube.com/watch?v=3axY1wz2OvA&t=204s)** concrete example from our inference act public inference act calculator. You guys can all check it out, semi-analysis.com. Uh both estimates use B200 GPUs serving the same model with roughly 8,000 input tokens and 1,000 output tokens, a pretty standard ratio. The P50 target is 100 output tokens per second for each user. Uh the serving stack is the software handling the model's responses.

**[03:50](https://www.youtube.com/watch?v=3axY1wz2OvA&t=230s)** In the P90 scenario, one of these stacks gives about 200 generated output tokens per second, while the other one gives about 300. That's a big difference and comes down to software, settings, and number of requests running. All choices made by the operator. Same chip, same target interactivity, about 50% more output.

**[04:16](https://www.youtube.com/watch?v=3axY1wz2OvA&t=256s)** That's a lot. So, what does that mean for the buyer's bill? What does that

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-04-24.jpg]]

**[04:24](https://www.youtube.com/watch?v=3axY1wz2OvA&t=264s)** intelligence actually cost the customer? For this this example, let's assume the hourly bill is the same for both deployments and both meet your requirements. At roughly 1 and 1/2 times the output, your rental spend per acceptable token is proportionally lower. That is to say, the hour buys you more usable and useful output.

### 04:45 What counts as useful intelligence

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-04-46.jpg]]

**[04:45](https://www.youtube.com/watch?v=3axY1wz2OvA&t=285s)** What

**[04:46](https://www.youtube.com/watch?v=3axY1wz2OvA&t=286s)** counts as useful intelligence? Useful intelligence has to do the job you hired it to do. Pretty simple, right? The answer needs to be good enough for the task, arrive quickly enough, and be available when you need it. Your information also needs to stay within the access boundaries you you've agreed upon. AKA, it needs to be secure. This is an overlooked requirement that is not captured in the chip's performance metrics, but it is essential for a chip to be usable and useful.

**[05:15](https://www.youtube.com/watch?v=3axY1wz2OvA&t=315s)** In our published security work, we found monitoring access that exposed another customer's logs and metrics. This is a case, and an unfortunately common one at that, where the GPUs were fast, and in the case I'm referencing, really, really fast, which makes the whole thing sadder. Uh and the service still failed horrifically. Um ensuring cluster security takes ongoing work, just as delivering the promised performance does.

**[05:42](https://www.youtube.com/watch?v=3axY1wz2OvA&t=342s)** In most cases, it is the operator that owns that responsibility.

**[05:48](https://www.youtube.com/watch?v=3axY1wz2OvA&t=348s)** Someone has to make the system work in production. Suppose a faster serving update becomes available. Someone has to test it on the customer's workload, check whether the output still meets the requirements, and then decide when, where, and how to deploy it. That means checking the actual responses, testing it under load, and keeping a way to return to previous version if the update causes problems once it's deployed.

**[06:14](https://www.youtube.com/watch?v=3axY1wz2OvA&t=374s)** Once it is deployed, someone has to maintain it and respond when issues come up. That work may sit with your provider, your own team, or both. Irregardless, you need to know who's responsible and whether they can actually do it.

### 06:33 Rating operators with ClusterMAX

**[06:33](https://www.youtube.com/watch?v=3axY1wz2OvA&t=393s)** So, how do we assess the operator? Uh Semi

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-06-36.jpg]]

**[06:36](https://www.youtube.com/watch?v=3axY1wz2OvA&t=396s)** Analysis ClusterMax, we're in version 3.0 at this point, uh assesses operating cap- capability on managed GPU clusters, couple couple hundred, uh growing. Please reach out if you want to be on ClusterMax 4.0. Um we look at provisioning, reliability, monitoring, and security. Uh hands-on testing, documentation, and customer feedback help us understand how the service runs, not just on a good day, but also when a machine fails.

**[07:05](https://www.youtube.com/watch?v=3axY1wz2OvA&t=425s)** I want to take the chance to reiterate that ClusterMax ratings apply to managed clusters, uh different from bare metal, very different. Um with bare metal, more operating work usually sits with the customer. Uh applying a managed service rating there does not automatically cover every product a provider sells. The tiers are relative to peers. Little bit of a tongue twister. Uh I nailed it, pretty happy with that. [laughter] And pricing and availability are also important factors in this assessment.

**[07:35](https://www.youtube.com/watch?v=3axY1wz2OvA&t=455s)** Uh these are metrics that do not directly measure uh token output, uh but are incredibly important. Obviously, very important. Uh assessment helps us understand who can deliver. Now we can move on to the next question.

### 07:48 Rental price vs. production cost

**[07:48](https://www.youtube.com/watch?v=3axY1wz2OvA&t=468s)** What does it actually cost to produce useful intelligence? Let's start with a compute bill and other costs that producers still has to cover. Rental

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-07-58.jpg]]

**[07:58](https://www.youtube.com/watch?v=3axY1wz2OvA&t=478s)** price and production cost are different. In our example, GPU provider the GPU provider rents out hours, the inference a producer buys those hours and sells responses. The rental bill is revenue to the provider and an input cost to the inference producer. The GPU owner pays for the equipment, power, space, and support. The inference producer's full cost includes rent plus whatever software, staff, and other services it pays for beyond that rental.

**[08:25](https://www.youtube.com/watch?v=3axY1wz2OvA&t=505s)** If the inference producer owns its own it equipment instead, we spread the equipment investment over its working life and add running costs. What the producer charges and what it spends are separate numbers. To understand the cost of useful intelligence, we need to know how much useful work

**[08:40](https://www.youtube.com/watch?v=3axY1wz2OvA&t=520s)** the spending actually produces. Uh better operations lowers that cost of useful intelligence. The B200 comparison showed why the amount of output matters. More acceptable responses from the same paid hours can spread the inference producer's rental expense over more useful work. For a producer that owns its GPUs, the same logic spreads the equipment investment and running costs over more output. Count all the spending needed to deliver the service over the same period, then divide by the output customers can actually use.

**[09:13](https://www.youtube.com/watch?v=3axY1wz2OvA&t=553s)** That gives us cost for acceptable token for a comparable workload. Better operations also require investment. Testing an update, deploying it safely, uh and keeping it working take people and money. The extra output has to justify the extra spending. Uh this advantage can persist when a team repeats that work as software and workloads change.

**[09:39](https://www.youtube.com/watch?v=3axY1wz2OvA&t=579s)** But one good benchmark doesn't establish it. You have to earn it every single day. Each new workload still needs checking, but a repeatable operating process from what we've observed can support a lasting cost advantage and a price advantage, too. Even if you do keep improving, though, your competitors are not sitting still.

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-10-00.jpg]]

### 10:01 Your cost position is relative

**[10:01](https://www.youtube.com/watch?v=3axY1wz2OvA&t=601s)** Your position on the cost curve is relative. This is this slide out of all the slides should make clear the importance of the commodity framework in all of this. Your position on the cost curve depends on what your competitors can deliver, not just yourself. It's a relative measure. Here's a simple hypothetical. We're comparing the same task, the same required quality using made-up cost units. I like to imagine bars of gold.

**[10:26](https://www.youtube.com/watch?v=3axY1wz2OvA&t=626s)** Your full cost per successful task falls from 10 to 8. In the same period, your competitors falls from 6 to 12. You improved. That's awesome. But both of you did. And in this example, you started as the cheaper producer and ended as the more expensive one. That gives the competitor more room to lower its selling price, provide provided customers find the two services equally acceptable.

**[10:52](https://www.youtube.com/watch?v=3axY1wz2OvA&t=652s)** Getting better does not automatically move you ahead. Applying the commodity framework makes you realize that you have to compare your your cost for useful work on a relative basis. Comparing your own product with what your competitors can deliver. That comparison can be easy to overlook in moments like today, where demand far outstrips supply and will for the foreseeable future. Two to three years.

**[11:17](https://www.youtube.com/watch?v=3axY1wz2OvA&t=677s)** Visibility. Good. Scarcity

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-11-22.jpg]]

**[11:22](https://www.youtube.com/watch?v=3axY1wz2OvA&t=682s)** can obscure those differences. When demand is strong and supply is constrained, producers with very different costs can can find customers. Strong revenue can make those differences feel less urgent. If you're a CEO, why would you focus on your precious time and energy and money shoring up your spot on the cost curve when you can be building a massive new data center? Uh in moments like this, it's important to step back and have a little perspective. Uh take a little historical perspective.

**[11:49](https://www.youtube.com/watch?v=3axY1wz2OvA&t=709s)** Uh every commodity in the history of humanity has had swings in supply and demand. Just because we don't see when that will be yet does not mean that this cycle will be any different. Uh unless you're a total AI maxi, which some of us are. So, I'm very open to being wrong. I'm wrong every day. Um but I would say if you're a business with leverage, you need to be especially conscientious of this. Being proactive with your built with building your cost advantage uh might be not be as sexy as making your top line bigger, but it matters deeply if you want to survive through a business cycle.

**[12:22](https://www.youtube.com/watch?v=3axY1wz2OvA&t=742s)** Uh that's why you want to build your operating capability and cost advantage while you have the opportunity uh when the sun is shining, when you can raise capital. Uh they matter even more when customers have more choices to make and prices come under pressure. So, how do we make clear what uh the buyer actually gets?

### 12:41 Grading comparable compute

**[12:41](https://www.youtube.com/watch?v=3axY1wz2OvA&t=761s)** Comparable compute needs clear grades. Now, let's look at the compute uh that an intelligence producer is buying. We've already seen that the same chip can deliver different results depending on how it's operated. Uh in two offers for B200 GPU hours can include different services and leave different operating jobs with the customer. A commodity framework needs a way to describe these differences so buyers know which services they can treat as comparable.

**[13:08](https://www.youtube.com/watch?v=3axY1wz2OvA&t=788s)** That's the job of a grade. The grade describes a particular compute service and what its buyers can expect. It doesn't make intelligence interchangeable across every task. Once we've defined that service, we can ask what its rental price tells us. What does a rental

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-13-28.jpg]]

**[13:28](https://www.youtube.com/watch?v=3axY1wz2OvA&t=808s)** price benchmark measure? Uh a rental price benchmark summarizes the price of GPU hours within its defined market. It isn't the producer's production cost or a measure of intelligence delivered. We need to know where those prices come from. An advertised offer and a completed trade are not the same thing. Service scope, contract terms, uh whose prices are sampled and how they're combined all shape that reference point.

**[13:56](https://www.youtube.com/watch?v=3axY1wz2OvA&t=836s)** Uh operating quality can influence those prices without the index measuring it separately. Running a rental reference doesn't tell you how much useful work your deployment will produce. To use it as a hedge, you need to understand how it tracks the rent you actually pay or earn.

### 14:13 What compute futures can hedge

**[14:13](https://www.youtube.com/watch?v=3axY1wz2OvA&t=853s)** Uh what

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-14-14.jpg]]

**[14:14](https://www.youtube.com/watch?v=3axY1wz2OvA&t=854s)** can compute futures hedge? There's been a lot of excitement lately about compute futures. For all of you that don't know, a futures contract has a standardized term for future delivery or cash settlement. Cash settlement depends on a price reference. Buyers and sellers both face uncertainty about rental prices. Think back to the serving stacks and monitor in the monitoring failure. Assessing who runs the system helps describe the service buyers get.

**[14:39](https://www.youtube.com/watch?v=3axY1wz2OvA&t=879s)** That helps us define grade so buyers know which compute services are comparable. The benchmark then needs to track the rent they actually pay or earn. That's why I make this argument. Rating the operator is an essential building block for building a credible compute futures market. A rating informs that work. It doesn't by itself define a futures grade, establish a sound benchmark, or create enough trading to buy and sell easily.

**[15:06](https://www.youtube.com/watch?v=3axY1wz2OvA&t=906s)** It also doesn't necessarily make a hedge effective. A rental price hedge can help offset rental price changes. It does not fix a failed deployment or ensure that your customer pays. Charging more than the index does not by itself make it a bad hedge. What matters is whether changes in the reference track changes in your rent. Unexpected changes in that relationship leave real price risk.

**[15:31](https://www.youtube.com/watch?v=3axY1wz2OvA&t=931s)** Those tool Those tools can help you understand what you're buying and manage the rental price risk. For an intelligence producer, rent is one part of the cost. The operator still has to turn that compute into work that the customer can actually use. This brings us full circle.

### 15:54 Takeaways

**[15:54](https://www.youtube.com/watch?v=3axY1wz2OvA&t=954s)** So, a GPU falls to the level of the operator. So, who can produce the intelligence you need at the lower cost? At the lowest cost. The producer who can repeatedly meet your requirements at the lowest full cost per successfully completed task. Count everything spent to deliver the service, then divide by the output that the customer can actually use. Operating capability affects both sides of that equation, what you spend and how much more useful work you can deliver.

**[16:22](https://www.youtube.com/watch?v=3axY1wz2OvA&t=982s)** Also, your position depends on that of your competitors. You can improve and still fall behind if your competitors improve faster than you. That's why understanding the operator matters through the cycle, not just at one point in time. Uh especially when customers have more choices and prices come under more pressure. In conclusion, if you just walked in and want the TLDR, this is it. A GPU falls to the level of the operator.

![[raw/assets/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn/00-16-48.jpg]]

**[16:50](https://www.youtube.com/watch?v=3axY1wz2OvA&t=1010s)** Help build a better informed compute market. Ladies and gentlemen, thank you so much for your time today. At SemiAnalysis, we know that markets do not become informed and efficient on their own. We seek to be an active engaged partner in that work. It takes two to tango though. Uh ideally more than two actually. Um If you'd like to partner with us, uh contribute, or join the team, we would love to hear from you. We are always hiring great people. Please reach out.

**[17:17](https://www.youtube.com/watch?v=3axY1wz2OvA&t=1037s)** If this resonated, uh please go ahead and email sales@semianalysis.com uh for partnership opportunities. Uh and if you're interested in potentially joining the team, my email is kennon@semianalysis.com, k e n n o n. Um thank you all for listening and have a fantastic rest of your day. [applause]

