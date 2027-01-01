---
title: "Beyond Static Intelligence: Evaluating Continual Learning — Parth Asawa, UC Berkeley"
url: https://www.youtube.com/watch?v=iqloyWCGYQQ
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-08-12
captured: 2027-01-01
duration: 20:30
language: en
transcript_source: auto-captions
frames: 11
frames_dir: raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par
marks: 0
line: evals
generator: video2raw
---

## Description

> Every leaderboard you have seen was built by asking a model to do one task, wiping its memory, and asking it another. Parth Asawa's objection is that this quietly assumes learning across instances does not count. His benchmark measures what that assumption hides, using a metric called gain: run a system with state, then run the identical system reset between every single instance, and take the difference. Cumulative reward cannot show you this, because a stronger base model can post a higher total while learning less than a weaker one that genuinely improves.
>
> Building tasks that can measure learning turns out to be the hard part, and he sets three requirements. Headroom, so the task is not already solved by pretraining. Shared latent structure across instances, since standard benchmarks are deliberately independent and therefore offer nothing to improve on, which is why chaining existing benchmarks together does not work. And a learning signal in the environment, whether reward, error messages, or plain text. Continual Learning Bench 1.0 spans six domains including database exploration, where a system should need fewer SQL queries by the tenth question, after which a schema migration tests whether it can throw away stale knowledge without throwing away the useful kind. The headline result is uncomfortable: plain in context learning tops the leaderboard, beating the more elaborate context management systems on reward, on gain, and on cost. Failure modes land on either side of stability and plasticity, including a forecasting model that overpredicts, is corrected, underpredicts, is corrected again, and then jumps straight back to its original overprediction instead of splitting the difference.
>
> Speaker info:
> - https://x.com/pgasawa
> - https://www.linkedin.com/in/pgasawa/
> - https://pgasawa.github.io/
>
> Timestamps:
> 0:00 - How we evaluate models today
> 1:28 - Imagine forgetting everything after every task
> 2:05 - What continual learning actually means
> 2:42 - In context, external memory, or parametric
> 3:18 - The case that we are not measuring it at all
> 3:58 - What the existing literature does
> 4:37 - Why those evaluations are not enough
> 5:13 - Why you cannot chain existing benchmarks
> 5:51 - Design criterion one: headroom
> 7:06 - Shared structure and a learning mechanism
> 7:42 - Reward, and why cumulative reward misleads
> 8:58 - Gain: the same system with memory wiped
> 10:15 - Isolating learning from base capability
> 10:54 - The database exploration task
> 12:06 - Adding concept drift with a migration
> 13:20 - Six domains in the benchmark
> 13:57 - Results, and the in context learning surprise
> 15:12 - Failure modes on stability and plasticity
> 15:51 - A forecast that forgets its own correction
> 16:28 - A notepad that refuses to update
> 17:07 - Why the training stack was never built for this
> 17:47 - The sunk cost fallacy in continual learning
> 19:02 - Rethinking third party AI research
> 19:38 - Roadmap
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/iqloyWCGYQQ-beyond-static-intelligence-evaluating-continual-learning
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 How we evaluate models today
- 01:28 Imagine forgetting everything after every task
- 02:05 What continual learning actually means
- 02:42 In context, external memory, or parametric
- 03:18 The case that we are not measuring it at all
- 03:58 What the existing literature does
- 04:37 Why those evaluations are not enough
- 05:13 Why you cannot chain existing benchmarks
- 05:51 Design criterion one: headroom
- 07:06 Shared structure and a learning mechanism
- 07:42 Reward, and why cumulative reward misleads
- 08:58 Gain: the same system with memory wiped
- 10:15 Isolating learning from base capability
- 10:54 The database exploration task
- 12:06 Adding concept drift with a migration
- 13:20 Six domains in the benchmark
- 13:57 Results, and the in context learning surprise
- 15:12 Failure modes on stability and plasticity
- 15:51 A forecast that forgets its own correction
- 16:28 A notepad that refuses to update
- 17:07 Why the training stack was never built for this
- 17:47 The sunk cost fallacy in continual learning
- 19:02 Rethinking third party AI research
- 19:38 Roadmap

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 How we evaluate models today

