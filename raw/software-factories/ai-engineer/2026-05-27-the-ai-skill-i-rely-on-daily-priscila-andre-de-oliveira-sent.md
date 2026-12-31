---
title: "The AI Skill I Rely On Daily — Priscila Andre de Oliveira, Sentry"
url: https://www.youtube.com/watch?v=li0SaBt9RDM
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-05-27
captured: 2026-12-31
duration: 17:04
language: en
transcript_source: auto-captions
frames: 12
frames_dir: raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Priscila Andre de Oliveira analyzed 116 of her own Claude sessions from daily work at Sentry. 67% were comprehension. 2% were code generation.
>
> Working in a codebase with 15 years of history, around 100 PRs merged per day, and 100,000 organizations depending on it, the unlock is not generation but understanding. She built a personal skill called catch me up with six exploration modes covering architecture, conventions, feature traces, syntax, testing, and history. The loop: understand what the agent found before you let it plan and implement, because a misaligned mental model is where slop comes from.
>
> Speaker info:
> - https://at.linkedin.com/in/priscila-andre-de-oliveira-ab34bb24b
>
> Timestamps:
> 0:00 Introduction and speaker background
> 2:25 Sentry's engineering environment and scale
> 3:50 AI-driven projects at Sentry
> 5:48 Maintaining code quality and technical debt
> 7:35 The role of comprehension in software development
> 9:38 Analyzing AI usage patterns
> 10:33 The "Catch Me Up" skill architecture
> 12:15 Short demo of the "Catch Me Up" skill
> 13:56 Planning vs. implementation in AI workflows
> 15:26 Conclusion and key takeaways
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/li0SaBt9RDM-comprehend-first-code-later-the-ai-skill-i-rely-on-daily
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Introduction and speaker background
- 02:25 Sentry's engineering environment and scale
- 03:50 AI-driven projects at Sentry
- 05:48 Maintaining code quality and technical debt
- 07:35 The role of comprehension in software development
- 09:38 Analyzing AI usage patterns
- 10:33 The "Catch Me Up" skill architecture
- 12:15 Short demo of the "Catch Me Up" skill
- 13:56 Planning vs. implementation in AI workflows
- 15:26 Conclusion and key takeaways

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Introduction and speaker background

**[00:07](https://www.youtube.com/watch?v=li0SaBt9RDM&t=7s)** [music]

**[00:14](https://www.youtube.com/watch?v=li0SaBt9RDM&t=14s)** >> Hello everyone. Uh today I'm going to share with you how I use AI at Sentry and this queue I use the most

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-00-22.jpg]]

