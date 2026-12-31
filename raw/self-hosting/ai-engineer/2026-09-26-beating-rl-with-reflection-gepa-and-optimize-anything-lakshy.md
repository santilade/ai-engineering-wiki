---
title: "Beating RL With Reflection: GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA"
url: https://www.youtube.com/watch?v=OA-Mc60Rboo
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-26
captured: 2026-12-31
duration: 21:27
language: en
transcript_source: auto-captions
frames: 24
frames_dir: raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> After one round of reflection on just three examples, GEPA doubled the gains that the RL algorithm GRPO reached after 25,000 rollouts. Lakshya A. Agrawal, creator of GEPA and a PhD student at UC Berkeley's Sky Computing Lab, explains why. RL squeezes a whole rollout down to a single score. GEPA instead has a model read the full trace, including chains of thought, tool calls and error messages, and write a better prompt. A Pareto pool of candidates keeps the search out of local optima.
>
> The same idea works on anything you can write as text and score, which is where Optimize Anything comes in. Agrawal shows it taking a four-line program to a six-step agent that lifts Gemini Flash on ARC-AGI from 32.5% to 89.5%. It pushed an AMD NPU coding agent from 4% to 30%, and improved a GPT-5 mini coding agent on Go issues from 24% to 93%, using learned skills that also carried over to Claude Sonnet. He also covers Databricks tuning an open model to beat Claude Opus at 90x lower cost, learning evals from production traces, and co-optimizing prompts and weights.
>
> Speaker info:
> X/Twitter: @LakshyAAAgrawal (https://x.com/LakshyAAAgrawal)
> LinkedIn: https://www.linkedin.com/in/lakshyaaagrawal/
> Website: https://lakshyaaagrawal.github.io/
>
> Related links:
> GEPA on GitHub: https://github.com/gepa-ai/gepa
>
> Timestamps:
> 0:00 Intro: reflective optimization
> 0:30 How we teach AI new tasks
> 1:00 The sample-efficiency bottleneck
> 2:05 What RL throws away
> 3:00 Reflecting in text space
> 4:25 GEPA
> 4:50 GEPA vs. GRPO: 3 examples vs. 25,000 rollouts
> 5:40 What GEPA learns
> 6:55 GPT-4.1 mini beats GPT-4.1
> 7:15 A new AMD NPU: 4% to 30%
> 8:25 How GEPA works
> 9:00 Why a Pareto pool beats a simple loop
> 10:10 Results across benchmarks
> 10:35 Beyond prompts: Optimize Anything
> 12:05 The API
> 12:55 A 3D unicorn
> 13:35 Discovering agent harnesses: ARC-AGI from 32.5% to 89.5%
> 14:40 MATH-500
> 15:10 Optimizing agent skills: 24% to 93%
> 16:40 Three optimization modes
> 17:30 In production: OCR and a 90x cheaper agent
> 18:40 Why better models need better prompts
> 19:10 Learning evals from production traces
> 19:55 Fast-slow learning: prompts and weights
> 20:20 Who uses GEPA
> 20:45 Get started
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/OA-Mc60Rboo-youtube-c7b7a577aa52a7d42876
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Intro: reflective optimization
- 00:30 How we teach AI new tasks
- 01:00 The sample-efficiency bottleneck
- 02:05 What RL throws away
- 03:00 Reflecting in text space
- 04:25 GEPA
- 04:50 GEPA vs. GRPO: 3 examples vs. 25,000 rollouts
- 05:40 What GEPA learns
- 06:55 GPT-4.1 mini beats GPT-4.1
- 07:15 A new AMD NPU: 4% to 30
- 08:25 How GEPA works
- 09:00 Why a Pareto pool beats a simple loop
- 10:10 Results across benchmarks
- 10:35 Beyond prompts: Optimize Anything
- 12:05 The API
- 12:55 A 3D unicorn
- 13:35 Discovering agent harnesses: ARC-AGI from 32.5% to 89.5
- 14:40 MATH-500
- 15:10 Optimizing agent skills: 24% to 93
- 16:40 Three optimization modes
- 17:30 In production: OCR and a 90x cheaper agent
- 18:40 Why better models need better prompts
- 19:10 Learning evals from production traces
- 19:55 Fast-slow learning: prompts and weights
- 20:20 Who uses GEPA
- 20:45 Get started

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro: reflective optimization

**[00:12](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=12s)** Hi everyone, my name is Lakshia Agraal and today I'll be presenting on behalf of a very large effort uh the problem of reflective

**[00:22](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=22s)** optimization or how can we self-improve prompts agents and models from textual feedback.

**[00:28](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=28s)** The question we start with

### 00:30 How we teach AI new tasks

**[00:30](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=30s)** is how can we teach AI to perform new tasks. The standard way has been to perform weight

**[00:36](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=36s)** updates with gradient descent either during pre-training, supervised fine-tuning or reinforcement learning. This has proven to be extremely effective, but it requires a huge number of examples. trillions of tokens for pre-training, tens of thousands of labeled examples for supervised fine-tuning

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-00-54.jpg]]

