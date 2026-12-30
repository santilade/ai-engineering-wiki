---
title: "Context Is the New Code — Patrick Debois, Tessl"
url: https://www.youtube.com/watch?v=bSG9wUYaHWU
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-05-03
captured: 2026-12-30
duration: 27:13
language: en
transcript_source: auto-captions
frames: 21
frames_dir: raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl
marks: 0
line: software-factories
generator: video2raw
---

## Description

> As AI coding agents become more capable, context is starting to matter as much as code. Yet while code has version control, review, testing, CI/CD, and production observability, the prompts, rules, and memory that drive agents are still often managed like ad hoc hacks.
>
> Patrick argues that context needs its own engineering discipline. He introduces the Context Development Lifecycle: Generate, Evaluate, Distribute, and Observe, along with the team practices that make context a shared, repeatable, and improvable part of software delivery. The session also explores the larger context flywheel, where better context leads to better agent output, which creates better observations, which in turn improves context again.
>
> Speaker info:
> - https://x.com/patrickdebois
> - https://www.linkedin.com/in/patrickdebois/
>
> Timestamps:
> 0:00 - Introduction to the talk
> 1:14 - Why context is the new code
> 2:37 - Introducing the Context Development Lifecycle
> 3:50 - Generate: Creating context for agents
> 6:26 - Evaluate: Testing your context
> 13:59 - Distribute: Sharing and packaging context
> 17:49 - Observe: Monitoring and feedback loops
> 22:33 - Conclusion and the context flywheel
> 24:49 - Q&A session
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/bSG9wUYaHWU-context-is-the-new-code
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Introduction to the talk
- 01:14 Why context is the new code
- 02:37 Introducing the Context Development Lifecycle
- 03:50 Generate: Creating context for agents
- 06:26 Evaluate: Testing your context
- 13:59 Distribute: Sharing and packaging context
- 17:49 Observe: Monitoring and feedback loops
- 22:33 Conclusion and the context flywheel
- 24:49 Q&A session

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Introduction to the talk

**[00:07](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=7s)** [music]

**[00:14](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=14s)** >> There's there's a few people who want to start earlier. I know I'm going to take the opportunity to officially open kind of the architect track. There's no track host, so I do it myself. So, thank you for coming here.

**[00:26](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=26s)** I hope you already had like a good conference. Um It's amazing that like so many people showed up. Um maybe before I start, um who's used any AI coding agent in this room? Raise your hand. Like lower it. Who hasn't? Raise your hand. Okay, my kind of people. Perfect. All right. Um Okay.

**[00:51](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=51s)** Context is a new code. Or context development life cycle. Um I feel honored to be here. Every time I try to do a different talk at the AI engineering. So,

**[01:02](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=62s)** this is a little bit of um you know, thinking ahead. It's an unpolished thought. It's not like

**[01:08](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=68s)** everything's there, but is there anything there in AI anyway? But

### 01:14 Why context is the new code

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-01-14.jpg]]

**[01:14](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=74s)** So, let's start. I assume you all are now vibe coding with prompts. I barely touch anymore kind of the code. I just tell the AI to do something different. So, I would say like context is the new code because it's being generated. A little bit more advanced maybe is I see myself having a tendency is I had large pieces of code that I was using maybe some helpers and some other pieces.

**[01:47](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=107s)** And I just turned them into a skill. We had that in our into our product. It was an onboarding from, you know, AI agents. Um People have Python, Node.js, all the various things. Then they have different tools for packaging and it is impossible to actually code that. Like it will require a lot of coding. But if I just say a skill says please first figure out what their package manager is, then figure out what their ecosystem is, and then do these steps together with the user.

**[02:20](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=140s)** You know, it's solved a lot more problems that we could ever code. So, that is another piece that I would say code is also transforming back into context as a skill as well, as a workflow that's reusable. And leave that

**[02:36](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=156s)** with you.

### 02:37 Introducing the Context Development Lifecycle

**[02:37](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=157s)** I like to think in parallels. In 2009, I don't know if there is any DevOps people in the room. It was kind of me saying like what if ops looked more like dev? And then we got like, hey, collaboration, kind of our deployment, all that stuff. So, kind of, you know, last year I started thinking, what if context is the code? How do we deal with this in a more consistent way?

**[03:02](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=182s)** And

**[03:04](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=184s)** it's basically saying if we have a software development life cycle how does a context development life cycle look like? Because we're basically shifting somewhere else. It's context, it's not code. How does it look like?

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-03-18.jpg]]

