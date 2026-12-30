---
title: "What's New in Inference Engineering — Philip Kiely, Baseten"
url: https://www.youtube.com/watch?v=75ckHC2LU_0
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-19
captured: 2026-12-30
duration: 19:09
language: en
transcript_source: auto-captions
frames: 19
frames_dir: raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> TurboQuant reached twenty million people in March, and the memory stock index dipped because everyone assumed the KV cache had just halved. Philip Kiely had published Inference Engineering weeks earlier and watched a technique he had not covered go viral. So his team did the math. Four bit cache instead of eight does double effective bandwidth, but the extra decode computation cuts tokens per second by more than half: unacceptable in a data center, close to ideal on a memory starved machine in your basement. That split runs through the talk. Local inference is get it working, then make it less dumb. Data center inference is get it working, then make it less slow. And the biggest change since February is that data center optimizations increasingly come out of a dedicated training process, blurring the line between training and inference.
>
> He walks the big three. Quantization, where the data center answer stayed four bit weights rather than a compressed cache. Caching, where the question is now compaction: a learned bottleneck cross attends fixed query vectors against the full KV cache and emits compact keys and values in one forward pass. And speculation, where the field moved fastest. Small draft models from the same family were never good drafters; training one on the target's hidden states worked far better; then a diffusion drafter arrived that proposes eight or sixteen tokens at once, and in production it more than tripled acceptance over the previous best. Days before the talk, a newer method paired it with a sequential drafter. And retraining the speculator continuously on live prompts lifts acceptance twenty percent to double, if you can afford storage, compute, and permission.
>
> Speaker info:
> - https://x.com/philip_kiely
> - https://linkedin.com/in/philipkiely
> - https://baseten.co
> - https://philipkiely.com
>
> Timestamps:
> 0:00 - Three years at the World's Fair, and a book
> 2:30 - Two kinds of inference engineering: local and data center
> 3:52 - Training for inference blurs the handoff
> 5:20 - What happened to TurboQuant
> 7:37 - Where four bit quantization actually lands
> 9:28 - KV compaction and a learned cache
> 12:11 - Speculation, from small models to trained drafters
> 13:32 - DFlash: diffusion for drafting
> 15:11 - DSpark, and continuous speculator retraining
> 17:04 - What comes next
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/75ckHC2LU_0-youtube-fb112da21cab1034f68b
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Three years at the World's Fair, and a book
- 02:30 Two kinds of inference engineering: local and data center
- 03:52 Training for inference blurs the handoff
- 05:20 What happened to TurboQuant
- 07:37 Where four bit quantization actually lands
- 09:28 KV compaction and a learned cache
- 12:11 Speculation, from small models to trained drafters
- 13:32 DFlash: diffusion for drafting
- 15:11 DSpark, and continuous speculator retraining
- 17:04 What comes next

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Three years at the World's Fair, and a book

**[00:12](https://www.youtube.com/watch?v=75ckHC2LU_0&t=12s)** Um I am here to talk about what is new in inference engineering. So hi I'm Philip and I'm here because I wrote a book. Uh this is my third

**[00:22](https://www.youtube.com/watch?v=75ckHC2LU_0&t=22s)** year at the AI engineer worlds fair. This is my favorite conference in the entire world. It's the highlight of the calendar every single year. I really got my start as a speaker and as an engineer here in 2024. I came back in 2025 and did a bunch of stuff. I'm here again. I love it here and I'm very thankful to the organizers for always having me. Um I wrote

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-00-44.jpg]]

**[00:44](https://www.youtube.com/watch?v=75ckHC2LU_0&t=44s)** this book called Inference Engineering. We published it three or four months ago and I've just been overwhelmed by the response. Uh we've

**[00:52](https://www.youtube.com/watch?v=75ckHC2LU_0&t=52s)** done more than uh I yeah I published it in on February 23rd. Um at this point we've

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-00-58.jpg]]

