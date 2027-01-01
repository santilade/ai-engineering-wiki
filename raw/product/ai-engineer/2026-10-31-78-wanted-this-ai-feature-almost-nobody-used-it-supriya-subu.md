---
title: "78% Wanted This AI Feature. Almost Nobody Used It - Supriya Subudhi, Bumble"
url: https://www.youtube.com/watch?v=CvmZtAPmAW4
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-31
captured: 2027-01-01
duration: 14:44
language: en
transcript_source: auto-captions
frames: 7
frames_dir: raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu
marks: 0
line: product
generator: video2raw
---

## Description

> Bumble product manager Supriya Subudhi shares five lessons from A/B testing an AI photo feedback feature in a dating app with over 20 million monthly users. 78% of surveyed users said they wanted feedback, but only 10-15% used it; the average win hid odd outputs like telling smiling people to smile more; the best model cost about 10x more; switching to a cheaper model also shrank the results; and regulation meant the feature couldn't ship outside the US. She closes with five questions to ask before you call any AI test a win.
>
> Chapters:
> 0:00 Intro
> 1:31 Bumble's AI photo feedback feature
> 2:38 1. Users ask for it, then ignore it
> 5:19 2. The average win hides the tail
> 7:54 3. Green dashboard, red bill
> 10:37 4. The win came from the model
> 11:49 5. There may be no global rollout
> 13:54 Five questions to ask
>
> Supriya Subudhi
> https://bumble.com
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Intro
- 01:31 Bumble's AI photo feedback feature
- 02:38 1. Users ask for it, then ignore it
- 05:19 2. The average win hides the tail
- 07:54 3. Green dashboard, red bill
- 10:37 4. The win came from the model
- 11:49 5. There may be no global rollout
- 13:54 Five questions to ask

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=12s)** Uh my name is Supriya. Uh happy to be here today. I'm here to talk to you all about why AB testing for AI products is weird. So, for those of you who don't know what AB testing is, it's just a method used to evaluate two versions of something with each other and see which is better. So, that could be two versions of an email where you're trying to see which one's getting more clicks. It could be two versions of a feature.

**[00:39](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=39s)** It could just be a feature against what's already live right now. So, let me ask a quick question.

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-00-46.jpg]]

**[00:47](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=47s)** Can I get a show of hands who thinks that if an AB test comes back positive, that the feature should actually ship? Well, looks like a lot of you are smart and already know that uh when it comes to AI, things can get a little weird. But here, let's talk about why.

**[01:06](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=66s)** So, what I found when um testing with AI features, specifically GenAI and using LLMs in consumer tech features, a

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-01-16.jpg]]

**[01:16](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=76s)** positive result from an AB test is actually just where the journey begins. It's not where it ends. And we're going to go over um five reasons that I've specifically discovered that were problems that we had to overcome.

### 01:31 Bumble's AI photo feedback feature

**[01:31](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=91s)** So,

**[01:32](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=92s)** I'm a product manager. I work at Bumble. Bumble's a dating app with over 20 million uh monthly active users. And so, what does a product manager do? We represent our users. We know the problems that they face and we try to deliver things that can solve the problems while still being responsible for the P&L of a company because we don't have unlimited resources to be able to solve the problems. So, in order to talk through the five reasons that I think AB testing with AI was weird, I I figured it'll be good for you all to have a visual example of what we actually shipped so that you can try to draw parallels with things that you're working on as well.

**[02:11](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=131s)** The feature that we shipped was an AI photo feedback feature. In a dating app, naturally, everyone needs a dating profile. So, they would add pictures and they wouldn't know what good looks like. So, we essentially came up with with the expertise that we had of what works and what doesn't work in a dating profile, we gave AI-generated suggestions of how people could improve the pictures that they were adding.

### 02:38 1. Users ask for it, then ignore it

**[02:38](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=158s)** So, let's go into the first one.

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-02-40.jpg]]

**[02:40](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=160s)** That users ask for it and then they ignore it. Now, I mentioned that a PM is supposed to know the problems of our users, right? The tools that we have to do that is research. The journey begins with discovery. What are the problems that people have and how can we solve them? Surveys, customer interviews are great tools to find out. When we do research at Bumble, one of the almost unanimous problems that everyone always talked about was that they didn't know whether their dating profile was good enough and they didn't get any support from us in understanding whether they were doing a good job or not.

