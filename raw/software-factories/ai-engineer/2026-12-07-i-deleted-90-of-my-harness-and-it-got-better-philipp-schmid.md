---
title: "I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind"
url: https://www.youtube.com/watch?v=AnUH-wLTizU
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-12-07
captured: 2026-12-30
duration: 15:59
language: en
transcript_source: auto-captions
frames: 17
frames_dir: raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid
marks: 0
line: software-factories
generator: video2raw
---

## Description

> An agent can solve a task correctly and still spend far more tokens than it needs. Philipp Schmid of Google DeepMind compares four harnesses across roughly 350 coding, knowledge work and terminal tasks, then shows how stronger models combine work through Bash. He explains why accuracy alone misses the cost of orchestration, and why every new model is a reason to retest the tools and instructions around it.
>
> Speaker info:
> - https://www.philschmid.de/
> - https://github.com/philschmid
> - https://www.philschmid.de/code-mode
>
> Timestamps:
> 0:00 - Introduction
> 1:35 - How models learn agentic work
> 2:52 - Rebuilding the harness around Bash
> 5:42 - Shorter system prompts
> 6:18 - Comparing harness accuracy and cost
> 9:11 - Demos: structured tools versus Bash
> 11:11 - Why stronger models chain more commands
> 13:10 - Measuring token efficiency
> 13:58 - Code Mode, MCP and what comes next
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got
>
> ---

## Chapters

- 00:00 Introduction
- 01:35 How models learn agentic work
- 02:52 Rebuilding the harness around Bash
- 05:42 Shorter system prompts
- 06:18 Comparing harness accuracy and cost
- 09:11 Demos: structured tools versus Bash
- 11:11 Why stronger models chain more commands
- 13:10 Measuring token efficiency
- 13:58 Code Mode, MCP and what comes next

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Introduction

**[00:14](https://www.youtube.com/watch?v=AnUH-wLTizU&t=14s)** If we look at what we have been doing at Google DeepMind for the last six months. So at May we had Google I/O

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-20.jpg]]

**[00:20](https://www.youtube.com/watch?v=AnUH-wLTizU&t=20s)** I/O and today is November 11 and we have been shipping relentlessly basically. Just earlier today we announced our first decision model with Gemini decision one. Yesterday we made Gemini four carbon available and then if we just look at the last six months we basically ship now models every few weeks. As already said Gemini carbon is now available

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-42.jpg]]

