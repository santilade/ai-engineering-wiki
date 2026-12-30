---
title: "Building ambitious software — Jonathan Kelley, Dioxus Labs & Cognition"
url: https://www.youtube.com/watch?v=H7vFrcNWXzs
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-11
captured: 2026-12-30
duration: 19:14
language: en
transcript_source: auto-captions
frames: 13
frames_dir: raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn
marks: 0
line: software-factories
generator: video2raw
---

## Description

> The Dioxus team got excited, maxed out their coding agent subscriptions, and turned out tens of thousands of lines of Rust covering features they had wanted for years. Almost none of it cleared the bar for merging. Those lines sat in draft, and Jonathan Kelley says they are sitting there still. He calls the failure mode becoming a slop cannon. Kelley founded Dioxus Labs five years ago, spending his last undergraduate summer on a cross platform Rust app framework instead of taking an internship, and the project now carries roughly 37,000 GitHub stars and an estimated 200 million cumulative end users across apps from voting software to collision avoidance for satellites. Getting there meant building almost everything from scratch, including a rendering engine with a browser grade CSS engine lifted out of Firefox, and a hot reload engine that patches running native code in place in about 100 milliseconds.
>
> The interesting turn is what changed when the agents got good at Rust. Kelley's team spent five years trying to file down Rust's learning curve, and now treats that curve as a feature, because the agents absorb the borrow checker and the edge cases on the developer's behalf. He is specific about where this pays and where it does not. Deeply integrated Kotlin and Swift build plugins went from years of hand written work to weeks. Release checklists, backports, and documentation accuracy became tractable for a team of three. Tests did not, because agents write tests for any API but rarely the right ones, though they excel at fuzzing harnesses. His verdict: code is cheap now, quality is not, and architecture is where the time goes.
>
> Speaker info:
> - https://www.linkedin.com/in/jonathan-r-kelley
> - https://jonathan-kelley.com
> - https://github.com/dioxuslabs/dioxus
>
> Timestamps:
> 0:00 - Five years ago, a first commit
> 2:49 - Where the project stands now
> 4:35 - Blitz and Subsecond
> 6:15 - The moment agents got good at Rust
> 7:07 - Why a hard language became an advantage
> 10:32 - Agents as patient specialists
> 13:04 - The mundane work worth automating
> 15:37 - Where tests fall short, where fuzzing wins
> 16:28 - Architecture is still an art
> 17:19 - Reading code over writing code
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/H7vFrcNWXzs-building-ambitious-software
>
> ---

## Chapters

- 00:00 Five years ago, a first commit
- 02:49 Where the project stands now
- 04:35 Blitz and Subsecond
- 06:15 The moment agents got good at Rust
- 07:07 Why a hard language became an advantage
- 10:32 Agents as patient specialists
- 13:04 The mundane work worth automating
- 15:37 Where tests fall short, where fuzzing wins
- 16:28 Architecture is still an art
- 17:19 Reading code over writing code

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Five years ago, a first commit

**[00:01](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=12s)** Hello, my name is Jonathan Kelly and today we're going to talk about what it means to build ambitious software in the age of AI.

**[00:22](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=22s)** 5 years ago, I made the first commit ever to a project called

**[00:26](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=26s)** Diosis. I used the last summer I had as an undergraduate and instead of getting an internship at Google or doing research in AI like many of my friends at the time, I spent it exploring an idea I had for a crossplatform app framework written in the Rust programming language. In 2021, Rust was still pretty niche, but the ecosystem was growing, the tooling was improving, and the pitch of native performance, a solid type system, and simple cross compilation really

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-00-56.jpg]]

**[00:56](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=56s)** sold me. It's extremely nerdy.

**[01:00](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=60s)** The idea for Diosis was straightforward. What if we had an crossplatform app framework? Instead of waiting through dozens of tool chains, programming languages, and idees, what if we simply wrote our all of our apps in Rust using HTML and CSS as the markup language? This was back in the day 2021 where React Native was janky, Flutter was too slow, and neither performed well with native APIs.

**[01:27](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=87s)** On the flip, with Rust, we could build native abstractly with no VM, no IPC, no JavaScript. And if we used a little bit of HTML and CSS for the UI and take some inspiration from React for the reactivity, we could reuse vast amounts of web components and web tooling. The goal was an extremely powerful app framework that was still quite familiar to the average developer.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-01-52.jpg]]

**[01:53](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=113s)** Sounds easy, right? Well, as they say, we choose to build an app framework from scratch, not because it's easy, but because we thought it would be easy. In reality, trying to challenge React Native and Flutter is extremely ambitious. In 2021, there were very few off-the-shelf components you could use to build Dioxis. Everything from reactivity to font rendering to hot reloading and application bundling had to be built from scratch.