**[03:17](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=197s)** So, when AI came in and there was all that potential with LLMs, we knew immediately that this was a problem that we could solve. And so, we came up with different versions of how we thought AI could help people's dating journeys without actually doing dating for them. And so, when we showed people examples of AI support and guidance that we could give them, the the response was great.

**[03:43](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=223s)** Almost 78% of the people that we spoke to came back and said they would love getting feedback from us and and tell us in and tell them how to do better. But when we shipped the AB test, which means that with 50% of the people getting the feature and 50% of the people not getting the feature, we only saw 10 to 15% people actually using the feature. What that taught us was that openness to AI doesn't actually predict whether people are going to use the feature.

**[04:13](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=253s)** And that's where we go back to product management 101, which is

**[04:18](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=258s)** you need to really bake in the entire journey of using AI into what people are already doing in the app. Education and awareness are super critical. What we did was instead of building a standalone

**[04:32](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=272s)** feature which people could just somehow find within the app, we went into the journeys that people were already using. So, when they were adding pictures, we asked them, "Hey, do you want feedback?" When they were hitting a wall when they were trying to find someone to date and not finding any matches, we would ask them, "Hey, did you go and check the feedback in your profile? Maybe you could change something." And that drove up adoption. It's really important that we obviously measure what it is we're trying to do.

**[05:01](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=301s)** Um that is going to form the foundation cuz ultimately, if the survey is coming back with a positive result and you ship the feature, and you haven't actually looked at whether people are using it or not, and you won't be able to improve that adoption in the first place.

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-05-18.jpg]]

### 05:19 2. The average win hides the tail

**[05:19](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=319s)** The second thing that we found was that the average win hit the tail. So, when we shipped this feature again, the top-line results were great. More people were adding pictures to their profiles. The number of changes that they were making to adjust their profiles was more than the people who weren't receiving the feedback. But when we went into the details, there were weird things happening. The AI-generated tips were actually telling people to smile more when they were already smiling in their pictures.

**[05:50](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=350s)** And so, what that told us is that the positive average was not enough to evaluate the success anymore. We had to go into the details. Let's look at two examples before I share what we actually did. So, I think Spotify has something called an AI DJ. It generates playlists for people using AI. And then, let's imagine that there's your banking app which helps you budget and decide what you should spend on and how much you should spend in a month.

**[06:19](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=379s)** The scope of error is quite different in both of these things. It's okay if two out of four of the songs that are generated by AI are not good, but it's not okay if an app is telling you to spend $2,000 when you really can't. So, that's where guardrails come into place. That's where we started. Setting strong guardrails of what our AI-generated feedback should and should not do was super critical. We couldn't be telling people to change things that they can't control, their skin color, their height.

**[06:49](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=409s)** These are things that the AI should not touch. The next thing we had to do was reading real outputs. So, this is where evals were super helpful. Now, there are way more experts here that know about evals than me. Uh you're in the right place to learn about that, but um setting up the right eval tools were super critical for us. We were able to dig in and see what real users were seeing when they were getting feedback, and that was helping us actually see whether our prompt was actually doing a good job or not.

**[07:22](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=442s)** And so, ultimately, the success criteria changed from looking at overall results of green versus red to what does the long tail of data have? Are we happy with the way different segments of users are receiving feedback? Um are women responding the same way to our feedback as men? Are different languages responding like people in different countries responding in uh the same way to feedback as well? Because maybe the language generated in French is different from the language generated in English.

### 07:54 3. Green dashboard, red bill

**[07:54](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=474s)** The third thing is that the green dashboard and the red bill. So, naturally, with generative AI, the success comes with a cost. When we started, we

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-08-06.jpg]]

**[08:06](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=486s)** knew that this was such a big problem for our users that we wanted the best quality of feedback and the highest accuracy. So, we went with the best LLM. Now, naturally, that was about 10x more expensive than a simpler approach. And then you add to that the cost of running evals on the solution that you've built. That was just too much. Now, Bumble is not a stranger to AI.

**[08:31](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=511s)** I mean, the matching algorithm is also a use of AI. But, when it comes to ML, the cost is different compared to GenAI. In In an algorithm, there's a lot of upfront cost of compute as well as uh training. But, then after after it's working, the incremental cost for every user to use it is not that much. With generative AI, the more successful your product, the more people that use it, and the more often they use it, the more your bill increases.

