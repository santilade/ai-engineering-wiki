---
title: "Field Guide to Fable — Thariq Shihipar, Anthropic"
url: https://www.youtube.com/watch?v=9fubhllmsBU
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-07-06
captured: 2026-12-29
duration: 19:28
language: en
transcript_source: auto-captions
frames: 26
frames_dir: raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Ask a chat model which Pokemon names end in aw and it fails, even though it knows every Pokemon by heart. Ask Claude Code and it writes a script, fetches the list, and filters for the answer in seconds. Thariq Shihipar, who works on Claude Code at Anthropic, calls that gap capability overhang: models get smarter in spiky ways, and the tools you give them decide which spikes you can reach.
>
> Thariq covers what it takes to work with Fable, Anthropic's newest model. Claude Code cut 80 percent of its system prompt, since heavy instructions now constrain a model more imaginative than the examples it's given. The ask user question tool went from barely working under Opus 4 to generating embedded HTML questionnaires under Fable. He built a full keynote deck in four hours with it, and argues teams should stop picking two of good, fast, and cheap and start demanding all three.
>
>
> Speaker info:
> - https://x.com/trq212/
>
> Timestamps:
> 0:00 Introduction and setting the stage for Fable
> 2:32 Unhobbling Claude: Understanding model behavior
> 9:08 Finding your unknowns: Navigating the gap between map and territory
> 14:29 Reflecting on the emotional shift in coding productivity
> 16:30 Being unreasonable: Demanding good, fast, and cheap results
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/9fubhllmsBU-field-guide-to-fable
>
> ---

## Chapters

- 00:00 Introduction and setting the stage for Fable
- 02:32 Unhobbling Claude: Understanding model behavior
- 09:08 Finding your unknowns: Navigating the gap between map and territory
- 14:29 Reflecting on the emotional shift in coding productivity
- 16:30 Being unreasonable: Demanding good, fast, and cheap results

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Introduction and setting the stage for Fable

**[00:01](https://www.youtube.com/watch?v=9fubhllmsBU&t=1s)** [music] >> Please welcome to the stage member of technical staff at Anthropic, Tarik Shaupar. >> [music] >> Hey everyone, I'm Tarik.

**[00:34](https://www.youtube.com/watch?v=9fubhllmsBU&t=34s)** I work at Anthropic on Claude Code. Before we get started, we have a tradition on Claude Code where we take a selfie before a talk. So, if you don't mind, if you strike a pose with me, I'll take a quick selfie at AI

**[00:46](https://www.youtube.com/watch?v=9fubhllmsBU&t=46s)** engineer. Okay, incredible. Well, uh yeah, to kick things off, like we said, Fable is back. Um we're rolling it out later today. Uh keep stay tuned for exact timeline. Me and Kat Woo and Simon Wilson will be doing a fireside chat at 12:30. We might have some updates for you then.

**[01:12](https://www.youtube.com/watch?v=9fubhllmsBU&t=72s)** Um but Fable is a model I'm just so so excited about. It's one of those Anthropic models where you just like you're just going to remember it, like Sonnet 3.5 new, Opus 4, Opus 4.5. It's a model that I just have a lot of like affection and excitement for. And the best way to describe Fable to me is like the the map is opening up, you know, like you were playing like an RPG and you've been on the tutorial.

**[01:41](https://www.youtube.com/watch?v=9fubhllmsBU&t=101s)** And now you get to the point where the like, you know, the open world starts, right? And there's so much that you can do and explore. Uh but there's also

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-01-52.jpg]]

**[01:52](https://www.youtube.com/watch?v=9fubhllmsBU&t=112s)** it's also a little bit intimidating and confusing, right? Cuz there's so much you can do. And so, what I wanted to do in this talk is give you guys a field guide to Fable, right? How do you work with this new class of models? So, I've got four parts to it.

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-02-10.jpg]]

**[02:10](https://www.youtube.com/watch?v=9fubhllmsBU&t=130s)** I've been working on this as a series of articles and blog post. Uh but, you know, when we announced Fable is coming out, I was like, "Okay, let me do uh all of this at once at the talk, uh you know, uh speed run." So, the four parts: unhobbling Claude, finding your unknowns, dealing with the grief, and being unreasonable.

### 02:32 Unhobbling Claude: Understanding model behavior

**[02:32](https://www.youtube.com/watch?v=9fubhllmsBU&t=152s)** So, first,

**[02:34](https://www.youtube.com/watch?v=9fubhllmsBU&t=154s)** unhobbling Claude. Um

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-02-38.jpg]]

**[02:38](https://www.youtube.com/watch?v=9fubhllmsBU&t=158s)** I think something we say really often is that the models are grown, not designed, right? We don't wake up and be like, "We need 99% on SWE-bench," right? Like, the models are, you know, something we we grow carefully. We give it data and feedback and compute. Um but, ultimately, it's, you know, something that we it's a little bit organic, and we sort of figure out and learn with the model as we use it.

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-03-06.jpg]]

**[03:06](https://www.youtube.com/watch?v=9fubhllmsBU&t=186s)** And so, um that what that also means is that what contains them is us, right? The harness we put them in and the way we prompt them is basically like a function of our understanding of Claude, right? And by unhobbling it, I mean, how can we understand Claude better to unleash it? And we need to understand Fable more. So, I think one of my points is that, you know, uh we're still so early, and I think there's a lot more it understanding in Fable uh to unlock.

**[03:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=219s)** And uh I I think I'll give you a quick example

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-03-42.jpg]]

**[03:42](https://www.youtube.com/watch?v=9fubhllmsBU&t=222s)** about how models get smarter, cuz it's a little bit unintuitive, right? Like, there I saw this viral tweet a couple weeks ago being like, you know, "Why can't LLMs say which Pokémon end in AW? There are a thousand Pokémon, right? And turns out there are two who whose names end in AW, Croconaw and Drednaw, right? And it turns out if you ask like a normal chat model, it can't answer it. Which is kind of confusing because like, you know, it definitely knows all the names of the Pokémon, right?

**[04:10](https://www.youtube.com/watch?v=9fubhllmsBU&t=250s)** But if you ask Claude Code, it can, right? Cuz what it

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-04-14.jpg]]

**[04:14](https://www.youtube.com/watch?v=9fubhllmsBU&t=254s)** does is that it fetches every Pokémon and writes a script to filter for AW, right? And so, this is what I mean by like unhobbling Claude. We call this capability overhang,

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-04-28.jpg]]