**[00:54](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=54s)** or hundreds of thousands of rollouts for reinforcement learning in domains like math, coding, etc.

### 01:00 The sample-efficiency bottleneck

**[01:02](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=62s)** However, most teams do not actually have that much data or compute and in fact the problems are that we are trying to tackle with AI now are bottlenecked by sample efficiency. What do we mean by that?

**[01:16](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=76s)** Two things. First of all, there is low availability of domain specific knowledge resources which means there is not enough data to perform offline algorithms like SFT. Second, the domains that we are trying to apply AI

**[01:30](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=90s)** increasingly are having expensive rollouts where either the LLM workflow pipeline or agentic rollouts are itself uh very slow or expensive to do or the task metric is very slow or expensive to execute. We are seeing that agents can now work for hours on end and if you were to apply an online learning algorithm to this uh it would require hundreds of thousands of rollouts and it would

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-01-54.jpg]]

**[01:54](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=114s)** not be feasible. So we are seeing increasing use of agents for real world product uh applications where uh these invoke tools which can also be long running further exacerbating

### 02:05 What RL throws away

**[02:05](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=125s)** the sample inefficiency issue.

**[02:08](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=128s)** The current dominant paradigm is reinforcement learning with verified rewards where given a model and a task, we perform any number of parallel rollouts and get rewards at the end. Finally, an algorithm like GRPO takes these rewards and converts it into gradients that are applied back to the model. However, as we can see, there was a lot of information in each of these rollouts, but we only learned an O of one

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-02-36.jpg]]

**[02:36](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=156s)** score and propagated that via gradient descent. We can see that there is chains of thought, the tool calls made to the environment, the envir environment's responses to those tool calls, which could potentially contain error messages which also provide diagnostic value and we learned almost nothing from all of that. So the question we ask is can we make use of this other extremely rich

### 03:00 Reflecting in text space

**[03:00](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=180s)** information. Our idea is to perform reflective optimization in text space where instead of only using the zero or one reward

**[03:10](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=190s)** signal, we can have a language model or an agent look at the trace of the entire rollout and reflect on what worked in them, what did not work in them. And this reflection could potentially use all intermediate outputs and potentially even make other tool calls such as retrieval from your company's knowledge base or some guide textbook and so on. So that's the first

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-03-34.jpg]]

**[03:34](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=214s)** key idea and the second is that instead of only updating weights with small deltas, we can instead update a prompt where a single natural language update can give a very large behavior change. Let's take a simple example. Let's say you're tasked with writing a text summarization system and the prompt of that system says generate a oneline summary. If I just go and tweak that prompt to say generate a 10-line summary, we can all agree that the behavior of the system would change quite significantly with that just one word change.

