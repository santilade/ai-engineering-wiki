---
title: "Better AI Models Won't Fix Your Engineering Team — Nicholas Arcolano, Jellyfish"
url: https://www.youtube.com/watch?v=Ve2bAarPA2I
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-22
captured: 2027-01-01
duration: 16:38
language: en
transcript_source: auto-captions
frames: 12
frames_dir: raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc
marks: 0
line: enterprise
generator: video2raw
---

## Description

> Nicholas Arcolano, head of AI and research at Jellyfish, uses data from about 50,000 engineers at 447 companies to ask how much the model really matters for AI coding output. When Cursor pushed many of its users onto Grok, merged PRs barely moved. Breaking down what drives throughput, the tool explains under 1%, skill use about 3% (heavy skill users see roughly a 30% bump), token usage about 9%, company and team about 12%, and the individual engineer most of the rest. The engineers who were top performers before AI are mostly still the top performers now. His advice for leaders: focus on the people, skills and environment you can control.
>
> Chapters:
> - 00:00 Intro
> - 00:40 A golf analogy
> - 02:01 Models keep getting better
> - 02:59 A natural experiment: the Grok switch
> - 04:54 What actually drives output
> - 07:14 The tool
> - 08:07 How well you use it: skills
> - 10:00 How much you use it: tokens
> - 11:23 Where you work
> - 12:22 You, the individual
> - 13:42 Is AI reshuffling the top engineers?
> - 14:50 What leaders can control
>
> Nicholas Arcolano, Jellyfish: https://jellyfish.co
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Intro
- 00:40 A golf analogy
- 02:01 Models keep getting better
- 02:59 A natural experiment: the Grok switch
- 04:54 What actually drives output
- 07:14 The tool
- 08:07 How well you use it: skills
- 10:00 How much you use it: tokens
- 11:23 Where you work
- 12:22 You, the individual
- 13:42 Is AI reshuffling the top engineers?
- 14:50 What leaders can control

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=12s)** I'm I'm Nicholas Arcolano. I'm the head of AI and research at Jellyfish. It's great to be back here at AI Engineer. And today I want to talk about why if you're not

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-00-22.jpg]]

**[00:22](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=22s)** getting the outcomes that you want with AI, uh chances are it's actually not the model, the the problem is you. Um since we're here, uh you know, we're doing this this finance themed thing we're in the leadership track, we're going to start with a golf analogy. Seems appropriate.

**[00:38](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=38s)** Uh is anybody here a golfer?

### 00:40 A golf analogy

**[00:40](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=40s)** Any golfers? Anybody? If you, okay. Um so yeah, I if you don't golf, bear with me. I apologize if if you do golf, I also apologize. It's a very painful sport. Um I love golf. Uh I'm a bad golfer. Um it's part of the culture to say you're a bad golfer, but I I genuinely am a bad golfer and when you're out there you just want to make the pain go away and one of the things you think of is like, oh good should I just buy better clubs, right?

**[01:08](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=68s)** That would make this easier. Uh and then you get an instructor and he's like, no, like you're the problem. You don't need better clubs, right? Uh it's about the fundamentals. But, you know, I'm a I'm a data guy, so I'm like, I don't I don't know, is that really true? Uh if you look at the data, like clubs

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-01-24.jpg]]

**[01:24](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=84s)** matter. Clubs have gotten better. So, what you're looking at here, this is the average driving distance for the PGA tour uh from 1980 to the present. In 1980, I was shocked. I actually didn't know this. The average was 257 yd. Like I've hit the ball that far and as I mentioned, I'm a terrible golfer. Uh so it's gone up about 20% since 1980. And you know, one bit of evidence that the clubs matter is uh this solid core ball era thing in the middle by uh 2000.

**[01:55](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=115s)** A bunch of techno- technological changes happened and there was like a 15-yard bump right at that time.

### 02:01 Models keep getting better

**[02:01](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=121s)** So, people didn't magically get better over that 3-year span, like that was all technology driven. And this