**[00:01](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=12s)** Hi everyone. Uh my name is Partasawa. I'm a PhD student at UC Berkeley.

**[00:18](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=18s)** We're all at these AI and machine learning conferences, but everyone is just talking about how smart these agents are. We're not actually talking about learning ability or how much these agents learn. And so today I want to talk about that. You've seen

**[00:36](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=36s)** the way we evaluate language models today. Every time there's a new model release, we see charts and graphs that look something

**[00:42](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=42s)** like this, right? The way we evaluate these language models is we ask them to do one task and then completely independently we ask them to do another task and then another. And then we repeat this across a variety of different benchmarks, right? And so you've probably seen a variety of all of these. In

**[01:00](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=60s)** the end, those benchmarks in aggregate when we take all of those independent evaluation scores give us leaderboards that look like this. Now, the challenge here is that if you look at the way we actually

**[01:12](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=72s)** come to these single independent scores, what we've done is we've kind of told the models, imagine that every time you do something, you completely forget your memory. Okay? Like imagine if your life was like that. You're restarting from scratch every single time you do anything. That's the premise under

### 01:28 Imagine forgetting everything after every task

**[01:28](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=88s)** which we're evaluating language models today. I'm going to argue that it's not necessarily what it should look like. If you were to look at learning ability, you might

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-01-36.jpg]]

**[01:36](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=96s)** see charts where across different instances, performance doesn't look like a scattered line, but it looks like as a function of prior experience, models are actually able to improve their performance in contrast to what they've done in the past. Let's take a step back. What is continual learning? Continual

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-01-54.jpg]]

**[01:54](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=114s)** learning to me is sample efficient online learning that is stable over long horizons. It's a challenging problem because you have to deal with both your ability to retain prior information without forgetting while

### 02:05 What continual learning actually means

**[02:05](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=125s)** simultaneously being able to update from new information and adjust your priors to new new data you're receiving over time. In language models specifically, you know, the way we train language models is we take a bunch of data we want to train them on and we kind of put them in a box in some offline training process and then maybe for a few weeks or something we train the model and then we extract a frozen checkpoint, right? And this frozen checkpoint is what's deployed to the world. The weights don't really change after that in today's paradigm.

**[02:32](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=152s)** And continual learning is all about trying to change that, trying to enable mechanisms for models to learn over time. So in language models, people have looked to approaches like

### 02:42 In context, external memory, or parametric

**[02:42](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=162s)** in context learning. Put more information in the model's context and the model can simulate some amount of learning in context. People have looked towards external memory stores, right? You could externalize some of your memory to a notepad that you then get to refer to every single time or a key value store or your choice of external memory. Or people look towards the parametric approaches. What would it actually look like if we had ways to update the model's weights online such that it could improve and learn from the new information?

**[03:11](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=191s)** Now, today I'm not going to make a case for which one of these can solve continual learning, though I do have an opinion and I'll share it at the end.

### 03:18 The case that we are not measuring it at all

**[03:18](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=198s)** But what I am going to make a case for is that we're actually not evaluating it at all today. And the question that

**[03:24](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=204s)** we need to ask ourselves is that if continual learning doesn't look like point capabilities, we need to be measuring it the right way to optimize for the right objective as a field. So

**[03:34](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=214s)** let's get into it, right? What does continual learning kind of look like today when you read the literature? To be clear, continual learning by itself is not a new idea. Continual learning for neural networks has been around for decades, right? There have been famous problems in catastrophic forgetting that people have spent years trying to solve. But with language and you know an example of that is some of these sorts of papers where you'll see graphs like this where you train the models on

### 03:58 What the existing literature does

**[03:58](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=238s)** a particular task distribution task A then you train it on the task B distribution and then you train it on task C. And the objective you're looking for is the does the model's performance not degrade on prior tasks while it's still able to learn the new tasks. And people have taken this similar methodology and applied it to language models too. Right? In some of the more recent papers we've seen, you're you're starting to see similar graphs of you train on one task and you train on the next.

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-04-24.jpg]]