**[04:06](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=246s)** And making that one word change is quite quick and we can reflect on our own behavior and identify what needs to change. If we were to achieve a similar kind of behavior update from our AI system, we would have to have thousands of gradient very tiny gradient updates sequentially. So with that key idea, we

### 04:25 GEPA

**[04:25](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=265s)** proposed JPEA which is a reflective prompt optimization

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-04-28.jpg]]

**[04:28](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=268s)** technique for agents. It uses an evolutionary loop along with a novel parto-based candidate selection which I will come to later. It is akin to doing reinforcement learning in text space where instead of just rewarding receiving a reward score we are actually obtaining score along with textual feedback which can be very domain specific and learn all about the

### 04:50 GEPA vs. GRPO: 3 examples vs. 25,000 rollouts

**[04:50](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=290s)** domain from it. Let's compare Japa with gRPO which is one of the leading RL techniques. On the x-axis we have the number of training steps uh also proportional to number of data samples seen and on the y-axis we have the performance on our domain that we are training for. And what we can see is that Japa in just one round of reflection using just three data points is already able to get twice the performance gains that gpo got after 25,000 rollouts.

**[05:21](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=321s)** Continuing to run Japa for a few more steps further increases that gap itself by another 2x. I want to note here that the model Quen 38B is optimizing itself here. There is no external expert teacher involved whatsoever. And

### 05:40 What GEPA learns

**[05:40](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=340s)** what does Japa learn? Unlike prior prompt optimizers somewhat which would uh uh use model idiosyncrasies like my grandmother will be really

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-05-50.jpg]]

**[05:50](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=350s)** angry if you don't generate a good prompt. Here Jpa is actually giving a very detailed problem specification which includes how to make sense of the input. What is the purpose and context of this particular pip part of the pipeline? What are some key observations and lessons from the data? So the prompt we are seeing here is for the second hop of a multihop question answering system where given a question we need to retrieve some documents that could potentially answer that question.

**[06:17](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=377s)** Look at those documents summarize it and then finally answer the question. And here what we see is Japa has found out that first hop documents that often cover one entity or aspect and the second hop should actually be uh recovering documents that are related to it. We have seen that human engineering teams whenever a new model comes out spend weeks of their time manually tweaking one word here and there trying to discover the problem specification.

**[06:45](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=405s)** This entire process is fully automated now with Japa which takes about half an hour to 1 hour to run depending on your uh pipelines.

### 06:55 GPT-4.1 mini beats GPT-4.1

**[06:56](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=416s)** We can also apply Japa to leading proprietary models. Just for an example here we were able

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-07-02.jpg]]

**[07:02](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=422s)** to optimize GPT 4.1 minis performance to outperform GPT 4.1 on a math task and we can see the kind of information distillation JPA has done in the prompt space

### 07:15 A new AMD NPU: 4% to 30

**[07:15](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=435s)** itself.

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-07-16.jpg]]

**[07:16](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=436s)** Coming back to the problem of sample efficiency, AMD developed a new hardware accelerator called NPU XDNA2 which had used a completely new API to program which had almost zero available information over on the internet and because of this uh the leading models at the time which was GPT4 was failing miserably to perform this task. We are able to take an existing agent which was getting 4.25% 25% on this task and apply Japa without any other change to the agent itself and we got this prompt and pushed this performance 7x to 30.52%.

**[07:53](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=473s)** So what this is uh what this goes to say is there can be lots of domain specific information which if you include in your AI systems prompts the models could actually perform much better and JPA can help you fully automatically discover that. I want to highlight the sentence saying avoid including ADF.h H. Now the interesting thing is AMD actually ships a library called ADF.h for programming NPUs but that did not work with this latest uh generation of hardware that we were working with and Jeppo was able to discover that in just one step.

### 08:25 How GEPA works

**[08:25](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=505s)** So how does it work? It's an extremely simple algorithm which simply takes your AI pipeline written in any agentic framework or even raw LLM calls that you may have. It simply runs your systems on a few examples and collects domain specific feedback.

