---
title: "Harness Engineering: How to Build a Software Factory — Dru Knox, Tessl"
url: https://www.youtube.com/watch?v=X6l4lpA0_NY
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-06
captured: 2026-12-29
duration: 20:31
language: en
transcript_source: auto-captions
frames: 7
frames_dir: raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox
marks: 0
line: software-factories
generator: video2raw
---

## Description

> In a software factory, agents write everything your users get. Your engineers build the factory.
>
> Dru Knox, head of product and design at Tessl, explains harness engineering (some now call it loop engineering), the discipline that takes a team from using coding agents to running a software factory. He defines a factory by three metrics: autonomy, automation and quality. He breaks the work into inner, outer and meta loops, and explains why harness engineering is hard: the field changes weekly, the work is unplanned, and the signals you need are stuck in local logs. Then he lays out three layers to build, a control plane, an agent-ready stack and improvement loops, and shows how Tessl's skills registry, Tessl Agent and Tessl Launch help you get there one workflow at a time.
>
> In this talk:
> • What a software factory is, and why the real payoff is higher quality, not just speed
> • Inner, outer and meta loops, and what each one improves
> • The three layers: control plane, agent-ready infrastructure, improvement loops
> • Metrics to track: manual takeovers, human PR comments, PRs started without a human
>
> SPEAKER
> Dru Knox, Head of Product & Design, Tessl
> LinkedIn: https://www.linkedin.com/in/dru-knox-6b57b830/
> X: https://x.com/drufball
> GitHub: https://github.com/drufball
>
> LINKS
> Tessl: https://tessl.io
> Tessl on X: https://x.com/tessl_io
>
> CHAPTERS
> 0:00 Intro
> 0:43 Who this talk is for
> 2:03 What is a software factory?
> 2:58 Autonomy, automation, quality
> 4:33 The payoff: higher quality
> 6:13 Harness engineering
> 6:43 Inner, outer and meta loops
> 9:08 Why harness engineering is hard
> 11:13 The three layers
> 11:33 Layer 1: the control plane
> 12:47 Layer 2: making your stack agent-ready
> 14:22 Layer 3: improvement loops
> 15:32 How Tessl helps
> 17:37 Tessl Agent
> 18:47 Tessl Launch
> 19:37 Metrics to track
>
> Recorded at the AI Engineer World's Fair 2026 in San Francisco.
> Subscribe for more talks from the engineers building with AI.
>
> AI Engineer: https://ai.engineer
> YouTube: https://www.youtube.com/@aiDotEngineer
> X: https://x.com/aiDotEngineer
> LinkedIn: https://www.linkedin.com/company/aidotengineer/
>
> #HarnessEngineering #CodingAgents #AIEngineer
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/X6l4lpA0_NY-harness-engineering-build-software-factory
>
> ---

## Chapters

- 00:00 Intro
- 00:43 Who this talk is for
- 02:03 What is a software factory?
- 02:58 Autonomy, automation, quality
- 04:33 The payoff: higher quality
- 06:13 Harness engineering
- 06:43 Inner, outer and meta loops
- 09:08 Why harness engineering is hard
- 11:13 The three layers
- 11:33 Layer 1: the control plane
- 12:47 Layer 2: making your stack agent-ready
- 14:22 Layer 3: improvement loops
- 15:32 How Tessl helps
- 17:37 Tessl Agent
- 18:47 Tessl Launch
- 19:37 Metrics to track

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:12](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=12s)** Quick introduction. My name

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-00-14.jpg]]

**[00:14](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=14s)** is Drew Knox. I'm the head of product and design at Tesselo. Tesselo is an agent enablement platform. We help you go from scaling skills to building your own software factory. So, today I'm going to talk about a few things. The core is going to focus on harness engineering, which we see as sort of the new discipline of agentic development, and how you can use it to ladder up to a software factory.

### 00:43 Who this talk is for

**[00:42](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=42s)** So,

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-00-44.jpg]]