**[04:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=268s)** right? Claude gets smarter in spiky ways. So, it doesn't just remember every Pokémon and reason through it, but if you give it the code execution tool, it can find the two Pokémon that end with AW, right? And so, this is I think part of the challenge with Fable is figuring out this capability overhang. What is now possible? And I think this is like a discovery that I'm excited to go on with you. Uh to make this a little bit clearer, I'm going to talk about a few different

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-04-54.jpg]]

**[04:54](https://www.youtube.com/watch?v=9fubhllmsBU&t=294s)** examples of how models have progressed in the past. Um one of the big examples obviously is like chat, you know, the chat models were had to be given context, right? Like maybe you paste in your code base and maybe naively you might have thought like, you know, the way we solve coding is by the context just gets really large and I can just paste in my entire code base, you know, it'll be a 100 million context window. But it turns out that instead, if you give it arms, like you give it the bash tool and ways to work with the environment, it can build and search its own context.

**[05:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=325s)** And that's sort of like the insight that led to Claude Code, right? And so, again, spiky, like a new like innovation kind of, right? In how we think about and work with the model. And then recently we we rolled out Claude Tag. Uh and what sort of unlocked Claude Tag is its ability to work proactively in multiplayer. Uh Claude Code, you know, is something that you have to prompt for it to do work, right? And uh, this ability for Claude to wake itself up and do work is something that we think is unlocking the new wave of agents.

**[05:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=358s)** But there's there's more here. So, for example, uh, we recently removed 80% of the

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-06-04.jpg]]

**[06:04](https://www.youtube.com/watch?v=9fubhllmsBU&t=364s)** system prompt for Claude code, right? And this is one of the ways in which models, you know, and what they need uh, changes over time. So, originally, like, you know, maybe back

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-06-14.jpg]]