**[00:58](https://www.youtube.com/watch?v=75ckHC2LU_0&t=58s)** done more than 11,000 paper copies. We're coming up on 30,000 digital copies and 24 million people around the world or 24 million Twitter accounts. So we'll see how many people that actually is um have seen something out of inference engineering. And with all of this, you know, great reception, there has been one question that people have been asking me.

**[01:22](https://www.youtube.com/watch?v=75ckHC2LU_0&t=82s)** Why in the world would you do this? Like why would you write a book about something that's changing so fast? Well, you know, I believe that a lot of the principles of inference engineering at this point have been pretty solidified and there's a lot that we can, you know, learn and and kind of repeat over generation and generation of model. But today I'm

**[01:42](https://www.youtube.com/watch?v=75ckHC2LU_0&t=102s)** here to talk about what's new in inference engineering. This is the first public addendum of all new information since the book came out. We are going to review the inference engineering principles a little bit and then we're going to talk about all the stuff that's happened since February 23rd of 2026 in the inference world. We're going to talk about what happened to Turboquant. Talk a little bit about KV compaction. We're going to spend a lot of time on deflash and some other new exciting things in speculative decoding.

**[02:10](https://www.youtube.com/watch?v=75ckHC2LU_0&t=130s)** And then I'm going to do a little bit of prognosticating, a little bit of forecasting of what I think is going to happen in influence coming up here and what I'm excited about. You know, hopefully being able to talk about next time you guys see me up here. Cool. So,

**[02:26](https://www.youtube.com/watch?v=75ckHC2LU_0&t=146s)** let's get started. So, you know, one thing I've been identifying

### 02:30 Two kinds of inference engineering: local and data center

**[02:30](https://www.youtube.com/watch?v=75ckHC2LU_0&t=150s)** now out of tons and tons of conversations with people about influence is a handful of of shared principles. And

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-02-38.jpg]]

**[02:38](https://www.youtube.com/watch?v=75ckHC2LU_0&t=158s)** one of the big ones I was on this uh podcast the other day with uh so uh we were talking about inference and you know there's two types of inference engineering that have really emerged. There's local inference where the overwhelming strategy is just get it working on whatever hardware you have by squishing the model with quantization, distillation, pruning, however you can, you know, splitting it across whatever GPUs you happen to have in your house.

**[03:05](https://www.youtube.com/watch?v=75ckHC2LU_0&t=185s)** And first you get it working and then you make it less dumb. you take away whatever you know catastrophic issues all of this compression of the model has created and you try and get it back to that baseline intelligence running at a batch size of one and then there's there's my world which is the batch size and data center world where it's get it working you know just day zero get the build of VLM up get it working and then make it less slow do stuff like KVAware routing speculation disagregation and you know with within these two worlds I think that we a lot to learn from each other.

**[03:40](https://www.youtube.com/watch?v=75ckHC2LU_0&t=220s)** I am in this talk going to be focused on advances in data center oriented inference engineering because that's what I know but there's a lot of really cool stuff happening in the local world as well.

### 03:52 Training for inference blurs the handoff

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-03-52.jpg]]

**[03:52](https://www.youtube.com/watch?v=75ckHC2LU_0&t=232s)** So in the book in inference engineering I generally assume that the weights are a finished product and I do think that the handoff from training to inference is an important one to keep in mind and it's a good way of kind of delimiting the space. However, what I've found more and more recently is

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-04-10.jpg]]

**[04:10](https://www.youtube.com/watch?v=75ckHC2LU_0&t=250s)** that many optimizations for inference come from a dedicated training process. And so the lines between training and inference are getting blurriier and blurriier. And that's an interesting thing to keep in mind. We're seeing this cycle where

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-04-24.jpg]]

**[04:24](https://www.youtube.com/watch?v=75ckHC2LU_0&t=264s)** you get faster inference, which gives you more data, which you use to train a better model, which gives you faster inference, which gives you more data, and you just kind of like keep doing that until you're super rich. Uh so with with training for inference uh we have a bunch of new techniques to talk about across

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-04-42.jpg]]

**[04:42](https://www.youtube.com/watch?v=75ckHC2LU_0&t=282s)** what I like to call the big three. So we're going to talk about some news in quantization, some news in caching, specifically the the KV cache mechanism, and some news in speculation because these are, you know, there's a lot of other stuff in the world of inference, including some stuff I'm going to talk about at the end. But when it comes to the practical day-to-day of how do I make X model faster usually these are the three techniques that people are reaching for.

**[05:10](https://www.youtube.com/watch?v=75ckHC2LU_0&t=310s)** So first thing I publish a book it's February I'm feeling awesome about myself. I'm like wow everything you need to know about influence in one place.

### 05:20 What happened to TurboQuant

**[05:20](https://www.youtube.com/watch?v=75ckHC2LU_0&t=320s)** And then uh we uh we had some news in the quantization world. So just as a quick review, quantization is when we use a smaller, less precise number format in order to save ourselves on bandwidth, save ourselves on compute, make TTFT better, make TPS better. Uh, it's usually kind of hardware specific, gives you cost savings, but potentially degrades model quality a little bit.

**[05:46](https://www.youtube.com/watch?v=75ckHC2LU_0&t=346s)** And by the way, if you want to hear my whole rant about quantization, I did a talk at AI Engineer Miami last month about how quantization is is not necessarily as evil as it sounds and that there's many things you can do to preserve quality through that process. So I was feeling good about my treatment of quantization and then

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-06.jpg]]

**[06:06](https://www.youtube.com/watch?v=75ckHC2LU_0&t=366s)** 20 million people saw Toboquant and in fact it like made the memory stock macro dip for for a minute just because everyone was like oh memory is going to be so much more efficient now like we don't need any more flash memory uh which which was wrong but anyway it was this new quantization approach um that was popularized in March of this year that uses polar coordinates for quantization and allows you to quantize the KV cache down to four bits.

**[06:34](https://www.youtube.com/watch?v=75ckHC2LU_0&t=394s)** And it was like super hot and I was like, "Oh man, like there's this whole thing that that I left out." And like what what is this going to look like?

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-44.jpg]]

**[06:44](https://www.youtube.com/watch?v=75ckHC2LU_0&t=404s)** And so our team did a bunch of research on this. Um this is if you know uh shout out Waterlue intern on Twitter. Um Ali from our model performance team. Um I'm not sure if he's still an intern actually. Uh but yeah, he is from Waterlue. Um anyway, so he he wrote this great piece about the math behind turboquant. And basically the benefit you get out of turboquant is that you get to represent the KV cache with four bits instead of eight bits.

**[07:11](https://www.youtube.com/watch?v=75ckHC2LU_0&t=431s)** You save half the room and half the band and and you get effectively double the bandwidth when you're moving KV cache around in your system memory. But the drawback is pretty big um for turboquant. Turns out that you need to do additional computation in the forward pass to account for this during decode and it cuts TPS by more than half and that's just an unacceptable trade-off for a lot of the production use cases. So we we took a good hard look at toocquant

### 07:37 Where four bit quantization actually lands

**[07:37](https://www.youtube.com/watch?v=75ckHC2LU_0&t=457s)** but but are not using it for you know any any of these real workloads. We're we're still on the traditional NVFP4 quantization. That said it actually is a great technique for the local inference folks. So if you are running a model especially a long context language model on your local computer on GPUs in your basement um you have a very limited amount of memory that's the number one bottleneck and so anything that can free up memory from KV cache and allow you to put those longer sequences on there is going to be very valuable and the additional forward pass computation is going to be like less of a a drawback.

**[08:15](https://www.youtube.com/watch?v=75ckHC2LU_0&t=495s)** Um, so still Turboquant is a fantastic research paper, a really great technique that just ended up not being as applicable in the data center inference world as it might have first appeared.

**[08:27](https://www.youtube.com/watch?v=75ckHC2LU_0&t=507s)** Um, you know, instead we're focused on, you know, NVFP4 with a focus on quantizing the weights versus the KV cache. Um, you know, doing our best to find rough edges in the quantized weights. um make sure that we're not flattening out of probability distributions for the KV cache itself. Focusing instead on KV aware routing, KV offloading, KV sharing using uh you know nickel and using Nvidia Dynamo and other tools in order to move the KV cache around the system and potentially offload to CPU, ordinary memory, etc.

**[09:01](https://www.youtube.com/watch?v=75ckHC2LU_0&t=541s)** um versus trying to use uh to Turboquant to to compress it. Um and then we're also focused on quantization across modalities. Um so thinking about how can we apply the benefits of NVFP4 not only to language models but also to you know image and video models. Ali also wrote a lot of great stuff on Twitter about that which you should check out. So that said the KV cache is still very important.

**[09:26](https://www.youtube.com/watch?v=75ckHC2LU_0&t=566s)** Let's talk about it. Let's talk about KV

### 09:28 KV compaction and a learned cache

**[09:28](https://www.youtube.com/watch?v=75ckHC2LU_0&t=568s)** compaction. Again quick

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-09-30.jpg]]

**[09:30](https://www.youtube.com/watch?v=75ckHC2LU_0&t=570s)** review. KV cache. If you put in the same prompt with the same prefix, uh you get to reuse the tokens that you calculated prefill on last time. That makes your whole system faster and more efficient. Broadly, KV cache is lossless memory. There's only a couple sources of lossless memory. When we think about our inference system, we have the content of the prompt, the context, you have the the KV cache, and that's going to scale linearly with the amount of data you pass in.

**[09:58](https://www.youtube.com/watch?v=75ckHC2LU_0&t=598s)** And now if you're thinking about you know million token sequence lengths uh that actually gets pretty substantial. So a lot of people are thinking about how do you compress memory? How do you compress context? Agent harnesses will compress context. Rag search all these techniques that we've been talking about for years are a sort of compression of a larger context into something that you can give to a model. You can write to files. All of these things scale sublinearly with the amount of data that you have.

**[10:26](https://www.youtube.com/watch?v=75ckHC2LU_0&t=626s)** But what if there was a middle load? What if there was a way where you could get quite a bit of compression in the data that you remembering with near lossless information retention? So

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-10-38.jpg]]

**[10:38](https://www.youtube.com/watch?v=75ckHC2LU_0&t=638s)** we uh you know we have a lot of different ways that we can think of what to keep in the cache. You know recent compaction methods have shown that we can replace the cache with a much shorter one. We've got papers like attention matching and cartridges that have given really promising uh outcomes here with uh high compression ratios. But both of these are run at inference time. Again, one of the techniques I want to talk about or one of the themes I want to talk about is training for inference.

**[11:04](https://www.youtube.com/watch?v=75ckHC2LU_0&t=664s)** So in this case I want to introduce something called still by the base 10 research team where the synthesis on top of the cache where we're keeping a loaned representation of the information rather than a the information directly or a sort of deterministic subset of it is amotized

**[11:22](https://www.youtube.com/watch?v=75ckHC2LU_0&t=682s)** via training. So Charlie and Mudith from our post training team did a fantastic chalk talk at Kosa compile recently. Um it's up on YouTube. So I would encourage you to take a look at it if you're interested in learning about KV compaction. Um I do not unfortunately have the time or the genius to explain everything up here. Um but the the basic mechanism is that still is a perceivable bottleneck um that takes a fixed set of loan query vectors crossends it against the full KV cache and produces a set of compact keys and values in a single forward pass.

**[11:59](https://www.youtube.com/watch?v=75ckHC2LU_0&t=719s)** This creates a fast differentiable compressed memory that the LLM can attend to as if it was real context. So if you're interested in KV compaction, definitely check out Charlie and Mudith's work. Um it's been a

### 12:11 Speculation, from small models to trained drafters

**[12:11](https://www.youtube.com/watch?v=75ckHC2LU_0&t=731s)** really fantastic thing to learn about.

**[12:14](https://www.youtube.com/watch?v=75ckHC2LU_0&t=734s)** So that's two of the techniques. We've talked about quantization. We've talked about caching. The final one is speculation. And there's been a lot of change here. Um

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-12-24.jpg]]

**[12:24](https://www.youtube.com/watch?v=75ckHC2LU_0&t=744s)** as a review, uh speculative decoding, we're going to use draft tokens. We're going to verify them during the forward pass and we're going to use that to generate more than one token per forward pass. It helps a lot with tokens per second and it is a fully lossless optimization which is great because we don't have to worry about quality at all. Now in in the sort of history of speculation we started with speculative decoding. All of these are in the book.

**[12:49](https://www.youtube.com/watch?v=75ckHC2LU_0&t=769s)** Um you have spec where you use a small model from the same family to generate draft tokens. Turns out small models are like not great draft token generators. They're great small models. So we invented as an industry a bunch of new methods like Medusa where maybe just you add decoder heads to the model and then eventually Eagle 3 which was hey what if instead of taking a tiny model from the same family, we actually train a billion parameter model on the hidden states of the target model to generate draft tokens.

**[13:19](https://www.youtube.com/watch?v=75ckHC2LU_0&t=799s)** And that actually worked really well. And so, you know, as of of maybe February last year of of February of this year, Eagle 3 was the best method in speculation.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-13-30.jpg]]

**[13:30](https://www.youtube.com/watch?v=75ckHC2LU_0&t=810s)** Now, we got Dlash. Dlash is

### 13:32 DFlash: diffusion for drafting

**[13:32](https://www.youtube.com/watch?v=75ckHC2LU_0&t=812s)** even better. So, it's diffusion for speculation. Uh, Dlash creates a sequence of draft tokens instead of a single token. So the model is a diffusion language model which means it creates a whole sequence of tokens in the same way that a video or image generation creates a sequence of frames or a sequence of pixels and iterates over it rather than doing a auto reggressive token generation. Dlash models might be two or four times slower to run, but they're going to predict eight or 16 tokens at once um in that in that window while Eagle is only doing one at a time.

**[14:07](https://www.youtube.com/watch?v=75ckHC2LU_0&t=847s)** So a single D flash forward pass is faster than the entire eagle draft phrase and predicts more tokens. These tokens are able to cross attend to each other and generally create a higher acceptance rate because in speculation acceptance rate is everything.

**[14:23](https://www.youtube.com/watch?v=75ckHC2LU_0&t=863s)** So in the wild we're seeing a more than 3x improvement uh from deep flash. Um this is measured with a single B200 quen 38B. Um and we can see it versus Eagle. It's a substantial improvement in the tokens uh both the token acceptance rate and the tokens per

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-14-42.jpg]]

**[14:42](https://www.youtube.com/watch?v=75ckHC2LU_0&t=882s)** second. These deflash models are trained with a attention mask for birectional drafting. Um so the target model is going to provide the context. Um and within each block we're going to have a subset of clean tokens that are sampled and the attention mask is going to enforce causal consistency. Uh but it is still going to allow for birectional attention. um where in you know a traditional auto reggressive model you're only looking at the tokens in a

### 15:11 DSpark, and continuous speculator retraining

**[15:11](https://www.youtube.com/watch?v=75ckHC2LU_0&t=911s)** single direction. So that's why we're able to you know take advantage of this diffusionbased architecture

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-15-16.jpg]]

**[15:17](https://www.youtube.com/watch?v=75ckHC2LU_0&t=917s)** and then you know I thought I was done and then a couple days ago uh DSpark came out. Now Dlash we do have up and running in production. Uh DSpark is is new research. Um so this one I can basically only say like hey it exists. It's cool. We're looking at it. Um the difference versus Dlash, it still has that diffusion model, but it also pairs it with a sequential model. And the idea is that we're going to improve acceptance weights um by having these two models work together rather than having just the iterative speculator uh just the diffusion speculator or just the auto reggressive speculator.

**[15:54](https://www.youtube.com/watch?v=75ckHC2LU_0&t=954s)** So DSpark very exciting um but we don't have any production results with it yet to share. Um hopefully you know we'll have those for next time.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-02.jpg]]

**[16:03](https://www.youtube.com/watch?v=75ckHC2LU_0&t=963s)** Um what we do have production results though on is continuous speculator retraining. So this is we're back to Dlash here. Um and this is the idea that you know speculative decoding is very dependent on the actual content of the prompts and responses that you're looking at in your system. And so if you are continuously retraining on those prompts and responses in your live system, you can see a 20% to even 2x improvement in your token acceptance rates.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-32.jpg]]

**[16:33](https://www.youtube.com/watch?v=75ckHC2LU_0&t=993s)** This is actually like really hard to do. Uh it takes a lot of storage and you have to make sure that you have permission to use the data that you're processing in this way. Uh it takes a ton of compute and you have to move all of this information around. And if you change the underlying model, you also have to change the speculator model. But when I look forward into the future, I do think that continuous speculation for very very large scale systems is going to be a worthwhile optimization.

**[17:00](https://www.youtube.com/watch?v=75ckHC2LU_0&t=1020s)** So what is next in inference? Um

### 17:04 What comes next

**[17:04](https://www.youtube.com/watch?v=75ckHC2LU_0&t=1024s)** the following is like personal opinion and speculation and public information and like if I knew anything that was actually coming out, I wouldn't be able to talk about it. Um so so this is just like what I think is going to happen. You know I've been through three hardware cycles um through the Ampio release, the Hopper release, the Blackwell release. Um and it always takes time for you know when these chips get shipped to when they get installed in data centers when the entire software stack really is able to take advantage of their capabilities.

**[17:35](https://www.youtube.com/watch?v=75ckHC2LU_0&t=1055s)** But some things that

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-17-36.jpg]]

**[17:36](https://www.youtube.com/watch?v=75ckHC2LU_0&t=1056s)** I'm excited about are, you know, with with Reuben, it looks like the NVFP4 performance is going to be fantastic. So the more we can like honestly borrow techniques from local inference and get a lot of confidence running models in this NVFP4 data format, the more we're going to be able to take advantage of the awesome performance of of the upcoming Ruben systems. I think that like disagregation and systemwide communication is going to be increasingly important.

**[18:03](https://www.youtube.com/watch?v=75ckHC2LU_0&t=1083s)** um we're seeing really excellent early gains from PD disagregation and the ability to you know move information like KV cache data around the system is going to be increasingly important and then like I said the theme of training for inference is going to be something that continues to have a big impact in the industry moving forward

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-18-24.jpg]]

**[18:24](https://www.youtube.com/watch?v=75ckHC2LU_0&t=1104s)** so thank you all so much for the talk uh for coming to the talk um I am on Twitter I'm on LinkedIn um and I'm giving out free books um you can download a PDF at the QR code or come down with me to the base 10 booth to get your free copy of Inference Engineering. Uh we've got a bunch there, maybe enough for everyone. If not, we will have a CO bring some more from the office. Um so yeah, I'll be downstairs at the base 10 booth. Thank you all so much and have a great day.

**[18:50](https://www.youtube.com/watch?v=75ckHC2LU_0&t=1130s)** [applause] >> [music]