**[00:22](https://www.youtube.com/watch?v=li0SaBt9RDM&t=22s)** in my day-to-day work. Um so but before we dive into

**[00:26](https://www.youtube.com/watch?v=li0SaBt9RDM&t=26s)** that, let me tell you who I am. Uh my name is Priscilla. I'm a Brazilian-based in Vienna, Austria. I'm a mom of a 2-years-old very energetic toddler. Uh I'm a maintainer of Verdaccio,

**[00:40](https://www.youtube.com/watch?v=li0SaBt9RDM&t=40s)** uh an open-source NPM registry. I'm core orga- co-organizer of Vienna JS, a very traditional meetup in Vienna and we talk all about JavaScript. And uh I'm I'm a senior software engineer at Sentry. Yesterday someone told me that I don't look like an a a uh software engineer, but guess what? I am. >> [laughter] >> Um So my my title my official title is senior software engineer, but I have given me a little promotion and I am now

**[01:12](https://www.youtube.com/watch?v=li0SaBt9RDM&t=72s)** an agent manager. Um no salary raise, but at least my reports they don't complain. Yes, uh this was me at

**[01:22](https://www.youtube.com/watch?v=li0SaBt9RDM&t=82s)** work uh a few wee- a few weeks ago. Uh my colleague uh Dominik Dorfmeister found it funny to see me managing a couple of agents uh and took this picture. >> [clears throat] >> Um Yeah, luckily I have uh three monitors, so that works pretty well. Um this is my new reality. So the

**[01:44](https://www.youtube.com/watch?v=li0SaBt9RDM&t=104s)** indus- uh sorry, uh this is how I feel actually orchestrating a bunch of agents. Uh yeah, it's it's weird, but it's fun. And the industry is changing, right? That's why you all are here and I'm also adapting. Uh since last year since December uh 2025, I haven't coded anymore. I'm only prompting.

**[02:11](https://www.youtube.com/watch?v=li0SaBt9RDM&t=131s)** Yes, um and even this presentation was created by AI skill. I have Yeah, I didn't do anything. Uh >> [laughter] >> Um

### 02:25 Sentry's engineering environment and scale

**[02:25](https://www.youtube.com/watch?v=li0SaBt9RDM&t=145s)** So as you can see, these are some of my recent contributions to Sentry uh and I created a a few PRs together with my favorite teammate Claude. And it's not just uh bug fixes, you know, it's also features, refactors, cross repositories contributions. So it's real. It's working. Um So

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-02-52.jpg]]

**[02:52](https://www.youtube.com/watch?v=li0SaBt9RDM&t=172s)** and this is Sentry. Um maybe you don't know Sentry, but we are very well known for error and performance monitoring, but we we have grown into a uh full observability platform. So we have error monitoring, we have a metrics, we have profiling, we have also uh agentic tools like uh to monitor your agentic platforms. Um Yes, uh the code base is very complex and uh it was founded in 2010.

**[03:23](https://www.youtube.com/watch?v=li0SaBt9RDM&t=203s)** It has 15 plus years of code. We got around 400 employees around the globe. We have 100k organizations depending on this code base working every day. And as employee I also depend on this code base working because I get my salary from it, right? So I don't want to just uh ship slop code. Um yeah, so it's a serious business.

### 03:50 AI-driven projects at Sentry

**[03:51](https://www.youtube.com/watch?v=li0SaBt9RDM&t=231s)** And we have code as well at Sentry. Uh recently we had a hackathon uh where we could we had a few days to just uh get ourselves familiar with AI and try out new things and a lot of good projects came out of this uh week, this hackathon project. And uh we have a for example Abacus. This was created to track uh the usage of AI internally at Sentry.

**[04:19](https://www.youtube.com/watch?v=li0SaBt9RDM&t=259s)** Uh we have Warden. This is a a code review agent. Uh you can have it in your PRs. Um we have a Junior. Junior is a bot we have in our Slack uh and because usually people they see like uh Oh, uh I don't like this UI. Something changed. Uh can you go fix it or why this was changed? They like to to go and share something maybe some bug they found in Slack

**[04:48](https://www.youtube.com/watch?v=li0SaBt9RDM&t=288s)** and then you can we can just a trigger Junior and Junior can analyze that

**[04:52](https://www.youtube.com/watch?v=li0SaBt9RDM&t=292s)** thread and create a PR and I'll go and fix the bug. And people are having a lot of fun with Junior. Daniel can Yeah, he loves that. And uh there is also this AI SDK testing repository.

**[05:06](https://www.youtube.com/watch?v=li0SaBt9RDM&t=306s)** Uh this was created before this hackathon, uh but this is basically a repository where we create tests to

**[05:14](https://www.youtube.com/watch?v=li0SaBt9RDM&t=314s)** for our AI integrations. So and this was really weird because I started contributing to this repository and uh

**[05:24](https://www.youtube.com/watch?v=li0SaBt9RDM&t=324s)** uh my team told me I shouldn't code at all. I should only prompt until I would get a nice result. So it was like a a different experience. Uh but yeah, it's working. We are using all of these tools like internally every day.

**[05:42](https://www.youtube.com/watch?v=li0SaBt9RDM&t=342s)** And yeah, at Sentry we are going all in AI.

### 05:48 Maintaining code quality and technical debt

**[05:48](https://www.youtube.com/watch?v=li0SaBt9RDM&t=348s)** But quality still matters. Um So uh also at Sentry last year uh during three months uh we we used this time like a quality quarter. We used this time just to improve our code base. So remove all the any types from TypeScript for example or all the to-do because usually I don't know if you guys have the same, but we had a lot of to-do uh do something else at certain time and uh so we used this time to simplify code and uh have uh remove unused feature flags and really have our our code base in a in a good shape and this is very important, right?

**[06:31](https://www.youtube.com/watch?v=li0SaBt9RDM&t=391s)** We want to that. This is uh called it technical debt. Um

**[06:41](https://www.youtube.com/watch?v=li0SaBt9RDM&t=401s)** So and as I told you before, the code base the Sentry code base is very complex and it's a moving target. We have about 100 PRs merged every day. We have a four offices. Uh Sentry is fair sources. So we you can contribute to Sentry. We have also contributors. Um and we are all the time deprecating components, adding new components, adding new lint rules.

**[07:08](https://www.youtube.com/watch?v=li0SaBt9RDM&t=428s)** Uh I don't know, you name it. Like all the time something happens at Sentry. I'm there over six years now and I can go on vacation. I come back and maybe my PR uh is full of conflicts and I have to solve those conflicts and I really need to understand like all the time I need to align and and understand something. It's a daily practice.

### 07:35 The role of comprehension in software development

**[07:35](https://www.youtube.com/watch?v=li0SaBt9RDM&t=455s)** So and this is not

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-07-36.jpg]]

**[07:36](https://www.youtube.com/watch?v=li0SaBt9RDM&t=456s)** new, right? Like uh you guys know there are the studies behind it like 70% of a uh

**[08:09](https://www.youtube.com/watch?v=li0SaBt9RDM&t=489s)** you you may think like you just tell AI to go explore the code base and after do something, but like maybe AI understood uh not the the correct thing, under- understood wrongly, you know? And you need to also understand because maybe you need to steer the AI to go on the correct path. You know? And yeah. So

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-08-36.jpg]]

**[08:37](https://www.youtube.com/watch?v=li0SaBt9RDM&t=517s)** This is how I'm using AI. Uh it made me faster, but not the way you think maybe because like before um let's say um an incident happened and I would have to track that down. I would have to open a PR uh oh open GitHub, sorry. I go git blame and then trying to understand like where the regression happened and now I can just prompt a simple phrase and I have it in a few seconds.

**[09:05](https://www.youtube.com/watch?v=li0SaBt9RDM&t=545s)** Or before maybe a product product decision. Um why this changed? And then I would I don't know uh ask this question in Slack. Maybe my colleague is in another another country, another time zone and I would need to wait for that answer in the next day and now I can just uh ask AI and I have it. So it's been really useful and this made me really productive uh but but like it the understanding part of it like Yeah.

### 09:38 Analyzing AI usage patterns

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-09-38.jpg]]

**[09:37](https://www.youtube.com/watch?v=li0SaBt9RDM&t=577s)** And

**[09:38](https://www.youtube.com/watch?v=li0SaBt9RDM&t=578s)** my prompts they kept repeating. Uh so I had this idea to let to to let Claude analyze my cache and see uh so it analyzed it 116 sessions and it classified everything in six categories. Comprehension, modification, process, review generation, and other. And guess what? This impressed even me.

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-10-08.jpg]]

**[10:07](https://www.youtube.com/watch?v=li0SaBt9RDM&t=607s)** Uh

**[10:08](https://www.youtube.com/watch?v=li0SaBt9RDM&t=608s)** oops. So, 67% of my AI usage was comprehension and only 2% code generation. So, this I was very surprised. >> [laughter] >> So, because my prompts

### 10:33 The "Catch Me Up" skill architecture

**[10:33](https://www.youtube.com/watch?v=li0SaBt9RDM&t=633s)** kept repeating, repeating, I created a skill for me. This is skill it's locally in my computer. I could share it with someone if I wish, but I use this is for me here and it's called catch me up. Um that is structures those comprehension questions in two six exploration modes. Architecture, convention, feature trace, syntax, testing, and history.

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-11-00.jpg]]

**[11:01](https://www.youtube.com/watch?v=li0SaBt9RDM&t=661s)** So, a skill is just a very detailed prompt, right? With a very clear goals. I can actually do like this here. Uh you can see how how is it. But it's it's just like it's a an MD file with human language. And I am a very visual person.

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-11-22.jpg]]

**[11:22](https://www.youtube.com/watch?v=li0SaBt9RDM&t=682s)** I work at Sentry a lot on the front end part of it. And I like to see things to understand. So, uh this skill brings me like uh the organogram like the structure a table for me to understand. I think it helps a lot. And I can now give you a short demo.

**[11:45](https://www.youtube.com/watch?v=li0SaBt9RDM&t=705s)** Um Just a minute. >> [clears throat]

**[11:58](https://www.youtube.com/watch?v=li0SaBt9RDM&t=718s)** >> Um By the

**[12:00](https://www.youtube.com/watch?v=li0SaBt9RDM&t=720s)** way, this is my presentation running. >> [laughter] >> Oh, it's here actually here. Um I already run this skill because I don't know maybe I would have some issues, but

### 12:15 Short demo of the "Catch Me Up" skill

**[12:15](https://www.youtube.com/watch?v=li0SaBt9RDM&t=735s)** uh Do you remember

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-12-18.jpg]]

**[12:18](https://www.youtube.com/watch?v=li0SaBt9RDM&t=738s)** that project I told you that I should only prompt and don't code anymore? So, in the beginning I was not familiar with that project. It was a new repository for me. And I I used my skill for that. I said, I am a new Can you guys see this well? Yeah. So, I said, I am a new contributor. Catch me up on how this repository works and clarify what it simulates a Sentry envelope and intercepts it during tests.

**[12:49](https://www.youtube.com/watch?v=li0SaBt9RDM&t=769s)** Um I am using cloud as you can see opus uh and it gave me it gave me here a summary.

**[12:56](https://www.youtube.com/watch?v=li0SaBt9RDM&t=776s)** And this I like this flow like how it works. Um And here also answered my question

**[13:06](https://www.youtube.com/watch?v=li0SaBt9RDM&t=786s)** like does it simulate envelopes? No, intercepts real ones. They spawn collector. Yeah, I'm not going to read

**[13:14](https://www.youtube.com/watch?v=li0SaBt9RDM&t=794s)** it, but this information all of this it's very useful. Like if I didn't have AI, I would have to do this myself, you know. Um I mean I don't like to to just ship something I don't understand. If it's a vibe coded project, that's fine, but this is a real serious business. It's my work. Um So, yes. This skill is helping me a lot with

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-13-40.jpg]]

**[13:40](https://www.youtube.com/watch?v=li0SaBt9RDM&t=820s)** that and also to review PRs because maybe I'm reviewing a PR of a colleague. I have a lot of context, but not enough to approve that PR. And I wanted to have that context. So, I use this skill to give me that. Uh okay. So,

### 13:56 Planning vs. implementation in AI workflows

**[13:56](https://www.youtube.com/watch?v=li0SaBt9RDM&t=836s)** back to my vibe coded presentation. >> [laughter] >> So, >> [clears throat]

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-14-04.jpg]]

**[14:04](https://www.youtube.com/watch?v=li0SaBt9RDM&t=844s)** >> Uh Jack Nation's wrote a blog post called it vibe coding our way to disaster drawing on Rich Hickey's simple made easy philosophy. He proposes three phases: research, planning, and implementation. I think you guys also heard about it outside like even cloud code has this planning mode, right? Um so, yes. I agree with all of that, but I think it's missing this step like you need to understand the research your agent did, you know?

**[14:36](https://www.youtube.com/watch?v=li0SaBt9RDM&t=876s)** You need to understand that and to steer as I said maybe it's going the wrong direction or maybe you need to explore something else and you need to have that to understand that. Then after that you can say, "Okay, plan that for me and let's do the implementation. Let's go ahead." Um So, Armin Ronacher he's the creator of Flask and a former Sentry.

**[15:04](https://www.youtube.com/watch?v=li0SaBt9RDM&t=904s)** Now he's working on his own startup. Today he's going to give a talk here by the way. He's around. Um So, he wrote in his blog post, "When more and more people tell me they no longer know what code is in their own code base, I feel like something is very wrong here." And yes, I agree.

### 15:26 Conclusion and key takeaways

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-15-26.jpg]]

**[15:26](https://www.youtube.com/watch?v=li0SaBt9RDM&t=926s)** Um so, what I hope you you can take away from this presentation is that the biggest unlock from AI in a large code base isn't generation. It's comprehension. I tracked my own usage and I was surprised. 67% of my prompts are com- comprehension and only 2% generation. Maybe you track your own AI usage as well and you can improve it, right?

**[15:55](https://www.youtube.com/watch?v=li0SaBt9RDM&t=955s)** Uh so, AI is the teammate who never gets tired of your questions. So, there is no dumb questions. It's the cheapest senior engineer out there. So,

**[16:06](https://www.youtube.com/watch?v=li0SaBt9RDM&t=966s)** just go for it. Yes, and align your mental model before you prompt because you know the code is going to flow naturally and don't ship slop code into

**[16:18](https://www.youtube.com/watch?v=li0SaBt9RDM&t=978s)** the code base that pays your salary. Ship keynote code. Really. This is the term the industry is using. And yes, thank you.

**[16:28](https://www.youtube.com/watch?v=li0SaBt9RDM&t=988s)** Um Try Sentry. This was a sponsored talk. We have a booth downstairs if you wanted to stop by to say hello. If you scan this QR code, you're going to get a three months free trial of our business plan and I hope you enjoyed the presentation. >> [applause] [applause]

**[16:53](https://www.youtube.com/watch?v=li0SaBt9RDM&t=1013s)** [music]