**[06:14](https://www.youtube.com/watch?v=9fubhllmsBU&t=374s)** in 3 sign of 3.5 new, the best practices for a system prompt was a small system prompt, few tools, and lots of examples, right? And then as the models get smarter, you can give it more information and more instructions, and they start following them. And so, it's a larger system prompt with lots of examples and many tools, right? But most recently, we found this new class of models want fewer what want a smaller system prompt.

**[06:40](https://www.youtube.com/watch?v=9fubhllmsBU&t=400s)** The examples tend to constrain it cuz it's actually more imaginative than the examples we give it. And so, uh, and we tried to give it context and not just constraints. We're really trying to avoid being like, "Do not do this." Um, which was really necessary for the previous models. Um, and so, this is like, uh, a way that the system prompt is changing and and probably will continue to change. Uh, another feature I really like is the ask you

**[07:06](https://www.youtube.com/watch?v=9fubhllmsBU&t=426s)** a question tool. This is something I worked on when I first got to Claude code. And and it's uh, when Claude, you know, is is planning or wants to ask you a question, it can show you a multiple choice dialogue. Uh, for Opus 4, it could barely call it. I had to like really tweak the tool to make sure that it was

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-07-24.jpg]]

**[07:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=445s)** uh, that it would work, right? And then, sometime at Opus 4.5, I was like, well, what if I asked it to like, you know, ask me 40 questions about the spec. It could start interviewing me, right? And so, its ability to ask questions jumped, right? And then, most recently with Opus 4.8 and Fable, I can now build a whole HTML report with the questions embedded inside of them. And uh it's just like a whole new way of interacting with uh with Claude, right?

**[07:52](https://www.youtube.com/watch?v=9fubhllmsBU&t=472s)** And and so this progression of like how Claude can get information from you has also changed.

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-07-58.jpg]]

**[07:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=478s)** Um speaking of which, uh Markdown and HTML is something I've also talked a lot about. Um you know, it turned Initially, Markdown was a a good output for the model. Um you know, it could show a little bit of rich information. And then, you know, with plan mode, it started to be for you. Like you could understand what Claude was about to do. Um and now, you know, Claude can build you these in-depth HTML reports, right? So again, a way of this the model is getting smarter in a spiky way.

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-08-28.jpg]]

**[08:27](https://www.youtube.com/watch?v=9fubhllmsBU&t=507s)** I

**[08:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=508s)** really like to emphasize that this is closer to a biology than a physics, right? It's still very empirical, very organic. Um we don't know all the rules, but there is some sort of science behind it, right? Like there is an intuition to build as well. And so I really, you know, encourage you to treat Fable like that. Uh one of my favorite papers uh that at Anthropic that we've written is on the biology of a large language model. Um all of our research papers are meant to be read by, you know, people with various degrees of technical expertise, but this is one of my favorite.

**[08:59](https://www.youtube.com/watch?v=9fubhllmsBU&t=539s)** So uh if you're looking to learn a little bit more, suggest you check it out. But so uh yeah, we talked about unhobbling Claude.

### 09:08 Finding your unknowns: Navigating the gap between map and territory

**[09:08](https://www.youtube.com/watch?v=9fubhllmsBU&t=548s)** But it turns out when you're working with Fable, you also need to unhobble yourself, right? And so one of the things that I think

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-09-16.jpg]]

**[09:16](https://www.youtube.com/watch?v=9fubhllmsBU&t=556s)** a lot about is that the map is not the territory, right? When I'm working on a coding problem, the plan and prompt and spec that I have in my mind is the map, right? But the territory is the actual code base, the real world, the constraints that Claude needs to navigate, right? And whenever Claude runs into something in the territory that's not in the map, I call that an unknown, right? Claude has to figure out what to do about it.

**[09:41](https://www.youtube.com/watch?v=9fubhllmsBU&t=581s)** It's a decision point that I haven't specified. And Fable is one of the first models where I felt that like I really have to figure out my unknowns because if not, it's going to traverse such a large area that like it's going to run into a lot of them. So, how do you figure out your unknowns? Um Yeah, it I Fable's bottleneck

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-10-04.jpg]]

**[10:04](https://www.youtube.com/watch?v=9fubhllmsBU&t=604s)** my ability by my ability to match the map and the territory to find my unknowns. So, a few um

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-10-12.jpg]]

