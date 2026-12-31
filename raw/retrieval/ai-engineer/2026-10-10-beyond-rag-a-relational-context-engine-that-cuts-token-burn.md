---
title: "Beyond RAG: A Relational Context Engine That Cuts Token Burn — Unblocked"
url: https://www.youtube.com/watch?v=ORVh4GivEU0
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-10
captured: 2026-12-30
duration: 19:44
language: en
transcript_source: auto-captions
frames: 16
frames_dir: raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn
marks: 0
line: retrieval
generator: video2raw
---

## Description

> Vector search can't answer "which PRs did I merge last week?" A relational context engine can, and it cuts token burn along the way.
>
> Peter Werry, founding engineer at Unblocked, explains what a context engine is and why coding agents need more than code search: the PRs, Slack threads and incident history that explain why the code is the way it is. He shows Claude sessions with and without that context, including one with about a 50% drop in cost and one that traced a regression to a model switch. Then he builds Unblocked's open-source document query engine step by step: automatic schema discovery, identity resolution across systems, query validation that blocks dangerous operators, retries that feed errors back to the model, and full-text search. He closes with the open-source context engine simulator for testing whether pre-gathered context helps your agents.
>
> In this talk:
> • What a context engine is, and how it lowers cost on real agent sessions
> • Why vector stores can't answer structural questions about your work
> • Turning plain-English questions into safe, validated database queries
> • Schema discovery, identity resolution, retries and full-text search
>
> SPEAKER
> Peter Werry, Founding Engineer, Unblocked
>
> LINKS
> Unblocked: https://getunblocked.com
> Document query engine (GitHub): https://github.com/unblocked/document-query-engine
> Unblocked on X: https://x.com/get_unblocked
>
> CHAPTERS
> 0:00 Intro
> 0:52 Agenda
> 2:22 Demo: agents with and without context
> 4:17 Half the cost
> 4:57 Tracing a model regression
> 6:17 Let's build
> 7:11 Questions vector search can't answer
> 8:21 The hard part: scaffolding
> 9:46 The document query engine
> 10:31 Automatic schema discovery
> 12:26 Identity resolution
> 13:45 Validating queries
> 15:50 Retries
> 16:35 Full-text search
> 18:30 Context engine simulator
>
> Recorded at the AI Engineer World's Fair 2026 in San Francisco.
> Subscribe for more talks from the engineers building with AI.
>
> AI Engineer: https://ai.engineer
> YouTube: https://www.youtube.com/@aiDotEngineer
> X: https://x.com/aiDotEngineer
> LinkedIn: https://www.linkedin.com/company/aidotengineer/
>
> #ContextEngineering #RAG #AIEngineer

## Chapters

- 00:00 Intro
- 00:52 Agenda
- 02:22 Demo: agents with and without context
- 04:17 Half the cost
- 04:57 Tracing a model regression
- 06:17 Let's build
- 07:11 Questions vector search can't answer
- 08:21 The hard part: scaffolding
- 09:46 The document query engine
- 10:31 Automatic schema discovery
- 12:26 Identity resolution
- 13:45 Validating queries
- 15:50 Retries
- 16:35 Full-text search
- 18:30 Context engine simulator

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=ORVh4GivEU0&t=12s)** Are we up? Okay. Can you hear me? Just like this just fine, everyone. Good. Okay. Um, so we're we're going to be doing a bit of a speedun here because uh uh we've only got 20 minutes, but um I'm I'm Peter from Unblocked. And at Unblocked, we build a context engine.

