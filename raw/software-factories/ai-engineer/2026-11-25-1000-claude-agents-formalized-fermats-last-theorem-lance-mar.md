---
title: "1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic"
url: https://www.youtube.com/watch?v=wrfbI5eyLAI
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-25
captured: 2026-12-31
duration: 18:43
language: en
transcript_source: auto-captions
frames: 16
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar
marks: 0
line: software-factories
generator: video2raw
---

## Description

> A team of 1,000 Claude agents formalized Fermat's Last Theorem in Lean over about 30 hours, using nothing but Git and a database, with no domain-specific harness and no human steering on the solution. Lance Martin shows how the lead agent built its own coordination tables and how the team reassigned itself as the work progressed. Then he turns to memory: why stronger models know what to write down, how Claude's Pokemon memory got tighter from Sonnet 3.7 to Fable 5, and how "dreaming" over transcripts fixes poisoned memories and builds better wikis.
>
> Speaker info:
> - https://x.com/RLanceMartin
> - https://www.anthropic.com
>
> Timestamps:
> 0:00 - Fermat's Last Theorem
> 0:57 - Formalizing the proof in Lean
> 2:27 - 1,000 agents, no domain harness
> 3:57 - The lead agent builds its own tables
> 5:27 - Agents reassign themselves over 30 hours
> 7:01 - Memory: understood backwards, lived forwards
> 8:31 - Daily memory vs long-term knowledge
> 9:16 - Stronger models use memory better
> 10:46 - Pokemon memory: Sonnet 3.7 vs Fable 5
> 12:16 - Dreaming over transcripts and notes
> 13:46 - Dreaming fixes a poisoned memory
> 15:16 - Building a company wiki
> 17:35 - Dreaming fills the gaps
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/wrfbI5eyLAI-1-000-claude-agents-formalized-fermats-last
>
> ---

## Chapters

- 00:00 Fermat's Last Theorem
- 00:57 Formalizing the proof in Lean
- 02:27 1,000 agents, no domain harness
- 03:57 The lead agent builds its own tables
- 05:27 Agents reassign themselves over 30 hours
- 07:01 Memory: understood backwards, lived forwards
- 08:31 Daily memory vs long-term knowledge
- 09:16 Stronger models use memory better
- 10:46 Pokemon memory: Sonnet 3.7 vs Fable 5
- 12:16 Dreaming over transcripts and notes
- 13:46 Dreaming fixes a poisoned memory
- 15:16 Building a company wiki
- 17:35 Dreaming fills the gaps

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Fermat's Last Theorem

**[00:12](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=12s)** Uh I'm Lance from Anthropic. I know we've had some issues with the when the prior keynote, so

**[00:18](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=18s)** we're set to go. I'm going to tell two stories about getting the most out of Claude and exploring Claude's frontier capabilities.

**[00:24](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=24s)** So the first is multi-agent. This is a blog I wrote with the Fable 5 2 launch and I want to kind of tell the story of what happened here.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-00-32.jpg]]

**[00:32](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=32s)** So Fermat's Last Theorem is one of the more kind of famous um claims in mathematics. It's stood unproven for around 350 years. And it's actually a very simple statement. Just A to the end is B to the end equals C to the end has no solution for any positive whole numbers greater than two. Now this deceptively simple kind of statement has proven to be quite difficult to actually prove. In the mid '90s, Sir Andrew Wiles uh did prove it.

### 00:57 Formalizing the proof in Lean

**[00:57](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=57s)** Uh he put out a proof and it took him seven years of work. It was extremely painstaking. And since that time, a major effort and interest in mathematics has been formalizing that proof or basically computationally checking every step. So proofs are kind of long chains of logic and you actually can computationally check proofs using different systems which I'll talk about for example using Lean.

**[01:19](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=79s)** So this is just kind of a visual kind of explaining the there's a very interesting video showing the effort that he went through is is extremely painstaking process to you know establish this proof.