**[00:44](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=44s)** before we get started, a few prerequisites. This is a bit of an advanced talk in the sense that like if you aren't already using coding agents, what I'm about to walk through is probably not where you want to get started. So, I'm sort of assuming that if you're working with coding agents, you're used to having a couple sessions at a time. Uh you've gotten to a place where coding agents will, for like easy tasks and maybe medium complexity tasks, frequently do the right thing.

**[01:14](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=74s)** This is your sort of at the sweet spot for starting to think about harness engineering, starting to think about a software factory. What I'm going to say here is not exclusive to that, but that's where you'll get your best results.

**[01:27](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=87s)** So, I'm going to walk through a few things. First, I want to define software factory and talk a little bit about why you might want to build towards one. Second, we're going to then focus a lot on harness engineering, which is kind of the core practice or skill that you'll use to reach a software factory. We'll talk about what are going to be the components you work on while you're doing harness engineering, and finally I'll walk through how the Tesselo product uh briefly can help you along that journey.

**[01:56](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=116s)** But, most of the topics I'm going to talk through here today work with any stack. They're mostly techniques. Tessell makes them

### 02:03 What is a software factory?

**[02:03](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=123s)** easy, but they're not exclusive to us.

**[02:07](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=127s)** Okay, part one, software factories. What

**[02:10](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=130s)** are they? There's no strict definition. I'm sure you're all probably as frustrated as I am with how quickly terminology changes and migrates in the in the industry today, but roughly speaking, a software factory is any agentic system where all of the end product of what you're building and shipping to users is created by agents. And your software engineering teams effectively focus on building the factory.

**[02:38](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=158s)** So, they work on making the factory more autonomous, more automated, and raising the quality of what it produces. I'll go into each of those terms in just a second. That's kind of the core idea of a factory though is everyone on your team effectively becomes internal tool builders, and then you're building a system that produces your product.

### 02:58 Autonomy, automation, quality

**[03:00](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=180s)** So, I mentioned three key metrics. These are sort of like the pillars you need to think about when building towards a software factory. And they sort of go in this order. So, autonomy is effectively how much human intervention do you need to get to the right answer. So, how many times you need to correct the code or provide a nudge on how the agent should be building. Automation Uh oh, sorry.

**[03:25](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=205s)** I've gotten them flipped here. Uh autonomy is the first one. It's how much do you have to do humans have to correct? Automation is how much can you let them run, right? How much do you need to review or build trust in the solution before you accept it? They sound quite similar, but there is a difference. You can have high autonomy in the sense that agents frequently are one-shotting the problems you're giving them, but low automation because you don't trust it yet.

**[03:53](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=233s)** And so you're reviewing all of the code directly, you are manually verifying everything. So, they are distinct things that obviously have a connection, right? You have to build up autonomy first before you can move to automation. The final quality, probably the most self-explanatory, how good is the product that you're actually producing for your users? These metrics are like your usual user analytics, your uh test quality, your test coverage, etc.

**[04:23](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=263s)** As you work towards a factory, you're going to go improving au- autonomy, then improving automation, all while keeping quality constant. And then the sort of payoff

### 04:33 The payoff: higher quality

**[04:33](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=273s)** at the end, why would you want a software factory? Is that ultimately we think you can raise quality once you have a factory. So, talk about this a bit. I think most folks look at factories as a way to ship faster. They'll say like, "Oh yeah, you'll get a little bit of sloth, but my god, you'll you'll launch so much more features. Like the cost return, the ROI will be worth it." I think that's a very short-term phenomenon, right?

**[04:59](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=299s)** As agents are sort of coming online and getting better. In reality, yes, you will move to a higher velocity with a factory, but every team has backlogs of bug fixes or improvements that they wish they could be making that they just don't have time to do, or explorations that they wish they were they were doing. With a software factory, the idea of a backlog kind of goes away. And so, you actually just have much more capacity to work on test quality improvements, architectural refactors.