**[02:20](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=140s)** There's nothing we could use. For us, tasks like building a web browser were just necessary steps along the way. Now

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-02-30.jpg]]

**[02:30](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=150s)** today in 2026, Diosis has achieved and far surpassed its original mission. We support all the features we originally set out to build from crossplatform support to native rendering to Rust hot reload and bundle splitting. We've basically reinvented and improved the entire app

### 02:49 Where the project stands now

**[02:49](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=169s)** development stack. Users can ship a powerful full stack web application in the exact same codebase sharing components as their iOS and Android apps. The Daxis project now has nearly 37,000 stars on GitHub with millions of downloads. Apps built in Dioxis are rolled across the globe with a cumulative estimate of over 200 million end users.

**[03:14](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=194s)** Users have built things like AI assistance, software for voting, data science tools, and even collision avoidance system for satellites in space. We've

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-03-26.jpg]]

**[03:26](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=206s)** put a ton of effort into making Dioxis as userfriendly as possible. Fewer files, build tooling, hot reloading, asset optimization, everything you need to easily ship across all platforms. Because Dioxis apps are written in Rust, they are structurally very simple. You rarely need to drop into platform specific code because all rest projects are alike. It's very easy for developers to dive into a new project.

**[03:51](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=231s)** You can completely skip annoying build system setup. All you need is a main.rs to get started. One of the most ambitious goals we had for ship lightweight but fully featured HTML and CSS rendering engine called Blitz. We extracted the browser grade CSS engine out of Firefox, built our own HTML DOM, and developed a hybrid GPU rendering pipeline.

**[04:17](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=257s)** Compared to Electron apps, which are RAM and storage hogs, Blitz apps are lightweight, coming in at less than 5 megabytes bundle sizes and consume less than 50 megabytes of RAM at runtime. And they're pretty cool. You can write your own custom components, spinning cubes, you can customize the browser however you want. It's a very cool project.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-04-34.jpg]]

### 04:35 Blitz and Subsecond

**[04:35](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=275s)** We also worked on a tool called Subsecond uh which is our generic hot reload engine for Rust, C and C++. Subsecond watches your code for edits, recompiles parts of the code that changed and patches the running app in place all in 100 100 milliseconds. This was an incredibly difficult technical challenge and is the only hot reload engine for native compiled code to have such wide language and runtime support. It works on every major system and even the web is compiled into web assembly.

**[05:05](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=305s)** No one has done this before

**[05:09](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=309s)** because these projects we've worked on along the way over the past 5 years are incredibly ambitious and are the result of a tiny but over every line of code by with our own two eyes and maintain a frequent but ambitious release cadence. The most amazing thing, every line of code in Dioxis until very recently has been painstakingly written by hand.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-05-36.jpg]]

**[05:37](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=337s)** Why do I say recently? Well, if you aren't aware, software engineering and development has taken a massive turn in the past 6 months. AI coding agents got really, really good. And specifically, they got really good at Rust. Our team, a bunch of cracked rest engineers, has been quite skeptical of AI for a long time. We had not felt the AGI, so to speak. And we definitely weren't using AI in our day-to-day work.

**[06:05](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=365s)** We thought the two things were incompatible, shipping high quality code tools. Seeing them get really good at Rust was a huge surprise to us. So,

### 06:15 The moment agents got good at Rust

**[06:15](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=375s)** we were finally excited.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-06-18.jpg]]

**[06:18](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=378s)** With this newfound excitement, we started building our team. maxed out our cloud code subscriptions, turned out tens of thousands of lines of Rust, and built all sorts of features we had long wished to have. Unfortunately, very little of the code cleared our quality bar of should we merge this in. Thousands of lines of new features, bug fixes, and integrations we had wanted for years sat there and draft and continue to sit there and draft.

**[06:45](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=405s)** We definitely did not know how to properly wield these tools and it was way too easy to become what we call a slop cannon. Um, so we reflected a bit and studied what worked and what didn't.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-07-00.jpg]]

### 07:07 Why a hard language became an advantage

**[07:07](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=427s)** to read, easy to write, good tools, good error messages. The coding agents generally don't care about this. We tried to make Rust easel with Dioxis still because Rust is harder to write. The coding agents deal with the development burden for you. They handle the edge cases and they fight the borrow checker, saving you from the cognitive burden of writing Rust apps.

**[07:34](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=454s)** The learning curve which we fought to reduce is now a feature.