**[01:28](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=88s)** And in September, we published that we used Claude to formalize it. This was like kind of first very important result that we kind of shared along these lines. And we used Lean to do it. So Lean allows you to computationally verify every step in a proof.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-01-46.jpg]]

**[01:46](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=106s)** Now doing this though is extremely painstaking. We started with a team of about down a dozen agents. And this is kind of just showing a schematic of that team. Very early on that team didn't work very effectively. We had to give it something called to me. Now this is a kind of a platform for orchestrating mathematics proofs, and it helped the agents significantly manage the state of the project. Lean you can think about as a harness.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-12.jpg]]

**[02:13](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=133s)** So basically it provides the agents with a graph that they can query. So it it's basically lots of scaffolding around this problem statement. You can think of it as like a very domain specific harness, okay? Now this is all setting up

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-24.jpg]]

**[02:24](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=144s)** what we actually did. We reported, this was back in September,

### 02:27 1,000 agents, no domain harness

**[02:28](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=148s)** the formalization. Now

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-30.jpg]]

**[02:30](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=150s)** what do I want to do for for 52 is show can we have a much larger team of agents? So going from around a dozen to a thousand, do this formalization with no domain specific harness, so without prove to me, and with no human steering with respect to the solution. So the report we talked about in September had both this domain specific harness, prove to me, and a lot of support from a researcher. This is testing whether or not a large team of able to agents can autonomously develop this this formalization themselves.

**[03:01](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=181s)** So this is just giving you a sense for the harness. It looks

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-03-04.jpg]]

**[03:04](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=184s)** kind of complicated, but it's actually pretty simple. Each of the thousand agents has its own sandbox with restricted network access. Most of this is directed on safety and security. So we have a thousand agents, each have their own sandbox. They can connect to two different things, Git and a SQL database. That's it. That's the those are the core primitives that we give this team. And we have real-time monitoring looking at every tool call for things like escapes.

**[03:30](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=210s)** We also have offline monitoring looking at runs of all the agents every 10 minutes. This is kind of the setup. Thousand agent team, very simple primitives, just Git and a database. The prompting is pretty simple. It establishes one lead agent, 999 helper agents. It gives them awareness of Git and the database and the problem statement. That's really it. We want to see if this team could then do this formalization.

### 03:57 The lead agent builds its own tables

**[03:58](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=238s)** What's interesting is this kind of the story

**[04:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=240s)** of what the team did. The lead very on, 5 minutes into the run, basically created these database tables. So agents now are sufficiently advanced that they can actually build primitives that they need to solve hard problems. We didn't tell them to build these tables. These are the tables that the agent actually just kind of built. A table where the lead can announce things, assign roles to workers, everyone can you know, agents can post note to subtask table, a table that indicates whether or not things are landed.

**[04:28](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=268s)** So the lead just creates these tables to orchestrate

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-04-30.jpg]]

**[04:30](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=270s)** this team. And this is a visualization showing how the agents wrote to and read from these tables over the course of this run. Now red on the top is

**[04:40](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=280s)** showing writes to the tables, green is showing reads. What's really interesting is you can see occasionally the lead writing to the announced table. This kind of announces major global

**[04:48](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=288s)** like kind of um announcements about the problem. Um it also assigns workers, these helpers to different statements in this theorem as they proceed. Notes are where they communicate and share kind of progress. Land is where they kind of actually write the lean code uh as part of the proof. And so the agents all autonomously without specific prompting use the database in this way to coordinate their work on this extremely hard long horizon task.

**[05:15](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=315s)** This ran for around 30

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-05-16.jpg]]

**[05:16](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=316s)** hours. And for particularly challenging parts of this proof, they actually developed their own abstractions. This is actually a task tree for this Lagrange's tunnel. This is one of the harder statements in the proof.

### 05:27 Agents reassign themselves over 30 hours

**[05:27](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=327s)** And this is actually showing the different dependencies of the tasks within this tree.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-05-32.jpg]]

**[05:32](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=332s)** And this is actually showing over time how you know the progress from like in progress to done in red. So the point of all this is really just to to kind of highlight agents can solve very long horizon problems without much scaffolding.