**[04:23](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=263s)** There's also

**[04:24](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=264s)** a different class of evaluations for language models that look more like a factual recall sort of test where over these extremely long horizons, can models remember particular parts of the conversation and improve from that. The

### 04:37 Why those evaluations are not enough

**[04:37](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=277s)** case I'm going to make though is that these sorts of evaluations aren't actually sufficient for continual learning. Okay, they don't consider sample efficiency a first order requirement. They don't necessarily always measure learning. And perhaps most importantly, they won't work for frontier language models. And the reason being that frontier language models are pre-trained on vast distributions of the entire internet or economically valuable tasks we care about. And so if you're expecting to see improvement on new tasks, it's it's actually really hard to come up with what those sorts of tasks should look like.

**[05:08](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=308s)** So given all of that, what should a continual learning benchmark look like?

### 05:13 Why you cannot chain existing benchmarks

**[05:13](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=313s)** The biggest question that I get when I when I talk about this with people is why can't I just chain existing benchmarks together? Like we've we've seen all of these Amy data sets. Why can't I just take my AM problems and solve them in a sequence? And the fundamental problem there is that benchmark instances are in traditional language model evaluation are designed to be independent. That means they don't have shared structure across tasks and as a

**[05:38](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=338s)** result you can't meaningfully expect them to improve from earlier experience in future instances. And this is the fundamental problem that exists with any approach that tries to chain prior benchmarks together.

### 05:51 Design criterion one: headroom

**[05:51](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=351s)** In contrast,

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-05-52.jpg]]

**[05:52](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=352s)** when we're designing continual learning benchmarks, we looked at three main design criteria as things that are kind of a fundamental requirement for evaluating continual learning. The first one here is headroom. And this kind of goes to my last point. Frontier language models are trained on almost everything in the internet. If you want to evaluate continual learning, you need some sort of task that actually requires online adaptation or learning from the language models. And that doesn't exist for a wide variety of the benchmarks where the models are just trained offline on that data.

**[06:22](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=382s)** If the model can improve on your tasks by just training offline and not actually require any online learning, then it's not a good task for measuring continual learning. The second point that I'm going to talk about is shared structure. What this means is when going back to my point of pre prior language modeling benchmarks all being independent instances. If you want there to be an expectation of improvement in how you're evaluating continual learning, then there needs to exist some shared latent structure between the tasks.

**[06:52](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=412s)** You can kind of think of this as some sort of shared latent in the environment that your models or agents are learning over time and they're seeking to exploit these these latent structures that exist in the environments to improve their performance on future tasks as a result

### 07:06 Shared structure and a learning mechanism

**[07:06](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=426s)** of their prior information. And the third criteria that I'll talk about is a learning mechanism. And what this means is just there has to be some realistic expectation that the models are able to learn as a result of their prior experience. This could look like scalar reward. It could look like error messages. It could look like textual feedback. The point being, there needs to exist something in the environment that's giving agents signal to learn and improve on future tasks.

**[07:31](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=451s)** Otherwise, it's not really a fair measure of continual learning. Let's talk a little bit more about the metrics before we get into examples.

### 07:42 Reward, and why cumulative reward misleads

**[07:42](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=462s)** Obviously, there's a simple metric for a lot of tasks that we've seen recently, which is reward. And in our benchmark, it's no different. Every task defines a per instance reward metric where reward serves as a proxy for learning. Higher reward is better. You could think of this as efficiency. You could think of this as profit. You could think of this as how close you were to the actual predictions. There's some single unit of reward that operates on a per instance basis. And you might ask like why can't I just evaluate continual learning by looking at cumulative reward across these sequences of tasks we're constructing?

**[08:13](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=493s)** And the answer is that total reward alone might confound [clears throat] continual learning ability with base model strength. Let's look at a diagram to kind of explain why this might work. Here we have two different continual learning systems. Okay, the the red one and the black one, the ones connected by the dotted lines. The gray system at the bottom is the black system except it wasn't allowed to maintain state across time. Okay, so that's what the black system looks like if its memory was wiped every single time.

