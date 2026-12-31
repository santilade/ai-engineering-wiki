---
title: "What Your Coding Agent Can't See in the Code - Tom Moor, Linear"
url: https://www.youtube.com/watch?v=Xw9utONfhIY
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-09
captured: 2026-12-31
duration: 21:12
language: en
transcript_source: auto-captions
frames: 13
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Tom Moor of Linear argues that writing code is no longer the bottleneck. The harder problem is keeping a product coherent as agents ship more and more of it. He walks through how Linear carries context from intake to merge: a triage agent that enriches each issue with customer and incident context, a review agent that checks changes against past decisions, reverts and regressions, and a daily automation that turns review feedback into lessons in the codebase. He shares real examples where that history caught problems a standard code reviewer would have missed.
>
> Chapters:
> 0:00 Intro
> 0:37 What Linear is
> 1:48 How fast software engineering changed
> 5:16 Context moves to the outer loop
> 6:04 Code isn't the bottleneck anymore
> 6:57 What agents miss in the code
> 8:57 Automating intake with a triage agent
> 12:16 Building with verification
> 13:40 Context-aware code review
> 15:53 Review examples from Linear
> 18:16 Turning feedback into lessons
> 20:04 What carrying context buys you
>
> Tom Moor
> https://linear.app
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Intro
- 00:37 What Linear is
- 01:48 How fast software engineering changed
- 05:16 Context moves to the outer loop
- 06:04 Code isn't the bottleneck anymore
- 06:57 What agents miss in the code
- 08:57 Automating intake with a triage agent
- 12:16 Building with verification
- 13:40 Context-aware code review
- 15:53 Review examples from Linear
- 18:16 Turning feedback into lessons
- 20:04 What carrying context buys you

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1s)** [music] >> Thanks for turning up to a talk about