**[05:32](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=332s)** So, at Tesla we believe that yes, at first as you transition, you will want to keep quality constant or maybe like a very small dip, but that the ultimate payoff is you should see better quality in the code that you're producing. Also, it's great for your overall team collaboration style. So, once you've moved to a software factory, it's much easier for people who aren't in technical roles to contribute ideas. So, it's easier to explore more and to have more perspectives coming in and contributing while your engineering team is much more focused on building the underlying system that everyone is using to push features out to your users.

**[06:09](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=369s)** So, I think ultimately it leads to a more dynamic and inclusive

### 06:13 Harness engineering

**[06:13](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=373s)** development experience. So, how do you get to a software factory? Harness engineering, uh as a sign of how fast terms evolve, it's also been started to be called loop engineering over the last couple weeks. Um this is really the core discipline that you're going to take to get towards a software factory. At its core, harness engineering is, you know, I mentioned the software factory is building your product.

**[06:40](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=400s)** You are building the loops that

### 06:43 Inner, outer and meta loops

**[06:43](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=403s)** automate and improve the quality of your factory. So, what do I mean by loops? What are the loops that you might be working on?

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-06-52.jpg]]

**[06:52](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=412s)** There are three core concepts. Each at maps to a certain phase of development. So, you have your inner loop, which is as the coding agent is working on a PR before it has put it up, right? So, these are very fast iterative loops. You want them to be cheap. You're expecting the agent to run them all the time. Improvements here will drive better autonomy. The They help catch things and correct the agent without your uh coming in and human intervention.

**[07:23](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=443s)** Once the PR is up, you move to the outer loop. So, this is where you're going to put more expensive, exhaustive checks that don't make sense to run over and over again as the agent is iterating on features, but they do encode things that otherwise a human would have to verify to build confidence in the system. And so this is because they're more expensive, but they are taking away human review time, they can be worth it, right? So this is where you might put something like agentic QA or where you might say like run mutation testing to check the quality of our test suite.

**[07:57](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=477s)** This is for expensive things you want to run once when the PR goes up and then have the agent iterate on on the results. Finally, you have the meta loop. This is where you'll drive quality. So the meta loop sits outside of the development process. It observes your coding agent logs. It looks at PRs, your issue tracker, user feedback. And it's basically finding mistakes that are making their way through the pipeline to your users.

**[08:29](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=509s)** Or that you had to correct as a human to stop that from happening. And it feeds back into the inner and the outer loop to make sure that that mistake is not made again. So, the outer loop is what really kind of once you have the infrastructure for each of these loops the outer loop, or sorry, the meta loop, is where you're going to be actually driving from a certain percentage of like,how "AI native am I?" You're going to driving it up by investing in your meta loop.

**[08:59](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=539s)** Before we get into like what are the components, what do you do to actually accomplish this? I think full disclosure up front, harness engineering at least

### 09:08 Why harness engineering is hard

**[09:08](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=548s)** raw unassisted harness engineering is hard for a few specific reasons that basically come down to human psychology. So the first hopefully this one will go away over time, but it's a new discipline and it's changing very fast. And so a lot of teams that get into harness engineering you basically become an AI researcher just to try and keep up. You're reading papers, you're watching blogs, you're coming up with best practices that go out of date the next week and then 2 weeks after that and actually at some point they become anti-patterns and you don't want to do them anymore.

**[09:45](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=585s)** Uh and so there's just like a lot of time and space you'll devote to keeping up with how to do harness engineering. And so if you want to get into this discipline you need to have a sort of upfront approach to how you're going to solve this problem. How are you going to make time and space to keep up with the knowledge that's changing every week. Second, and this one is more durable in my opinion, harness engineering is fundamentally unplanned work.

**[10:10](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=610s)** So, you will start shipping a feature. You have no way to anticipate will agents fail, how will they fail, how long is it going to take me to fix it? And all of that work that you're going to do to try and make the agent better competes with shipping, right? So, it will slow you down from getting the features out and we all know that is just a perpetually hard trade-off to make. You either don't do it and you get stuck in the local maxima of the agent never improves or you do it and you miss your deadline for the feature and you get in trouble and so no one ever does it.