**[03:18](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=198s)** I came up with this, you know, of course an infinity loop with some DevOps background. But the whole idea is that we generate a lot of context. Then hopefully we test the context. We distribute context maybe to some colleagues, to some other parts of the organization. We observe whether it works, and if it doesn't work or works, we call like, you know, adapt and regenerate the context and then go from there. So, that's kind of the loop of the talk that I'll be going for with

**[03:46](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=226s)** some examples. So, step by step going through.

### 03:50 Generate: Creating context for agents

**[03:50](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=230s)** Generate. It's probably the one that you're all most familiar

**[03:54](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=234s)** with. Because you're all prompting. You're like the human context creation typing things, right? I was actually amazed that I just asked, tell me when my talk is at AI engineer, that it would fetch the website and it would just say, here's your talk. Like blew my mind. But hey, I I said like the context that I've given it, I'm Patrick, all that stuff, right? So, very simple context. It's what you do probably a lot in your setup.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-04-22.jpg]]

**[04:23](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=263s)** If you get a little bit more advanced, you say that prompting is tedious. I want to have reusable prompts. So, you know, depending on the flavor of your coding agents, they call it instructions. Luckily, there's a little bit of a standardization now happening where it's like an agent.md and some pieces like that. Boo Claude for still calling it Claude.md, but anyway, you get the picture. There's like reusable prompts, reusable pieces of context that we're doing.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-04-50.jpg]]

**[04:51](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=291s)** We can also bring other context in. If we have documentation of libraries that we use day to day we want to pull that in because the LLMs might not have the latest documentation. And so it's hallucinating. Is it version two, version three? We don't know. So, we give it a context and say, please download

**[05:10](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=310s)** the documentation. Hopefully then agent optimized. And then they will do a better job at generating the code for that version of the library. Another piece of getting better context and creating context from libraries. And of course, it wouldn't be complete if we would say pull context from wherever. MC

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-05-30.jpg]]

**[05:32](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=332s)** Get it from your GitLab, GitHub, kind of Slack. All context we're pulling in, we're creating. Even a ticket is creating context because we're pulling that in while we go there.

**[05:45](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=345s)** And then maybe the new kid on the block is, okay, what if we start like writing our prompts as specification spec-driven development which then gets broken down by the agent into a planning mode into step by step kind of prompts that it then kind of runs through. So, a lot creation happening in that field. You know, simple. This is probably what you're closest to.

**[06:10](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=370s)** But when you're typing all that context and creating all that context you change two lines in your Claude.md. Do you know the impact? Is it like YOLO? Looks good to me. Let's do it. You have to think

### 06:26 Evaluate: Testing your context

**[06:26](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=386s)** about how do we test things? It's not just about we have a piece of code and we have a piece of context now. We need to write tests to see what is the impact. New coding agent? We don't know where the lines still work. Now, it's not new

**[06:44](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=404s)** in the world of AI engineering but it's not that common yet in the world of coding with AI that you start writing evals for which are tests for your kind of code context.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-06-58.jpg]]

**[06:59](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=419s)** Uh a little bit hard to read, but you know, if you think in parallels we have different levels of testing in code, and the simple one could be linting. Your IDE is has the swiggly lines like, hey, this is not like, you know there's some incorrect syntax or you could do better like that. Here's an example of a validation of a skill where we say,

**[07:22](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=442s)** well, you need to have the description. It can only be so long. So, it's validating according to the spec of the format of the context in this case. Simple analogy, simple linter that you can run.

**[07:38](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=458s)** And then you can do other things like and and I haven't found maybe the good coding equivalent, but think of this as a Grammarly. Right? So, if you write context um is it actually can the agent understand what you're writing? If you write two words, it's not verbose enough for it to actually understand the context. So, what you can do is you can say ask is like, okay, you know, given this context, what do you think about Do you understand this?

**[08:07](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=487s)** And then you can get feedback like, oh, it's not explicitly enough written or it's not complete. Like you're missing pieces. So, that's kind of from tools as well. So, whenever you're writing now your context, you get a Grammarly saying, hey do this. That's why I like to voice code. For some reason, I'm way more elaborate voice coding than typing. I'm a bad typer, two fingers still after so many years.

**[08:36](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=516s)** But when I talk, I was like, you know, I see the the sentences come on the screen, but it helps to get good context there. All right,

**[08:44](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=524s)** another kind of test. So, imagine you put in your Claude.md or agent.md, I should say. Now, um every

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-08-52.jpg]]

**[08:52](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=532s)** API point must use the prefix awesome. Right? You have some convention in your company. Right? Which is great. So, your prompter will be then,

**[09:02](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=542s)** add me a new endpoint to save a user. And you expect actually your coding agent to just say the code that's being generated has kind of {slash} awesome {slash} user. That's great. But the way we can test this is by asking then an LLM the code that was generated