**[08:40](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=520s)** whatever information your environment contains is observed. Second, it runs reflection with an LLM or agent that reads the feedback and proposes a better prompt. Finally, and most importantly, it keeps a parto pool where it keeps every single candidate that wins on even one training example and not just the

### 09:00 Why a Pareto pool beats a simple loop

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-09-00.jpg]]

**[09:00](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=540s)** top scorer. The question is, but why keep a parto pool? And we kept getting asked this question a lot that is Jepper really better than running the model in a loop. So we went and tested it out and what happens is a loop keeps only the best and gets stuck in a local optima. So on the left hand side you see a search tree that was generated by using an LLM in a loop starting from a seed prompt at the top left where um we asked the LLM to improve the prompt.

**[09:29](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=569s)** It improved the prompt and it generated a prompt that gave us the middle node. However, this prompt got stuck in a local optima and once again when we asked the LLM to try and improve it, it proposed something but that was not actually better.

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-09-42.jpg]]

**[09:42](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=582s)** So, it went back and it again tried to improve it and it kept doing this and it exhausted all of the search budget. On the other hand, with Japa's parto based candidate selection strategy on the right, we can see that it maintains a much more balanced search process eventually converging to a much higher score. Across four benchmarks, we saw that more than half of the gains seen with Japa actually account for this and it gets almost twice the performance gains that you would get with just applying the model in

### 10:10 Results across benchmarks

**[10:10](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=610s)** a loop. Japa

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-10-12.jpg]]

**[10:12](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=612s)** can perform really well across diverse benchmarks. Here we see results on question answering, instruction following, claim verification as well as math which all the leading frontier model companies are already optimizing their models a lot for and we are still able to get plus 10% just by optimizing the prompt on it. So we have so far seen Japa only optimizing the prompts but Japa

### 10:35 Beyond prompts: Optimize Anything

**[10:35](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=635s)** goes far beyond prompts. And because prompts are just text artifacts that determine AI system behavior, the same algorithm can improve anything that you can express as a piece of text and you can score. For example, your entire agent harness is eventually just a Python or a JavaScript file and we can apply the same kind of reflective optimization process to that entire file and we can work with it. So if you can write it as text and score it,

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-11-02.jpg]]

**[11:02](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=662s)** JPA can optimize it. So with that insight in mind, we propose optimize anything which is a universal API for optimizing any text parameter given any domain like code optimization where let's say you want to optimize the CUDA kernel code. The input is just that CUDA kernel code where an evaluator looks at this piece of code, maybe compiles it, profiles it, generates a bunch of related information that we call as actionable side information which is then provided to an LLM which proposes an better candidate maintaining this parto and it keeps the uh repeating this process um till we get convergence.

**[11:40](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=700s)** The same thing can be applied to numeric optimization where your numbers can actually be serialized as text or harness optimization where an entire harness can be serialized as text or even cloud scheduling policy optimization where the scheduling policy or heristic algorithm can be expressed as a piece of text and the evaluator can be something like the negative of cost or some function measuring accuracy uh efficiency and the actionable side information can be something

### 12:05 The API

**[12:05](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=725s)** like job traces SLA violations and so on. The API is dead simple to use. All it requires is you give us the set of problems that you care to be solved along with an evaluator function or a fitness function that returns a score along with any available domain specific side information. If your domain produces expert feedback, return that. If your domain produces compiler error messages, profiler messages, tool call error messages, return that.

**[12:33](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=753s)** If you have maybe a written up documentation, return that. any kind of it's

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-12-38.jpg]]

**[12:38](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=758s)** a very open-ended dictionary. You can return literally anything and all you do is you call optimize anything with this fitness function and the set of problems that you have and optimize anything will sort of take care of it um and give you a optimized solution. Let's see some applications. Let's say you were tasked

### 12:55 A 3D unicorn