**[10:43](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=643s)** The final piece is that once you've solved these initial problems to like make time and space for harness engineering, you'll find that a lot of the information you want access to is not available. It's hidden away in local coding agent logs or it is on someone's machine somewhere, it's in someone's head. A lot of the signals that you want to see to make agents better, you need to do some work to move your workflows onto surfaces where everything is saved and publicly available for later optimization

### 11:13 The three layers

**[11:13](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=673s)** loops. Okay. With all that aside, then what are the pieces that you should be working on as you're doing harness engineering? I've broken it into three layers. These aren't by any means standard terms, though if you want to help me make them so, I would be forever grateful. The first layer, and

### 11:33 Layer 1: the control plane

**[11:33](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=693s)** these are sort of like in the order you need to do them as far as Tesla is concerned, is you have to get your control plane right. And so, I mentioned how most of the data that you want to have access to to make agents better and move towards a software factory is not legible. If you move your workflows into, for example, at Tesla, we have all issue all work starts as an issue on the issue tracker.

**[11:58](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=718s)** It gets sent to a headless agent running in a sandbox. The agent puts up a PR, and then engineers engage with comments on the PR. So, it still has manual correction, it still has manual interface, but now all of your touch points with the agent are legible. So, we can you can then point tools at them to pull that information down and make things better. Typically, the three things that everybody comes to when they're trying to set up a control plane, so you have some way of tracking issues and kicking off agent work from that.

**[12:30](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=750s)** You're going to have some way to review, GitHub PR review is probably like the easiest. Uh and then you're going to have some way to uh standardize and distribute workflows, playbooks, things that make the agents better. Typically, that ends up being something like a skills registry or a shared GitHub repo where

### 12:47 Layer 2: making your stack agent-ready

**[12:47](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=767s)** you push skills that improve agent quality. Next is a massive grab bag that I call agent IT, which is, uh, if anyone's ever tried to move like a project that had a lot of local config into something that someone else can set up, and you realize with horror all of the dependencies that you thought were cleanly isolated and are not, you basically are going to have to go through the same thing with agents. There's going to be all these things that you thought were easily accessible by an agent, right?

**[13:15](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=795s)** Like CLI, API access, giving away for the agent to click through your product to build it. I I promise it's worse than you think. Like there's no one who has come in thinking like, "Yeah, yeah, yeah, it's not going to be that hard for us has left saying that at the end. And so there's just like a lot of pieces you'll work work through and this is probably the most unplannable and most like spend a week, spend 2 weeks and just get it done.

**[13:43](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=823s)** But it will come through things like writing writing down in your company brain how you get work done, what are your workflows, etc. You're going to have to give access to all your internal services which will require governance and like API access questions. You're going to want to give a way to access production logs and that's going to have its whole own question of like what's your compliance stance, things like that. And then you'll need an environment where the agent can execute the code that it is running.

**[14:12](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=852s)** There's infinite more but they're generally pretty company specific and you'll just work through as you try to get agents to put code up without you intervening, you'll quickly learn what are the problems.

### 14:22 Layer 3: improvement loops

**[14:23](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=863s)** Finally, this is where you'll end up spending most of your time. These are the improvement loops. So these are the things I mentioned before the like inner outer metal loop. These are components that tend to go into your metal loop. So repo maintenance, you're going to want things that sweep your code base every day, every night, every week, something like that to look for problems. You're going to want playbooks for common development practices. So how to add a feature to your CLI.

**[14:51](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=891s)** You're going to want to find a way to identify repeated tasks and automate them. And ideally as quickly and easily as possible because otherwise people won't do it. And then you're going to want something that looks at the output quality just on a consistent basis and brings back improvements and learnings to the rest of your code base. So say things like oh, I saw the agent made this mistake. Let's update a skill on at like the playbook you have for adding features to the CLI.

**[15:16](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=916s)** Let's update that so it doesn't make this mistake again in the future. So those three control planes Tessel sort of exist to try and help you solve them. As I mentioned, everything I've said before here are just techniques. You could go do them all yourself if you wanted.

### 15:32 How Tessl helps