**[00:32](https://www.youtube.com/watch?v=ORVh4GivEU0&t=32s)** So I'm going to show you a couple of things. The talk's going to be split into two parts. Um I'm going to show you what a context engine is and how it can add value to your organization. And then we're going to actually go and build a component of a context engine. And I'm going to show you a couple of open source projects that you can uh go and play with after this.

### 00:52 Agenda

**[00:54](https://www.youtube.com/watch?v=ORVh4GivEU0&t=54s)** So there's the agenda. What's a context engine? How does it deliver value? And then we'll build. Um

**[01:02](https://www.youtube.com/watch?v=ORVh4GivEU0&t=62s)** so let let's just hop back in time maybe a few years to the times before AI agents. And in those days

**[01:10](https://www.youtube.com/watch?v=ORVh4GivEU0&t=70s)** um you were the context layer.

**[01:14](https://www.youtube.com/watch?v=ORVh4GivEU0&t=74s)** Imagine that you're a new employee to an organization and you're just trying to get to grips with what's what's happening. What you usually end up having to do is look at the look at a whole bunch of code, rip around documentation systems just trying to find the information that you need to get your work done. Um, and not to mention like all of the the sort of shared history that's built up over time through an organization dealing with incidents and the battle scars that come with it.

**[01:43](https://www.youtube.com/watch?v=ORVh4GivEU0&t=103s)** Um,

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-01-44.jpg]]

**[01:44](https://www.youtube.com/watch?v=ORVh4GivEU0&t=104s)** so what a context engine does is it takes all of that institutional knowledge and it pulls it in and what you get the scattered context that goes into the context engine and out the other end you get grounded context which means that the context is all interrelated to each other. It's intent specific. It's personalized and it's permissions aware.

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-02-12.jpg]]

**[02:12](https://www.youtube.com/watch?v=ORVh4GivEU0&t=132s)** And so I'm going to show you exactly what I mean by that. Now let's imagine

**[02:21](https://www.youtube.com/watch?v=ORVh4GivEU0&t=141s)** that I'm going to go

### 02:22 Demo: agents with and without context

**[02:22](https://www.youtube.com/watch?v=ORVh4GivEU0&t=142s)** into here into Claude and I'm going to show you a couple of interesting sessions that I had. So um I asked Claude here, this is without a context engine attached to create a plan to optimize a component in our layer called the source mark engine. And uh I'm sure you're all familiar with what Claude does when it starts a new task. It's like a new employee. It doesn't understand anything about your your codebase or your organization.

**[02:49](https://www.youtube.com/watch?v=ORVh4GivEU0&t=169s)** So the first thing it does is it reps around your codebase and and tries to figure out what's going on. And so you can kind of see that here. And you know it figures it out eventually

**[03:00](https://www.youtube.com/watch?v=ORVh4GivEU0&t=180s)** or at least you know it confidently projects that it's figured it out. Um, and so it provides kind of like a a recommendation for me there. But now I'm going to show you what it looks like when you attach a context engine to the back end. So now what it does

**[03:16](https://www.youtube.com/watch?v=ORVh4GivEU0&t=196s)** is it calls the unblock context engine and unblock now delivers a very comprehensive but taskspecific context bundle for this task. And what you can see is that it it's referencing not only the source code but also you know notion

**[03:32](https://www.youtube.com/watch?v=ORVh4GivEU0&t=212s)** documents that talk about the architecture um pull requests slack conversations that

**[03:38](https://www.youtube.com/watch?v=ORVh4GivEU0&t=218s)** were had about optimizing this particular component um and

**[03:42](https://www.youtube.com/watch?v=ORVh4GivEU0&t=222s)** the the the net out is that you get this really tight context bundle with all these links. So now uh if if um you know Claude wants to go back and fetch more information, it has all these great jump off points. But the really interesting thing is is this.

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-03-58.jpg]]

**[03:58](https://www.youtube.com/watch?v=ORVh4GivEU0&t=238s)** So here I spent um you know a dollar 29 on this and it took about a minute and 30 seconds. Um that was with the context engine but without

**[04:12](https://www.youtube.com/watch?v=ORVh4GivEU0&t=252s)** I'm spending up to you know 260 and 3 minutes. So what you see essentially is

### 04:17 Half the cost

**[04:17](https://www.youtube.com/watch?v=ORVh4GivEU0&t=257s)** a 50% reduction in cost which is pretty incredible. Um now I want to show you another interesting demo um which is uh an interesting session that my colleague Whoops sorry bring this out here. It's an interesting um

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-04-34.jpg]]

**[04:34](https://www.youtube.com/watch?v=ORVh4GivEU0&t=274s)** session that my colleague had with unblock the other week. So what he we also have a code review product and Richie works on that and he discovered that the number of issues that the code review product was surfacing was was starting to drop. So he just asked unblocked and unblocked was able to pull this information um and and you

### 04:57 Tracing a model regression

**[04:57](https://www.youtube.com/watch?v=ORVh4GivEU0&t=297s)** know narrow it down very quickly to uh a likely cause which was that we

**[05:02](https://www.youtube.com/watch?v=ORVh4GivEU0&t=302s)** switched from Opus 48 or Opus 46 to Opus 48 and the behavior characteristics behind the scenes um you know caused all those issues to drop and uh so what he did is he asked on block to just fix it and now on locked

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-05-20.jpg]]

**[05:20](https://www.youtube.com/watch?v=ORVh4GivEU0&t=320s)** um was able to just create a PR behind the scenes and it has all that context and it knows what to do. But the really cool part is you can see that it created this description and it's it's just remarkable like it it um understood the PR that caused the regression in the first place and then it found a Slack conversation where the conver where where this was being discussed and pulled on some of the data here to help inform

**[05:46](https://www.youtube.com/watch?v=ORVh4GivEU0&t=346s)** um the fix which which is just nuts. So, I'm going to go back to wh I think I lost my keynote presentation here. Let's

**[05:58](https://www.youtube.com/watch?v=ORVh4GivEU0&t=358s)** see. There we go. So, you have the same problem with agents, right? Cost. Oh, sorry. This is the wrong [laughter] It's the wrong keynote.

### 06:17 Let's build

**[06:17](https://www.youtube.com/watch?v=ORVh4GivEU0&t=377s)** There we go. So now I think what we're going to do is we're just going to get

**[06:22](https://www.youtube.com/watch?v=ORVh4GivEU0&t=382s)** right into the building part because we're we're quite short on time today. Um and so I'm just going to summarize this. You've got context scattered all over the place. You've got context in PRs, reviews, comments, issues and tickets, docs, conversations. Um and and all of that is uh semantically queryable, but it's also structured

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-06-42.jpg]]

**[06:45](https://www.youtube.com/watch?v=ORVh4GivEU0&t=405s)** and rag nails the content part. Um, it it can be it can handle things like content questions, find the code, the PR that changed it, the Slack thread that's debating it, and if you wrap that stuff in an agent loop, it can go really really far. You give an agent loop tools to do file search after this and it it's very powerful but it doesn't handle some of the other type of

### 07:11 Questions vector search can't answer

**[07:11](https://www.youtube.com/watch?v=ORVh4GivEU0&t=431s)** uh structural questions like PRs that I merged last week who reviewed payments the most open PRs etc. Um, and these are queries. They're not semantic searches. So, I want to just show you again, um,

**[07:28](https://www.youtube.com/watch?v=ORVh4GivEU0&t=448s)** going back to Richie's example here that he started the the conversation with unblock by asking it a query based question because there's a temporal element. Can you show me a chart of ratio weekly since January 1st? Okay. So, in order to do this, it's not going to be able to just pull this information from a vector store because that's not where that information is encoded. So, it's it's going to have to do that um through some sort of query engine.

**[07:59](https://www.youtube.com/watch?v=ORVh4GivEU0&t=479s)** And so, you know, retrieval has two halves essentially. We've got semantic retrieval and that can handle those types of semantic based questions. But today, we're going to work on this the structured part. We're

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-08-12.jpg]]

**[08:12](https://www.youtube.com/watch?v=ORVh4GivEU0&t=492s)** going to turn structured queries or natural language queries into structured queries. But generating the

### 08:21 The hard part: scaffolding

**[08:21](https://www.youtube.com/watch?v=ORVh4GivEU0&t=501s)** queries is actually the easy part. The hard part is the scaffolding that sits around it. So you need to do things like understand the schema so you can pass it to the LLM so it generates the a tightly bound query. Uh you need to also be able to map identities. If I ask a question like open PR is by Rashene, um it's not going to know who Rashene is because his identity in GitHub might be completely different.

**[08:46](https://www.youtube.com/watch?v=ORVh4GivEU0&t=526s)** So we have to be able to map that somehow. And then when you get the query out of the LLM, it's untrusted. It could have uh operations that are dangerous. It could cross tenant boundaries. And so you have to have some way of validating that the query is is uh correct and safe. And then finally, uh, even though you do that validation, there could be errors. Um, and when you actually do the query against the database, there could be errors there as well.

**[09:15](https://www.youtube.com/watch?v=ORVh4GivEU0&t=555s)** And so we can actually get the LLM to try to correct itself if it gets into that situation.

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-09-20.jpg]]

**[09:21](https://www.youtube.com/watch?v=ORVh4GivEU0&t=561s)** So this is what we're aiming for here. We want to go to uh to this. We want to be able to say something like open PR is by machine and then we want to get this kind of query on the back of that.

**[09:34](https://www.youtube.com/watch?v=ORVh4GivEU0&t=574s)** So, just take a sec here. U this is the open- source repo that we're going to be building against. And I'm going to jump right into what that looks like actually.

### 09:46 The document query engine

**[09:48](https://www.youtube.com/watch?v=ORVh4GivEU0&t=588s)** So, this is the repo here. It's called the document query engine. And I want to show you what it looks like when we just boot it up the first time. So, I can say, you know, PR is by Peter at ground zero. Oh, actually we're actually not running it. So, I'll go back. Let's run it first.

**[10:15](https://www.youtube.com/watch?v=ORVh4GivEU0&t=615s)** Now I can ask my question. So, when you start it's going to have it's not going to be wired up at all. It's going to produce nothing. So, we're going to just gradually build this thing up here. Okay.

**[10:29](https://www.youtube.com/watch?v=ORVh4GivEU0&t=629s)** First thing we're going to talk about

### 10:31 Automatic schema discovery

**[10:31](https://www.youtube.com/watch?v=ORVh4GivEU0&t=631s)** is automatic schema discovery. This is completely dynamic. is schemalist. Not and not all databases are schemalist, but the same kind of principle can apply. You can dynamically discover the schema at runtime. Um and so what what the technique involves is sampling a whole bunch of documents in the document store and then deriving a schema from that. And uh you know I just want to show you like one tricky part

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-10-58.jpg]]

**[10:58](https://www.youtube.com/watch?v=ORVh4GivEU0&t=658s)** of that which is inferring enums. Um now the the the outcome from this is that you can use an LLM as a Thor hammer um and it can do a pretty good job but actually you get uh really really far just using traditional procedural methods. So you can you know don't always fall back to an LLM to do this kind of what looks like non-deterministic work.

**[11:24](https://www.youtube.com/watch?v=ORVh4GivEU0&t=684s)** This is actually quite deterministic this kind of thing. So now that we've discovered schema, I'm just going to show you what that looks like in our demo. Whoops. First we have to level up to the next and then run. So now we've discovered the schema from our um GitHub collection and this is just pull requests.

**[11:53](https://www.youtube.com/watch?v=ORVh4GivEU0&t=713s)** Okay, so it has not only the schema here but also um indexes that will help improve the performance of queries. The next step is identity resolutions that thing I talked about about mapping you know users to uh real identities and um again this

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-12-16.jpg]]

**[12:16](https://www.youtube.com/watch?v=ORVh4GivEU0&t=736s)** is this can be solved just using simple procedural tricks. So um that that's actually more or less how we do it. Uh and underneath the hooded unblocks

### 12:26 Identity resolution

**[12:26](https://www.youtube.com/watch?v=ORVh4GivEU0&t=746s)** when we take usernames or identities from different systems and map them across um you can do this kind of fuzzy matching and then in the end if you have to you can pass a list of names to an LLM and have it act as a tiebreaker.

**[12:45](https://www.youtube.com/watch?v=ORVh4GivEU0&t=765s)** And finally, uh, the last step before we can actually show the cool stuff is this. It's the synthesis part. And

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-12-54.jpg]]

**[12:54](https://www.youtube.com/watch?v=ORVh4GivEU0&t=774s)** roughly speaking, this is actually the easiest part. We just take the schema that we dynamically resolve from earlier. We take the current date and time, uh, maybe some information about the user that's asking the question, so it can easily resolve questions like my PRs and not just Peter's PRs. Um and then we pass it to the LLM and ask it to synthesize a query for us. And the outcome uh will look something like this.

**[13:24](https://www.youtube.com/watch?v=ORVh4GivEU0&t=804s)** Let's get to this one. So now I can go back to my engine and try to run that query again. And it's going to pull the documents for me now and generate this query.

### 13:45 Validating queries

**[13:45](https://www.youtube.com/watch?v=ORVh4GivEU0&t=825s)** Now the next step

**[13:46](https://www.youtube.com/watch?v=ORVh4GivEU0&t=826s)** I I was talking about was was validation. This is actually the most important thing. Um your your uh query could contain really dangerous operators like the function operator for example which would execute raw JavaScript um on the DB server which is definitely not ideal. Um, but there could be other things that you want to do with this. Like for example, you might have hidden fields that you don't want uh to be surfaced either to the LM or for the LM to to derive and execute.

**[14:15](https://www.youtube.com/watch?v=ORVh4GivEU0&t=855s)** If you have metadata fields, for example, that contain um tenant IDs and you want to isolate each query to a specific tenant, you're better off making sure that the LM doesn't interact with those fields at all and then just constraining it behind the scenes. you can inject those fields underneath.

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-14-36.jpg]]

**[14:36](https://www.youtube.com/watch?v=ORVh4GivEU0&t=876s)** And that's kind of what that looks like. So again, we're going to just quickly show the payoff for that and what that looks

**[14:44](https://www.youtube.com/watch?v=ORVh4GivEU0&t=884s)** like. Let's go up to our validation step. Oops. Run it again. So if I now ask a question like this PRs with authentication in the title that is probably going to drive some kind of like regular expression thing and there we go. Okay. So uh our validation engine said sorry regular expressions aren't allowed you're getting bounced and now we're not allowed to do that.

**[15:17](https://www.youtube.com/watch?v=ORVh4GivEU0&t=917s)** So validation is cool. Um but what do we do with that? you know, we got an error. Um, but what we can do instead is just take that error and just loop it back in to the LLM and have the LLM kind of self-correct.

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-15-34.jpg]]

**[15:34](https://www.youtube.com/watch?v=ORVh4GivEU0&t=934s)** And that's kind of what it that's all it is. That's all it looks like from a technical standpoint. It's just a loop with some sort of maximum retry. And so if I try this again,

### 15:50 Retries

**[15:52](https://www.youtube.com/watch?v=ORVh4GivEU0&t=952s)** bounce up to my retries and run that. Now, if I try that query again. Oops, that's the wrong one. Let's try this one. Now what you can see is that it actually took a couple attempts. Um but it got there in the end.

**[16:18](https://www.youtube.com/watch?v=ORVh4GivEU0&t=978s)** However, um it constrained it down to use match and unfortunately this is an exact title match. We don't have any PRs with that exact title. So we need one more thing which is this full text search.

### 16:35 Full-text search

**[16:35](https://www.youtube.com/watch?v=ORVh4GivEU0&t=995s)** So

**[16:36](https://www.youtube.com/watch?v=ORVh4GivEU0&t=996s)** now if we add full text search to our engine um hopefully the outcome that we get is something that looks a little bit like this. So let's try it one more time.

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-16-48.jpg]]

**[17:03](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1023s)** Awesome. So there you go. We got we went from start to finish there. This is all open source. So you can take a look at how it's implemented and play around with it yourself. And this is what we built. Something that can effectively handle all of the uh other half of rag. So, anything that has to do with uh structural based data, you can have filters, aggregations, it's time scoped, and it selfcorrects.

**[17:35](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1055s)** But what's really cool is that it also powers a chat agent. And so if I go over here and I say something like um what authentication related things have we've been working on last week.

**[18:00](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1080s)** Now you get this whole thing that will show you exactly what it's doing, all the queries that it creates. And now it has the data and it's just kind of reasoning about it behind the scenes. And there we go. Very cool.

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-18-18.jpg]]

**[18:19](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1099s)** So there you are. Structured queryable context for agents and humans. Now there's just one last thing. Um on the description you probably saw that

### 18:30 Context engine simulator

**[18:30](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1110s)** we were promising a context engine simulator. If you don't want to wire up unblocked uh right away because you've got some constraints in your in your environment, um we have an open

![[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-18-42.jpg]]

**[18:42](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1122s)** source project that will allow you to do this entirely locally yourself. And so the idea is uh it will create a context bundle for you on a taskbytask basis and then take that context bundle and run an AB test against the same task and show you the benefits of having all of that context at your fingertips for your agents.

**[19:04](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1144s)** And that's the uh PR code for that if you want that. All right.

**[19:18](https://www.youtube.com/watch?v=ORVh4GivEU0&t=1158s)** And one last thing, if you want some coconuts, come by the booth. Thank you.
