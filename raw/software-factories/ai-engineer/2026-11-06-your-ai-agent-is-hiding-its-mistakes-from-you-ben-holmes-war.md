---
title: "Your AI Agent Is Hiding Its Mistakes From You - Ben Holmes, Warp"
url: https://www.youtube.com/watch?v=pz74r-4dGfQ
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-06
captured: 2026-12-29
duration: 19:19
language: en
transcript_source: auto-captions
frames: 16
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Ben Holmes of Warp shows how to build agents that improve their own setup by reviewing their past work. He walks through collecting every agent conversation with its tool calls and outputs in one place, scoring them with LLM-as-judge rubrics for redundant tests, verbosity and efficiency, and running a daily agent that finds patterns in the failures and opens pull requests to fix skills and config. Along the way he shows how agents quietly work around broken instructions without telling you, and demos Skill Doctor, a skill you can run on your own Claude Code or Codex history.
>
> Chapters:
> 0:00 Intro
> 0:55 What a software factory is
> 1:59 Engineering the factory itself
> 2:40 The self-improvement loop
> 3:24 Getting all agent conversations in one place
> 5:08 What to capture: transcripts, tool calls, outputs
> 6:00 Scoring redundant tests
> 6:55 Scoring verbosity
> 7:52 Scoring efficiency
> 8:57 Writing a scoring rubric
> 10:41 Grading a real conversation
> 12:51 A daily agent that suggests fixes
> 13:47 Try it: Skill Doctor
> 16:14 Tracking scores over time
> 17:59 Self-improvement PRs in Warp
>
> Ben Holmes
> https://www.warp.dev
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/pz74r-4dGfQ-your-ai-agent-is-hiding-its-mistakes
>
> ---

## Chapters

- 00:00 Intro
- 00:55 What a software factory is
- 01:59 Engineering the factory itself
- 02:40 The self-improvement loop
- 03:24 Getting all agent conversations in one place
- 05:08 What to capture: transcripts, tool calls, outputs
- 06:00 Scoring redundant tests
- 06:55 Scoring verbosity
- 07:52 Scoring efficiency
- 08:57 Writing a scoring rubric
- 10:41 Grading a real conversation
- 12:51 A daily agent that suggests fixes
- 13:47 Try it: Skill Doctor
- 16:14 Tracking scores over time
- 17:59 Self-improvement PRs in Warp

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:12](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=12s)** I'm Ben Holmes and I'm a DevEx engineering lead at Warp and I'm going to be talking about building self-improving agents, agents that look through their past work and figure out how to improve their own setup. Uh so for a bit of context, I work on Warp Factories, which is open flexible infrastructure to help you all build software factories of your own and crucially ones that improve themselves as part of the stack.

**[00:37](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=37s)** Uh, I'm not going to be talking too much about software factories as a whole today, but I'm going to be talking about one crucial part of it, which is having agents introspect all of the work that they do inside of one of those systems and suggest improvements so that the agent performs better and better over time. Uh

### 00:55 What a software factory is

**[00:55](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=55s)** so I'm going to start by just presenting what

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-00-58.jpg]]

**[00:58](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=58s)** you might think of when you hear the word software factory for a bit of definition setting. It's the idea of automating the software development life cycle. You may have seen this as an assembly line of different agents doing different things and handing off. You may have also seen it as a wheel, as you see in this case, where you start from a task list, a board, Slack messages, wherever you're tracking work; and you have an assembly line of agents go through the process of researching it or triaging, maybe working with a human to write a spec, implementing that change, and bringing computer use into the picture to take screenshots and recordings so that it's actually a good pull request that you get on the other side.

**[01:35](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=95s)** And also maybe doing rounds of adversarial code review in the mix uh to make sure that it's something that is ready for human eyes. Um and on the other hand you have agents monitor the system and around and around we go. Uh but the more interesting

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-01-50.jpg]]

**[01:50](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=110s)** part I would say is all of the sort of meta engineering that goes around making that wheel run as efficiently as it can.

### 01:59 Engineering the factory itself

**[01:59](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=119s)** Um so a few terms have been maybe floating around right now like meta engineering, gardening, or something that we've been using which is factory engineering. It's the idea of actually putting in engineering work to improve the system that is driving the agents themselves. And there are a lot of things that you might want to optimize inside of that system. It may be the skills that are driving the agents, it may be improving the code architecture and doing static analysis to make sure the agents are working on the right parts of the code base.