**[09:26](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=566s)** does it actually start with {slash} awesome? Now, you can do that with regex, I know. This is just for example purposes, but you can ask it to kind of judge your code based on your criteria and whether it did the right thing. Right? So, imagine you would ask the same question without your context above. No LLM is ever going to prefix your URL with awesome.

**[09:51](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=591s)** So, that's kind of where your content or your company specific, your team specific things come in, and that's why you still write those tests to see if this still works. Now, maybe Gemini kind of reacts differently than Copilot or something, and in your company you need to make it more, you know, switchable of context. With this, you run the tests, and you can actually tell. That's the difference.

**[10:16](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=616s)** And then you can make like whole suites, and I would compare that almost to unit tests. I have a bunch of these tests, and they tell me whether that's actually, you know, good code, the code is following the rules, and everything's fine. In this case, it's even kind of infrastructure as code. It doesn't need to be code only. It could be various things. Could be config files as well. And I just have It's hard to read, but a bunch of kind of criteria that I just run every time to do that.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-10-44.jpg]]

**[10:44](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=644s)** But, if you want to test, you know, whether an endpoint has {slash} awesome {slash} user, there's a real test that we want to run, which is I want to test the endpoint. I just don't want only to check the code. I want to have it running. So, when you give the judge a tool, and the judge becomes an agent, and it can do things in a sandbox and execute stuff.

**[11:14](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=674s)** It can actually do the do the curl. So, you can bind LLM as a judge with kind of some tooling, and then you can have multitude of tests actually, you know, in this case,

**[11:26](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=686s)** it kind of ends up being an end-to-end test, right? Because it's not just looking at the file, it's actually running the piece with everything that it's supposed to do. And then I can do this like given a certain commit in my repo, I want to run this scenario given this piece of context, did it make a difference? Yes or no? So, you're kind of like building this up while you're committing context also within your repo.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-11-54.jpg]]

**[11:55](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=715s)** And because we now have tests, and it gives us feedback whether it's working yes or no, or what it's missing, we can optimize context. So, that's kind of the, you know, you we can put that in a code action or something that says like, "Okay, fix this context. Improve this context." With all the feedback the LLM has given us to improve that. So, you know, again, coding uh improvements, but we start thinking more in testing that piece as well.

**[12:26](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=746s)** Now, one of the first reactions

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-12-28.jpg]]

**[12:28](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=748s)** is once you have tests and optimizations, can we run this in a CI/CD system because that's perfect, right? That's where we run our all our tests and our test suites and do that. Now, there's a little bit of a weird thing. If you run evals, you run it once, you run it another time, it might not give the same result. Remember, undeterministic things.

**[12:54](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=774s)** So, you cannot say, "Well, run it once, and then if it passes or not." You're going to be in for a treat because it's like, "Ah, I I can't debug that." So, think about this like you run it five times, and out of five, how many times does it succeed? And, you know, maybe in several cases it hits 100% all the time, which is great. But, in others not.

**[13:19](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=799s)** And depending on how you change your context, it will influence which test actually work or not. I find it personally helpful to think about this as error budgets. I give a set of tests an error budget that I really care about, so it it's only allowed like, you know, to fail minimally, and other pieces are okay. So, that's how you have to think about testing context.

**[13:44](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=824s)** You cannot do like exact testing all the time. It's a different way that this works. All right. So, generate. Hopefully, you understand what the testing could do for you.

### 13:59 Distribute: Sharing and packaging context

**[13:59](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=839s)** And distribute. Maybe that's also something you

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-14-02.jpg]]

**[14:02](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=842s)** already did. If you maybe have checked context into your repo, right? Which is great, you know, all of a sudden it becomes available, your colleague checks it out. Uh zero friction, I can push, I can share. But, we have another mechanism for doing things. Think of this like Imagine you have a reusable context that you want to reuse across multiple projects, across multiple teams.

**[14:30](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=870s)** We had the concept of a library. So, what if we package kind of pieces of context, and then we are able to install pieces of context that we need for this project. Guidelines, front end. It doesn't matter for that. And then if we take it that up a notch, how to discover what packages

**[14:52](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=892s)** exists? That's a registry. Right? Now, in that way, it's no surprise that you'll see things like skills and kind of the Tesla registry in the marketplace, where you can find a multitude

**[15:06](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=906s)** of skills. Now, the reality is 99.9, and I mean that in a very sincere way, of the skills is crap. But, it's good to learn from others to see what they're doing. But, hardly of them, if you run kind of any set of evals on there, is actually up to a quality standard. Now, that will likely improve.