**[05:46](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=346s)** This is showing kind of the overall kind of um allocation of the agents across these different tasks over the course of this run. And um this kind of shows how the lead and the agents themselves kind of reallocate themselves and kind of reassign themselves to different parts of the problem as it progresses and as the statements, there's 60 statements in this proof, are all solved. So, the agents using simple primitives get and the database can coordinate themselves across this very hard problem to solve it progressively over time.

**[06:19](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=379s)** That's really the key point. And you can see time progressing here.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-06-22.jpg]]

**[06:22](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=382s)** This is from one of our runs. This is one of the notes that the agents left, basically saying total freeze of the origin, effective now, magnificent work all 999 of you. So, so basically what is really interesting about this is we are able to show this formalization, which was expected to take many, many years. Back in September, we showed initially we could do it with 12 with like a dozen agents with a lot of scaffolding.

**[06:47](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=407s)** This proved to be harness and a lot of poking and and and support from a researcher. This new result is showing we provide a lot of structure in terms of safety and monitoring, but the agent team was able to accomplish this task

### 07:01 Memory: understood backwards, lived forwards

**[07:01](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=421s)** with very simple primitives without a domain specific harness in this particular case. And agents are getting increasingly good at orchestrating themselves and knowing how to coordinate using these simple primitives for very challenging long horizon tasks. That's really the key kind of observation, which is very interesting from this work.

**[07:19](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=439s)** Now, I want to shift gears and talk about memory, which is entirely different when I talk about it in terms of multi-agent, but it's highlighting another area where we're seeing Claude gain significant capabilities. So, previously we talked kind of about Claude's ability to orchestrate large teams to solve very long horizon problems. Memory is is a different capability. It's showing that Claude is increasingly capable to organize his context to help solve long horizon problems.

**[07:42](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=462s)** So, I published an Eng blog on this fairly recently and this is actually the lead line of the blog. I think this actually encapsulates the idea of the blog and like one of the central ideas around memory I think is very interesting. And this is from the philosopher Kierkegaard. So, life can only be understood backwards, but it must be lived forwards. This is a fundamental paradox of agent memory because agents write to memory typically as they go about a task. They they something weird or interesting, they write to memory.

**[08:08](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=488s)** But memory needs to be a coherent a map of an agent's knowledge that agent can look back on and reflect on. So when they're writing to memory, they're writing kind of myopically. They're looking greedily within a session saying, ah, this seems important for this task at hand. But memory needs to be something that's globally coherent and not redundant. So this is like a very tricky paradox of memory. And frankly, we as humans have the

### 08:31 Daily memory vs long-term knowledge

**[08:31](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=511s)** same kind of challenge. We go about our day, we write to short-term memories, believe that the hippocampus kind of is the place that that's orchestrated. At night, it's believed that the hippocampus replays to the neocortex is where long-term knowledge is stored. Uh so it's believed that actually this dreaming process for humans help consolidate the fragments or like the most important aspects of our daily experience into long-term knowledge. So there's this decomposition between daily memory and kind of long-term knowledge.

**[08:59](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=539s)** And we found agents can benefit from the same decomposition. That's really the key point of the post.

**[09:05](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=545s)** Now here are some results kind of telling the story. So this is actually uh an open source continual learning benchmark called CL Bench. And [clears throat] this is showing that uh different

### 09:16 Stronger models use memory better

**[09:16](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=556s)** models as you go from like Sonnet up to like Opus 55 get increasingly good at using memory. Now this task is a very simple setup. It asks Claude just to ask to solve 40 questions about a database. In between each question, it's a fresh session and Claude can write to notes like a memory directory between each session. So it's kind of like a set of sequential questions and Claude can write memories to help with future questions, right? So what happens is the the dark bars are showing when you give Claude the memory store and then the the hash is like without memory, okay?