**[12:55](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=775s)** with generating a 3D unicorn. This is all the code that you would write or your agent can now write it because we have seen that optimize anything is a very easy to use API for leading agents like plot code. So all you do is write this code which says optimize a Python program

**[13:12](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=792s)** to generate a 3D unicorn. Um and the candidate is a Python script that produces a PNG rendering whatever and here is the result.

**[13:20](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=800s)** On the left hand side we can see claude opus 4.6. If you gave it this task, this is what it generated. And on the right hand side, what what we the unicorn that we get with optimize anything. This just for fun. But let's say you were

### 13:35 Discovering agent harnesses: ARC-AGI from 32.5% to 89.5

**[13:35](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=815s)** tasked with writing an agent to solve a specific task. Typically teams spend lots and lots of time tweaking their agents, building tools for it, writing tool descriptions, uh carefully orchestrating the control flow and so on. Here we started with a simple four-line Python program that was simply calling a model's uh chain of thought to solve an RKGI problem. Within just 16 rounds of reflection,

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-14-00.jpg]]

**[14:00](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=840s)** JEPA within optimize anything was able to find this sophisticated sixstep agent that took RKGI accuracy on RKGI uh that took RKGI accuracy of Gemini flash from 32.5% to 89.5%. And we can see that this agent is automatic like by itself doing rule hypothesis induction code synthesis. It executes and traces the code automatically debugs this code goes back and proposes new versions of that code.

**[14:28](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=868s)** And finally it runs it on the actual test inputs and returns the output. This is a runnable example. You can go to this QR code and you can run this example right now.

### 14:40 MATH-500

**[14:40](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=880s)** So um applying the same uh uh like approach of discovering agent harnesses to math 500 we are able to push its accuracy of GPT 4.1 nano by

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-14-52.jpg]]

**[14:52](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=892s)** 20% by simply creating a two-step agent and again I want to emphasize that all we did is we asked optimize anything to optimize an agent file and it was automatically discovering the sophisticated agent architecture and we did not have to do anything other than specifying the objective and the task.

### 15:10 Optimizing agent skills: 24% to 93

**[15:10](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=910s)** Finally, every single one of us is using uh some coding agent like cloud code or codex or maybe your favorite agent and agent skills has become a very leading part of the ecosystem where almost all coding agents understand skills. Let's say you want to optimize skills for your specific repository. This is the code that

**[15:30](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=930s)** you write which says learn a skill from the trajectory. When the coding agent is presented with similar problem, the skill should be helpful. We just gave it this natural language behavior. And what we see is we started with minisu

**[15:42](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=942s)** agent with GPT5 mini because we were very budget constrainted and we were able to take its performance from 24% to 93%. An almost 3x jump on go repository issue resolution but more importantly the skills that were optimized very cheaply on a GPT5 mini agent we are able to take that and apply to the latest claude sonnet. This was done of uh about

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-16-06.jpg]]

**[16:06](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=966s)** a few months back but we applied it to clots onet 4.5 pushing its accuracy to 100% issue resolution while more importantly cutting down the execution time or issue resolution time by almost 50%. We cut it down into half which also means it spent less tokens because skills contain information about how the repository is organized, how to invoke the test cases, where a particular feature is implemented, um what are the build system used by this repository and so on.

**[16:36](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=996s)** This is a a feature called GSkill. You can find it in the JPA repository

### 16:40 Three optimization modes

**[16:40](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1000s)** and it's fully open source as well. So, optimize anything is a single

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-16-44.jpg]]

**[16:44](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1004s)** uh interface that provides three optimization modes. If you have just a single problem like there is a single matrix multiplication kernel that you want to optimize you can use it that way. If you have any number of related problems like you want to optimize a matrix multiplication kernel along with a dot product kernel and you know there might be some information transfer between these two you can use what we call as the multitask search mode and finally build a skill which is if you want to optimize on a set number of problems but your uh deployment can actually come up with many new problems.