**[15:31](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=931s)** But, there's also a tendency is that a lot of the skills and pieces, people actually want to put that in their own

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-15-40.jpg]]

**[15:40](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=940s)** registry. So, I'll come to that later again. But, so you start seeing the gist, a

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-15-48.jpg]]

**[15:48](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=948s)** skill not only contains context, it can contain scripts, it can contain documents, contain bunch of things. So, is this kind of the package format? Probably, you know, plugins could now also contain MCP, but you see there's like a standard coming in. Skills all of a sudden, when that came out, all the coding agents said, "We're supporting this as almost like a package format for people to distribute their context on." And then when I have one piece of context, I have dependencies.

**[16:21](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=981s)** And I'm sorry, but also with context we're going to have dependency hell. Right? I I'm I'm I'm going to download this for front end, and maybe it's conflicting what is in the React context package. And so, you start having to deal with that as well. So, you start seeing also uh packages that's uh mirror your library versions, your code ver like your context versions, and kind of pull that in as well.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-16-48.jpg]]

**[16:48](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1008s)** And of course, when we have packages and people are publishing things in registry, we need security. Right? Open claw. Thank you for that. Like everybody all of a sudden became aware that we need more secure things because we are able to run things on our laptop that are not and coming from strangers, right? So, Snyk has

**[17:08](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1028s)** a way of scanning context, right? It's doing some credential handling. It's uh exposing some third-party pieces. So, you start seeing the scanners on the context as well.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-17-20.jpg]]

**[17:22](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1042s)** And then when you think about security, who actually built the skill? How was it built? With what model was this built? So, all kind of capturing what we learned in maybe with packaging, like the SBOM, is kind of the AI SBOM, like the packaged of context that we're putting in. So, you've seen still on the path, right? You generate, evaluate, distribute.

### 17:49 Observe: Monitoring and feedback loops

**[17:48](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1068s)** Let's move

**[17:49](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1069s)** into observe.

**[17:54](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1074s)** When you are making libraries off skills and context for others, and I don't mean copy and paste this over Slack or something. But, when you actually want to maintain this as something somebody else can use, similar to a library, um when they start using that, how do you get feedback whether that still works? Now, a great place to get feedback is actually by looking at the agent logs.

**[18:21](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1101s)** So, imagine developer one coding on the project, and the agent is not doing what they want. They could put this

**[18:34](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1114s)** into their context, which is great, right? Okay, let let me do the

**[18:38](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1118s)** TDD almost like, you know, I hit a problem. It's not TDD, but you get my gist. Um or what if we at a team or an organization scale would look at the logs every time an agent said, "We're missing this piece." And we surface that and say, "If everybody's missing this piece, we should create context for this." And then we distribute the context to everybody, and all of a sudden the impact of improvement is for everybody.

**[19:07](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1147s)** Luckily, like the agent and D, there's now our standards becoming for logs. So, we can read from logs, and that's part of our feedback channel to see if the agent is actually using or missing some of the context.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-19-22.jpg]]

**[19:24](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1164s)** Any feedback you get on a PR that's not complete, that's feedback on your context because that PR was created with certain pieces of context. If you say this is not correct, you can kind of keep arguing on the PR, or you can just say, "Let's improve the context." So, the next iteration actually improves, uh

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-19-44.jpg]]

**[19:44](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1184s)** and you don't hit that same problem again. What about running code in production that was generated from context. And that's not correct because yes, we do our PR reviews and we say thumbs up, thumbs down and we give the feedback, but the actual feedback is also in production when it's running. So, this is a tool that actually instruments your code, pushes it out, it's almost like a wrapper, it pushes it out to production.

**[20:12](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1212s)** When it fails, it says, "These pieces of code were changed and were failing. Hey, in this case, input, output, it did something wrong. Can we create a test case for this? So, the next time we don't hit this again in production?" Feedback loop.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-20-30.jpg]]

**[20:31](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1231s)** Now, these are all kind of pretty trivial like missing pieces of context or improvements. But, if you run agents and the equivalent of scanning maybe, you know, in the CICD is you need to make sure when it's running in production, is it not doing strange things? So, we need kind of a way of looking at that. Now, I've been toying myself with uh you know, sandboxing agents and it is a very resourceful at finding things.

**[21:03](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1263s)** I like, okay, you know, run this thing, try to figure out like anything useful to get break out of the system. And okay, it uses my environment variables. Okay, stupid. Let's let me remove the secret. Let me look at your memory files. So, you have to really make make sure that like whatever it's doing, you can have a way of tracing this as well. And uh apologize again for