**[02:29](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=149s)** I've been hearing a lot about like SonarQube and other sponsors at this event that are doing things in this vein. The improvement loop that we're going to be talking about is specifically around agent skills and configuration.

### 02:40 The self-improvement loop

**[02:40](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=160s)** And the loop is going to look something like this. It's the idea that you can have agents review their past conversations.

**[02:47](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=167s)** You can set up some scoring agents to score the quality of how those conversations went. So, think of this like an LLM as a judge reviewing against rubrics that you define across tricks like efficiency or code quality or test coverage.

**[03:00](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=180s)** And then once you graded a whole lot of conversations across all the work your team is doing, you can find all the failures, figure out reasons that those failures are happening, and then maybe an agent wakes

**[03:10](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=190s)** up on a cron to suggest improvements. And then you can continue evaluating, seeing how the scores perform, and so on. So, I'm going to break down that wheel into the individual

**[03:20](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=200s)** segments that we can talk about each of them individually.

### 03:24 Getting all agent conversations in one place

**[03:24](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=204s)** So, the first part of that loop that I showed you is getting all of your agent conversations in one place so that the agent can actually reason about all the work that your team is doing. If you're working with you know local

**[03:38](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=218s)** agents like Claude code or codex or pie or any of those, those are going to be files on your system. So, Claude you're going to have a Claude folder world that lives. Codex you're going to have a codex folder. And that works well enough if you want to sort of optimize your single player setup. I've actually talked to teams that set up an S3 bucket and an automation to like take everyone's dot Claude folders and zip them up and put them in a shared S3 instance just so we have everyone's conversations in one place.

**[04:06](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=246s)** It It's a way of doing things. Um but there are other ways that you can sort of centralize this information. Uh if you're using a software factory system, it kind of comes for free. This is the idea that agents are running inside of maybe a shared computer. So not on everyone's individual laptops, but like a shared computer that everyone's going to send tasks into. That might be like a long-running compute instance on OpenClaw or it might be like isolated sandboxes that spin up for every run that you do.

**[04:37](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=277s)** Uh if you're using Warp Factory setup, it would be isolated Docker sandboxes for each agent working on tasks. Using other cloud runners, you'll probably end up in the same sort of system. But it's all the same idea. We want to find a way to get everyone's team your whole team's conversations in one place so that they're easy to introspect and figure out how to improve your setup. And if you're doing it on one cloud runner where all the tasks flow through, you kind of get that for free cuz all the agent traces belong to a single instance.

**[05:06](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=306s)** Um so that's something that's baked in.

### 05:08 What to capture: transcripts, tool calls, outputs

**[05:08](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=308s)** And inside of that, you're going to want to make sure you have all the information up front. So not just the like transcript talking to the agent, what did it send back, what did the human send back. You also want all of the metadata around it. So that means the tool calls, the file system calls, the MCPs that it's connecting to, everything that connects the agent to the outside world should also be inside of that agent trace when you start doing this analysis.

**[05:35](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=335s)** And you also want the outputs to be in there. That can just be the code diffs that live inside of all of your conversations. It can also be the actual pull request on the other side if you like pin the commit and look at the diff. In any case, you just want to make sure that you have three things. You got the transcript of what was said, you've got the tool calls that show what the agent did, and then you have the output which is something that you may want to grade for quality purposes.

### 06:00 Scoring redundant tests

**[06:00](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=360s)** Uh and once you have all of that, you can start actually scoring the quality or rather you can have an agent start scoring the quality. Um so, I like doing a a show of hands for this little part. Um how many people in here feel like their agents write too many tests? Too many tests. Okay, I expected more, but for those at home, it's about like 40% of people, which I think is a pretty big number. On our team, it was about 100% of hands.

**[06:26](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=386s)** Uh it can depend on your model, and it can depend on your instructions. But, let's say that your team is noticing your agents are writing a lot of tests. Maybe extraneous ones, maybe you have your own opinions about do you need end-to-end test coverage versus integration coverage versus unit test coverage. People are experimenting with all sorts of things there. So, you might want to set up a scorer for that called redundant test that evaluates how often is the agent writing too many tests across each conversation that it has.