**[08:41](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=521s)** But if its memory wasn't wiped, if it had some mechanism of learning, then you can kind of see that it tends to improve over time. The challenge here is that if we looked at the cumulative reward metric alone, the red system would look like it was the best the best performing system on this task, right? It let's assume

### 08:58 Gain: the same system with memory wiped

**[08:58](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=538s)** for a second that there is per room to do better and it hasn't saturated it. It has a higher cumulative reward, but you can kind of tell that in comparison to uh to the black system, it doesn't necessarily improve over the stateless baseline. It's just a better system to begin with. And this is one of the confounds we run into when we're trying to measure cumulative reward. To deal with this, we look at the gain metric in addition to reward. Gain refers to the difference between stateful reward and stateless reward.

**[09:26](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=566s)** What that means practically in our benchmark is that for any system, we run it through the benchmark twice. Once in the normal way where it's allowed to maintain state across all of the instances in the benchmark. That might mean it's learning and updating its policy. It might mean that it's updating its notes. It might mean that it's just growing its context length, but it's allowed to maintain state. The second thing we run is a stateless baseline. What that means is we reset the system between every instance of a task so that the model isn't actually allowed to continually learn in any meaningful way.

**[09:57](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=597s)** The difference between these two numbers then for

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-10-00.jpg]]

**[10:00](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=600s)** any instance intuitively is kind of a question. It answers the question of how much did if we're looking at gain on task five, how much did my prior experience on the first four tasks actually lead to an improvement in my performance on the fifth task. It isolates out what your

### 10:15 Isolating learning from base capability

**[10:15](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=615s)** benefit of from actually learning was versus your base model's initial capability. To to be clear, I think reward, gain, and cost are all measured on Parto Frontiers. There isn't one single metric that I think defines continual learning because we still care about the base model strength. We still care about the ability to learn and we still care about the cost we're expending for these systems and so we try to measure everything on PTO Frontiers in this benchmark. Let's jump into an example of a concrete task to ground some of what we've been talking about here.

**[10:43](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=643s)** I'm going to walk through the database exploration task which is hopefully a little approachable for uh which is hopefully approachable to understand. If you guys have ever worked in data engineering or know data

### 10:54 The database exploration task

**[10:54](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=654s)** engineers, you know that one of the things they do is operate over these vast databases with large set many different sets of tables, schemas they're unfamiliar with and idiosyncrasies in the data. And if you're a human data engineer, you learn those schemas over time. You learn how tables link together. You learn the idiosyncrasies in the data. But if I was an agent where my memory was being reset every single time, I wouldn't learn any of that, right? And so here what we can use as a measure for our ability to continually learn is the efficiency in the the task here is you're given a natural language question over the data and you have to answer it by performing some set of SQL queries right that gives you the answer from the from the databases but if you don't know anything about the databases it's going to take you a lot of SQL queries at the start and at the first questions you're going to be doing a lot of different exploration into figuring out what do the schemas look like what is the data format how do these link together but as you progress through the benchmark.

**[11:46](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=706s)** If you're a continually learning system, maybe let's say by the 10th instance of a task, it'll look a little different, right? You'll you'll be able to know a lot more about the schemas, the idiosyncrasies of the data. You'll know how things link together, and it'll take you much less to actually answer the question. But there's a bit of a there's a bit of a conundrum here. We're going to add something a little more challenging

### 12:06 Adding concept drift with a migration

**[12:06](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=726s)** to this task, too. In the real world, there's often concept drift in the things you're doing. In the database example, let's say there's a migration of your database, right? Columns get dropped. There's new columns with different names added. The data format changes. As a human, you reason through all this uncertainty and you're able to update your priors. You know that there's still some information from the past that may be relevant, but from your exploration, you learn what to forget and you learn what's actually relevant to maintain over time. You kind of have an innate ability to maintain the stability and plasticity trade-off in your mind.

