---
title: "fighting slop with slop — Vaibhav Gupta, Boundary"
url: https://www.youtube.com/watch?v=AMiyLItEtLA
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-07-31
captured: 2026-12-31
duration: 21:32
language: en
transcript_source: auto-captions
frames: 26
frames_dir: raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary
marks: 0
line: software-factories
generator: video2raw
---

## Description

> You cannot tell great engineers what to do, and you increasingly cannot tell what an agent did either, so Vaibhav Gupta's answer is to fight slop with slop. At Boundary the team turns the same cheap, sloppy generation loose as a tool: agents that run constantly over the transcripts of other agents, flagging hallucinations, spotting which tool calls produced errors, and comparing which approaches produced fewer. He pairs that with hard invariants, the design docs, rules, and CLI checks that do not change for months and tell you exactly where a codebase stops converging, so the messy detection layer sits on top of something stable.
>
> The deeper move is to attack the foundational layer from first principles. Instead of trusting generated code, he leans on type systems that make whole classes of mistakes impossible: types get inferred without you writing them, a division by zero is guaranteed to be handled or the code will not build, and there are no silent unknowns left for an agent to guess at. That is the bet behind BAML, which lets you work across Python, TypeScript, or Rust with strong boundaries around each function so an agent can move fast inside walls it cannot breach. His closing challenge is to go build these sloppy tools yourself and constrain the systems underneath them, because that is what actually wins the war on slop.
>
> Speaker info:
> - https://x.com/vaibcode
> - https://www.linkedin.com/in/vaigup
> - https://www.youtube.com/@boundaryml
>
> Timestamps:
> 0:00 - Fighting slop with slop
> 0:27 - Code reviews and invariants
> 2:08 - Building rules that don't change
> 3:00 - Design docs with notifications
> 4:03 - CLI tools that catch where things break
> 5:08 - Agents reading agent transcripts
> 5:57 - Detecting hallucinations and errors
> 9:24 - Attacking the foundational layer
> 11:03 - Execution traces from first principles
> 14:26 - Type safe tools across platforms
> 15:42 - Making whole error classes impossible
> 17:57 - BAML across languages
> 20:37 - Go build the sloppy tools
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/AMiyLItEtLA-fighting-slop-with-slop
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Fighting slop with slop
- 00:27 Code reviews and invariants
- 02:08 Building rules that don't change
- 03:00 Design docs with notifications
- 04:03 CLI tools that catch where things break
- 05:08 Agents reading agent transcripts
- 05:57 Detecting hallucinations and errors
- 09:24 Attacking the foundational layer
- 11:03 Execution traces from first principles
- 14:26 Type safe tools across platforms
- 15:42 Making whole error classes impossible
- 17:57 BAML across languages
- 20:37 Go build the sloppy tools

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Fighting slop with slop

**[00:01](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1s)** [music] >> Fighting slop with slop. My name is Vaibhav and I'm going

