---
title: "Your Fine-Tuned Model Is Tech Debt: A 50x ROI House of Cards — Dan Bjornn, Lease End"
url: https://www.youtube.com/watch?v=4loPnxvWWhg
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-08-20
captured: 2026-12-31
duration: 16:39
language: en
transcript_source: auto-captions
frames: 10
frames_dir: raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> A customer replied good morning to an outreach text and the model called him immediately. Another confirmed a Thursday appointment, said sounds good, and was told a call was happening right now. Both reached production, from a finetuned classifier that had also generated $12 million of revenue at 50 times return inside a year. Dan Bjornn's talk is about what that model was quietly costing underneath those numbers, which he calls the calcification tax.
>
> The repair loop is where it accrued. Gather examples of the new failure, synthesize more when there are too few, validate those by hand, sort them into intent buckets, review again, and only then train, which took about an hour and was the shortest step in a process that ran a week. Each round fixed its target and reintroduced something older, so bugs ended up ranked by how much customer pain was tolerable while they waited. The promised portability never arrived either, since training data does not transfer cleanly between model versions, let alone between providers, so they stayed put and could not adopt newer architectures while busy keeping the old one alive. The rebuild swapped the tuned model for skills, prompts, and context on a model agnostic framework. Fixes now ship in under an hour as files uploaded to a bucket, accuracy went up, cost per message went up, and total cost went down.
>
> Speaker info:
> - https://www.linkedin.com/in/dkbjornn
>
> Timestamps:
> 0:00 - Classifying customer intent with retrieval
> 1:54 - Four reasons to finetune, all of them reasonable
> 3:32 - The pipeline, and $12 million at 50x return
> 4:24 - The confused confirmer, and the overeager puppy
> 6:04 - A week per retrain, with training the shortest step
> 8:39 - Ranking bugs by tolerable customer pain
> 9:31 - The calcification tax, in model and architecture
> 11:18 - The realization from changing skills, not models
> 12:14 - Rebuilding on skills, tools, and context
> 13:08 - Fixes in under an hour, deployed as files
> 14:54 - Cross your reason off the list before you finetune

## Chapters

- 00:00 Classifying customer intent with retrieval
- 01:54 Four reasons to finetune, all of them reasonable
- 03:32 The pipeline, and $12 million at 50x return
- 04:24 The confused confirmer, and the overeager puppy
- 06:04 A week per retrain, with training the shortest step
- 08:39 Ranking bugs by tolerable customer pain
- 09:31 The calcification tax, in model and architecture
- 11:18 The realization from changing skills, not models
- 12:14 Rebuilding on skills, tools, and context
- 13:08 Fixes in under an hour, deployed as files
- 14:54 Cross your reason off the list before you finetune

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Classifying customer intent with retrieval