**[09:48](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=588s)** Now what's interesting is with Sonnet 46, giving Sonnet memory, you can see in the dark blue, has very little benefit. Can't really use memory. And we looked in the results and we found Sonnet doesn't um doesn't reliably know when to write to memory and also doesn't really uh naturally read from memory, okay? It's also worth noting that these experiments are done with no specific memory prompting. It just tells the agent that director is available, use memory if you want.

**[10:16](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=616s)** That's really it. So Sonic 46 doesn't natively use memory effectively. Sonic 5 does does indeed better. Opus and so on. And so basically the models get better and better with the same simple instruction at using memory. And really the the key idea here is that what happens is with stronger models they know intrinsically when to write to memory and they kind of know intrinsically when to read from memory to retrieve information.

**[10:42](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=642s)** Their memories are also better. They're like they're highly verified statements or predictions

### 10:46 Pokemon memory: Sonnet 3.7 vs Fable 5

**[10:46](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=646s)** about kind of the state of the database or what may happen next versus earlier models tend to write um lower quality memories. And I'll show you a very fun example of this from a different game.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-10-56.jpg]]

**[10:57](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=657s)** This is from Pokémon. So this is showing you Claude 37's memory directory from Pokémon versus Fable 5. Um here is the key point. The size of each box indicates the um the number of memory files in each of these directories, okay? So when we have Claude play Pokémon, we give Claude a memory directory just like I did in that prior benchmark, right? Claude can write whatever it wants that

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-11-22.jpg]]

**[11:22](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=682s)** directory while plays the game. What's really interesting is Sonic 37 we see it writes a huge amount to memory. And when we look at the memories, it's indiscriminate. It's basically writing down all sorts of experience. It creates this huge, unwieldy, just disgusting memory directory of things that are not really relevant or strategic for gameplay. And it proceeds much worse in the game than Fable 5. Fable 5's memory directory is much tighter.

**[11:47](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=707s)** It's really strategic insights, tactical knowledge, things you can't just get from game state very easily. So what we see is better models are much are have much better instincts for salience and like what to write to memory. And you can see this reflected in the size of the memory directories. It's much tighter. It's much more strategic and gameplay indeed with Fable 5 gets much further than Sonic 37. So it gives us another intuition around the fact that Claude is is better at writing to memory, knowing kind of what to write, and salience, and what's salient.

### 12:16 Dreaming over transcripts and notes

**[12:15](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=735s)** And

**[12:16](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=736s)** uh and and also kind of using and reading from memory. So, models are getting more more um kind of effective at knowing salience, knowing what to write, and also reading. Now, both of these represent what I would consider in my initial framing of like writing to memory during experience. So, basically in both of these tasks, we let Claude write to memory while it plays this game. We let Claude write to memory while it does the CL Bench benchmark. But as I mentioned, there's also the dreaming side of memory.

**[12:44](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=764s)** So, this is allowing Claude to reflect over memories to fix things. And I'll show some interesting examples of that.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-12-50.jpg]]

**[12:51](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=771s)** This is kind of a a framing of dreaming. And so, you can think about memory in terms of um there are transcripts. Transcripts you can think about as kind of the foundation of memory. So, imagine a memory system could very simply be just transcript search. Claude writes to a transcript as it goes about a task. Future session can read from the transcript. Of course, transcripts are large. It's very unwieldy. We talk a lot about in the blog post the fact that transcripts often contain information that, you know, a very very small amount of information in transcripts is actually salient and matters.

**[13:23](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=803s)** So, we also allow Claude to do things like writing memory notes. Also, I just talked about as it goes, it can write notes to memory. But dreaming lets you do more. Dreaming lets you reflect over transcripts and these written notes and re- re-represent them, build memory representations like wikis as an example, actually promote certain memories to injected context and load it preemptively into every future session. So, memory is this dreaming

### 13:46 Dreaming fixes a poisoned memory

**[13:46](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=826s)** is this mechanism where you can kind of process existing transcripts or existing memory notes and build new things from them, including representations, injected contexts, and more.