**[02:08](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=128s)** chart reminded me a lot of what we're seeing with the model frontier, right? We're seeing the steady advance of models getting better and better. This is a chart from artificial analysis. I assume everyone has seen one or many of these and checks them every time a new model comes out, right? So, the models have gotten better and better. I think that's uncontroversial. We can do things that we just could not do a year ago, right? So, the models matter a lot.

**[02:35](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=155s)** Right? Yes? Well, I So, I

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-02-38.jpg]]

**[02:38](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=158s)** don't know. The So, this is interesting, right? So, I work um I work at this company called Jellyfish. Uh we join AI coding tool and agent telemetry with engineering workflow data, engineering outcomes. We have the largest data set of its kind, hundreds of thousands of developers, about 1,300 companies.

### 02:59 A natural experiment: the Grok switch

**[02:59](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=179s)** And we're tracking sort of all the things they're doing with AI in the development space. And one thing that I noticed in our data is this is data from around the time when SpaceX announced its acquisition of Cursor and we noticed a huge bump in Grok usage and the biggest model change that we've ever seen, far faster than just normal engineers sort of changing their preferences and trying to seek out the best model for the job.

**[03:28](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=208s)** And when we dug into it, what happened was Cursor was doing a lot of things with the UI, sort of promoting Grok up in the up in the UI, changing how auto mode worked. And so, you know, it shot up very fast and what was exciting about this as being a a data scientist is

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-03-46.jpg]]

**[03:46](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=226s)** this is what we call kind of a natural experiment. There was this external shock and a natural question

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-03-52.jpg]]

**[03:52](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=232s)** to ask would be, well, what what happened? Right, did output change for instance? So, what you're looking at here on this chart, this is change in merge PRs per engineer. And so, over that time span I showed you, every dot here is an engineer. And the x-axis is how much of their model share went from not using Grok to using Grok on a scale from 0 to 100%.

**[04:18](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=258s)** The y-axis is the relative change in their PR throughput relative to their colleagues at the same company. And the story here is a non-story. There's the the cloud sort of center around zero. There's no statistical correlation. Output didn't change. Sort of shunting everyone to Grok didn't really matter. So, I left this experiment confused and wanting to know how much does the model matter.

**[04:44](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=284s)** And if it doesn't matter much, what are the other things that do actually matter? So, that's what we're going to spend the rest of the talk talking about.

### 04:54 What actually drives output

**[04:53](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=293s)** Uh

**[04:54](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=294s)** So, here's what we're going to do. We're going to continue to focus on this output metric of merge PRs per engineer per week. We're going to use a curated data set here. This is a subset of our data where we've got all the pieces we need to do this experiment. About 50,000 engineers at 447 companies. Data from this year for Cursor and Claude code users. And some of the stuff that matters. So, you've got the tool. We're going to put the harness and the model together because they're very intertwined.

**[05:22](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=322s)** This is like your clubs, okay? There's how well you use it. By that, I mean things like you know, skill use, cursor rules, the the harness customization, the tricks of the trade that we're all learning as AI engineers to make the way that we use these tools better. Golf equivalent would be like this is knowing how to get out of a bunker, which is not like a natural thing. It's a thing you have to learn. There's how much you use it. So, separate from these things, just raw amount of token spend.

**[05:49](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=349s)** So, golf time on the course, right? Uh and then there's factors like where you work, your environment. So, your company and your team, this is the course itself, something you don't have control over as a golfer. And then there's you, the individual, all the things that you carry with yourself as an engineer that, holding all these other factors constant, that make you still distinct. [snorts] So,

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-06-14.jpg]]

**[06:14](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=374s)** this is the map for the rest of our talk. You put all this stuff together, you do a bunch of big statistical analyses, the details of which I would love to get into here, but would bore everyone except for statisticians like me. But, this is the map. You've got about uh less than 1% the in terms of how your how much your PR throughput changes is controlled, explained by the tool.

**[06:39](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=399s)** How well you use it, the skills part, that's about 3%. Uh how much you use it, that's like 10x uh the tool, that's 9%. Where you work is 12%. The biggest piece is you, the individual. We'll go through each of these and explain a little bit about why this looks like this.

**[07:10](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=430s)** Mhm. No, there's no quality metric here, but quality's a thing we look

### 07:14 The tool