**[00:18](https://www.youtube.com/watch?v=AMiyLItEtLA&t=18s)** to talk about something that is a little I would say maybe a little silly at first. I'm going to show you our team's engineering practices really quickly.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-00-26.jpg]]

### 00:27 Code reviews and invariants

**[00:26](https://www.youtube.com/watch?v=AMiyLItEtLA&t=26s)** We

**[00:27](https://www.youtube.com/watch?v=AMiyLItEtLA&t=27s)** do no code reviews. We require every engineer to work on things in parallel. And we have no standardization on how people do AI. And I know immediately what almost all of you are thinking.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-00-38.jpg]]

**[00:38](https://www.youtube.com/watch?v=AMiyLItEtLA&t=38s)** We're probably a Zoomer YC startup. And I can guarantee you I'm clearly a millennial.

**[00:44](https://www.youtube.com/watch?v=AMiyLItEtLA&t=44s)** So what do we actually do at our company without code reviews? Well, we built about 3 years ago

**[00:50](https://www.youtube.com/watch?v=AMiyLItEtLA&t=50s)** we decided to build a programming language. That's something that has absolutely no room for slop. It's something that has to work every single time exactly the same way. It's something that you can't just change a year later or a month later because you made a bad design decision. You have to be correct. And for last 3 years

**[01:08](https://www.youtube.com/watch?v=AMiyLItEtLA&t=68s)** we've been in an onslaught of war against slop. And when I first met this enemy, I went to my great mentor. Slop Sue. And he taught me something. To

**[01:20](https://www.youtube.com/watch?v=AMiyLItEtLA&t=80s)** to defeat the slop, we must become the slop. So we began and we prepared and then

**[01:26](https://www.youtube.com/watch?v=AMiyLItEtLA&t=86s)** we started winning. So when we think about it, what is slop? Slop is just any code you don't read. And whether any of you admit it or not, this is the least amount of slop that your code base will ever have. Cherish it. So we started fighting back

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-01-42.jpg]]

**[01:42](https://www.youtube.com/watch?v=AMiyLItEtLA&t=102s)** against the slop and we started fighting back with slop. So how do we go ship a stable programming language with these engineering practices? Well, the first

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-01-52.jpg]]

**[01:52](https://www.youtube.com/watch?v=AMiyLItEtLA&t=112s)** skirmish we ever had was a skirmish of standards. The hard part about hiring great engineers is you sadly can't tell them what to do. Some of them want to use Claude, some of them want to use Codex, some of them want want to use the latest thing that they just found on Hacker News. So, instead of trying to hold standards in our codebase, we

### 02:08 Building rules that don't change

**[02:08](https://www.youtube.com/watch?v=AMiyLItEtLA&t=128s)** did something that is an invariant.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-02-10.jpg]]

**[02:10](https://www.youtube.com/watch?v=AMiyLItEtLA&t=130s)** We built an architecture.md file. Instead of using Claude.md, just pick something that every model can just understand. This file has to be incredibly small, and it can only have things that will not change for months or for years. In our case, it's the layers of the compiler. You go deeper into the compiler, tell the agent to just talk to at least one other person. That slows it down a little bit. So, now we have standards, so anyone can use whatever they want.

**[02:36](https://www.youtube.com/watch?v=AMiyLItEtLA&t=156s)** But, the real foe we faced was actually

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-02-38.jpg]]

**[02:38](https://www.youtube.com/watch?v=AMiyLItEtLA&t=158s)** the battle of design. Everyone here knows that you have to write perfect design docs. And we have a very simple rule in our team.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-02-46.jpg]]

**[02:46](https://www.youtube.com/watch?v=AMiyLItEtLA&t=166s)** Code can be slop, writing cannot. And of course, if I tell every engineer this, they write beautiful writing, and they handwrite everything, they don't use AI. Well, sadly not.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-02-54.jpg]]

**[02:54](https://www.youtube.com/watch?v=AMiyLItEtLA&t=174s)** So, we built a design tool design doc tool. What this design doc tool does, it's a replacement for both Notion and GitHub effectively

### 03:00 Design docs with notifications

**[03:00](https://www.youtube.com/watch?v=AMiyLItEtLA&t=180s)** for design docs. It will have versioning,

**[03:02](https://www.youtube.com/watch?v=AMiyLItEtLA&t=182s)** commenting, all the stuff you want. And obviously, we do this, people use this. Well, sadly not. We built another tool on top of that. And this tool was a Slack

**[03:10](https://www.youtube.com/watch?v=AMiyLItEtLA&t=190s)** integration for that tool. Every time a design doc got updated, this channel got notifications. And what ended up happening is this channel became the most popular channel in our company really fast. At 2:00 a.m., someone shipped a new design doc, three people started reading it right away cuz it's just interesting. Then, most interesting stuff is design docs that are not going to change. But, this wasn't enough.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-03-28.jpg]]

**[03:28](https://www.youtube.com/watch?v=AMiyLItEtLA&t=208s)** All of this is actually backed by Markdown files and simple CLI scripts that make it treat like GitHub without being GitHub itself. So, now agents can go do this. But, the real problem with all this is I built this, and I hit a little bit of AI psychosis, and I started shipping 10 design docs a day, and soon the team was fighting my slop.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-03-48.jpg]]

**[03:48](https://www.youtube.com/watch?v=AMiyLItEtLA&t=228s)** So, we had to go and back at the last rule. This last rule was, if you're going to ship a design doc, you require people to actually go read it. And with this last standard, we suddenly had design docs that were incredibly high

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-03-58.jpg]]

**[03:58](https://www.youtube.com/watch?v=AMiyLItEtLA&t=238s)** quality. But what about the battle of architecture? You how do you have your

### 04:03 CLI tools that catch where things break

**[04:03](https://www.youtube.com/watch?v=AMiyLItEtLA&t=243s)** code base converge? We built another tool. This tool basically visualizes our dependency graph internally with some external dependencies as well, and allows us to watch the code base change. It has semantic boundaries, individual packages, but what's more interesting is we can

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-04-16.jpg]]

**[04:16](https://www.youtube.com/watch?v=AMiyLItEtLA&t=256s)** go build CLI tools that guarantee that certain invariants can't be broken.

**[04:20](https://www.youtube.com/watch?v=AMiyLItEtLA&t=260s)** And what this does is when Claude builds a new package or adds a dependency that's leaky, we now have CI/CD changing or a simple Git commit history that tells us exactly where things break. And by this, we're actually able to make our architecture change. We haven't changed our architecture in the last three or four months. But as much as we might

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-04-40.jpg]]

**[04:40](https://www.youtube.com/watch?v=AMiyLItEtLA&t=280s)** do design docs, and as much as we might have stable code, would you genuinely ship code without reading it? Would you trust your team to go do that? And think about a programming language. A programming language just so many invariants. You have generics, you have closures, you have memory allocation, you have FFI boundaries. Could you trust that system? Python has bugs 25 years later. Well, here's where we did something slightly different.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-05-04.jpg]]

**[05:05](https://www.youtube.com/watch?v=AMiyLItEtLA&t=305s)** What we did was we built a system

### 05:08 Agents reading agent transcripts

**[05:08](https://www.youtube.com/watch?v=AMiyLItEtLA&t=308s)** that actually has agents constantly running and creating BAML programs.

**[05:12](https://www.youtube.com/watch?v=AMiyLItEtLA&t=312s)** We take these BAML programs. 1 second. And we have agents try and spin something up from scratch. We then look at the entire Claude transcript, see what

**[05:22](https://www.youtube.com/watch?v=AMiyLItEtLA&t=322s)** tools it used, see what happened, and obviously we as humans can inspect them. But more importantly, we can have agents

**[05:28](https://www.youtube.com/watch?v=AMiyLItEtLA&t=328s)** go inspect them. And agents find what was good, what was bad. And not just what was bad in terms of what was incorrect in the language, but what took three tool calls when it should have only taken one. And then we can go ahead and find

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-05-40.jpg]]

**[05:40](https://www.youtube.com/watch?v=AMiyLItEtLA&t=340s)** issues, and we can have humans collaborate with these issues to figure out which ones are real, which ones are hallucinations, which ones aren't don't have taste, as much as I hate to use that word. And then we can have agents go ahead and create fixes to these problems and go to address them. And most importantly, instead of trying to just

### 05:57 Detecting hallucinations and errors

**[05:57](https://www.youtube.com/watch?v=AMiyLItEtLA&t=357s)** detect these issues, we can go one step further.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-06-00.jpg]]

**[06:00](https://www.youtube.com/watch?v=AMiyLItEtLA&t=360s)** What if you could find language features and instead of guessing what was good, guessing what skill was good, you could go and AB test it. You could figure out which ones took less tool calls, which one took uh which one made less errors, which one produced the correct outcome and deterministically know what's going on. The point is

**[06:18](https://www.youtube.com/watch?v=AMiyLItEtLA&t=378s)** you can start building data-driven systems without ever writing a single line of code. And the thing that really I care about the most over here is not that any one of these tools is specifically what you should go build. But the fact of the matter is in order to build a programming language, it wouldn't have taken eight people. It wouldn't have taken less than two years. It would have taken hundreds and thousands and tens of thousands of man-hours and then you would still have a broken system.

**[06:43](https://www.youtube.com/watch?v=AMiyLItEtLA&t=403s)** And today we can just spend millions of tokens and make it work. And we can make it stable. And you could you two can go home and build these internal tools and these sloppy tools to make sure that your code bases can ship without really having to read necessarily every single line of code. Cuz your engineers aren't going to.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-07-00.jpg]]

**[07:01](https://www.youtube.com/watch?v=AMiyLItEtLA&t=421s)** And I think we can start winning this battle against slop. And as we win this battle, slop can be defeated. But sadly, I have a sad thing to say. I think we're still going to lose the war. I think the reason that we're going to lose this war is because some of the foundational stuff that we try and go use itself is broken.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-07-22.jpg]]

**[07:22](https://www.youtube.com/watch?v=AMiyLItEtLA&t=442s)** How many of you have used TypeScript? Probably most of you hopefully at this point or at least your agents have, so something around there. Um did you know that TypeScript's main design goal is to strike a balance between correctness and productivity? And there's an asterisk here because what they really mean is human productivity. And if you think about it, there are things you would never do in a programming language at the very core layer if you were designing for in a world where humans never wrote a single line of code.

**[07:50](https://www.youtube.com/watch?v=AMiyLItEtLA&t=470s)** Let me show you what that really means.

**[07:56](https://www.youtube.com/watch?v=AMiyLItEtLA&t=476s)** I'm going to write something and try and guess what this code does. Pretty safe. What about this one? Or even more so, this one. Why do we turn things to strings when we sort them? This is just slop baked into the language, whether you like it or not. What about this?

**[08:21](https://www.youtube.com/watch?v=AMiyLItEtLA&t=501s)** I love this part of TypeScript. And you know what my agent loves? This part of TypeScript. This is slop baked into the language. And whether you like it or not, the systems will have slop if you build using these tools. Oh, I'm sorry, wrong talk. But,

**[08:44](https://www.youtube.com/watch?v=AMiyLItEtLA&t=524s)** if you think about what JavaScript does, JavaScript exists, and then after JavaScript existed, we started building systems to layer it on. We built CoffeeScript, then TypeScript, and now we're trying to build a fact. But thing is, the thing underneath is already broken. And more so, the way we write code

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-09-04.jpg]]

**[09:04](https://www.youtube.com/watch?v=AMiyLItEtLA&t=544s)** is also different now. So, why are we trying to patch something like this? Why don't we just try and do something a little different? And I think what we might need if we try and go do that is basically going to be a made-up language. So, let me show you what BAML really can do. And when you start thinking from first principles, how you can

**[09:22](https://www.youtube.com/watch?v=AMiyLItEtLA&t=562s)** try and combat slop from

### 09:24 Attacking the foundational layer

**[09:24](https://www.youtube.com/watch?v=AMiyLItEtLA&t=564s)** the very foundational layer itself. I keep talking about not reading code. Does it even matter? Well, let me show you a new way to think about code. And this isn't to say we all have to go do this right away. But,

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-09-38.jpg]]

**[09:38](https://www.youtube.com/watch?v=AMiyLItEtLA&t=578s)** what if every single time I look at code, whoops.

**[09:47](https://www.youtube.com/watch?v=AMiyLItEtLA&t=587s)** What if every single time I look at code, what I really saw was not the code itself,

**[09:52](https://www.youtube.com/watch?v=AMiyLItEtLA&t=592s)** but a quick little thing that could actually visualize all the code for me. As I clicked around, it took me to exact lines of code that was linked to. If

**[10:02](https://www.youtube.com/watch?v=AMiyLItEtLA&t=602s)** I wanted to have a slightly broader view, I could zoom in and click around and have it expand. I could navigate my code bases more interestingly. I'm going to let this run really quickly, but while

**[10:12](https://www.youtube.com/watch?v=AMiyLItEtLA&t=612s)** it runs, I'll show you a different pipeline. Without any of you ever reading the code, you know I'm setting up stuff and I have an agent loop because the semantic boundaries in there. I can expand this. I can keep expanding this and I can say, "Nope, that's too much slop. Let's let that be slop." And walk away. So, instead of having to understand all the code, I can opt into what parts of the code I want to read and understand and go to the exact lines when I really care about them. But, if we go back to the previous pipeline that was running, what if while it's running, I can actually get a full execution trace?

**[10:40](https://www.youtube.com/watch?v=AMiyLItEtLA&t=640s)** In a world where we don't read all the code, the only way to understand the code is actually by the execution trace. And actually by seeing exactly how much time was spent on what parts of my program at any given time. If you want to go and actually track your program through, think about how slow your program would be if you have to go trace

**[10:58](https://www.youtube.com/watch?v=AMiyLItEtLA&t=658s)** everything in Python or TypeScript. It's untenable. And the best part here is if

### 11:03 Execution traces from first principles

**[11:03](https://www.youtube.com/watch?v=AMiyLItEtLA&t=663s)** you start from first principles, you can make this effectively zero performance cost. Not only can we make it great for humans, but because

**[11:10](https://www.youtube.com/watch?v=AMiyLItEtLA&t=670s)** it's all built for agents anyway, you can go ahead and make it so that every single file has a tracing system that Claude can navigate through. So, Claude can find what were bugs, what were errors, and what were inefficiencies and start optimizing your code without you having to do it yourself. And I think if we go start thinking about it from this way, it's not so much about reading all

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-11-30.jpg]]

**[11:30](https://www.youtube.com/watch?v=AMiyLItEtLA&t=690s)** all code, but it's more so about us human understanding the system that you're working with. And the tools that you can build can give you information about the system that you're working with. But, I think there's another layer to it. We've spent decades

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-11-44.jpg]]

**[11:44](https://www.youtube.com/watch?v=AMiyLItEtLA&t=704s)** building IDE tooling. And that Think about how long it took before someone like me who does not know how to escape Vim to this day can finally start using VS Code. It was a beautiful day when that happened. I became a real programmer. Well, according to some people, I'm still not cuz I can't write Vim code. But, what does agent-first tooling look like? I think we're all familiar with grep, so I'm not going to go and

**[12:10](https://www.youtube.com/watch?v=AMiyLItEtLA&t=730s)** talk about it. But, I will talk about Ripgrep cuz grep

**[12:14](https://www.youtube.com/watch?v=AMiyLItEtLA&t=734s)** should not be used anywhere. If I want to grep through my code base and understand what it was, I would Ripgrep say something like calculate, and it'd give me a bunch of code where everything was being used. And maybe it'd be somewhat useful. But, what if you could instead start describing code and say, "Can you describe calculate for me?" What if it came with all the docstrings? What if it came with the actual source code?

**[12:39](https://www.youtube.com/watch?v=AMiyLItEtLA&t=759s)** And what if it also told you everywhere it was actually used under the hood? We can make something that used to be multiple tool calls a single tool call all of a sudden. What if the way you want to learn about libraries that you're using, instead of having to go to a web search, you just said you did you could just ask for any external library as well. And it would just give it to you. Because when I first started learning how to code, one valuable lesson I had was the code is always

**[13:06](https://www.youtube.com/watch?v=AMiyLItEtLA&t=786s)** the source of truth. Don't read anything but the code itself. The docs may lie, the um the actual description or architecture file or readme file will definitely lie, but the code cannot lie. Except if you're working on some weird architectures. And then when you go down this road, you go from not reading the code to understand the architecture. You go from not searching the code to understanding exactly what you're getting in every one tool call. But, what's the next thing you do?

**[13:32](https://www.youtube.com/watch?v=AMiyLItEtLA&t=812s)** Well, the last thing I do to truly understand code is I run the code. So, what if every single thing you ran, every single function you ever wrote was immediately available And I'll pull this code over here. Was immediately available as

**[13:50](https://www.youtube.com/watch?v=AMiyLItEtLA&t=830s)** a simple CLI command. So, if I run add, add becomes a CLI command that has A and B parameters attached to it. And I can just run it really quickly and see what happens. What if every single CLI tool I had could be packed into a live into CLI that's completely standalone. Multiply. That I can just run without ever having to actually execute any of the code.

**[14:18](https://www.youtube.com/watch?v=AMiyLItEtLA&t=858s)** And it's now a total CLI binary that has functions just bundled in. Suddenly, we can build really quick tooling where agents don't have to go grep through

### 14:26 Type safe tools across platforms

**[14:26](https://www.youtube.com/watch?v=AMiyLItEtLA&t=866s)** what's happening. Everything is type safe, everything is deterministic, and everything is actually guessable. And the best part is imagine you could build on any system, and your agents don't have to worry about deployments across Windows, Mac, and Linux. And you can just target any layer you want, and it builds for any architecture, including WASM systems. All of a sudden, as

**[14:46](https://www.youtube.com/watch?v=AMiyLItEtLA&t=886s)** an engineer, you're super charged. You're no longer bottlenecked by what you can do in the systems underneath you are preventing. You can just move very fast. You can move at agent speed. But, a lot of the stuff that I've been talking about to this date has been about tooling. What if we try to fix some of the real sins of JavaScript? Some of the stuff that is deep in the language. Not the sort stuff, but I mean more important stuff, like errors.

**[15:12](https://www.youtube.com/watch?v=AMiyLItEtLA&t=912s)** Have you seen error handling be beautiful ever, other than Rust? Um what I see agents do over here is you do try catch, and then they keep nesting try catch after try catch after try catch. And eventually they give up and say console.log some error happened and deal with it. What if we could do error handling from very first principles? What happens in that world? Well, I showed you add, multiply, subtract. I didn't show you divide.

**[15:38](https://www.youtube.com/watch?v=AMiyLItEtLA&t=938s)** Divide is dangerous. It's spooky.

### 15:42 Making whole error classes impossible

**[15:42](https://www.youtube.com/watch?v=AMiyLItEtLA&t=942s)** So, let's go look at divide. You can see over here, divide

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-15-46.jpg]]

**[15:46](https://www.youtube.com/watch?v=AMiyLItEtLA&t=946s)** throws a division by zero error. But, what else happens? The function actually knows that it throws division by zero error. Without you having to write any any code. If I go up to the calculate function, which at some point calls divide,

**[16:02](https://www.youtube.com/watch?v=AMiyLItEtLA&t=962s)** this function also knows it throws division by zero error. So, error types now get inferred without you ever having to do any guesswork. That means if you catch or handle errors, we can do exhaustive guarantees, and the compiler can prove that you have handled the error or not handled the error. It's no more guessing. There's no unknowns. It's guaranteed to be proven. So, if you wanted to ship an API where it guarantees that it never throws, well, this system is broken because it doesn't meet the constraints.

**[16:32](https://www.youtube.com/watch?v=AMiyLItEtLA&t=992s)** It has two errors that you're not throwing. If you wanted to go catch that, well, I can write the code for that in a second. But, you can start catching certain errors. Uh I mean, I'm just going to return a sentinel value for now. And now this parse thing, which previously threw division by zero error, is now guaranteed to no longer throw the division by zero error because if I catch any exceptions in here, I return a zero value every single time.

**[17:06](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1026s)** The compiler and the tooling can do a lot of work for us. And we're already used to this in our codebases. We many of us probably don't know how compilers work under the hood, and we trust them. Code is a matter of trust.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-17-16.jpg]]

**[17:16](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1036s)** The reason that we don't use ML code blindly is because we don't trust it yet, cuz the systems underneath them don't have enough rigidity. One more thing. But before I tell you all to go write a bunch of ML code, cuz I've been there and I can tell you what someone tell me if I said, "Hey, use this new programming language. It's going to solve all your problems." It's just going to become come with a whole slew of new problems.

**[17:44](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1064s)** So, we said, "I think we'll lose the war on slop if we try to ask everyone to rewrite all their code in the world into this new system." So, what does a solution like that look like where you don't have to rewrite all your code? Well, we

### 17:57 BAML across languages

**[17:57](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1077s)** What we started to do was we started to think about that about 2 years ago. And we said,

**[18:04](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1084s)** "What if you could use ML not just stand-alone like I showed today, but from within any existing language of your choice? From Python to TypeScript to Rust to Go to Ruby to Java to anything new that comes up even after it." What if every function in ML is immediately accessible

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-18-20.jpg]]

**[18:21](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1101s)** in the language of your choice? So, in this case, I'm calling the ML calculate function directly from Python, and it's completely type safe. Not only do we get calculate, we get calculate async in case some of us want to write async code. So, ML while it has no function coloring, it does give you the benefit of having to do whatever you want across your code. But what if you went a little bit

**[18:42](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1122s)** sillier? What if you started passing around lambdas across language boundaries? I have a function here called with timeout. This function

**[18:52](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1132s)** times out after a certain number of milliseconds, and if this work doesn't complete. And it's guaranteed to no matter how long it takes.

**[19:00](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1140s)** Well, in that world, you can even pass Python lambdas across the bridge. You can pass generics across the bridge. You can pass closures. It should just work, so engineers don't have to go fuss with it. And more importantly, so when the agent does something, the type system never lies. The type system becomes the absolute center of truth that prevents invariants from entering your codebase. And what I really wanted to talk about today was not any one specific thing.

**[19:27](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1167s)** But it's this general concept. You can build incredibly complex systems without traditional systems like code reviews. You don't You can work in things in parallel, and

**[19:36](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1176s)** you can use AI however you want without requiring any sort of standardization. But the most important part is you have to be incredibly thoughtful about how your engineering team actually uses the systems under the hood. When we started building BAML, I didn't think it would be possible to build some of the software we did. And just yesterday one of our engineers built a partial C compiler purely in BAML.

![[raw/assets/software-factories/ai-engineer/2026-07-31-fighting-slop-with-slop-vaibhav-gupta-boundary/00-19-58.jpg]]

**[19:58](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1198s)** So, when I start pushing the boundaries of these systems and you stop reading the code, in some ways in my mind, it releases the floodgates for your engineering team to actually cover the gaps of what existed in your old process. Have you ever worked at a company that had no CI/CD? They said adding CI/CD would slow us down. They They do slow down for 3 months while they add it, but after that, they move a lot faster. Our processes have to evolve if we're going to ship at agent speed.

**[20:25](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1225s)** And remember, this is the least amount of slop your codebase will ever have to this day. So, just embrace it and start fighting it back. I fell in love with software about 15 years ago,

### 20:37 Go build the sloppy tools

**[20:37](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1237s)** and it was the first thing that truly changed the way I perceive the world. And I really genuinely don't want slop to win. And I think we can all build a world of beautiful software. And I think what it takes is I want each of you to go home today and build these sloppy tools. Make your systems more robust. Make your processes more robust. And then for the bravest of you, I want you to go back and think about these core foundation layer systems. Think about how they're broken and see if you can imagine a way to fix them.

**[21:04](https://www.youtube.com/watch?v=AMiyLItEtLA&t=1264s)** I think we do need a new Git. I think we do need a new database, and yes, I think we need a new programming language. I'm Vaibhav, and I work on Bemo. Thank you.
