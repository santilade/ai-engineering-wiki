---
title: "How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic"
url: https://www.youtube.com/watch?v=TvsF67C2F54
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-24
captured: 2026-12-31
duration: 22:29
language: en
transcript_source: auto-captions
frames: 43
frames_dir: raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Jarred Sumner, creator of Bun, recently merged a PR of several million lines that adds an ahead-of-time compiler to Bun, the runtime behind Claude Code. It went through five rewrites in about a month, and the result uses about 4x less memory and starts about 2x faster. He explains why the team made JavaScript faster instead of rewriting Claude Code in Rust, why tests that predate the project are what make agent-written code trustworthy, and what he actually does all day while 140 agents write code.
>
> Speaker info:
> - https://x.com/jarredsumner
> - https://bun.sh
>
> Timestamps:
> 0:00 - A multi-million-line PR for Bun
> 1:42 - Five rewrites in a month
> 2:27 - Testing decides the approach
> 3:57 - Why not rewrite Claude Code in Rust
> 4:42 - 4x less memory, 2x faster startup
> 6:12 - Types as predictions
> 6:57 - Tests that predate the project
> 8:27 - Three versions that must agree
> 9:12 - Write in batches, then fix
> 10:46 - When the code was slop
> 12:21 - 140 agents at once
> 13:06 - Build times and the fifth rewrite
> 15:21 - Long-lived subagents
> 16:51 - Hourly scorecards and fuzzing
> 19:06 - What you actually do all day
> 20:36 - Lessons for large agent projects
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/TvsF67C2F54-ship-millions-lines-agent-written-code
>
> ---

## Chapters

- 00:00 A multi-million-line PR for Bun
- 01:42 Five rewrites in a month
- 02:27 Testing decides the approach
- 03:57 Why not rewrite Claude Code in Rust
- 04:42 4x less memory, 2x faster startup
- 06:12 Types as predictions
- 06:57 Tests that predate the project
- 08:27 Three versions that must agree
- 09:12 Write in batches, then fix
- 10:46 When the code was slop
- 12:21 140 agents at once
- 13:06 Build times and the fifth rewrite
- 15:21 Long-lived subagents
- 16:51 Hourly scorecards and fuzzing
- 19:06 What you actually do all day
- 20:36 Lessons for large agent projects

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 A multi-million-line PR for Bun