**[07:14](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=434s)** at a lot. I'm happy to talk more about that later, but good question. [snorts] Uh so, let's do the tool first.

**[07:23](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=443s)** So, we'll kind of speed through this. This is the least interesting, as you might guess uh um from the title of my talk. But, what happens when engineers switch tools? We saw what happened when they were kind of encouraged, let's say, to switch tools,

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-07-38.jpg]]

**[07:38](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=458s)** uh but engineers uh switch the models they use all the time, they switch harnesses. So, you can do things like look at change in the weekly merge PRs. You can compare an engineer to themselves and look at what happens when they go all in on Opus versus Sonnet, switch to chat GPT. Um what happens if they switch from Cursor to Cloud Code, which we have a lot of data around people who've made that switch. What happens when uh you switch from working totally in an autocomplete mode to an agentic mode.

**[08:06](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=486s)** The story's kind of

### 08:07 How well you use it: skills

**[08:07](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=487s)** the same. Statistically, it's kind of a nothingburger. There's not a lot here in terms of explaining any meaningful change in um the amount of PR throughput that you get.

**[08:20](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=500s)** What about how well you use it? This is 3%, so much bigger piece of the pie. Let's talk about skill use. This one's interesting because skills This should be bigger. Skills actually we find matter a lot. One of the reasons it doesn't matter more is and I don't This might surprise some folks.

**[08:40](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=520s)** People who use skills that much like in the real world outside of like this this wonderful land of AI engineering conferences that that we're inhabiting. Uh this chart shows um you know, skill use engineer weeks over time. So, proportion of engineering weeks that have, you know, low skill zero skill use, a low level, a medium level, and a high level of skill use. And as of September, you know, almost half of the weeks here shown had essentially no skill use.

**[09:11](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=551s)** Uh and only 12% had are using skills at a level that I think we would consider as like what you should be doing in terms of modern AI engineering. And the reason that this is so

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-09-22.jpg]]

**[09:22](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=562s)** important is because skill use when it's prevalent moves output way more than model choice. So, I'm showing here again those results I flashed from earlier about changing model family as as kind of a reference. But on the bottom here is level of skill use and the amount of effect it has in terms of changing the level of PR throughput holding these other factors constant. And you can see you get um you know, when you get up to 30 plus runs uh of using skills uh per engineer per week, that's a 30% bump just from that factor alone holding other things constant.

### 10:00 How much you use it: tokens

**[10:00](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=600s)** So, it's a big effect. [snorts] All right, let's talk about how much you use it. This is consumption. This is tokens. This is active use days. Uh this one I could do a whole talk about this. In fact, I did

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-10-16.jpg]]

**[10:16](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=616s)** a whole talk about this at the AI Engineer World's Fair. So, I encourage you if you find this interesting to uh to take a look at that. Um but I'll give you the one slide version. So, the data you're looking at here is from that talk. So, this is um about 500,000 developer weeks of behavior. Each dot is a two percentile

**[10:36](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=636s)** bin of uh folks that use the same level of consumption in that week, and it's their average token span and their merged PR's per developer per week. And the basic story is more tokens, more throughput. And there's diminishing

**[10:52](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=652s)** returns. So, there's sort of a saturating curve. I likened it to the rocket equation in that talk. It's like rocket fuel. And what you get is if you look at the top 10% versus the median, uh you can basically double your output between the median and the top 10%. It costs you about 10x the tokens. But more tokens mean more output. Now we get to the bigger

**[11:16](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=676s)** pieces of the pie. These are interesting. So, there's the factor of you know, where you work, your company, your team.

### 11:23 Where you work

**[11:23](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=683s)** Actually, if you tease out the factors, about a third of it's the team, two-thirds is the company. You know, your your code base, your review process, um your culture. So, once you sort of fix the amount of consumption, you know, do these other things still matter? One way to look at this is, you know, if you fix

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-11-44.jpg]]

**[11:44](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=704s)** these factors and just look at the variability, you look at the spread of companies relative to the average company holding these other things fixed. Um, this is what it looks like. And one way to interpret this is, I just showed you that token curve. So, you could spend 10x the tokens to move from the median up to the top 10 percentile and get double the output. There's also a 2x spread between the top 10% company and the bottom 10% company in this distribution holding your consumption fixed.