**[13:56](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=836s)** So, some fun examples of this. This is from Pokémon gameplay. Dreaming is an effective way to correct mistakes in memory. So, as I talked about, when Claude's going about a task, it can write incorrect notes to memory. Just it makes a mistake. This happened. This is in in this particular game um Claude wrote incorrectly wrote the location uh of a particular landmark in the game. Now, what happened is with this incorrectly written memory, Claude got trapped in a loop where basically it would mislocalize itself at this particular point in the game, fall down this trap door, and it would basically send it back to the prior level.

**[14:31](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=871s)** That's like the high-level intuition. The details aren't that interesting or important. The key idea is a poisoned memory was injected and it's stuck there. Dreaming can rescue that. That's really the intuition on why dreaming is extremely powerful for reflecting over memories and correcting them.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-14-46.jpg]]

**[14:47](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=887s)** So this is showing some trajectories of the game where orange is memory and dreaming. Up is good. So basically up represents game progress and down represents kind of game regression. And what's interesting is raw memory basically without dreaming, we can see crashes out. A incorrect memory is planted and Claude continues to basically regress or fall in the game when it hits that particular point. With dreaming, it rescues that mistake.

**[15:13](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=913s)** Claude proceeds to the next level.

### 15:16 Building a company wiki

**[15:16](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=916s)** That's really the key observation. And this is a very general principle that Claude can use dreaming to correct mistakes in memory that are otherwise stuck there. It's a very important way you can kind of kind of correct from errors.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-15-26.jpg]]

**[15:27](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=927s)** Now, this is another fun example of building representations in memory. So there's been a lot of interest in wikis as kind of general kind of ways that Claude can organize knowledge. This is a really fun example from We acquired a company Stainless back in May. And we had access to the the company Corpus, all its documents and Slack messages and so forth. And we we anonymized things and we built kind of a a data set from it which allowed us to test dreaming.

**[15:57](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=957s)** So what we did was we created kind of an email set of 25 questions about the company that can only be answered from this corpus. We allow Claude to build a wiki from this information to help it answer questions. What you see is we compare a raw search tool that's just like some kind of semantic search over this this kind of documentation. We compare that as a baseline, which does reasonably well. You can see it's like 53% just for search.

**[16:23](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=983s)** We also test letting Claude build a a wiki over this knowledge. You can see as you push, you add more and more dreaming tokens, the wiki gets better and better and better allowing Claude to answer questions. So Claude natively can kind of build up over time uh a representation of this of this kind of corpus of knowledge through a wiki. And as you add more dreaming compute, the wiki gets more and more useful. We think this is a really nice mental model to think about how agents can kind of build knowledge over time.

**[16:50](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1010s)** They can be given access to kind of raw corpora of texts, of transcripts, and they can kind of build these representations that allow them to search those contexts much more easily to answer questions and to connect their knowledge in effective ways. We also find that adding the wiki and the search tool together actually bumps further beyond just raw search. So it's kind of another intuition that basically Claude can also build representations like wikis in its kind of memory um in order to help it kind of solve problems.

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-17-18.jpg]]

**[17:19](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1039s)** And and a final example, this is from a different benchmark uh but um this is showing two different wikis that Claude built. So this is prior to dreaming and after dreaming. What we saw is when Claude was building wikis in this particular case, there were some gaps.

### 17:35 Dreaming fills the gaps

**[17:35](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1055s)** And for example, this initial wiki had a bunch of placeholders for pages that didn't exist. This can happen when Claude's kind of building different memory representations. And without dreaming compute, there may not be opportunities to rescue or fix those errors. What we saw is when we ran dreaming, dreaming can look over Claude's existing representation, like for example, a wiki, and can fill in mistakes. So in this case, it fills in a lot of missing gaps. It make creates an index. And so again, dreaming is a way that Claude can reflect and and kind of apply compute across its memory to improve it by correcting mistakes like I talked about, by filling in gaps in its knowledge like we see here, uh or for example, by creating new representations like wikis.

**[18:15](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1095s)** Um

**[18:16](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1096s)** so with that, I uh thank you all for listening. And um

**[18:20](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1100s)** I I'll be at the at the Anthropic booth, so please come see me and happy to talk about any of this.