**[00:01](https://www.youtube.com/watch?v=TvsF67C2F54&t=1s)** [music] Hello everyone. My name is Jared. Uh I'm the creator of Bun uh and I work at Anthropic. Um uh Bun is the JavaScript runtime that powers Cloud code. And

**[00:26](https://www.youtube.com/watch?v=TvsF67C2F54&t=26s)** recently I merged a several million line of code PR um to add an ahead of time compiler uh to to Bun which is uh basically the idea is uh instead of paying the cost of a JIT at runtime, you can uh uh you can compile all the code ahead of time.

**[00:48](https://www.youtube.com/watch?v=TvsF67C2F54&t=48s)** Um and it's it's like a really big project. Um over the summer I uh rewrote Bun in Rust. Um uh and this is a project on a larger scale. This ahead of time compiler is like a larger project than that. Um and I think one of the challenges right now with large projects is like how do you actually confidently ship a like millions of lines of code written by agents.

**[01:19](https://www.youtube.com/watch?v=TvsF67C2F54&t=79s)** Um so that's what I'm going to talk about.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-01-22.jpg]]

**[01:23](https://www.youtube.com/watch?v=TvsF67C2F54&t=83s)** This was like the opening prompt after some discussion with it was like basically uh we need to make Cloud code use a lot less memory and uh and faster and we can modify either WebKit or Bun. Um Bun uses JavaScript Core which is WebKit

### 01:42 Five rewrites in a month

**[01:42](https://www.youtube.com/watch?v=TvsF67C2F54&t=102s)** um under the hood. Uh and it's been a little bit over a month. Um

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-01-48.jpg]]

**[01:49](https://www.youtube.com/watch?v=TvsF67C2F54&t=109s)** uh uh this is this compiler has gone through five rewrites. Um you can see the like the first couple ones like pretty short. And then I like almost shipped the blue one. Uh and then I was like, this is building way too long. Like it's taking way too long to compile the code. So we wrote it again. Uh and this next one is shipping next week.

**[02:18](https://www.youtube.com/watch?v=TvsF67C2F54&t=138s)** Uh this is kind of the the way I think about a project like this is like you're really constrained by how

### 02:27 Testing decides the approach

**[02:27](https://www.youtube.com/watch?v=TvsF67C2F54&t=147s)** you test that the code works. Um so that's like even more important than what you're specifically like like the approach you go with for how to build it is entirely driven by how do you verify that it actually is going to like work and not be buggy and that you can trust it.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-02-42.jpg]]

**[02:42](https://www.youtube.com/watch?v=TvsF67C2F54&t=162s)** Um and so just a little more background on like like why this particular project, why the ahead of time compiler? And it's because uh for a typical JavaScript based application roughly half of like the the CPU time is just spent compiling code on demand. Um and so a lot of the general like thing you've seen in a lot of applications where people are rewriting their code bases in in a language like Rust or sometimes Go um it's like when coming from JavaScript, it's because uh like there it's really the the combination of the JIT and that it's a single threaded application.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-03-26.jpg]]

**[03:25](https://www.youtube.com/watch?v=TvsF67C2F54&t=205s)** Um

**[03:27](https://www.youtube.com/watch?v=TvsF67C2F54&t=207s)** so that's sort of the difference between a JIT and AOT is that uh you compile before, whereas with a JIT you compile as you go along.

**[03:38](https://www.youtube.com/watch?v=TvsF67C2F54&t=218s)** This is particularly important for something like Cloud Code where when using like the Cloud Code like iOS app where the CPU time is a lot uh if you're if you have to have every session of Cloud Code also compiling.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-03-54.jpg]]

**[03:55](https://www.youtube.com/watch?v=TvsF67C2F54&t=235s)** Um

### 03:57 Why not rewrite Claude Code in Rust

**[03:57](https://www.youtube.com/watch?v=TvsF67C2F54&t=237s)** so we talked a lot about like like should we rewrite Cloud Code in Rust? Um, because the Bun team us re- rewrote Bun in Rust, so like we're pretty good at rewrites.

**[04:10](https://www.youtube.com/watch?v=TvsF67C2F54&t=250s)** Um, uh, and we decided not to.

**[04:16](https://www.youtube.com/watch?v=TvsF67C2F54&t=256s)** Um, and the the reason why is because like for in Bun's case it's actually like pretty easy to do. Like Bun is an easy project to do a Rust rewrite because the tests were written in a language

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-04-28.jpg]]

**[04:28](https://www.youtube.com/watch?v=TvsF67C2F54&t=268s)** that's independent of the one it runs in. So because all the tests were written in TypeScript, um, we could run the tests on both the Zig version and the Rust version.

**[04:38](https://www.youtube.com/watch?v=TvsF67C2F54&t=278s)** Whereas for Cloud Code, uh, we

### 04:42 4x less memory, 2x faster startup

**[04:42](https://www.youtube.com/watch?v=TvsF67C2F54&t=282s)** like Cloud Code's tests are written in TypeScript. So we would have to port Cloud Code's test suite. And as soon as you're like rewriting the tests, then you can't really trust the tests anymore. Um, so that seemed like it'd be too risky.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-04-58.jpg]]

**[04:59](https://www.youtube.com/watch?v=TvsF67C2F54&t=299s)** So instead, what if we just make JavaScript faster so we don't have to rewrite it in Rust?

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-05-06.jpg]]

**[05:07](https://www.youtube.com/watch?v=TvsF67C2F54&t=307s)** Um, this was another prompt a little bit later. Um, uh, and the result

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-05-18.jpg]]

**[05:18](https://www.youtube.com/watch?v=TvsF67C2F54&t=318s)** is that it actually did uh have JavaScript's memory like the memory usage uh it uses about 4x less memory. Um, uh, it starts about two times faster. Um, uh, and we we're dogfooding this internally and it'll be external soon.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-05-40.jpg]]

**[05:40](https://www.youtube.com/watch?v=TvsF67C2F54&t=340s)** Um, some more benchmarks uh and then I'll also go into more detail about how we actually did this. Um, so like it's it's possible that if an interesting thing is like uh like TypeScript 7 re rewrote their code by by hand um from uh JavaScript / TypeScript to to Go and uh the single-threaded version uh with it you when compiled via Bun compile is now faster than the single-threaded TypeScript Go port.

### 06:12 Types as predictions

**[06:13](https://www.youtube.com/watch?v=TvsF67C2F54&t=373s)** Um and we will add threads also to the ahead-of-time compiled version of Bun, but we haven't done that yet.

**[06:22](https://www.youtube.com/watch?v=TvsF67C2F54&t=382s)** So there is a PR. Um and so a little bit about like the actual ahead-of-time compiler um uh TypeScript is not type TypeScript types are don't necessarily need to be correct. So it treats types as predictions uh instead of like trusting them.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-06-42.jpg]]

**[06:43](https://www.youtube.com/watch?v=TvsF67C2F54&t=403s)** Um and this kind of problem works really well for models because uh they're just really good at writing compilers. Um so so uh uh this is sort of like

### 06:57 Tests that predate the project

**[06:57](https://www.youtube.com/watch?v=TvsF67C2F54&t=417s)** more about like how you how uh like should we like how we were thinking about this

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-07-04.jpg]]

**[07:04](https://www.youtube.com/watch?v=TvsF67C2F54&t=424s)** decision. Um and a b a big thing here is like there's so many tests you can run when you're when it's like uh in ahead of time like like for something like this because we don't need to write any tests pretty much ourselves. Like we actually do write a lot of tests, but uh we can largely trust that the tests that predate the project work. Um and this was the same thing with the the Bun Rust rewrite where we had Bun's existing test we we could run.

**[07:31](https://www.youtube.com/watch?v=TvsF67C2F54&t=451s)** And now with the compiler uh we have Bun's existing test suite plus WebKit's tests plus test 262 plus Cloudflare Codes tests.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-07-40.jpg]]

**[07:41](https://www.youtube.com/watch?v=TvsF67C2F54&t=461s)** Um and then we also made it so that way Bun itself the Bun's own test runner could be run in the AOT mode.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-07-48.jpg]]

**[07:50](https://www.youtube.com/watch?v=TvsF67C2F54&t=470s)** Uh and like the we have one breaking change with or really it's two breaking changes with the ahead-of-time compiler and that's pretty much why these particular tests are failing. Um but the and the the two breaking changes are actually like, mostly security things, um, to prevent prototype pollution attacks, but they also end up benefiting for performance.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-08-16.jpg]]

**[08:16](https://www.youtube.com/watch?v=TvsF67C2F54&t=496s)** Um, so like what makes this particular kind of problem pretty good for agents is like uh, you run it with you can run all three versions of an application,

### 08:27 Three versions that must agree

**[08:27](https://www.youtube.com/watch?v=TvsF67C2F54&t=507s)** one with a JIT, one with ahead of time compiled, and one also without the types. And as long as the three of them uh, behave the same, then you know that it works at least for that specific application. But then

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-08-40.jpg]]

**[08:40](https://www.youtube.com/watch?v=TvsF67C2F54&t=520s)** you can take that kind of problem and fuzz it a lot. Um, uh, and just have Claude like turn out code generators to like fuzz different patterns. Um,

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-08-54.jpg]]

**[08:54](https://www.youtube.com/watch?v=TvsF67C2F54&t=534s)** and you can catch a lot of bugs that way. Um, uh, this is a very large project. This is the biggest I think I've worked on uh, in terms of like code volume. Um, most of this is tests, um, and also because we

### 09:12 Write in batches, then fix

**[09:12](https://www.youtube.com/watch?v=TvsF67C2F54&t=552s)** rewrote it five times. Um, when you're like doing this kind of project, what how I think about it is like you have like batches of like okay, we need to write a lot of code at once and then after that initial batch, then it's okay, let's have let's like fix everything, make sure it compiles, make sure it passes a bunch of tests, um, and make sure it like really truly works.

**[09:37](https://www.youtube.com/watch?v=TvsF67C2F54&t=577s)** Um, and the actual logistics of that are like when you're in the big batch kind of project stage, then uh, you don't want to run builds. You want to run one build because otherwise you're going to spend all your time compiling and like waiting for build errors and it's going to like not be a good use of anyone's time. Uh, and then separately uh, for like longer running like once you have

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-10-04.jpg]]

**[10:04](https://www.youtube.com/watch?v=TvsF67C2F54&t=604s)** once you've written all the code uh, you want to uh, have it like have lots of individual agents. Um, this is like a little bit of the timeline um, of this project. Uh,

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-10-22.jpg]]

**[10:23](https://www.youtube.com/watch?v=TvsF67C2F54&t=623s)** the first one was not very good. Uh, like Cloud Code was a gigabyte um, which is terrible. Uh, uh, and like this used as much as possible from JavaScript Core's existing code. Um, so it was like

**[10:42](https://www.youtube.com/watch?v=TvsF67C2F54&t=642s)** basically the ceiling was what is is like at only

### 10:46 When the code was slop

**[10:46](https://www.youtube.com/watch?v=TvsF67C2F54&t=646s)** as good as like what it could be from

**[10:48](https://www.youtube.com/watch?v=TvsF67C2F54&t=648s)** that. Um, uh, so then a little bit after this we added a TypeScript type checker into Bun itself.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-10-56.jpg]]

**[10:56](https://www.youtube.com/watch?v=TvsF67C2F54&t=656s)** Um, these were prompts uh, uh, and so we added Bun Check and then we're like hey Claude, please use

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-11-06.jpg]]

**[11:06](https://www.youtube.com/watch?v=TvsF67C2F54&t=666s)** Bun Check. Um, uh, and then after that startup time got two times faster and uh, in Cloud Code and uh, started using about 3x less memory.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-11-20.jpg]]

**[11:22](https://www.youtube.com/watch?v=TvsF67C2F54&t=682s)** But the code was slop. Uh, and like like this is not good. It should never it basically this meant that any object that accessed a property called archive it would then assume that the Bun.archive API was potentially used. Um, and I looked at this and I was like we cannot ship this. This is not good. Um, so then

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-11-46.jpg]]

**[11:46](https://www.youtube.com/watch?v=TvsF67C2F54&t=706s)** uh, uh,

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-11-52.jpg]]

**[11:54](https://www.youtube.com/watch?v=TvsF67C2F54&t=714s)** this is like yeah and then this is another thing too is like it just like to like when you're doing like a large planning like when you're trying to like have it do a bunch of design docs and stuff it just loves writing Markdown docs and it doesn't make sense because who's going to like 1,500 markdown files is just not reasonable. Uh

### 12:21 140 agents at once

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-12-22.jpg]]

**[12:22](https://www.youtube.com/watch?v=TvsF67C2F54&t=742s)** uh So for this it was like this was like I think the third compiler version, maybe it was the fourth. No, this was the third. Um uh it to like just to kind of fast get it all out 140 agents at the same time, write all the code all at the same time, then get Cloud Code to run. Um uh

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-12-50.jpg]]

**[12:51](https://www.youtube.com/watch?v=TvsF67C2F54&t=771s)** and then uh this is the fourth one um and this one the code was not slow um pretty good um with like basically the same performance as before. However,

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-13-04.jpg]]

**[13:05](https://www.youtube.com/watch?v=TvsF67C2F54&t=785s)** the compilation time was

### 13:06 Build times and the fifth rewrite

**[13:06](https://www.youtube.com/watch?v=TvsF67C2F54&t=786s)** way too slow cuz people coming from like a JavaScript background don't expect any compilation time. Um uh so 50 seconds for like Cloud Code is like a pretty large codebase, but this meant that like other projects would take like single digit seconds and people don't want to wait that long. Um so

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-13-30.jpg]]

**[13:30](https://www.youtube.com/watch?v=TvsF67C2F54&t=810s)** uh we're going to rewrite it again um and and uh cuz in in older versions of this compiler it was taking like 10 to 20 seconds. Uh and then Cloud does this thing where like it'll try to like size up everything to judge whether or not it's worth working on, but it's really easy to convince yourself that like your measurements are good um when they're not good.

**[13:58](https://www.youtube.com/watch?v=TvsF67C2F54&t=838s)** Uh uh and like part of it was also like why is this 900,000 lines of code this should be a lot like smaller. Um

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-14-12.jpg]]

**[14:13](https://www.youtube.com/watch?v=TvsF67C2F54&t=853s)** uh so then we did it one more time. And the code was good. And the build time was under 20 seconds.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-14-28.jpg]]

**[14:32](https://www.youtube.com/watch?v=TvsF67C2F54&t=872s)** It's possible that we end up with a sixth time sometime later, but the fifth one is like very shippable and I've worked on this for enough time that it's like time to ship it.

**[14:44](https://www.youtube.com/watch?v=TvsF67C2F54&t=884s)** A lot of this was like just like hey Claude, try this idea and then see what happens and then it would like size up the idea. And I think this is like still kind of not right. Like I think a lot of this are like things that we should try again and not let it like kind of what I said earlier about like sizing up the the impact of a change is like it's really easy to under or to like size it up incorrectly and then talk yourself out of it.

**[15:17](https://www.youtube.com/watch?v=TvsF67C2F54&t=917s)** So I think this probably needs to be revisited more.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-15-20.jpg]]

### 15:21 Long-lived subagents

**[15:22](https://www.youtube.com/watch?v=TvsF67C2F54&t=922s)** My old approach, particularly with like the the Bun runtime, was very much leaning on like Claude code workflows to do things. And pretty much now with the most recent models, I mostly just rely on sub agents that are like very long lived. Except for that initial part where you're like writing all the code all at once. And this with the sub agents it works pretty well because they keep all the context of the relevant code in their head or like in the context window.

**[15:58](https://www.youtube.com/watch?v=TvsF67C2F54&t=958s)** And that's like less wasteful. And like they can just keep going.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-16-08.jpg]]

**[16:10](https://www.youtube.com/watch?v=TvsF67C2F54&t=970s)** Here's a little more about like how the different parts of the compiler works. Generally it's like there's if we can confidently prove that the value is like the types are the same, that they're monomorphic, then it can become a field access. Otherwise, it has to check every single time. Uh and it has like some inline caching, but not like a lot. Um

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-16-36.jpg]]

**[16:37](https://www.youtube.com/watch?v=TvsF67C2F54&t=997s)** uh as for the project of this size, you really do need to it's kind of hard to follow sometimes like what everything what everything's happening. So uh I leaned a lot on like just having an hourly update

### 16:51 Hourly scorecards and fuzzing

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-16-52.jpg]]

**[16:52](https://www.youtube.com/watch?v=TvsF67C2F54&t=1012s)** um and where it would post a scorecard comparing a bunch of metrics that we were prioritizing. Um usually though when it was posting in Slack, it would show like a previous and this version, so that way it was easy to see if numbers went up or down. Um but it's like not helpful in a slide cuz the previous one is just the JIT. Um

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-17-16.jpg]]

**[17:19](https://www.youtube.com/watch?v=TvsF67C2F54&t=1039s)** the the important thing is like none of these tests for the most part are things that are like made up. Um uh they're things that like pre predated the project so that way we know that like the agent couldn't have messed with it.

**[17:36](https://www.youtube.com/watch?v=TvsF67C2F54&t=1056s)** V8 Zilly is like a JavaScript engine fuzzer that V8 uses. Um so uh and we were already using that

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-17-44.jpg]]

**[17:44](https://www.youtube.com/watch?v=TvsF67C2F54&t=1064s)** in one, but we also extended it to have uh to like test for TypeScript types um as well. Um uh and it's also important to check that the tests actually catch things because it's really easy to fool yourself that it's finding bugs when it 's not finding bugs.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-18-06.jpg]]

**[18:07](https://www.youtube.com/watch?v=TvsF67C2F54&t=1087s)** Some more numbers uh on the ahead of time compiler. Um it generally for most projects outperforms the JIT. Um not always. The you can see in the uglify JS And that's basically if it has to use the interpreter a lot. So if there's a lot of like eval or a new function, um then it's not faster. Um but most applications don't do that.

**[18:32](https://www.youtube.com/watch?v=TvsF67C2F54&t=1112s)** Uh and it's like it's like a make it like it's as close as possible as you can get to like a one liner to like make an application run faster. Um this is not 100% true cuz as you can see uglify JS and there are other cases as well. Um but it is often true.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-18-56.jpg]]

**[18:56](https://www.youtube.com/watch?v=TvsF67C2F54&t=1136s)** So like yeah the the other thing is object prototype. Uh this is like a a rare edge case but basically there's a lot of security vulnerabilities in

### 19:06 What you actually do all day

**[19:06](https://www.youtube.com/watch?v=TvsF67C2F54&t=1146s)** JavaScript applications called like prototype pollution. And this usually works by assigning properties onto object dot prototype. Um and the compiler bans that.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-19-18.jpg]]

**[19:18](https://www.youtube.com/watch?v=TvsF67C2F54&t=1158s)** So like for a large project like this what do you actually do all day? These are like the top messages that I sent saying continue a lot. Um uh also like my laptop kept dying. Um uh

**[19:38](https://www.youtube.com/watch?v=TvsF67C2F54&t=1178s)** and then like but like more concretely what you actually do is like a bunch of leading questions like why are we doing this? Uh can we do this? Also I end up saying like can you do this faster or like what's taking so long? Cuz it kind of like talks itself into making up rules. Um uh

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-20-02.jpg]]

**[20:03](https://www.youtube.com/watch?v=TvsF67C2F54&t=1203s)** and also it tends to not be uh it tends to like underestimate what it can do. Um so I often end up saying things like this to Claude to to get it to like uh try harder. And the

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-20-24.jpg]]

**[20:24](https://www.youtube.com/watch?v=TvsF67C2F54&t=1224s)** result is that uh JetStream three, which is one of the main benchmarks that JavaScript engines use, um uh the Bun outperforms both

### 20:36 Lessons for large agent projects

**[20:36](https://www.youtube.com/watch?v=TvsF67C2F54&t=1236s)** JavaScript Core's JIT and Node Node.js in like V8 JIT um in most of them. Uh

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-20-48.jpg]]

**[20:49](https://www.youtube.com/watch?v=TvsF67C2F54&t=1249s)** and the whole time like it's been using Cloud Code to like build the Bun compile, like to build Bun compile itself, and then using the build of Cloud Code that was compiled with Bun compile. Um uh

**[21:05](https://www.youtube.com/watch?v=TvsF67C2F54&t=1265s)** so sort of how I think about this is like like the testability thing is super important when you're working on a large project with Cloud uh and to make sure that the tests actually test things. Um and if you're not actively re-measuring, then it's going to like get worse cuz it's just if there's so much stuff going on, it's really easy to lose track. Um uh and like it's easier for large projects like this that haven't shipped yet to uh rewrite than it is to refactor.

**[21:41](https://www.youtube.com/watch?v=TvsF67C2F54&t=1301s)** Um and if you don't act ambitiously, then the models will like start having like 0.1% improvements instead of like 10% improvements. So you kind of have to constantly nudge it to like hey, you can do really cool things if you try harder.

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-22-00.jpg]]

**[22:02](https://www.youtube.com/watch?v=TvsF67C2F54&t=1322s)** Uh you can try this now if you want uh by running Bun upgrade dash dash canary if you have Bun installed. Um and then just Bun compile. Thanks everyone.