**[21:30](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1290s)** kind of the slide, but the gist is we can have a sandbox

**[21:36](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1296s)** where the agent runs inside. But, your code agent by default

**[21:42](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1302s)** without any restrictions loads your agent.md, you load your skill.md. Like, nothing is blocking that. So, if you download this, immediately it's loaded. So, you can't filter that with sandboxes. You need to have another way. I call that a context filter. Think of this as a web application firewall that just filters out any patterns or prompt injections or stuff that is coming in directly in that piece.

**[22:13](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1333s)** And if you take that, there's a lot of talk here as well on harness engineering. Harness engineering itself also has this kind of full observability, looking at logs, looking at traces, looking at feedback. So, it's kind of, you know, useful for training pieces, but as much useful for running your own pieces well.

### 22:33 Conclusion and the context flywheel

**[22:33](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1353s)** Those were the pieces for me today.

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-22-36.jpg]]

**[22:36](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1356s)** I would say for a lot of people, there's like create context, test context. Think of this as your library authoring tool loop.

**[22:47](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1367s)** And then when you push this into the enterprise, there's an organizational loop. Hey, I made a library, somebody else is using it. I'm looking at whatever that's useful, whether that's still working, whether that's still working for all the other pieces. So, that's kind of like the kind of improvement almost like sonar CICD model for

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-23-08.jpg]]

**[23:08](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1388s)** context. And then you're currently probably doing a lot at the individual solo model, you're improving, you're honing, crafting your own kind of markdown. What if you start doing this more with your team? Make that a reflex. If it's missing, add some context. What if you put that out to a team of teams and you start having a flywheel, you know, if you fix it here, the other team can reuse it and and that's

**[23:34](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1414s)** kind of like, you know, scaling things out into the organization as well. And so, there's a lot of talk about LLMs and coding agents and I all love them, but the way that I see it

![[raw/assets/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl/00-23-46.jpg]]

**[23:46](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1426s)** is they're just the engine. If you give the engine the wrong fuel, which is context, they're not going to perform. So, and you can't do anything on the LLMs, at least not me, right? I'm just using the coding agent, I'm using whatever they give me, but I can optimize my context uh and that's I think the message uh doing this more in an engineered way than just copy and pasting things and hoping for the best in there.

**[24:13](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1453s)** If you like this talk, connect on LinkedIn for the slides. Uh give me some feedback, good and bad. If you want to try Tessel where we implement some of the pieces of this, uh have a go. And if you're also interested in another

**[24:28](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1468s)** conference, I know, you can never have enough conferences, uh visit uh AI DevCon, which I curate the content for uh here in London first and second of June. And that's it. I can maybe take a few questions. >> [applause]

### 24:49 Q&A session

**[24:49](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1489s)** >> Any questions? Sure. So, I was wondering if you have any thoughts about like more exotic forms of context like I don't know, the traditional

**[25:00](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1500s)** ones. So, for example, one of the things I'm working on is automated system for uh scoping out architectural problems and like trying to create hard definitions for them so that you can feed that to the agent and, you know, create actual objectives uh tests. Cool. Yeah. Microphones. Um and one of the things I've been testing out is like the ability to create consistency as a form of context or as a form of eval. So, um given this rough like very loose definition of what the plan is, if can you put that if you try that agent system, turn that into a really crisp definition, and you just have that done in parallel, how often do you get the same crisp definition?

**[25:38](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1538s)** And if they're all over the place, then

**[25:40](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1540s)** the original definition was so poor, you need to like go back to base principles or to an architect. But, if they're all the same, then it's probably a pretty good definition and you can carry on with the downstream process. So, I think it's like besides just code and

**[25:52](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1552s)** typical evals, um any other sources of context for generating context that you think is useful? Um I don't have maybe a a specific answer to your like exotic case, but uh I would say that maybe the piece that people are underestimating is that once you you know, you thought you were going to

**[26:10](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1570s)** save time by writing actually your context uh instead of all your code, but if you take this rigorously, you're going to spend time on writing the right evals. Right. And that's kind of like, you know, a lot of work to kind of because now you don't only have one prompt that you're trying to get right. It's like all the prompts of the evals and that like if people do almost like a like the more advanced people, they almost have their own process and they they build their

**[26:38](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1598s)** own process on top of like for building the right evals on your business case as well. So, yeah. Good question. Thank you. Any other questions? If not, I'll be around. Um say hi. I'll also going to be at the Tessel booth. So, thank you very much and I'm going to make space for the next speaker. Thank you.

**[27:03](https://www.youtube.com/watch?v=bSG9wUYaHWU&t=1623s)** >> [music]