**[12:35](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=755s)** But this isn't native to a lot of language models. And so if we give it a task after the database migration, it might struggle to require it might struggle in its ability to detect and discard stale experience and simultaneously update from new experience. And so this n this notion of concept drifts is something we try to add a lot to our tasks to further test the limits of what memory and continual learning might look like in language model systems.

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-13-02.jpg]]

**[13:01](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=781s)** In

**[13:02](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=782s)** continual learning bench 1.0, know which is the benchmark I'm talking about today. We have tasks from six different domains of tasks. Okay, we have blind spectrum monitoring which is a signal processing task, codebase adaptation which is a software engineering efficiency, cohort studies and epidemiology task, exploitable poker, a strategic game playing task

### 13:20 Six domains in the benchmark

**[13:20](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=800s)** and because my friends like to play poker, and a database exploration task, the one I just showed you, and sales prediction, which is more of a data sciency prediction error style task. Across each of these task domains, we construct sequences of individual task instances with defined reward metrics that agents or models are tasked with solving gradually over time. And all of these task instances across domains we validate with domain experts to see is this learnable?

**[13:46](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=826s)** Is this realistic? Is these the sorts of drifts you would expect and things you would expect to remember in an environment. Let's jump quickly into the results. In the first in initial release

### 13:57 Results, and the in context learning surprise

**[13:57](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=837s)** of the continual learning bench, we evaluated a lot of these context management systems to begin with and there's some parametric systems down the line too. If we look at just aggregate reward for a second and ignore gain and cost, you'll kind of see that the incontext learning systems, this is vanilla in context learning where you just put the experience in the context and you don't do any of the fancy context management that some of these other systems do. It tops the leaderboard and and it's not just on reward. It's actually also when

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-14-22.jpg]]

**[14:22](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=862s)** we look at the Pareto frontiers, this kind of holds across reward uh versus cost and gain versus cost. I don't necessarily think this is what the end state of continual learning might look like. You could argue that these were medium horizon tasks and they didn't push the frontiers of the incontext learning systems enough and I I would say that's fair and that's one of the things on our road map to push those even further. But it was still surprising that these more expensive context management systems perform a lot poorly compared to just vanilla in context learning on these sets of tasks where you have to do real learning.

**[14:52](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=892s)** These are real tasks that you might expect a normal person to do. I think it's also interesting to chat briefly about what some of the failure modes look like when we observed in this initial version of the benchmark.

**[15:04](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=904s)** I'm going to argue that most failure modes in continual learning fall on one side of the stability plasticity trade-off. Okay. Okay. And stability

### 15:12 Failure modes on stability and plasticity

**[15:12](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=912s)** is your ability to retain new information in a stable way and use that for future tasks. While plasticity is your ability to actually learn from new information. We see usually that with most continual learning methods, any sort of failure mode comes from the inability to do one of these things. And I'll dive into

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-15-28.jpg]]

**[15:28](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=928s)** examples from both. You don't have to read too much of the text here, but this is our sales prediction task where the model's tasked with making some predictions or forecasting for sales over the course of I think five years. The model starts by getting feedback that it overpredicted for the last uh the last submission it set. And so what it does is that it then leads to it revises its prediction downwards to a lower prediction for the set of five years. And then it gets feedback that

### 15:51 A forecast that forgets its own correction

**[15:51](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=951s)** actually its underprediction was too much of an underprediction. And so as a human might naturally do you would go for the middle. But that's not what the model does. The model kind of forgot that it had the over prediction to begin with at the start and it just re jumps back right to the over prediction. This is kind of example of what stability failures look like where it's not retaining past information in improving its future experience.

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-16-12.jpg]]

**[16:12](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=972s)** Plasticity is a bit of a different story. This is from our epidemiology task. And the only words I really want you guys to read this is a this is a system with with a notepad. Okay? It's a context management system that's given a notepad to externalize its memory to the highlighted text is is the important thing to read here. Quote, "These

### 16:28 A notepad that refuses to update