**[10:12](https://www.youtube.com/watch?v=9fubhllmsBU&t=612s)** few ways to think about this. I like to think of it in a a matrix. So, like for any problem, I have a bunch of known knowns. This is usually like what I write in my prompt. What do I want, right? Then I have known unknowns. Things that like I know I haven't don't really know yet, but I just haven't figured out yet. I can um Uh yeah. Then I've got unknown knowns. Like what's so obvious that I just wouldn't write it down, you know, but I I'd know it when I see it, right?

**[10:38](https://www.youtube.com/watch?v=9fubhllmsBU&t=638s)** And then finally unknowns unknowns. What haven't I considered at all? What do I not know, right? Like what is something that if I knew could change how I prompt Claude?

**[10:48](https://www.youtube.com/watch?v=9fubhllmsBU&t=648s)** And and luckily, you can use Claude, you can use Fable to find your unknowns. So, I'm going to go over a few examples of how I do that with Fable. Um

**[10:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=658s)** The first is I like to do what I call a blind spot pass. So, I like to say something like, "Hey, I'm working on a new auth provider that I know nothing about uh like in this code base. Can you do a blind spot pass to help me figure out my relevant unknown unknowns and help me prompt better, right?" And so, this like might have Claude go through the the auth module and figure out like, "Oh, you know, this is kind of like a hairy little uh dead end that comes up a lot." Maybe search in my Git diff or Slack.

**[11:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=685s)** I might tell it where there's context, right? So, that I can learn about, you know, all the gotchas. And and you can use this very broadly, right? You can use it to teach you about new fields. I I recently did this for color grading when doing video editing. Um I think this is really powerful and and Sable is incredible at it. Um in many ways, the model knows more about you know, almost everything than I do. I just need to get it out of it.

**[11:50](https://www.youtube.com/watch?v=9fubhllmsBU&t=710s)** Um then I like to do some brainstorms

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-11-54.jpg]]

**[11:54](https://www.youtube.com/watch?v=9fubhllmsBU&t=714s)** and prototypes. Uh this helps me figure out my unknown knowns, right? Things like especially for design, it for me it's like know it when you see it, right? So, I might ask it to uh create a dashboard. Um and I tell it I have no visual taste. Uh make me an HTML page with four widely different design decisions so I can react to them, right? And then you know, you tweak this as you want, but like the idea is to sort of get an idea of like what are the things that you uh you know, you can't describe in words, right?

**[12:23](https://www.youtube.com/watch?v=9fubhllmsBU&t=743s)** And uh like work with the model to help figure that out.

**[12:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=748s)** Uh then then interviews. So, once I have an idea of like, you know, this is what I want to do, uh there's probably still a lot of like uh unknowns here, right? Where I might not have considered something, I might not have specified it. And so, I'll ask Claude to interview me, right? And I'll give it a little bit more context. In any of these questions, like giving it a little bit more context about you and the work and the stage you're at, like, "Hey, yeah, prioritize questions that would change the architecture." is extremely helpful.

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-12-58.jpg]]

**[12:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=778s)** Uh then references. One of the best ways to give Claude a map is to give it another map, right? So, instead of me writing out the spec, uh I can just say, "Hey, here's some code that represents what I want to be done, right? It could be in a different uh system or language. Uh but just read this code, understand it, and then use that to start your work, right? And uh again, this can be in a lot of different ways.

**[13:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=805s)** If I'm making a a React component, I might have an HTML mock-up that is my map, right? That I pass in as a reference. I think this is a really, really powerful. Fable is really incredible at it. Uh

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-13-36.jpg]]

**[13:36](https://www.youtube.com/watch?v=9fubhllmsBU&t=816s)** something else I've like really appreciated is implementation notes. So, if uh while you're running Fable uh and it runs into an unknown, ask it to log it, right? So that um you uh you can see where the deviations happened and then you can sort of figure out why as well, you know? It will usually give you some context about what happened. And

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-13-58.jpg]]

**[13:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=838s)** then finally, I'd like to get a Fable to quiz me about what happened uh just to make sure I understand what I'm doing and I can represent this work, you know, when I'm creating a PR or merging it. Um this is a really great way of like making sure that you're like really in the loop with Fable.