### 06:55 Scoring verbosity

**[06:55](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=415s)** Uh another thing

**[06:56](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=416s)** that you may want to score is um the way the agent communicates with you. So, maybe another show of hands, how many people feel like their agents

**[07:04](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=424s)** write too many comments? Curious about this one. Yeah, I'm not going to call out the model name, but I I have an idea. Uh It it could depend. Uh but, this is also a common issue with agents, and it's not just for noise or for visuals, because we all know that code review is kind of the biggest bottleneck right now. It does matter how well the agent communicates changes, both summarizing them, and also in the comments that it leaves within the code itself, because they can be barriers to actually get a code change reviewed quickly.

**[07:36](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=456s)** Um so, you may have another metric like verbosity, which is what we call it, which is is the agent overly verbose when it's talking to you or when it's writing code? Both of those are examples of kind of the same thing, which is a handle on language. Um so, you could

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-07-50.jpg]]

**[07:50](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=470s)** set up a scorer that sort of defines that.

### 07:52 Scoring efficiency

**[07:52](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=472s)** And a third one I like to bring up is just efficiency of the agent, and this speaks to the need for tool calls and MCP calls in your traces. Because when you're running things a little bit uh without a human in the loop, so you're sending them off on longer and longer runs, maybe they're running in a cloud sandbox, so you're not looking at the conversation itself. It becomes easier and easier to miss all of the failed tool calls that an agent does.

**[08:18](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=498s)** Like, an agent these days are very persistent and will work around whatever roadblock that they run into, and they won't tell you about it. They'll just tell you that it worked on the other side. And one common failure mode that we ran into was like, in our test harness, there were a ton of bad instructions that were out of date in the skills; but the agent worked around them and never told us because it figured it out just by trying to ping a bunch of port numbers, figure out its environment, and then eventually start doing code. So, the most that we knew was like, "Oh, the agent takes like 2 minutes longer than maybe we expect." But, under the hood, there's actually a lot to be improved.

**[08:48](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=528s)** So, that's something you can evaluate as a score to just say, looking through the tool calls, is it efficiently getting to the solution, or is it spinning its wheels a little bit?

### 08:57 Writing a scoring rubric

**[08:57](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=537s)** And I can show you what one of these scores looks like. Uh, it's just markdown, as you would probably expect. Uh, in our setup here, it'll kind of be like a specialized skill definition, where you can define what thing you're

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-09-10.jpg]]

**[09:10](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=550s)** trying to score with an LLM as a judge approach. Um, so here we're evaluating efficiency in this score, saying whether the agent worked towards the result or wasted effort on redundant steps and unnecessary back and forth. And then we set some labels

**[09:24](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=564s)** that define what success and failure look like on that criteria. So, if you remember back in high school writing five paragraph essays, and the teacher gives you a rubric of like, "You wrote a good essay if you have exactly five paragraphs, and you only use active voice instead of passive." That sort of thing. It is still kind of helpful to put an agent through those paces for things that can be pretty clearly defined, efficiency being one of them. Um, so we set up one of these rubrics to have that teacher agent go through and decide, do you get good marks on efficiency, or is it kind

**[09:56](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=596s)** of below the bar? And you can decide what pass and fail look like. In our

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-10-00.jpg]]

**[10:00](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=600s)** case, maybe the bound is halfway through this list, so if it's a 0.4 or 0.2, that's kind of a failing grade, something went wrong in that conversation, and above it, it is a passing grade, and probably doesn't need to be evaluated. Things went mostly okay. And then down here is the actual definition of what that rubric means and it's going to restate some stuff that you would expect. So, cost human, the information gathering phase, routine step overhead.

**[10:25](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=625s)** And you should keep this as

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-10-26.jpg]]

**[10:26](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=626s)** succinct as possible and just build it up as you go. Um this is a template that we like to give to people, but you can set it up with literally just like a couple bullet points and just your rubric and test it out yourself. It's more of an art than a science. Um

### 10:41 Grading a real conversation

**[10:41](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=641s)** but once you have all these scores set up, then you can start having agents actually grade the conversations. So, over here, let's say we have

**[10:48](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=648s)** uh some sample sessions that we want agents to look through

**[10:52](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=652s)** uh starting with like an off service that the agent implemented in a full stack context. Let's say that we had a full agent conversation about building a full stack implementation of this and the PR was merged and now it's time for