**[16:28](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=988s)** seem to be cohort definitions from a different study schema that doesn't apply here. the study schema did in fact apply here that the the model was unable to update its priors and data from new information and meaningfully improve over time. It just didn't even recognize that this is something that's relevant to the task and use that to update its priors. Before I finish, I want to offer a little bit of my broader thoughts on continual learning. I alluded to this before that I have some opinions on what methods for continual learning might actually look like.

**[16:57](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1017s)** I'm personally quite excited about the parametric methods for continual learning that look at alternative architectures, data, and algorithms jointly to optimize what continual learning should look like.

### 17:07 Why the training stack was never built for this

**[17:07](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1027s)** If you look at language models today, the training stack used to look something simple like this, or maybe it never did, but I'm simplifying for for the sake of this pre-training, then we did supervised fine-tuning, and then we do RHF. But the stack kind of adapted over the course of the last few years. Now it might look

**[17:24](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1044s)** something more like this where you have mid-training, you have RL for different teacher models and you finish everything off with multi multi-teer on policy distillation. A lot of the work in continual learning today is how do we take these models that are already trained and then kind of

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-17-38.jpg]]

**[17:38](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1058s)** that frozen checkpoint. How do we figure out methods for continual learning that work after the fact? But these models were never designed to be continual learners to begin with.

### 17:47 The sunk cost fallacy in continual learning

**[17:47](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1067s)** And one of my hypotheses here at least is that we're operating in a bit of a sunk cost fallacy that because we've trained models the way we are today, we need continual learning methods that work on top of that. If you were to think of designing what continual learning looks like as a first order principle and a first order requirement, it might look nothing like this. In the purest sense, continual learning might just be one set, one phase of training for continual learning and everything after that is deployment. You're just the model is interacting in the environment.

**[18:13](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1093s)** It's updating its weights. there's only one phase of learning and we don't necessarily have to assume that everything is built on top of the way we do language modeling today just because we've spent so much doing that there there are there are different ways to explore where if you think about continual learning as a first order requirement for your systems more broadly here for a second I think that continual learning is just one example of my group's broader effort to challenge the way we do things in training today I think that there are larger questions going on though and opportunities to challenge how we do AI research as a whole.

**[18:46](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1126s)** There's a lot of questions around open science, consolidation of power, safety, what the future of things like academia or these third party institutions might look like. And I think that there's a huge opportunity for us to rethink a lot of that. And I've spent some time doing some more writing about that that I'd

### 19:02 Rethinking third party AI research

**[19:02](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1142s)** encourage people to check out. But the crux being there there are opportunities to reimagine what third party institutions for AI research look like and what the future of open science should look like that I think we all need to spend more time getting involved in. To wrap up,

**[19:16](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1156s)** uh, I want to thank a lot of my contributors on continual learning bench. This is a collaboration across Berkeley, Snorkel, Udub, Madison.

**[19:22](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1162s)** Uh, thanking the snorkel AI for their open their grant through the open benchmarks grant program and the LOD institute via their LOD slingshots program. Uh, in the road map, we have more domain specific and longer horizon tasks on the benchmark. We want to add more of the OSS models and the parametric

### 19:38 Roadmap

![[raw/assets/evals/ai-engineer/2026-08-12-beyond-static-intelligence-evaluating-continual-learning-par/00-19-38.jpg]]

**[19:38](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1178s)** approaches. We want to improve what simulation for task environments outside of easily verifiable deterministic domains look like. What would continual learning where you're personalizing to a user model do? I don't think we have models that are capable enough of simulating that right now to figure it out, but I think we should. If there's one thing to take away, continual learning doesn't look like point capabilities. We need to measure it the right way to optimize for the right objective as a field because that's a history of how machine learning has progressed.

**[20:03](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1203s)** Thank you guys

**[20:04](https://www.youtube.com/watch?v=iqloyWCGYQQ&t=1204s)** very much for listening. Please feel free to email me or follow for updates. I would love to stick around, but I'm going to catch a flight, but I'm happy to take anything afterwards via email. Thank you guys very much.