**[00:42](https://www.youtube.com/watch?v=AnUH-wLTizU&t=42s)** for you. So if you are a Google AI Ultra subscriber you can use it in Antigravity, you can use it in the Gemini app, you can use it in AI Studio. Carbon is number one on the Cursor bench eval and also number one on the Perplexity benchmark and internally at Google we have been using it already a lot.

**[01:00](https://www.youtube.com/watch?v=AnUH-wLTizU&t=60s)** And much more exciting is that I'm happy to share that we launched the Gemini Decisions API roughly one hour ago with our new Gemini Decision one model. So it's a similar model to Chef. You can provide all of the existing Gemini inputs meaning it's multimodal so you can provide text, audio, images, video and also PDFs natively and then provide up to 1,000 questions in a single request. The average end-to-end latency including all of the network overhead is between 150 to 250 milliseconds and it costs 10 cents per 1 million tokens.

**[01:34](https://www.youtube.com/watch?v=AnUH-wLTizU&t=94s)** So

### 01:35 How models learn agentic work

**[01:35](https://www.youtube.com/watch?v=AnUH-wLTizU&t=95s)** how do models get good at agentic work? And that's a rough overview

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-01-40.jpg]]

**[01:40](https://www.youtube.com/watch?v=AnUH-wLTizU&t=100s)** on how post training works. So we have a task, we have our model, the model has a certain set of tools and then we have some kind of compute environment and at the end we have some verifier and the model tries to basically solve that task, use different tools and then based on the score from the verifier we update the model. But no one is telling the model which tools to and basically it receives that reward feedback. So if we look at two examples on how a model can do a certain tasks with tools, we have the path A where we have dedicated tools

**[02:12](https://www.youtube.com/watch?v=AnUH-wLTizU&t=132s)** for file system control. So you all have probably used coding agents and you have seen a read file call or an edit file call. So that's one way of doing it and the other way of doing it would be just using a single inline bash script for all of the changes. So on the left side we roughly need around 10 turns to make the same changes to a coding repository compared to the two turns on the right side just using bash.

**[02:38](https://www.youtube.com/watch?v=AnUH-wLTizU&t=158s)** That also reflects in the

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-02-40.jpg]]

**[02:40](https://www.youtube.com/watch?v=AnUH-wLTizU&t=160s)** amount of tokens we need. So the left path takes around 10 x more tokens than the right path and it's doing the exact same thing at the end for the model to achieve that task.

### 02:52 Rebuilding the harness around Bash

**[02:52](https://www.youtube.com/watch?v=AnUH-wLTizU&t=172s)** So in my experiment

**[02:54](https://www.youtube.com/watch?v=AnUH-wLTizU&t=174s)** every roughly six months I try to build a new coding agent harness from scratch and I always ask myself, okay, how much of the harness do I really need to achieve the same tasks and what is overhead to the model and we no longer need. So if we look at the coding agent

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-03-10.jpg]]

**[03:10](https://www.youtube.com/watch?v=AnUH-wLTizU&t=190s)** harness which from 2025 we had roughly around 10 to 15 to 20 tools. We had dedicated tools for file editing. We had dedicated tools for planning, for to-do lists and also we had a lot of dedicated rules in our system prompt which told the model what to do and what not to do and that worked of course, but since then we made a lot of changes. So in my experiments first one was done roughly now two years ago in February where we did not really

**[03:42](https://www.youtube.com/watch?v=AnUH-wLTizU&t=222s)** had agents, right? We had workflows. We basically had predefined steps. Rock applications back then were very popular. We had the planner, we had search, we reflected on whatever was found and then we generated an answer. Then we started to see our first

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-03-54.jpg]]

**[03:54](https://www.youtube.com/watch?v=AnUH-wLTizU&t=234s)** agents. We had many many different tools for all sorts of fine granular actions and then came the coding agents where we had those roughly 10 to 20 tools. And now in my last experiment, I tried to see, okay, what's going to happen if I provide only one tool to my agent. And the outcome is was pretty exciting to me. So this one tool agent works the same way as every other agent

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-04-18.jpg]]

**[04:18](https://www.youtube.com/watch?v=AnUH-wLTizU&t=258s)** except that it only has one tool, which is Bash. And the model can use that tool for any sorts of tasks. And the Bash tool is very simple, so it runs in a separate clean subshell. And it supports the command argument. I also added a description so that it's nice and easier to display to the user what the model is actually doing. And then like some async parameters. So basically when the model runs a Bash command, the parameter tells the model, okay, if it is the command longer running than this milliseconds, it's being that the tool call resolves and the model receives a local file handle where it can look up later, okay, if the process is still running.

**[04:57](https://www.youtube.com/watch?v=AnUH-wLTizU&t=297s)** That's very interesting if you do like all sorts of like web development, for example. And the single Bash tool actually works for all of the things we are using agent. So we can have long running work where we can start on the foreground and then automatically move it to the background. The model receives some file handle and since it has Bash available, if we store it to a file system, it can read the logs which are being streamed.

**[05:20](https://www.youtube.com/watch?v=AnUH-wLTizU&t=320s)** If the agent itself is a CLI, it can call itself using Bash. So there's practically no need to create sub agent tools for it because it can invoke itself. And then of course, we don't need dedicated planning or memory tools because we have our file system available. We can provide some context to the model so the model can keep track of its own work with the file system and

### 05:42 Shorter system prompts

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-05-42.jpg]]

**[05:42](https://www.youtube.com/watch?v=AnUH-wLTizU&t=342s)** using the Bash tools. And addition of course to our tools, we have system prompts. And similar to tools, system prompts evolved over time. Every dot here is roughly around 100 tokens and you can see that coding agents mid 2025 had a lot of context we needed to send in every request. Of course, this also improved. And similar story here is like okay, what do I really need to provide to my agent to make it successful and work?

**[06:11](https://www.youtube.com/watch?v=AnUH-wLTizU&t=371s)** And what of all of the system information and details we had in the past are now basically part of the model.

### 06:18 Comparing harness accuracy and cost

**[06:18](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s)** So how much of the harness helps and how much is in the way? And to find that out, I was running a lot of different evaluations of a lot of different agent harnesses with a lot of different tools. And one example I like to show here, which was done with Gemini 4 Carbon from an eval task from Deep SVE is like, okay,

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-06-38.jpg]]

**[06:38](https://www.youtube.com/watch?v=AnUH-wLTizU&t=398s)** what happens if I provide my existing coding agent tools with read, write, search, grep and my bash only tool? And I think you can pretty clearly see that the top line is taking a lot of more tokens, a lot of more turns, and a lot of more times to achieve the same task. And what stood out really well is that okay, reading is done in parallel in the beginning, but as soon as we start going into making code changes, we see that same behavior that the model is making turn by turn a single edit, which of course consumes a lot of time and a lot of tokens.

**[07:15](https://www.youtube.com/watch?v=AnUH-wLTizU&t=435s)** So

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-07-16.jpg]]

**[07:16](https://www.youtube.com/watch?v=AnUH-wLTizU&t=436s)** how that does this look at protoscope? So I have my own eval set of around 350 tasks for coding, knowledge work, uh and terminal commands all run with Gemini 4 Argon here and four different agent harnesses. One is the bash only harness. And then okay, with bash we still have that issue on how can I read images, right? If I'm I cannot cut screenshot.png, it would return a binary and it will fill my context and the model cannot see the image.

**[07:47](https://www.youtube.com/watch?v=AnUH-wLTizU&t=467s)** So I added a view media tool which basically returns the image in a way the model can see. Then we have uh two different agent harnesses with structured tools uh for file system operations. And if we just look at the score column, all of them look roughly identical, right? So if we would just evaluate model in an agent harness looking at the score, it would basically not really matter which one of those we would pick.

**[08:15](https://www.youtube.com/watch?v=AnUH-wLTizU&t=495s)** Of course, there's a slight variance in the scores, but I only ran each task one time, so might be just some noise or maybe something else. So you would probably need to run a few more samples per per harness, but the score looks roughly the same. So how would we now know which harness should I choose? If we just look all at all of the evals being shown, it's always mostly about score.

**[08:41](https://www.youtube.com/watch?v=AnUH-wLTizU&t=521s)** But if we look at the token column or even more at the dollar per task, there's a picture which is changing. So the token per task is getting lower. Interestingly, if we just use bash, and then also the cache hit rate increases. So if we just compare like the bash media as the the baseline, the tasks are almost 2x cheaper compared to more complex, more tools, agent harnesses, and we would not see it if we just look at the score.

### 09:11 Demos: structured tools versus Bash

**[09:11](https://www.youtube.com/watch?v=AnUH-wLTizU&t=551s)** And to show you a few examples,

**[09:14](https://www.youtube.com/watch?v=AnUH-wLTizU&t=554s)** I prepared some demos. So here I'm using the Pi harness, which makes it super simple to basically define what tools you want to use. I have the the same prompt for 3.5 Flash, which we released roughly 6 months ago for all tools. So like whatever Pi ships out of the box. Then we have it for bash only, and then

**[09:36](https://www.youtube.com/watch?v=AnUH-wLTizU&t=576s)** we have it for Carbon, and sorry, for Carbon with the default tools and then with with bash only. This runs

**[09:44](https://www.youtube.com/watch?v=AnUH-wLTizU&t=584s)** now. Since we only have roughly around 20 minutes, I

**[09:48](https://www.youtube.com/watch?v=AnUH-wLTizU&t=588s)** recorded all of that and clicked that very nice accelerate button here. And what we can see on the right side is that the same paradigm basically applies when models get better, they roughly need less tools. So with 3.5 Flash PC with the default tools compared to bash only, we had the same amount of model calls, we had the same amount of tool calls, and we had roughly the same amount of tokens. And if we look

**[10:14](https://www.youtube.com/watch?v=AnUH-wLTizU&t=614s)** at the or the traces, we can see for Bash only, we have some cut commands to read different files. We have some inline scripts to make changes and then like some Git changes. If we look at the default

**[10:26](https://www.youtube.com/watch?v=AnUH-wLTizU&t=626s)** tools, we can see roughly the same. We had read file commands. We used the edit tool and then had some Git commands to make those changes.

**[10:34](https://www.youtube.com/watch?v=AnUH-wLTizU&t=634s)** If we now look at Carbon with the default tools, it already used way less tool calls and model calls. So it it's basically doing work in parallel, but also trying to reduce it. So we had for example

**[10:48](https://www.youtube.com/watch?v=AnUH-wLTizU&t=648s)** the still same for write read calls and also the edit calls. But what starts to get

**[10:54](https://www.youtube.com/watch?v=AnUH-wLTizU&t=654s)** interesting if we are going to look into Bash. And in Bash we had even less tool calls and model calls. And the interesting part here is that the model

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-11-04.jpg]]

**[11:04](https://www.youtube.com/watch?v=AnUH-wLTizU&t=664s)** writes a single Python script to make all of that changes in one go and no longer needs to call multiple tools.

### 11:11 Why stronger models chain more commands

**[11:11](https://www.youtube.com/watch?v=AnUH-wLTizU&t=671s)** So if we go further, what does it means in terms for for Carbon

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-11-16.jpg]]

**[11:16](https://www.youtube.com/watch?v=AnUH-wLTizU&t=676s)** here and how Bash pays off is that the better the model gets or the more reasoning and like capability it gets, Bash helps the model to be able to chain more commands in the single call. For Carbon it was roughly 2.2 to 3.7 commands per Bash call. And for Flash it was only 1.3 to 1.8. So we are seeing up to 3x less tokens by Carbon to achieve the same task compared to having the same tools we need to use.

**[11:50](https://www.youtube.com/watch?v=AnUH-wLTizU&t=710s)** So two more examples to look at it as well is like we have on the left side Carbon with the default tools. So we see our coding agent tools with write, with edit. And we see okay

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-02.jpg]]

**[12:02](https://www.youtube.com/watch?v=AnUH-wLTizU&t=722s)** it does some parallel work in turn two, some parallel work in turn three and four. And then we have all of the changes. And on the right side where it just has the Bash tool, it uses Python to write an inline script to make all of that changes at the same time with much less token. And the same counts for if we compare Gemini 3.5 Flash to Gemini

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-24.jpg]]

**[12:24](https://www.youtube.com/watch?v=AnUH-wLTizU&t=744s)** 4 Carbon Flash with bash only is not chaining those commands. So here it is not really it doesn't matter if I'm having a a retool, a write tool, a edit tool and a bash tool or if I have just a bash tool because 3.5 Flash used to use bash for single turn commands. So it had a single turn for reading, it had a single turn for writing. But if we look at Carbon, which in here in this example is the exact same task, it needs less way turns.

**[12:52](https://www.youtube.com/watch?v=AnUH-wLTizU&t=772s)** So the reading is not needed to read all of the different files and completely it just uses rip crap and like some intelligence searching to find where we need to make changes and then it writes a single Python inline bash command to make all of those edits in one go, saving us a lot of tokens. So

### 13:10 Measuring token efficiency

**[13:10](https://www.youtube.com/watch?v=AnUH-wLTizU&t=790s)** what does it bring us? Models

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-13-12.jpg]]

**[13:12](https://www.youtube.com/watch?v=AnUH-wLTizU&t=792s)** will keep eating the harness and I'm pretty sure that 2027 will also be a lot more about how many tokens do we need to solve a task. Even for the few improvements we made between Argon and Carbon is the the better model needs less tokens per task, which of course is very exciting for all of us because then we can use it more. And also it matters a lot what the harness provides. And we will might not see it if we just look at the accuracy.

**[13:39](https://www.youtube.com/watch?v=AnUH-wLTizU&t=819s)** It's also very important that we start measuring the token efficiency because harnesses can look the same on accuracy because our models are now very good. So if your harness is more complex to use, the model will work around it, will find solutions around it, but needs more turns and more tokens to achieve the same results.

### 13:58 Code Mode, MCP and what comes next

**[13:58](https://www.youtube.com/watch?v=AnUH-wLTizU&t=838s)** And then also what comes afterwards. So I will try to do the same experiment six months from now. And currently the trend we

**[14:06](https://www.youtube.com/watch?v=AnUH-wLTizU&t=846s)** see slowly rising at least on like social media and like the industry is that we might go back to some code mode tool that we instead of writing a bash

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-18.jpg]]

**[14:18](https://www.youtube.com/watch?v=AnUH-wLTizU&t=858s)** commands that we write TypeScript or Python directly, that MCP will come back. I'm a big fan of MCP and like they are making great changes to make it more easily easily usable, especially interesting for all of that code mode work is MCP servers now allow you to return structured outputs so the model can write better scripts to take more actions in the single turn and it also allows us to do some better proxy around the security because bash calls are very hard to understand, but if I have some obstructive layer in TypeScript, I can watch all of the commands being executed and make sure those are secure.

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-58.jpg]]

**[14:58](https://www.youtube.com/watch?v=AnUH-wLTizU&t=898s)** And for you build totally delete your code before the model does. Give your model to a computer, not a toolbox. And when a new model ships, I definitely recommend you trying to think a little bit outside of the box, be more ambitious, try to really see, okay, what if I remove my complete harness and just give it one tool? And then also please scan the QR code. You will get free credits.

**[15:23](https://www.youtube.com/watch?v=AnUH-wLTizU&t=923s)** We will send them out after the AI Engineering event to try out Carbon and also to try out the new Gemini Decisions API. So if you have some time today, I really can recommend checking out the new Decisions model, Carbon, and thank you

**[15:38](https://www.youtube.com/watch?v=AnUH-wLTizU&t=938s)** for your time. [applause]