**[15:32](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=932s)** There's plenty of tools that do that. So, I'm going to talk a little bit through how Tessel will help you if you want to use us.

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-15-40.jpg]]

**[15:40](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=940s)** To start, why would you want to use us? So, we focus really hard on making it relatively iterative and sustainable to get to the cutting edge. So, we try to make it like a bunch of small lifts rather than one massive snake eating the moose all at once. We're batteries included. So, we solve the knowledge gap by saying we will keep up and you will have an agentic experience that basically knows the best practices of harness engineering is kept up to date on your behalf.

**[16:10](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=970s)** We have a real commitment to being modular and open. So, we don't think every component of a factory is going to be best in class with a single company. We want to make sure you can pick and choose what is the most important piece for your stack. And then, like I said, we focus on making it easy. So, we have automated loops for you that you can install and just react to the changes that are proposed. And we really try to make sure it's just incremental steps so that you 6 months later are like, "Oh, wow, we're like 40% there to a software factory.

**[16:38](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=998s)** We never had to stop and delay shipping or anything like that." So, the first place that Tessel helps is in setting up your control plane. We have a skills registry where you can publish and version the workflows and the automations that you're working on with built-in governance, things like security reviews, quality reviews, controls for who can publish and update what. We also have easy connectors for issue trackers to GitHub.

**[17:06](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1026s)** Right now, we're focused on linear to GitHub so you can basically file a linear ticket and get it to run a GitHub workflow with more connectors coming soon. And then, then also have a suite of tools for code review. Just make it easy to set up your standards for agentic code review as well as more targeted checks. See here an example of something that had like a workflow that has been posted to the registry being scanned for security, quality, uh, and how much it actually improves the agent's output.

### 17:37 Tessl Agent

**[17:38](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1058s)** After this, I'm going to play a video while we talk. See if this goes. So, uh, we have an agentic experience called Tesla Agent which will help you with creating and then maintaining your improvement loops over time. So, the first thing that we do is we will help you with that change management of like how do I actually make the time to find

**[18:00](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1080s)** repeated tasks and set them up in automation. So, the agent will mine through PRs, issues, things like that and find like every week you do a hunt for flaky tests,

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-12.jpg]]

**[18:12](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1092s)** why don't we just set that up as a skill for the workflow and then we'll put it in automation on a GitHub action. So, we help you actually make time to do the automations just like one workflow at a time. The second is that we come

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-24.jpg]]

**[18:24](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1104s)** with a lot of out-of-the-box maintenance tasks. So, I mentioned you want to have weekly scans for things like architecture quality, code duplication, uh, how good are your test suites, do you have any security vulnerabilities. So, if you use Tesla, you can just sort of like one-click install a bunch of those things and just get weekly improvements to your code base without any other effort.

### 18:47 Tessl Launch

**[18:47](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1127s)** And then finally, we offer a way to turn any skill into an automated workflow. So, it's through a command called Tesla Launch where you effectively take a uh, skill that codifies a workflow. You can then pick a particular coding agent that you want to handle it. Tesla Agent can be one of them, but for most coding tasks, you probably want to use something like Codex, Cloud Code, Gemini. We have access to all of them and we will run them in a sandbox that has the appropriate permissions.

**[19:13](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1153s)** Can be long-running. Will have GitHub tokens that it can put up a PR and respond to comments as you leave them. That so just makes it really easy to automate workflows like that. And so with these things together, we just make it really easy to get started and just one at a time find an improvement, take a workflow, turn it into a skill, ship it to everyone, and then get your improvement loops going.

### 19:37 Metrics to track

**[19:39](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1179s)** The what where you're going to focus on as you're doing this work is driving down manual takeovers, driving down human PR comments. These are like metrics that you can track to see like how far am I towards software factory. And then over time you want to see more PRs initiated without human input. That's a sign that you're automating more. And then of course you want to first hold quality constant and then aim to drive it up after that.

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-20-04.jpg]]

**[20:05](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1205s)** That's it. If you want to learn more, Tesla booth is just that way. Please give a scan, come over, see us. We love to chat. Thank you all for your time.