**[00:14](https://www.youtube.com/watch?v=Xw9utONfhIY&t=14s)** agents and context. I, you know, I I didn't think these were keywords that would really hit today. Uh, I'm sure it won't be the the last the last time you hear about it. But I'm going to try and kind of get out of the the inner loop a little bit uh and think more about the outer loop of agents. So, um excuse me if it feels a little off-topic at times, but we'll get there.

### 00:37 What Linear is

**[00:37](https://www.youtube.com/watch?v=Xw9utONfhIY&t=37s)** So, yeah, I I work at a company called Linear. Um I'll start with a just a quick intro for those in the room that might not be familiar. Uh Linear started life as an issue tracker. Um it was born out of the frustrations with the existing products in the space. Uh how poor quality they were, kind of slow, hard to use, buggy, slow. I won't name any specific products, but you may have used other products in the space.

**[01:05](https://www.youtube.com/watch?v=Xw9utONfhIY&t=65s)** Um So, you know, the founders very selfishly uh wanted to work with great tools. You know, the grea- the the the best crafts people always invest in the highest quality tools that they can

**[01:18](https://www.youtube.com/watch?v=Xw9utONfhIY&t=78s)** afford. Uh and we felt that at the time, you know, engineers had a distinct lack of good tools. Uh now this this was around 2019. This is when uh Linear was founded. Um And you know, you you might say that the world has changed a lot since then. Um Some some things have happened since 2019 or since 2020. Uh but as you know, as a company we're we're still striving to to build build high-quality software and and build systems that enable that for everybody else.

### 01:48 How fast software engineering changed

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-01-48.jpg]]

**[01:48](https://www.youtube.com/watch?v=Xw9utONfhIY&t=108s)** So, what what changed? I hope you guys will just humor me for a second here. Um this is not new information to you, but I I I want to just like bask in in how fast this stuff moves for a split second. Like we've we've had a complete reinvention of software engineering in the time that that our company exists and is only half a decade old. Um it's not that long ago that tab completion came out.

**[02:16](https://www.youtube.com/watch?v=Xw9utONfhIY&t=136s)** Um at least AI assisted tab completion with like GitHub Copilot in 2021. Um coding agents did not exist in any functional sense until 2 years ago. Um the first coding agents came out in 2024. Um these were really early. They were not that great and you definitely had to be kind of cutting edge to be using them. Um so coding agents themselves are both like long in the tooth and like super early right now.

**[02:46](https://www.youtube.com/watch?v=Xw9utONfhIY&t=166s)** Um I'm assuming that if you're in this room, you're probably using a coding agent as the primary way to work right now. Um that is the assumption of this talk. If not, come to me afterwards. I'm intrigued what you're doing. Um you may have you may have moved to to a world beyond this and definitely come and talk to me then. Um so, you know, we hear a lot talk about software factory now.

**[03:12](https://www.youtube.com/watch?v=Xw9utONfhIY&t=192s)** I don't know if that's the right terminology. You're also going to see our co-founder did a talk a couple of weeks ago about how we shouldn't call it a factory. I'm not going to harp on that particular piece. Um but I do think that we are you know, one of the important pieces here is that we're kind of quickly moving from a world where you're hand driving an agent on your local device um to orchestrating more agents or uh having them run in the cloud automatically and things like that.

**[03:37](https://www.youtube.com/watch?v=Xw9utONfhIY&t=217s)** And so that that does uh change how it does change you the how you use the context,

**[03:44](https://www.youtube.com/watch?v=Xw9utONfhIY&t=224s)** what context you need. Um yeah, if we look forward like this this this is just the beginning, right? Like that that speed that we've seen, it's we're still at the the very very beginning. There's a lot of folks on Twitter that are like naysayers saying that oh, the free ride's over. It's all going to go up from here, like they were just subsidizing. I don't believe in that at all. The cost is going to keep dropping.

**[04:09](https://www.youtube.com/watch?v=Xw9utONfhIY&t=249s)** Like this this graph just is just an example of, you know, 3 years ago what the intelligence that would have cost you $100 now costs you 5 cents. So it's is you can extrapolate

**[04:20](https://www.youtube.com/watch?v=Xw9utONfhIY&t=260s)** that into the future and kind of get very interesting results. In a few years like ultra-fast will be common. You'll You'll snap your fingers and a feature's worth of code will appear.

**[04:31](https://www.youtube.com/watch?v=Xw9utONfhIY&t=271s)** And then on top of that like task horizon is exponential too. So excuse the graph pitch. Pitch is great software but it does not let you It does not let you do an exponential axis.

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-04-42.jpg]]

**[04:42](https://www.youtube.com/watch?v=Xw9utONfhIY&t=282s)** But it makes it look more impressive. So you know, the important thing here is we're now leaving these coding agents running longer and longer. So think back to 2024, you had a coding agent but you were definitely kind of very in the loop tight loop there, right? And now these things can run for hours, days. You hear You hear folks leaving things running over the weekend having success with it. I don't know how much truth there is in that, how much of that code actually ships.

**[05:10](https://www.youtube.com/watch?v=Xw9utONfhIY&t=310s)** But no doubt it's increasing and will continue to do so. So why am I mentioning all this? Like what's

### 05:16 Context moves to the outer loop

**[05:16](https://www.youtube.com/watch?v=Xw9utONfhIY&t=316s)** what's this got to do with agent context? I I think that one of the main reasons is that the context kind of moves out of that inner loop and a largely into the outer loop. If we have like super-fast systems completing tasks for cents and running for hours or days, you're not going to have humans manually delegating and starting and stopping them. So we need to start building systems to manage this chaos and manage the context.

**[05:46](https://www.youtube.com/watch?v=Xw9utONfhIY&t=346s)** So yeah, that this sounds great, right? Like we're going to have tons of code produced. It's going to be really cheap. We're going to build software factories. We're going to pump it out like features coming out left, right, and center. And I think like to to be a a little trite like you know, code code is not the bottleneck now.

### 06:04 Code isn't the bottleneck anymore

**[06:04](https://www.youtube.com/watch?v=Xw9utONfhIY&t=364s)** Implementation is not the bottleneck now. Um the failure mode here isn't an inability to build. Um the failure mode is like an inability inability to maintain coherence, um to have a product that makes sense as a whole. Um what makes a product great is something something we care about a lot and we something that we are trying to build a product that helps you build great products too. So, it's very meta.

**[06:30](https://www.youtube.com/watch?v=Xw9utONfhIY&t=390s)** Um but what makes a product great is consistency, like restraint, uh trade-offs, and like lots of tiny decisions that reinforce one another. This was a Codex generated image of a uh >> [laughter] >> a settings page that's gone a bit crazy. Uh don't look too closely at it. Um but it's a good example, right? Like just add another setting, you know, what could I have done to do? Um

### 06:57 What agents miss in the code

**[06:57](https://www.youtube.com/watch?v=Xw9utONfhIY&t=417s)** So, you know, a a coding a coding agent today will will read the code, but it can still and that's great like that there is a lot of value in the code, obviously. Um but it can still miss a lot of the context behind it. Um so, some examples would be like um the intent the intent, what what problem are we solving here? Why does this matter? Uh why does this matter to the end user?

**[07:22](https://www.youtube.com/watch?v=Xw9utONfhIY&t=442s)** Um which decisions were made previously? What were the trade-offs that resulted in this design or in this feature? You know, um how should this look like visually outside of the the code? Uh how should this feel like in the product? Um maybe things like is there other work underway in other parts of the organization? Um and like who who is the decision maker on this? Who's leading this project? Who's ultimately responsible for the decisions that happen here?

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-07-50.jpg]]

**[07:50](https://www.youtube.com/watch?v=Xw9utONfhIY&t=470s)** And then are there any like additional risks? Like you can see some things from the code, right? But you can't always see oh, um like a revert happened 2 weeks ago in this area of the code base may not be immediately apparent. So, the idea here is that we carry this uh we carry this context through Um from the initial idea through planning, implementation, and review.

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-08-16.jpg]]

**[08:16](https://www.youtube.com/watch?v=Xw9utONfhIY&t=496s)** So, I'm I'll I'll talk a little bit about our system for doing that. Most of this is in production in some form and most of it's in production in a way that other people can use, too. This this isn't a linear ad. You you can use linear for this, of course, but the principles apply broadly and you can you build this into any system that you're using. And it's it's agents all the way down, I'm afraid. This is one of the reasons I'm I'm bullish on AI as a whole.

**[08:43](https://www.youtube.com/watch?v=Xw9utONfhIY&t=523s)** Like, every time you deeply dive into a problem, the solution is more AI. And it's definitely the case here.

**[08:56](https://www.youtube.com/watch?v=Xw9utONfhIY&t=536s)** So,

### 08:57 Automating intake with a triage agent

**[08:57](https://www.youtube.com/watch?v=Xw9utONfhIY&t=537s)** the first thing we did is automate is automate intake. You have, you know, as if you're developing a product you have ideas coming in from Zendesk, Slack, Teams, Gong, Twitter, your internal product team, your CEO. All of these ideas kind of need to be collected. We feed it into this concept called triage. Data dog alerts.

**[09:23](https://www.youtube.com/watch?v=Xw9utONfhIY&t=563s)** Like, this this so many things. I this is like 1/5 of it.

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-09-28.jpg]]

**[09:28](https://www.youtube.com/watch?v=Xw9utONfhIY&t=568s)** Then we have something called triage agent. It labels, it assigns, and groups [snorts] the incoming work into themes. It closes duplicates. It roots things to the correct people and the correct teams. And it serves serves as decisions when more input might be needed to clarify the problem. It also investigates.

**[09:53](https://www.youtube.com/watch?v=Xw9utONfhIY&t=593s)** The This is this is part of like the investigation it does. And when the investigation is done, it's it's left on the issue in our case. Issues are kind of the center of our world still. And it's left as detailed context for the next human or the agent to use. So, by the end of that investigation, we have, you know, the problem that came in or the idea that came in, who requested it, it's been enriched with the customer information.

**[10:19](https://www.youtube.com/watch?v=Xw9utONfhIY&t=619s)** Hey, this is a high-value customer. This is the third time they've requested this in a month. Any slack stack traces maybe if it's a bug, logs from Datadog that are associated. It's hooked up to your internal MCPs so you can have like internal account IDs and things like that. And then also related things that have previously touched this area, related issues, and decisions that were made on those. This is all surfaced on the on the issue itself and kind of forms this this base context.

**[10:49](https://www.youtube.com/watch?v=Xw9utONfhIY&t=649s)** So, you can have something very simple that comes in like this crashes in this scenario and then by the time the triage agent is done, you have a really a really filled out context.

**[11:02](https://www.youtube.com/watch?v=Xw9utONfhIY&t=662s)** A few examples of where this was useful for us recently. Um I don't know, you probably can't read this. It doesn't matter too much, but, you know, this is an example where the video captions kept getting turned was it on? Yeah, kept getting turned on. Um and here like our triage agent went beyond finding just the setting or something like that. It actually reproduced the bug and discovered that there was an automatic browser action that was being mistaken for user intent.

**[11:31](https://www.youtube.com/watch?v=Xw9utONfhIY&t=691s)** Um This level of detail left on the on the issue context it was key in success of like automatically fixing the issue at this point. Um

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-11-44.jpg]]

**[11:45](https://www.youtube.com/watch?v=Xw9utONfhIY&t=705s)** Here's another example uh where the research checked the existing code base. It found some similar similar shipped work, made sure it wasn't a regression. In this case, you know, is this a missing feature? Is this a bug? Um it found all of the customers that are associated with this request uh and realized it's high value. It also found a likely point in the code base to get started. So, as you can imagine, this is just like a really great starting point for your coding agent at this point.

**[12:12](https://www.youtube.com/watch?v=Xw9utONfhIY&t=732s)** It probably massively increases the chances of success.

### 12:16 Building with verification

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-12-16.jpg]]

**[12:16](https://www.youtube.com/watch?v=Xw9utONfhIY&t=736s)** So yeah, we have a pretty nice base context. The next step is to build either automatically from the triage agent deciding to deciding that the issue is quick enough. In our case we we have a if the bug is small enough we automatically fix it, but you could do this manually. It could be locally via MCP or it could be remote in the cloud cloud. I'm not going to harp on this slide too much.

**[12:42](https://www.youtube.com/watch?v=Xw9utONfhIY&t=762s)** I'm sorry if this is where you expected most of the talk to be, but in my experience this is kind of a solved problem today. The most important thing here apart from the base input context that we just created is the ability to verify and the ability for CI failures to feed back into the agent. So between those two pieces I see a lot of success between the base the base context being able to verify and being able to see failures we see a massive amount of success in our team.

**[13:22](https://www.youtube.com/watch?v=Xw9utONfhIY&t=802s)** Lauren at XAI you would probably potato on Twitter. She has a great set of skills you can use to generate the verification skill for your coding agent. Really makes a huge difference. So

### 13:40 Context-aware code review

**[13:40](https://www.youtube.com/watch?v=Xw9utONfhIY&t=820s)** the next place where context matters and I I think it's still ill-considered is in review. It's also where it gets quite interesting. Like if you think about your setup today, what does

**[13:50](https://www.youtube.com/watch?v=Xw9utONfhIY&t=830s)** it look like? Do you do you just have codex running on your on your PR's? Code rabbit, reptile, one of these products? What are they considering when they review your code? It's it's likely that they're getting all of their context from the code base itself. And mostly focusing on logical correctness. >> [snorts] >> That's okay. That's good. The coding agents the the review agents are really really great.

**[14:15](https://www.youtube.com/watch?v=Xw9utONfhIY&t=855s)** They catch a lot of bugs.

**[14:18](https://www.youtube.com/watch?v=Xw9utONfhIY&t=858s)** But at this point we make internally we make much more context available than just the code base. We dispatch another agent. Hey agents. We have a review agent. It starts with that original issue and that base context that we created with the customers and the original

**[14:36](https://www.youtube.com/watch?v=Xw9utONfhIY&t=876s)** intent. And then it goes and looks at product history. So things like previous decisions, reverts, regressions and incidents in the same area. Now we have code to compare against to write. So we know which

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-14-50.jpg]]

**[14:50](https://www.youtube.com/watch?v=Xw9utONfhIY&t=890s)** code has been touched and we know the intent of the PR. We can we can further enhance enhance the context with this. We also need to refine related issues. Hey, we now we now have the code context. This might be weeks later. It might be minutes later, but it might be a long time later too. We also want to catch overlapping and conflicting changes. And we also have the full agent session. All of the decisions that were made in that. Maybe it was a one shot.

**[15:16](https://www.youtube.com/watch?v=Xw9utONfhIY&t=916s)** Maybe somebody went round and round and made some critical decisions along the way. And finally ownership tells us who should make the product trade off. And where review coverage may be missing. You know, it's not always people that are in the code base. It could be your product lead. It could be your CEO. Could be your head of product that needs to be heard too.

**[15:43](https://www.youtube.com/watch?v=Xw9utONfhIY&t=943s)** So now we're thinking like less about is this code correct and more about is this the right change for the product?

### 15:53 Review examples from Linear

**[15:53](https://www.youtube.com/watch?v=Xw9utONfhIY&t=953s)** So I have a couple of concrete examples

**[15:56](https://www.youtube.com/watch?v=Xw9utONfhIY&t=956s)** of this. These are all within the last few weeks of our product. In this case our review agent found several relevant changes from six months ago and seven months ago. where This was marked as an incident risk um, due to holding a DB transaction open. Um, this is actually really great.

**[16:21](https://www.youtube.com/watch?v=Xw9utONfhIY&t=981s)** Like, I you know, a review agent uh, a standard review agent may have been able to find that, potentially. Um, but in this case, the extra context really helped. And Codex did not find it.

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-16-32.jpg]]

**[16:33](https://www.youtube.com/watch?v=Xw9utONfhIY&t=993s)** Um, this is a pretty visceral example where we surface decisions made uh, 1 year ago, uh, where we dropped some UI because it was busy. Um, this is the kind of decision we make a lot in a product, right? Like, ah, this this doesn't feel right. This doesn't feel good enough. How do you get that back into the coding agent's context? Uh, in this case, like, a PR attempted to re-add that same iconography uh, that'd been rejected multiple times before.

**[17:00](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1020s)** Uh, we were able to surface that and then of course, these review comments get fed straight back into the coding agent um, as additional context.

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-17-10.jpg]]

**[17:10](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1030s)** And, uh, one more here. We we have the the concept of team and workspace labels in our product as a as a hierarchy. Um, and in this case, it looked like the workspace labels were being displayed below the team labels. Um, I don't think a code code review uh, tool would generally pick that up. Uh, but in this case, yeah, it had a a previous revert and an issue um, related to this and was able to surface that.

**[17:37](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1057s)** So, this is where it's able to like maintain that sense of coherence. There's no place in the code that defines that. There's so many places that labels are listed, for example.

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-17-48.jpg]]

**[17:49](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1069s)** Um, we also built a UI around this that will guide a human reviewer through the change set uh, and acts as a place to surface those decisions. Um, and places where the judgment calls are needed. You can use any review product for this, of course, but you know, we we we want to build tools. We we we're we're a big fan of like, um, handcrafted tools

**[18:10](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1090s)** and we wanted to make the the best one we could, so we built this surface.

### 18:16 Turning feedback into lessons

**[18:16](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1096s)** Um, and then the final stage is like distilling that feedback. So, along the way, these comments have been stored um, on issues, on PRs, changes have been merged into the code base, a lot of context has

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-18-28.jpg]]

**[18:28](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1108s)** built up. Um this this is like multiplied at the organizational level, not just in the code. Um this gives like the human corrective influence beyond the the current change. Hopefully we spend less time making the same correction twice.

**[18:48](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1128s)** And then on top of those changes that end up back in the code, end up in the issue tracker, end up in the pull requests, we also have a specific loop set up. This is an automation that runs once a day, but it could could be less or more depending on your PR volume that will troll through all of the code that has been merged in that day. Um it will find actionable lessons, places where um these types of comments happened in the PRs and changes were made or reverts happened, um extract learnings, and then inject them back into the code base, um either in the agents.md or in the related documentation, um just to make sure that those learnings are con- continuously compounding.

**[19:32](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1172s)** Uh the exact prompt is something you you just have to experiment with and um obviously these changes aren't something you want to build up forever. You don't want your agents.md to end up like a million lines of context, so this is this is something that that you have to uh it's very time >> Is this prompt always actually handled by the >> This is this is a linear automation, but you could use any automation product for it. Yeah. Um you know, I I think every product has has some sort of automation trigger at this point.

![[raw/assets/software-factories/ai-engineer/2026-11-09-what-your-coding-agent-cant-see-in-the-code-tom-moor-linear/00-20-02.jpg]]

### 20:04 What carrying context buys you

**[20:04](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1204s)** So, what does carrying the context through the whole workflow buy us? Um hopefully I've kind of described it, right? Like fewer changes that solve the wrong problem to begin with. Um at intake, understanding the intent helps us with that. Um during implementation, the the product history and conventions help us build on decisions that we've made before. At review, seeing the related work helps us catch conflicts in the product and with ongoing work.

**[20:34](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1234s)** I didn't give an example of that, but it exists. And decides like whether the change like fits the product as a whole. The aim here is to to is a few avoidable mistakes, less rework, and with that we get faster iteration faster faster iteration. And then at that final distillation loop, that final automation, you know, human judgment that happened during this whole process becomes context for the next loop around.

**[21:02](https://www.youtube.com/watch?v=Xw9utONfhIY&t=1262s)** You know, our our judgment matters more as code gets cheaper.