**[00:01](https://www.youtube.com/watch?v=4loPnxvWWhg&t=1s)** [music] >> All right. Hello, everybody. Thank you for coming. I'm Dan Bjorn. I'm a senior data scientist at Lease End. Lease

**[00:22](https://www.youtube.com/watch?v=4loPnxvWWhg&t=22s)** End, we connect people who are coming to the end of their auto lease with financing options so that they can buy out their lease and keep their car. Now, as part of this, we built a an LLM-based application in late 2024 to help our customers connect with with our sales team. This application allowed them to send messages

**[00:50](https://www.youtube.com/watch?v=4loPnxvWWhg&t=50s)** through text. They could ask questions about the sales process. They could schedule calls. They could get reminders, all of this stuff. Our first solution

**[01:00](https://www.youtube.com/watch?v=4loPnxvWWhg&t=60s)** used a workflow-based approach built on top of a rag system where we searched a vector database of messages that we had already seen and classified with the customer's intent. So, for example, a message saying, "Call me tomorrow." would be classified as the customer wants to wants to talk later.

**[01:26](https://www.youtube.com/watch?v=4loPnxvWWhg&t=86s)** A message saying, "I've got time now." would be classified as the customer wants to talk right now. This has worked, but not super amazing. There's a lot of nuance in in messages and and conversation, and this rag approach just couldn't quite pick up on that nuance. And so, we started to look for for new options to improve this.

**[01:51](https://www.youtube.com/watch?v=4loPnxvWWhg&t=111s)** And naturally, being a data scientist,

### 01:54 Four reasons to finetune, all of them reasonable

**[01:54](https://www.youtube.com/watch?v=4loPnxvWWhg&t=114s)** my first thought was, "Hey, let's start fine-tuning."

**[01:56](https://www.youtube.com/watch?v=4loPnxvWWhg&t=116s)** This seemed like a fun thing to do and I was sure that this was the right call. Um there's a few reasons for that. First

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-02-04.jpg]]

**[02:04](https://www.youtube.com/watch?v=4loPnxvWWhg&t=124s)** of all, uh we need a better accuracy. Uh our entire system uh was built upon us getting the user's intent correct. Did they want to talk now? Did they want to schedule a call? Did they want to opt out? All of this hinged on that decision and so we needed to make sure that we got that first and foremost. Next, uh we could use smaller models with fine-tuning and so this would lower the cost and also lower latency.

**[02:33](https://www.youtube.com/watch?v=4loPnxvWWhg&t=153s)** So, this is really important for us because we were uh responding to thousands of messages a day in real time and so it it uh would help us scale a lot. Then next, like I said, we were classifying the intent of the user and so this was a very narrow structured task that we were trying to do and so it lent itself very nicely to supervised fine-tuning. Uh we would bucket uh that conversation in one of six different categories and the model would learn the differences between those.

**[03:07](https://www.youtube.com/watch?v=4loPnxvWWhg&t=187s)** Uh so, seemed like a great option there. Lastly, uh I believe that this would help us have a little bit more control over our destiny with the the model providers. Uh the idea was that we had the data and all we would need to do is pass that into a new model, go through the fine-tuning process and we could get similar results

### 03:32 The pipeline, and $12 million at 50x return

**[03:32](https://www.youtube.com/watch?v=4loPnxvWWhg&t=212s)** no matter uh what we decided to use. So, we could be model agnostic. So, this was the approach that we took um and I built a pipeline to collect examples, run LLM as judge uh classifications to label our data, I'd uh manually review that, create holdout sets, go through the fine-tuning process, check my metrics.

**[03:58](https://www.youtube.com/watch?v=4loPnxvWWhg&t=238s)** This was a data scientist's dream. And uh the numbers

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-04-02.jpg]]

**[04:02](https://www.youtube.com/watch?v=4loPnxvWWhg&t=242s)** sure helped. Within a year, this application had helped us bring in $12 million of revenue at a 50x ROI. Um it was pretty awesome. But uh the whole time it

**[04:16](https://www.youtube.com/watch?v=4loPnxvWWhg&t=256s)** was quietly accumulating debt underneath that we didn't see. So, I want to show a couple examples of how

### 04:24 The confused confirmer, and the overeager puppy

**[04:24](https://www.youtube.com/watch?v=4loPnxvWWhg&t=264s)** this application could get things wrong. Uh first of all, uh the confused

**[04:30](https://www.youtube.com/watch?v=4loPnxvWWhg&t=270s)** confirmer is a situation where um when customers set up an appointment with a sales rep, we send them a confirmation message to let them know that it's been scheduled and give them the details of that. Uh so, a conversation may look like this.

**[04:48](https://www.youtube.com/watch?v=4loPnxvWWhg&t=288s)** We reach out and say, "Hi Tracy, just confirming your Lease End call with your advisor is set for Thursday at 2:00 p.m. We'll call you then." Tracy then sends us a message back saying, "Sounds good." And then our LLM responds with, "Great, I'm calling you right now." Uh it's not what we want. We just confirmed a an appointment for a following day, and then all of a sudden we start calling them.

**[05:14](https://www.youtube.com/watch?v=4loPnxvWWhg&t=314s)** This led to frustrated customers and some missed opportunities. Uh the next one um I've come

**[05:22](https://www.youtube.com/watch?v=4loPnxvWWhg&t=322s)** to lovingly call the overeager puppy. Um the the conversation looks like this. So, first,

**[05:30](https://www.youtube.com/watch?v=4loPnxvWWhg&t=330s)** "Hi James, this is Alex with Lease End reaching out about your upcoming lease maturity." James then says, "Hi, good morning." And "Good morning, I'm giving you a call." Um just like a puppy that gets so excited that somebody's giving it attention. Our model decided to to give a call right

**[05:52](https://www.youtube.com/watch?v=4loPnxvWWhg&t=352s)** there. Um obviously this is not what James wanted. This actually did happen in production. Um very embarrassing there. Uh but this is a these are a

### 06:04 A week per retrain, with training the shortest step

**[06:04](https://www.youtube.com/watch?v=4loPnxvWWhg&t=364s)** couple examples of of where it went wrong and and don't get me wrong, the the app did well. The revenue numbers show that that it was working, but it could also mess up pretty spectacularly. Um the big issue wasn't how to fix it, but how to make it the fix manageable. The the fine-tuning process

**[06:26](https://www.youtube.com/watch?v=4loPnxvWWhg&t=386s)** was pretty complex. Uh first we needed to gather examples of the problems that we started to see. Um then we needed to ask ourselves, uh do we have enough examples for uh to go through fine-tuning? If not, we synthesized those examples. Uh we passed it through an LLM. It created some some possible examples there.

**[06:51](https://www.youtube.com/watch?v=4loPnxvWWhg&t=411s)** We'd have to validate those, which was a very manual process uh because we wanted to make sure it had the best training data possible. And then once we had enough, uh we labeled those with the the categorization bins and we validated validated those through a manual review. Surprisingly, the fine-tuning process was the shortest part of all of this. Uh normally it took about an hour depending on the size of the data that we had, but uh we never got it on the first iteration.

**[07:23](https://www.youtube.com/watch?v=4loPnxvWWhg&t=443s)** Uh normally what happened was we would uh we would fine-tune and we'd evaluate this and uh we fixed the problem that we were just trying to solve, but then we caused regressions in other things. And so this turned into kind of a whack-a-mole process where we would solve something new, but then other old issues kept popping up that we had to to whack down. Um this whole process took about a week to gather the data, label everything, go through the fine-tuning process, and iterate, and then deploy.

**[07:56](https://www.youtube.com/watch?v=4loPnxvWWhg&t=476s)** So, it was costly. Um therefore, we needed to triage

**[08:02](https://www.youtube.com/watch?v=4loPnxvWWhg&t=482s)** all of these issues that we ran into. We asked ourselves three questions before we did any any retraining. How frequent is the issue? Is it something that customers are seeing every day? Is it one-off? Um One big exception to this was if it was hurting the customer experience too much. So, for example of this would be uh somebody repeatedly stating what their uh their preference for a call time is, and then the uh the model ignoring that.

**[08:36](https://www.youtube.com/watch?v=4loPnxvWWhg&t=516s)** Another one would be a customer scheduling

### 08:39 Ranking bugs by tolerable customer pain

**[08:39](https://www.youtube.com/watch?v=4loPnxvWWhg&t=519s)** a call, we tell them that we've scheduled it for them, but we don't return the payload in in the proper way, and so the the call never gets scheduled, and so we don't follow up with them. So, these kinds of things needed to be fixed right away, but before we did that, uh we asked the last question. Is there anything that we can do in order to prevent a retrain? Can we have some kind of a band-aid fix to get out there so we don't have to go through a whole week-long process uh for one or two issues.

**[09:11](https://www.youtube.com/watch?v=4loPnxvWWhg&t=551s)** And so, we we

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-09-12.jpg]]

**[09:12](https://www.youtube.com/watch?v=4loPnxvWWhg&t=552s)** ranked our own bugs uh based on how much customer pain we could tolerate at the moment. Um so, not a great situation to be in with a production system. This led

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-09-24.jpg]]

**[09:24](https://www.youtube.com/watch?v=4loPnxvWWhg&t=564s)** to what I've come to call the calcification tax. Uh the more we use the model, the more rigid

### 09:31 The calcification tax, in model and architecture

**[09:31](https://www.youtube.com/watch?v=4loPnxvWWhg&t=571s)** everything became. This manifested in a couple different ways. First, we were locked into our model. You remember when I said that uh fine-tuning would give us uh more freedom in what model we did. That was not the case. Um within providers, there's nuance between one model version to another, and so that changes the the training data that you need to provide it.

**[09:58](https://www.youtube.com/watch?v=4loPnxvWWhg&t=598s)** Um across model providers, uh it's extremely different. The structure of the data you need to pass to it, it's different, the amount of the training data to get good results, the way to interact with the training interface. All of this caused a lot of complexity, and so it was just too costly for us to switch. And so um to we kept it the same model for consistency because we already had a lot to do with uh with each retraining process, and we couldn't afford to upgrade the model.

**[10:34](https://www.youtube.com/watch?v=4loPnxvWWhg&t=634s)** So, uh the other way that this locked in was architecture. And we built this app in uh late 2024 uh when workflows were kind of the um gold standard if you wanted good uh production results, and uh the AI world moves very fast, and we couldn't adapt to that because we were so locked into this, just trying to keep it running.

**[11:03](https://www.youtube.com/watch?v=4loPnxvWWhg&t=663s)** And we couldn't take advantage of the new architectures um and and improve performance that way. So, earlier this year I had an

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-11-14.jpg]]

**[11:14](https://www.youtube.com/watch?v=4loPnxvWWhg&t=674s)** aha moment. Um we started using Claude Code

### 11:18 The realization from changing skills, not models

**[11:18](https://www.youtube.com/watch?v=4loPnxvWWhg&t=678s)** for our coding tasks, and I noticed that we never needed to change the model depending on what task we're using. Um we just changed the skill, the resources that we passed it, the context. Um you drop in the better better context, you get better results. And I thought, "Why can't we do this with our messaging app?" Um this was obviously difficult for me to admit cuz I was the champion for fine-tuning and uh luckily, we were able to piggyback on a project that was already happening um and so we migrated our workflow approach to a series of skills, and tools, and resources that the skills could could load into or load up um and get that context.

**[12:09](https://www.youtube.com/watch?v=4loPnxvWWhg&t=729s)** And so we pushed this as one of our first production tests of our

### 12:14 Rebuilding on skills, tools, and context

**[12:14](https://www.youtube.com/watch?v=4loPnxvWWhg&t=734s)** our new agentic framework that that was being built already. Now, uh I want to compare the process before and after our rebuild. Uh before, we already

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-12-26.jpg]]

**[12:26](https://www.youtube.com/watch?v=4loPnxvWWhg&t=746s)** went through the kind of the training cycle, but there was this triage cycle beforehand where we needed to make sure that we had reached a critical mass of problems before we would even attempt to uh fine-tune again to improve everything. Like I said, this took about a week, so it was a long process, costly. Uh after the rebuild,

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-12-50.jpg]]

**[12:51](https://www.youtube.com/watch?v=4loPnxvWWhg&t=771s)** um it was a simple process of you find a problem, you adjust the simp system prompt or the skill that was affected, we validated performance on a curated set that we had been collecting over the time that this was in production. We iterate a few times,

### 13:08 Fixes in under an hour, deployed as files

**[13:08](https://www.youtube.com/watch?v=4loPnxvWWhg&t=788s)** and then we deploy that simply by uploading MD files to an S3 bucket. Um this whole process from discovering a problem to deploying the fix, we reduced down to less than an hour. So, it extremely improved all of this, and we could be far more reactive, give our our customers way better performance, or better experience there.

**[13:34](https://www.youtube.com/watch?v=4loPnxvWWhg&t=814s)** Now, I'll be honest,

**[13:36](https://www.youtube.com/watch?v=4loPnxvWWhg&t=816s)** it did cost us a little bit more per message. We were using better models. Um so, the API costs were a little higher. But, accuracy went way up. I said before that accuracy was the key to to getting all of this right. Um and we did that. Accuracy uh was far better with this than it ever was with fine-tuning. Um next, like I said, we reduced our uh our fixed process from days down to minutes.

**[14:09](https://www.youtube.com/watch?v=4loPnxvWWhg&t=849s)** Next, we were able to unfreeze our model and finally get that freedom from a vendor that we never had with fine-tuning. Um the our agentic framework was built model agnostic, so we could use OpenAI, we can use uh Anthropic, we can use any other model that we want. The important part is the context that we're providing to that model. And then lastly, while it cost us a little more per message,

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-14-36.jpg]]

**[14:36](https://www.youtube.com/watch?v=4loPnxvWWhg&t=876s)** the total cost went down because we were spending far less time trying to keep it up and running, and fine-tuning to uh to keep it working properly. So, before you fine-tune,

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-14-52.jpg]]

**[14:52](https://www.youtube.com/watch?v=4loPnxvWWhg&t=892s)** I'd ask you, can

### 14:54 Cross your reason off the list before you finetune

**[14:54](https://www.youtube.com/watch?v=4loPnxvWWhg&t=894s)** you cross your reasons off of this list? So, I thought we would get better accuracy. Uh the rebuild beat the fine-tuned model. Um I thought we would get lower cost at the volume we were doing. Um I was looking at the wrong costs. We we paid more per message, but the total cost ended up going down with our rebuild. Lower latency. We We did see marginal gains on the these smaller models, but they were so small that in practice it really didn't make any difference.

**[15:26](https://www.youtube.com/watch?v=4loPnxvWWhg&t=926s)** And then maybe you've got a narrow or structured task. Our textbook case still became tech debt. Um And lastly, vendor control. It's not as simple as just plugging the data in. The other two situations where you you might have privacy and data control or you need some off-line off-line solution. I would say this these are the situations where a fine-tuned model may be useful, but you need to be cautious.

**[15:57](https://www.youtube.com/watch?v=4loPnxvWWhg&t=957s)** There are other solutions out there. Um but um you need to make sure that it's not uh not causing issues in the long run. So, finally,

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-16-08.jpg]]

**[16:09](https://www.youtube.com/watch?v=4loPnxvWWhg&t=969s)** fine-tune only when you literally cannot call a frontier model. And even then, your decision still has to beat the the tax. Thank you. >> [applause]