**[11:06](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=666s)** an agent to go grade how that conversation went. Well, the agent will spin up. In our case, we're saying one agent per conversation or one agent run per conversation run. You can set it up by random sampling for, you know, just the sake of tokens or you can run it across every conversation. Really depends.

**[11:24](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=684s)** Um but let's say in a random sampling, it pulled out this one and then told an agent to grade across each of those criteria.

**[11:30](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=690s)** So, walking down the line, it might say, "Looking at the test coverage, it wrote a ton of unit test for the off service when our guidelines say that you should mostly prefer end-to-end test." And so maybe we give it a fail because it didn't really follow the instructions that we expected. And then maybe for verbosity, it was actually pretty clear. It was using a new model selection that doesn't write code comments. Uh go GPT, anyone anyone in the room? I don't know.

**[11:55](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=715s)** Uh but let's say that it didn't really write too many comments. It was very easy to understand the PR, so it gets a pass. And then moving on to efficiency, let's say it was trying to do a lot of exploration in

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-12-06.jpg]]

**[12:06](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=726s)** its test environment to figure out how to test this change in the first place when really it should have had some upfront instruction on that. And that would probably be a failing grade on that score. And again, pass and fail is just did it fall below the line on the rubric that we set. Uh and then you can just go through each of your

**[12:24](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=744s)** agent conversations and continue scoring them. So, automatically, usually the trigger being a PR merged, kick in an agent to review that conversation across your grading criteria.

**[12:34](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=754s)** And then over time, you'll start aggregating a lot of data on how conversations go. And

**[12:40](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=760s)** each of these will include like the pass and failure rates. So, did it pass and fail across each definition? And then you also have an agent describe why one of those failures or passes happened.

### 12:51 A daily agent that suggests fixes

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-12-52.jpg]]

**[12:51](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=771s)** And then this becomes

**[12:52](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=772s)** context that another agent can use to decide what improvements to make. So, the way that we set it up, going back to this wheel, is the idea

**[13:00](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=780s)** you grade conversations as soon as they happen. And then maybe on a cron job,

**[13:04](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=784s)** every 24 hours, go through a sampling of the past 24 hours of conversations. Maybe there's been like 200. Filter it down to the failures. And then pass in all of those failing reports that describe what failed and why to a self-improvement agent. And tell it, "These were the 50 conversations that failed. Here are the notes that were left on each conversation. Go ahead and find commonalities. Here's access to our skills repository and the code base if you want to make architecture changes." Um

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-13-32.jpg]]

**[13:32](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=812s)** so, in this little snippet I showed, maybe it adds a coverage pyramid because redundant tests are popping up across a lot of PRs. And I can show you a couple other examples. Um both in a skill that you can take home, and also the automated system that we have inside of Warp Factories.

### 13:47 Try it: Skill Doctor

**[13:47](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=827s)** So,

**[13:48](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=828s)** this is going to be the easiest one that y'all get to try. Um so, it's called Skill Doctor. It's something you can find at warp.dev/skilldoctor. I'll show the link in a second. Um but this is a skill that you can run on your single-player setup, and it'll crawl through all of your agent conversations in Claude, Codex Pyre, whatever else, and just do a one-time grading. So, if you've been wondering about all the hidden gems in your conversations cuz you haven't done this approach before, you can just run this across your setup and see what happens.

**[14:14](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=854s)** So, this was a sample I ran across some code sessions building this project here and we can see

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-14-20.jpg]]

**[14:20](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=860s)** on the side that it grades in batches for a little bit of token efficiency and it came up with some score reports across all of the metrics that we care about. And this test environment has efficiency and code quality as the ones that it evaluates. Uh and

**[14:34](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=874s)** then on the other side, the self-improvement agent looks at all those scores and comes back with a report. Um so, let's go ahead and take a look at that. Uh I like to show the animation.

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-14-44.jpg]]

**[14:45](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=885s)** We love it. Uh but this is like kind of your skill report card that shows how the agent performed across all of those rubrics that we defined. Again, this is one shot. It's probably something that you want to do continuously on your setup rather than whenever someone remembers. But as a first go to just see what you can optimize right now, it's nice to get some low-hanging fruit. Um so, in this example, it graded across these metrics and noticed that these were a little bit lower than expected for verbosity, it was fine.

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-10.jpg]]