**[07:40](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=460s)** So throughout the process of adopting the coding tools to work on Dioxis, we learned a wide array of lessons. Many of the thing the coding agents do really well today and many things they just aren't there yet. So the next couple slides I want to talk about some of the things we learned and what it means to to build ambitious software projects in the age of agent coding.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-08-04.jpg]]

**[08:05](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=485s)** Um, it's important to talk about first what it means to build an ambitious software project. Um, there's many different types of software out there. Depends on what you ship every day. Um, you might be doing research and the quality of your code isn't the most important thing. You might be doing prototyping code and and iterating fast, moving quickly is important. You might be building applications which people don't see the code internally.

**[08:30](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=510s)** They just see what it looks like on the outside. But for us and for Diosis, we care about a few different things. Primarily, of course, we care that our code works all the time and that if it breaks, we can easily fix it. I think this is something people don't think about enough these days that you need to continue to build easily maintainable code and like the velocity that you ship lays down on this substrate that you've built and if the substrate isn't good, nothing you build on top is going to be good.

**[09:03](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=543s)** Secondarily, we care about shipping new features. Our road map is really long. It extends into the far future. There's dozens of features we still have yet to build for Dioxis. And we want to ship these quickly to keep up with the times, but we also want to maintain quality. When building a large ambitious project like Deiosis, there's a constant tension of shipping fast, adding new features, and then also making sure you don't break things and that in a patch release, you're not like breaking APIs that millions of people rely on.

**[09:38](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=578s)** For a project that people build their businesses on, there's also a high bar for releases. We need to maintain uh high quality of our documentation, of our examples, of our tests, of our benchmarks. If it if anything is out of place, people figure it out pretty quickly.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-09-56.jpg]]

**[09:56](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=596s)** So, we really do like coding agents as a a form of an excellent assistant for very hard technical problems. Coding agents bring a level of patience and massive knowledge that is very hard to muster as an individual working on a very large software project. Many problems in Dioxis are knowledge problems. Our team can't feasibly know every detail about every build system, every runtime, every operating system, every programming language, every API, every quirk.

**[10:28](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=628s)** Fortunately, this is exactly where the coding agents excel.

### 10:32 Agents as patient specialists

**[10:32](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=632s)** They can quickly quickly sift through thousands of pages of documentation, read all the bespoke APIs, dig into binaries, reverse engineer APIs. They have so much more patience than an individual developer does. We were able to implement things like cotlin and swift plugins for dioxysis deeply integrated into our build system which is a really hard feature. If you know react native turbo modules these things took many years of development to get right by people writing them by hand.

**[11:03](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=663s)** We were able to ship this in like two to three weeks with coding agents and we probably could have gone faster. I think implementation was done in like the first day and we spent two weeks building test cases and testing on real devices. And in Blitz, the thing on the right, our custom web engine, web agents have accelerated debugging hard CSS, styling, and layout issues for us. The agents know the CSS spec exceptionally well. You might be writing a line of code that's trying to resolve some sort of painting or layout issue.

**[11:33](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=693s)** And the agents can instantly recall exactly how Google Chrome and Safari do it. Can tell you the right way of handling it for your problem. and you don't have to go open the the WebKit source code that's nested deep somewhere in Apple's Git repositories. We're able to invest time in doing things the right way, not the hacky way, which interestingly is a turn and compared to how we used to do it.

**[11:59](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=719s)** We would always gauge a project based on its complexity and tend to take shortcuts as humans to ship things faster but not at a high quality bar. So coding agents give us the ability to maintain quality and do things the right way which is very interesting.

**[12:15](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=735s)** Um a less sexy application of coding agents for ambitious projects is actually doing the extremely mundane tasks. Uh our team is very small. We have three core engineers working on Diosis. uh any time that we spend like verifying the tarball extracts into the right directory structure is like time wasted from us thinking about the architecture and the the hard problems of our software. Um Dioxis is a large project and it's been a challenge to maintain a high quality bar across the entire codebase across every release.

**[12:46](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=766s)** In one release we might add an extension for a new editor like zed. We might not be able to test that editor every time we do a patch release. And it might be easy to break that. Applying agents to the problem actually lets us automate many of these like hard tedious tasks that would have taken like countless hours before.

### 13:04 The mundane work worth automating

**[13:04](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=784s)** And then for us like the code is the product. People download the code, they build on the code, users interact with our APIs, they read our docs, and they build on our architecture. So any laziness in the the quality of the code, the SDKs that we ship to users translates directly into a worse developer experience and people either getting upset, their businesses being stalled, or them turning off the product. So coding agents have been excellent at maintaining uh tasks like verifying release checklists, backporting bug fixes onto stable releases, and ensuring our docs and documents are of extremely high quality.