**[14:14](https://www.youtube.com/watch?v=9fubhllmsBU&t=854s)** And I think that's like one of the most important parts of Fable is like staying in the loop and making sure that you uh you get what you want. So, um those are some of my tips for working with Fable. Uh I also

### 14:29 Reflecting on the emotional shift in coding productivity

**[14:29](https://www.youtube.com/watch?v=9fubhllmsBU&t=869s)** want to say that the first

**[14:30](https://www.youtube.com/watch?v=9fubhllmsBU&t=870s)** time I used a Mithril class model, uh used Fable, I felt both a huge sense of like gain, but also a sense of loss. And I I wanted to talk a little bit about that, you know? Um when I think about

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-14-46.jpg]]

**[14:46](https://www.youtube.com/watch?v=9fubhllmsBU&t=886s)** coding before LLMs, it feels like a foreign country, you know? Like I used to run a YC startup about 30 people and we were just constantly forced into trade-offs because of how hard code was, right? Like we could make the the app fast or we could try prototyping new feature and and this might take a month or this would take 2 months. And so we had to choose. It was just really, really hard. Um and now I went back to that code base a couple weeks ago and I thought about some of the things that I wanted to do.

**[15:15](https://www.youtube.com/watch?v=9fubhllmsBU&t=915s)** And uh it was just way easier. It was like

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-15-18.jpg]]

**[15:18](https://www.youtube.com/watch?v=9fubhllmsBU&t=918s)** the things that would have taken me weeks, I could do in hours, you know? And uh at some point it's like, yeah, like how can you not laugh? Also, how can you not cry, all honestly? Like, it's like one of these things where I really, really loved programming and writing code by hand. I love the feeling of like seeing the code base in my mind and like rotating it. But I also remember just, you know, like staying up late nights trying to debug, working on things for weeks without working, right?

**[15:48](https://www.youtube.com/watch?v=9fubhllmsBU&t=948s)** I just remember swimming in

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-15-50.jpg]]

**[15:50](https://www.youtube.com/watch?v=9fubhllmsBU&t=950s)** failure. I just remember that like the most of the projects I've ever worked on have failed. Most startups go bankrupt, you know? I think just overall programming and coding is extremely hard. And like as much as I enjoyed those highs, I I can cannot go back, right? And

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-16-08.jpg]]

**[16:08](https://www.youtube.com/watch?v=9fubhllmsBU&t=968s)** the way my reflection here is like the only way out is through, right? There's still a lot to learn with the gentle coding. There's a lot to learn with Fable. But I think if we try really hard and if we like stay in the loop, we on hobble it, we can get there, you know? And we can come out on the other side with just so much more. And so, the last bit I wanted

### 16:30 Being unreasonable: Demanding good, fast, and cheap results

**[16:30](https://www.youtube.com/watch?v=9fubhllmsBU&t=990s)** to talk about is is the so much more part, right? I call this being unreasonable. One of my favorite parts of Anthropic

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-16-40.jpg]]

**[16:40](https://www.youtube.com/watch?v=9fubhllmsBU&t=1000s)** is that we believe that tradeoffs are not real. Um, like I think that very often, I like in my previous company, I was very used to being reasonable. So I'd like write down this list of priorities and I'd be like, well, I guess we can prioritize this against this, right? And like, you know, that makes sense. So we'll this will be our priority this quarter. But what if you just did all of it, you know? What if you forced reality to show you the tradeoff, right?

**[17:09](https://www.youtube.com/watch?v=9fubhllmsBU&t=1029s)** Um, this is one thing I really valued out of our culture in Anthropic. And that my reflection going forward is that I'm going to be a lot less reasonable. Um, I think one of

**[17:18](https://www.youtube.com/watch?v=9fubhllmsBU&t=1038s)** this like the math of Claude and Fable really changes how you think about tradeoffs. And there are so many tradeoffs that you make implicitly in your head, right? Like good, fast, cheap. Now it's pick three, right? Um I think that like the best way to like do more ambitious work is to uh like reframe and make big make ourselves more ambitious.

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-17-40.jpg]]

**[17:40](https://www.youtube.com/watch?v=9fubhllmsBU&t=1060s)** Because I think the only way to prove that agents work is to do the best work of our lives faster than ever before. Um you know, for example, I made this deck last night in about 4 hours with Fable. I feel like it's a it's a deck I really like and I I really enjoyed it, but I also um you know, I did it really fast. Uh and I think that if you're here, you know, at AI engineer, the world is kind of looking at you to prove that AI works, right?

**[18:08](https://www.youtube.com/watch?v=9fubhllmsBU&t=1088s)** That it's not just like a fad or something, but that it can make us more productive and also save us time. And and that's my resolution for this year is to work be more productive, but work less and spend more time with people I really care about.

**[18:22](https://www.youtube.com/watch?v=9fubhllmsBU&t=1102s)** Uh I think it's also worth calling out that building is easier, but generating value is still hard. And I think this is something that we run into, you know, as AI engineers sometimes where we think so much about the process of building and our our setups. Um but the the point is to generate value, right? And uh there it takes a lot of swings, it takes a lot of tries to find the valuable stuff.

**[18:49](https://www.youtube.com/watch?v=9fubhllmsBU&t=1129s)** Uh but that really is the goal and that's like, you know, again, what the world is looking to us to prove that AI can really transform it.

**[18:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=1138s)** So, to to end, I just want to say like go explore, make it real, and uh yeah, be less reasonable. Thank you.

**[19:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=1165s)** >> [music] >> Woo!