**[09:04](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=544s)** And so, what do you do? Maybe don't jump to using the best model from the start. And it's very important to understand why you're using AI in the first place. There are a lot of my peers that I've spoken to who have just gotten mandates from their companies to use AI in their features in their product. But, you really need to understand why you're doing it. Is it for long-term benefits or is it for something short-term?

**[09:31](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=571s)** Now, let's look at Amazon as an example. They have um an AI assistant that can help you buy something on Amazon. Now, why would Amazon need to launch this assistant? Is it for short-term benefits that good recommendations lead to more purchases and therefore more revenue in the short-term? Or is it But, what if the recommendations aren't great? Does that mean they don't do it?

**[09:58](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=598s)** Maybe not. In the long-term, having an assistant that you can rely on might make people choose Amazon over other e-commerce companies. And so, the reason to launch the assistant is just for brand equity and a long-term benefit of keeping your users on your platform. And so really understanding why you're trying to use AI is going to be critical here because your budget and how much you're willing to spend is going to come from that.

**[10:25](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=625s)** From a short-term benefit, yes, maybe the ROI can be a quick decision, but if it's for a long-term play, maybe it's worth getting that extra budget.

### 10:37 4. The win came from the model

**[10:37](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=637s)** So I spoke about the fact that we just jumped to using the best model. Naturally, the cost was way too high and we could not scale that. So we switched what we made the simple decision to switch to a cheaper model. But as the cost went down, so did the impact of the results because the accuracy went down as well. Which basically told us that the AI feedback that we were giving was and the the results that we saw from our AB test was due to the model that we were testing, not the concept of giving feedback itself.

**[11:09](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=669s)** And so what did we do? What we learned at this point was just that we really need to test a lot and being able to be data-driven was critical. And eval setups really help us do that. Looking at being able to test how much different models can impact different data sets, the difference in the cost, and then being able to retest different versions of prompts and feedback quite quickly, that was critical.

**[11:39](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=699s)** And ultimately, we resulted in the cheapest option which helped us get the good result.

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-11-48.jpg]]

### 11:49 5. There may be no global rollout

**[11:49](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=709s)** And now the last one, which is sometimes there just may not be a global rollout. So Meta recently launched Muse AI. I'm not sure if you all have used it. I'm from London, so I haven't yet. And that's because Muse AI is only available in the US and Canada. And this is because AI regulation is constantly changing and is different all over the world. And there is a financial and legal risk to companies to not be compliant with that.

**[12:19](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=739s)** So, when we started our project, we started in the US. We shipped in the US, but then that's it. Like we had to stop. We were not able to ship the feature that was available in the US as is to other countries. And so, what did we do? We realized almost immediately that whether you're a product manager or not, whether you're an aspiring product engineer, forward deployed engineer, everyone needs to start being a generalist and thinking about compliance and legal applications of products that they're building early on.

**[12:56](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=776s)** It can't come later. So, what that means is you can have multiple approaches. You could start with, "Oh, I definitely know I want to ship this feature all over the world. Therefore, let me understand all the restrictions and build something within all of those things." Or you could go the approach of, "Hey, I know that US is where I'm going to get my maximum impact and therefore I will launch the best thing possible in the US and then maybe not anywhere else." So, there's going to be a spectrum of decision-making that you will have to make with this new set of data.

**[13:31](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=811s)** It's not just about building anymore. If you build the best thing, but you can't get it in the hands of users, it doesn't mean anything. So, you could take the path of, "Okay, one country." Or you could take the additional cost of making a version of the app which works differently in different countries as well. That's the decision that now needs to be made.

### 13:54 Five questions to ask

**[13:54](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=834s)** So, to summarize, I think whenever it comes to AI features, when you all are building, ask yourself these five questions. Are people using it or are they just saying that they will use it? Do you read real outputs or just look at the averages? Does it still pay off after factoring in all the costs that went into the solution?

**[14:20](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=860s)** Is a win on the best model something you can afford? And are you clear legally on which markets you can ship in?

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-14-30.jpg]]

**[14:30](https://www.youtube.com/watch?v=CvmZtAPmAW4&t=870s)** Because the question is not just did the feature win the AB test anymore. Thank you. [applause]