**[13:41](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=821s)** We still do write a lot of docu comments ourselves, but it's very easy to give the agent a task of making sure everything is documented properly. Everything has an example and everything actually is documenting the thing that it says in the way that it says. Um, as humans, you know, you'll go edit the code, but you won't edit the comment. So, a lot of your comments will actually be out of date over time and things get very confusing. Um, and if you just look at the numbers, we've shipped more patch releases in our most recent DAXis version than we ever had before.

**[14:10](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=850s)** So, we've been able to maintain weekly or multiple times a week release cadence for a large ambitious piece of software in a way that we would be scared to do a release earlier.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-14-20.jpg]]

**[14:21](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=861s)** Um, one thing I'm not 100% convinced yet, uh, we have found varying levels of success is using AI to write tests or at least blindly writing tests. Um, one place we've struggled with Diosis is testing. It can be very hard to test foundational software, especially like end to end for complex systems. It's hard to test that your extension installs into zed and works the way you want it to do with literally opening zed and like using the extension.

**[14:50](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=890s)** Um, the coding agents struggle here too to an extent. Uh, they also are, you know, have a tendency to write kind of sloppy tests. you'll give it a constructor and then it will go test the constructor and that's not a very interesting test. Um they can easily write tests for any given API but much like humans they fail to write the right tests. So we still find ourselves enumerating test conditions manually um crafting test APIs our ourselves and handling test runners um but it is sometimes a great sounding board to come up with the test ideas for a particular thing you're trying to to make sure has coverage and then enumerating the the edge conditions um but one place that we have actually really enjoyed using coding agents to do testing is building test harnesses.

### 15:37 Where tests fall short, where fuzzing wins

**[15:36](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=936s)** So

**[15:37](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=937s)** fuzzing is a critical part of building like production grade software which means taking your application and putting it under millions of different inputs and quite often adversarial inputs basically like malformed inputs or uh ways of using the software that users should not be using the software but they they can use the software and coding agents are excellent at building these harnesses.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-16-02.jpg]]

**[16:03](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=963s)** Um, one thing we've found that code extra code architecture is still an art. Um, coding agents enable you to ship at an exceptionally high velocity. I mentioned this earlier. If the substrate on which your coding agents code lands is bad, their contributions will be bad as well. Unlike a human engineer, coding agents aren't typically afraid to voluntarily go on a huge refactor of a system or

### 16:28 Architecture is still an art

**[16:28](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=988s)** redesign the architecture when a feature doesn't quite fit. They'll typically just ship. Most of our development time is actually now spent thinking about software architecture about what features we'll want in the future and how the system will evolve. Just like human engineers can write spaghetti code, so can the agents, but now just faster. However, I will say with fable level tools, the actual code quality itself is so high, provided you properly communicate your intent, that proper software architecture will probably take the vast majority of time in the future.

**[16:59](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1019s)** Actual code writing, not so much.

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-17-02.jpg]]

**[17:02](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1022s)** Um, one thing we do for Daxis, which maybe you guys still do, maybe you don't, uh, is we review every PR line by line. Um, we definitely use AI review to spot bugs ahead of time, but we still do like to read the code that we ship. We

### 17:19 Reading code over writing code

**[17:19](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1039s)** receive lots and lots of PRs from strangers. Actually, uh, Daxis is big open source project. Uh, and not every PR is made the same. Uh we find that users can be quite bad at communicating their intent to the models. Contributors don't usually think deeply about how the codebase should evolve over time. They just want their bug fix or their feature in. Uh and many solutions are glued in place. So we're we're not quite at the point where the coding agents can read our minds. Uh and thus we're still limited by the medium of text.

**[17:47](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1067s)** And as ridiculous as it sounds, prompt engineering is quite real. The quality of an implementation can be very much dependent on the the prompt that you give the model. But in a sense, nothing really has changed. Reading code has always been more important than writing code. Um maybe not in the beginning, but eventually as the project evolves, uh it

**[18:06](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1086s)** does. So my closing thoughts on on using coding agents to build ambitious software is that code is now cheap, but quality is not. Um the the job of a software engineer has never really been about putting lines of code on the screen. It's it's been about architecting elegant solutions to complex problems to thinking 10 steps ahead about how a system will evolve about retaining flexibility in the face of changing requirements.

**[18:34](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1114s)** These facts have not changed and the bar for software engineering is higher than ever. Uh

**[18:42](https://www.youtube.com/watch?v=H7vFrcNWXzs&t=1122s)** if you would like to work on the tools of the next generation of software, Cognition, the people who have acquired Dioxis are hiring. Uh the Daxis team joined Cognition to be part of the future and hopefully you will too. Thank you. [applause] >> [music]