**[17:14](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1034s)** So like uh in case of math op like in case of math prompt optimization we are training on some examples but when we deploy it we can receive a completely new kind of query. So we care about generalization mode. So there you can do prompt optimization agent architecture optimization and so on.

### 17:30 In production: OCR and a 90x cheaper agent

**[17:30](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1050s)** So optimize anything is can be used for

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-17-34.jpg]]

**[17:34](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1054s)** a broad set of domains including cloud scheduling policy optimization where we were able to cut costs by almost 40% compared to expert huristics write custom solvers to match and exceed Optina even in blackbox mathematical optimization create agent skills prompt optimization and so on. It is so easy to use that within just 20 hours of releasing it, people at Snorkel had already improved some of their internal benchmarks with it and were tweeting about it.

**[18:02](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1082s)** So, and Japa also improves multimodel VLM models performance.

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-18-06.jpg]]

**[18:06](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1086s)** Here we are able to cut OCR error rates for leading models by almost 35%. And this is an externally validated report. Um, similar similarly, data bricks actually achieved 90x

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-18-18.jpg]]

**[18:18](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1098s)** cost reduction in their deployed agents performance. uh uh performance and here they were able to tune GPT OSS 120B to outperform Claude Opus while being 90x cheaper. More importantly, the performance delta improvement that you see on top of Claude Opus is actually bigger than the one you see on open source models. Some people have asked me

### 18:40 Why better models need better prompts

**[18:40](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1120s)** that oh as models get better the importance of prompt optimization will go down. I argue the opposite which is as models get better they will get better at instruction following and the more precise instruction about your task that you have to give to a very smart model the better that model will be at a uh solving your task and this is exactly what we see happening here the better the instruction was claopus actually jumped much uh higher some people have this question of uh what if

### 19:10 Learning evals from production traces

**[19:10](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1150s)** we have subjective tasks which are very hard to evaluate jpa can actually learn evals for your task from production traces. The way to do that is you collect a bunch of production traces from your agent. Get a human to annotate just about 50 of those trajectories giving very detailed feedback. This is a long response. This is a short response. This is a good response. This uses this terminology, whatever. And once you get those human annotations, you can use JPA to optimize an LLM as a judge prompt.

**[19:37](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1177s)** And you can use that LLM as a judge prompt then to go back and optimize your agent and deploy that agent. And this becomes a data flywheel where you can keep improving it. And this is a successful paradigm that uh some leading teams in production are already using. Then the question we get asked is like can we actually use this

### 19:55 Fast-slow learning: prompts and weights

**[19:55](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1195s)** uh reflective optimization to train models and

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-19-58.jpg]]

**[19:58](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1198s)** we recently had this paper called learning fast and slow where we propose fast slow learning where we can co-optimize model weights and prompt harnesses and this shows some very strong properties that one would want in a continual learning algorithm. Um I don't have much time to go over details but please uh look at the uh papers and uh since

### 20:20 Who uses GEPA

**[20:20](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1220s)** uh since release Japa has

**[20:22](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1222s)** been used in production by these companies as well as the main methodology

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-20-26.jpg]]

**[20:26](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1226s)** in these papers and here the CEO of Dropbox and Shopify are talking about their use of Japa and OpenAI also wrote a blog post about how you can build self-improving AI systems with Japa. Um so it's very simple to get started. It can plug into any framework, any model and it has absolutely zero

### 20:45 Get started

**[20:45](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1245s)** hard dependencies.

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-20-46.jpg]]

**[20:46](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1246s)** So you can deploy it any in any kind of setting. So

![[raw/assets/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy/00-20-50.jpg]]

**[20:50](https://www.youtube.com/watch?v=OA-Mc60Rboo&t=1250s)** um don't be afraid to optimize in the tech space and many problems can be framed as optimization. So bring actionable side information and surface as much domain specific information as you can to optimizers and the optimizers of future will be able to work with them. So please go and check it out. Thank you very much.