**[15:10](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=910s)** Um so, it went through all of the notes that were given by the scoring agents and then suggested some changes to the skill makeup. And this one is going to mirror what I was mentioning earlier

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-20.jpg]]

**[15:20](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=920s)** uh where it noticed that the agent was usually trying to fight for port numbers on the machine that it was testing and it didn't really understand how the environment was set up. So, this proposed a change to the end-to-end testing skill to have the agent get better instructions on finding a port number first and then going for it instead of just banging against the wall until it got something running. Um so, that can save a little bit of efficiency uh in the tool calls. It also noticed that I constantly wanted to write a different changelog report with the language that was specified and so it rewrote my changelog skill to have

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-15-50.jpg]]

**[15:50](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=950s)** a more uh prescriptive language on how these things are written. So, I don't have to do that manual back and forth every time an agent opens a PR. Um, and these were things that I could have gone

**[16:00](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=960s)** and found myself. But especially this one on port numbers since I'm not watching the traces super closely, it's usually just behind like a working toggle if you're using like an agent harness or it's behind the cloud, uh it's nice to pick up on things like this so you don't miss them.

### 16:14 Tracking scores over time

**[16:14](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=974s)** Um so, the last thing that I'll leave you with is how you can run this continuously

**[16:18](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=978s)** over time. Uh oh, shoot, it was just there. No, I lost access to my staging.

**[16:25](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=985s)** Uh well, I can at least describe with words what

**[16:28](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=988s)** that was. Uh which is the set of sort of graphs on the scores that are written. Because one thing I was actually explaining this to someone who uses like a memory system in their harness. Uh and memories are a really useful way of having agents like introspect. Maybe you've heard of like dreaming overnight and thinking about how conversations went. It's very similar to what we talked about here, but the one part that's kind of missing from that is it's very invisible what the agent actually decided or what takeaways that it got from all the conversations.

**[16:59](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=1019s)** It's useful when you're using scoring to have an actual dashboard that explains how all of those conversations went. So, I'll kind of draw it out here where if you have like the efficiency over time, it's pretty easy to start aggregating data. I have not practiced this live. Let's try it. Uh where maybe you can actually track over time how the efficiency score has been fluctuating. So, the agent's constantly scoring setups and it's giving grades of like 50% 60% on average.

**[17:29](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=1049s)** And you can attribute changes that you made in your agent setup to inflections in the score. So, not only are you having the agent improve themselves, you also have some proof points of like oh it shipped this change and I got this result out of it. So, I actually know that when I merge that skill that it suggested something real happened on the other side.

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-17-48.jpg]]

**[17:48](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=1068s)** So, you could say oh there was an inflection point here. This is when I merge the skill and I can see that efficiency went up by a certain percentage. By having scores in the loop with self-improvement, you can get that sort of view into things.

### 17:59 Self-improvement PRs in Warp

**[17:59](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=1079s)** And this is the dashboard that we have for proposing those self-improvement PR's. So, in war factories, if you set up like your software factory with this, instead of running it one time, the agent is continuously scoring conversations all the time. And then on a cron, an agent can look through those scores and suggest PR's to improve your setup. So, this is the inbox of things

![[raw/assets/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war/00-18-22.jpg]]

**[18:22](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=1102s)** that need our team's review right now. This is actually our agent setup. So, this is across all of the different agents that back our team. And we can take a look at one of them that was merged, where it noticed an issue in the uh triage skill, where we were missing some config to let it spawn sub-agents. So, it was continuously like banging its head trying to figure out how do I make sub-agents? And it just wastes a bunch of tool calls. This found it and suggested, "You want to patch that part of your factory config next time.

**[18:47](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=1127s)** That will save you some tokens." Um so, this is one of many examples that we've merged in that just make our agents a little bit more efficient and higher quality. Um so, with that, uh if you're interested in any of these ideas, you can check out Warp Factories. It's an easy Google search. Um or you can

**[19:02](https://www.youtube.com/watch?v=pz74r-4dGfQ&t=1142s)** search for Warp Skill Doctor to try out that skill I mentioned as just a way to try this out on your own setup and see if you get a little bit of benefit out of it. With that, uh thank you so much and enjoy the rest of conference.