**[12:13](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=733s)** So, in other words, your culture, your team, your company, there's a lot of variation just in those things even for fixed AI spend. This matters a lot and

### 12:22 You, the individual

**[12:22](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=742s)** it's interesting for this group in the in the leadership track here because this is what leaders can control. Like, this is our our job is to control these things even if maybe our CFO tells us we can't have any more tokens than we have. Um, which hopefully they don't. So,

**[12:40](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=760s)** what about the biggest piece? You, the individual, right? This is this three quarters of this statistical model. So, it matters a lot. [snorts] Um, one way of thinking about

**[12:52](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=772s)** this is this question that a lot of people have asked is, you know, does AI mean that you need different engineers? Do we need different people, right? Is it resorting the rankings? Is it changing what it means to be a good engineer? So,

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-13-06.jpg]]

**[13:07](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=787s)** uh, you saw that distribution I just showed you with companies. If you do the same sort of distribution for engineers, it's even wider. So, there's even more variability and that's why it's such a big factor in this this statistical map we've we've laid out for ourselves to explain the different levers available to us. Uh, it's even wider. It's, you know, 3.5x spread between the bottom 10% and the top 10% uh, instead of 2x as for companies.

**[13:34](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=814s)** And there's a lot to unpack here. This will be a whole another talk to unpack all the things that make different uh, AI engineers uh, better than

### 13:42 Is AI reshuffling the top engineers?

**[13:42](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=822s)** others. One thing that we can answer a little bit in the few minutes I've got left is is AI changing who the most uh, productive engineers are.

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-13-52.jpg]]

**[13:52](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=832s)** So, one way to look at this, here's a small study ranking 10,000 engineers. We have long uh, you know, longitudinal data, long timeline. Jellyfish has been around 10 years. So, we have, you know, tons of history about how engineers behave. And if you look at you know, how um, top engineers rank uh, you know, quarter over quarter, 6 months over 6 months, uh, we can look at, you know, how much do your top engineers cycle in terms of productivity here.

**[14:18](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=858s)** Um, PR throughput we're still talking about. How much uh, they cycle out of the top quartile. And if you compare that uh, so, you know, about 44% cycle out of the top quartile

**[14:30](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=870s)** uh, every half year. Uh, if you look at before AI versus after, it actually tightens a little. People get a little less mobile. It's 41%. So, and we've done other studies like this. We're not seeing um, you know, a big re-sorting of the world order. Your your best engineers before AI by and large are still your best

### 14:50 What leaders can control

**[14:50](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=890s)** engineers. So, the the sort of narrative that AI's leveling the the playing field uh, there's craft still matters for a lot and that's why part of why this factor is as big as it is.

**[15:02](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=902s)** So, you know, going back to this this picture that I've I've been showing you. When you add it all up, you know, what I want you to take away is is these things on the left, you know, the tool especially are like really exciting to talk about. It's the cool new tech. It takes up kind of all the air in the room, all the air on on Twitter. And like that's exciting and I love that stuff. Um, but we don't have a lot of control over that. I don't work at a foundation lab. I can't make the tools better.

**[15:27](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=927s)** Uh, and as cost tighten, we have um, less and less freedom maybe to buy the tools that we want. But as leaders, the things we can control are on the other side of the uh, the equation. It's it's the people, it's the organization. And I think what's, you know, going back to our golf analogy, what's really

**[15:46](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=946s)** exciting about that is unlike golf, you can change the course. You can change your environment. So, you can like fill in water hazards or do things that they yell at you if you try to do on a golf course. But um, those are things as leaders that are available to us. So, in closing, um, you know, if you're not getting the outcomes that you want, I would encourage you to think, you know, maybe it's not the model, you know, maybe it's you.

**[16:16](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=976s)** So. [applause] Thank you. Appreciate

**[16:20](https://www.youtube.com/watch?v=Ve2bAarPA2I&t=980s)** that. That's all I've got. If you're interested, we publish monthly benchmarks with all of this data and more. Go to Jellyfish AI engineering trends. Uh, a lot of our research is published on our Substack. Uh, thank you.

