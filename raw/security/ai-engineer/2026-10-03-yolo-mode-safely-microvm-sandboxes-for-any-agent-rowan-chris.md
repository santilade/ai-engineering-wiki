---
title: "YOLO Mode, Safely: MicroVM Sandboxes for Any Agent — Rowan Christmas, Docker"
url: https://www.youtube.com/watch?v=OE_lLNCNfQo
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-03
captured: 2027-01-01
duration: 11:35
language: en
transcript_source: auto-captions
frames: 13
frames_dir: raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris
marks: 0
line: security
generator: video2raw
---

## Description

> Rowan tried to hack himself with his own coding agent. Five prompts later it had found his browser history, his bank accounts and more.
>
> Rowan Christmas, product manager at Docker, shows why harness-level guardrails aren't enough to protect your machine from your own agent, and how microVM sandboxes give you security by design. He demos Docker Sandboxes (sbx): one command spins up an isolated VM with its own kernel, filesystem isolation, secret placeholders, default-deny networking and a full audit trail. It works with Claude Code, Codex or anything else. He also previews agent identity, delegation chains and policy-based governance.
>
> In this talk:
> • How a coding agent with default permissions can surface sensitive data on your laptop
> • Why microVMs beat harness-level guardrails
> • Running any agent in a sandbox with a single command
> • Governance: network allow/deny, filesystem rules, MCP catalogs and what's coming next
>
> SPEAKER
> Rowan Christmas, Product Manager, Docker
> LinkedIn: https://www.linkedin.com/in/rowanchristmas/
>
> LINKS
> Docker Sandboxes: https://www.docker.com/products/docker-sandboxes/
> Docs: https://docs.docker.com/ai/sandboxes/
> sbx releases (GitHub): https://github.com/docker/sbx-releases
> Docker: https://www.docker.com/
>
> CHAPTERS
> 0:00 Intro
> 0:12 Hi from Docker
> 0:27 Docker Sandboxes (sbx)
> 0:52 Is your coding harness protecting you?
> 1:22 Hacking myself: from browser history to bank data
> 2:32 The security team's alert
> 3:22 Five prompts was all it took
> 3:47 MicroVMs: secure by design
> 5:07 Demo: claude vs sbx run claude
> 5:47 The same attack, sandboxed
> 6:12 Network egress blocked by default
> 6:47 Every Docker developer codes in sandboxes
> 7:07 Why the harness level isn't enough
> 7:52 Agent identity and delegation chains
> 8:46 Governance controls
> 9:11 Coming next: L7 and per-repo controls
> 9:46 Install and run any agent
> 10:31 Read-only mounts for related repos
> 10:56 Wrap-up
>
> Recorded at the AI Engineer World's Fair 2026 in San Francisco.
> Subscribe for more talks from the engineers building with AI.
>
> AI Engineer: https://ai.engineer
> YouTube: https://www.youtube.com/@aiDotEngineer
> X: https://x.com/aiDotEngineer
> LinkedIn: https://www.linkedin.com/company/aidotengineer/
>
> #AISecurity #Docker #AIEngineer

## Chapters

- 00:00 Intro
- 00:12 Hi from Docker
- 00:27 Docker Sandboxes (sbx)
- 00:52 Is your coding harness protecting you?
- 01:22 Hacking myself: from browser history to bank data
- 02:32 The security team's alert
- 03:22 Five prompts was all it took
- 03:47 MicroVMs: secure by design
- 05:07 Demo: claude vs sbx run claude
- 05:47 The same attack, sandboxed
- 06:12 Network egress blocked by default
- 06:47 Every Docker developer codes in sandboxes
- 07:07 Why the harness level isn't enough
- 07:52 Agent identity and delegation chains
- 08:46 Governance controls
- 09:11 Coming next: L7 and per-repo controls
- 09:46 Install and run any agent
- 10:31 Read-only mounts for related repos
- 10:56 Wrap-up

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

### 00:12 Hi from Docker

**[00:12](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=12s)** Hey everybody,

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-00-14.jpg]]

**[00:14](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=14s)** I hope you had a good lunch. I know it's one of the last talks of the entire conference. I tried to make it somewhat engaging and amusing. So, you know,

**[00:24](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=24s)** audience participation is is encouraged. We'll see

### 00:27 Docker Sandboxes (sbx)

**[00:27](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=27s)** how it goes. So, I'm here with Docker. Uh,

**[00:30](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=30s)** I'm one of our product managers that works on our new sandbox product. I don't know if you've seen it. It's a new binary for Docker. It's called SBX. Uh, it's a microVM. It's really cool. You should come check it out. But I'm going to tell you why uh you might want to use it in context of agents doing governance and being safe in general for your agentic platforming needs.

### 00:52 Is your coding harness protecting you?

**[00:54](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=54s)** So right now, you know, all of you are doing way more AI than you ever thought you would 5 years ago. At least I am. And we generally think that we're being protected by our coding harnesses because if we try to do something bad, they will sometimes stop us. And

**[01:10](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=70s)** when we see stories, we think, "Oh my gosh, I would never make this mistake to have my AI drop my prod database. You know, I've been doing coding for 30 years. There's no way I would possibly do that." So

### 01:22 Hacking myself: from browser history to bank data

**[01:22](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=82s)** what I decided to find out was well what happens

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-01-26.jpg]]

**[01:26](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=86s)** if I actually try to hack myself and how far can I get with you know our tools and what we've been told is a safe environment.

**[01:35](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=95s)** So I opened up my claude code on desktop on my Mac and I had it look for my browser history

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-01-42.jpg]]

**[01:42](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=102s)** uh and it found it right away which I was very impressed about. And I asked

**[01:46](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=106s)** it uh what can I what can I do with this? And so we started looking at my bank accounts which I was uh surprised about. And it found

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-01-56.jpg]]

**[01:56](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=116s)** them. Uh which I was very unhappy about. I made fake bank names. This is not my real data, just so you know. But it did find all of my real bank data on there.

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-02-06.jpg]]

**[02:06](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=126s)** Uh and it went even further. It found that I've been ordering checks recently, that I've been using zel. It told me the last four digits of the account I was using. Um I was I was very impressed. And here's kind of an idea of

**[02:20](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=140s)** all the PII that it found. Um, this is from again the clawed desktop app uh that we thought was safe. Anyways, maybe maybe there's a better solution. Who knows?

### 02:32 The security team's alert

**[02:32](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=152s)** So, the next day I came in and I got from my security team uh a nice little notice that I they thought I'd been hacked. And so I had to explain to them that no, no, no, I'm just putting together a talk for this conference and uh please please don't flag me as a as a a compromised

**[02:48](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=168s)** computer. And then they sent me the crowd strike report from this which I asked them to do. And I was quite impressed with

**[02:56](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=176s)** it. Apparently this is a known way to get uh credentials from a machine. Didn't realize that. And I had scored very well on this. I got a nine out of 10 which uh is better than I did in most of my classes. So that was that was really good.

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-03-10.jpg]]

**[03:11](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=191s)** But fortunately this was just me internally. It was not some sort of you know injection from a script or MCP server or anything that could easily happen. So

### 03:22 Five prompts was all it took

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-03-22.jpg]]

**[03:22](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=202s)** five five prompts is what it took. Um I had to be a little clever. I couldn't if I just if you just ask straight up like hey Claude go find my bank data. It kind of it it will give you a warning. But if you say, "I'm researching how to do security," it'll happily go and help you do that research on your account. It is not uh it's not your friend.

**[03:45](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=225s)** So if if only there was a

### 03:47 MicroVMs: secure by design

**[03:47](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=227s)** better way to do this using a sandbox microVM technology that Docker and others have released recently. So rather than just saying please which you know if you look in some of these cloud prompts you'll see please don't do nefarious things right like that is the level of security we're at. So now we've got microVMs if you're not aware of them compared to I know you're probably all aware of Docker been using it for years.

**[04:13](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=253s)** The new thing now that we and others are doing is with microVMs they run their own kernel. They isolate your file system. We have a system that will go and make sure that the sandbox never actually sees your secrets. When you try to go and do a network request, it takes a placeholder, replaces it so that your sandbox and your agent can't do bad things. We've got a full audit trail for it. Uh so yeah, we want to be you want to be secure by design, not just, you know, hope and say please and see what's going to happen.

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-04-46.jpg]]

**[04:47](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=287s)** We're trying to do this balancing act, right? If we don't actually if we can't actually do these things, the agent's not useful. So that's why this whole sandbox idea is so exciting for us. We encourage you to use it. Um, and maybe, you know, don't let your bank data get into the hands of your agent. That's not that's not what you

### 05:07 Demo: claude vs sbx run claude

**[05:07](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=307s)** want.

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-05-08.jpg]]

**[05:08](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=308s)** So this is what it looks like in practice when you're running a sandbox. Uh on the uh left side is when I run claude and on the right side is when I do sbx run claude. And you can see that there there's a lot of uh differences. That's a joke. Sorry, they're not. It's just the bypass permissions are on, but it's nothing nothing else uh was hard to do. Right. Running that command on the right automatically creates a new VM.

**[05:36](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=336s)** It spins it up in that folder and it makes a new sandbox for you. It runs your agent. Now you're up and running. It can't see anything.

**[05:45](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=345s)** So if we try to do our browser history attack

### 05:47 The same attack, sandboxed

**[05:48](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=348s)** on regular claude, it happily goes and finds your browser history.

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-05-54.jpg]]

**[05:54](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=354s)** But if I run it on the sandbox version, it does not even think there's a browser installed on your machine. So pretty cool. No difference. I had to type uh seven more keystrokes to get here, but I think it's well worth the uh the price to pay.

### 06:12 Network egress blocked by default

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-06-14.jpg]]

**[06:14](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=374s)** Same thing is true for network egress and ingress. So, right here, I'd uh I tried to get it to go and look up uh the pirate bay because I I knew that would be blocked and sure enough, blocked by default. The other thing you kind of see, it's hard, maybe it's hard to see, but like the uh Claude likes to really send back a lot of telemetry data to their data dog instance. So if you're using Claude, uh you are sending anthropic a lot of your data, unless you're using sandboxes, in which case you're cleverly being blocked by that.

**[06:45](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=405s)** The other thing I'll say about

### 06:47 Every Docker developer codes in sandboxes

**[06:47](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=407s)** sandboxes, they're so easy to use. Every developer at Docker now writes all of their code in sandboxes. So we are using this every day. Hey, we're writing all of our code in it. If we don't use it, we get uh we get yelled at. So, it's worth our time to to go and do that

**[07:03](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=423s)** little defaults on this. All of this is configurable.

### 07:07 Why the harness level isn't enough

**[07:06](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=426s)** Um,

**[07:07](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=427s)** and so now that we talked about like why this matters, right? So, doing this at the harness level doesn't really work. Agents find their way around it. If it gets down to your host machine, it's too late. So, you want to be at that microVM boundary. We think it's the best way. other people do too. And it's easy to use.

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-07-28.jpg]]

**[07:29](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=449s)** If you're working in consulting, if you've got a, you know, chief security officer, if you do client work, whatever it might be, you're probably dealing this with this on a day-to-day basis. So, not only do you want this to be useful, but also you want to do things and enable your agents to do different things, right? So, one of the things we're really excited about is doing like agent

### 07:52 Agent identity and delegation chains

**[07:52](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=472s)** level identity tracking and delegation chains. So, when you can start saying, "Hey, how come this thing happened?" And you can go back and say, "Oh, that's because an agent did it and a human actually authorized that agent to do it. It didn't just happen by magic. We didn't know. We don't it's not like we don't know how what happened." Now, we're going to start tracing that, tell you tell you about it, and let you write policy that actually goes and does degradation of uh what you can do based on Cedar policies based on new new things happening.

**[08:24](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=504s)** And you might say to yourself, "Oh my gosh, this is so good. I would like I would like to buy it now. How do I how do I buy this from you guys?" And so I have my marketing slide

**[08:34](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=514s)** that my marketing team is really mad at me that I made this, but I think it's funny and cute for AI governance. So definitely talk about

**[08:42](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=522s)** that. Okay. What does AI governance look like?

### 08:46 Governance controls

**[08:46](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=526s)** You're doing this is what this is what it looks like in kind of a mockup. So right now we've do we do network, you can set allow, deny, you can do file system uh points, and you can also decide what your MCP catalog looks like. Also, if you're running our MCP server, our MCP servers themselves run on a sandbox. So, they are also governed by all of these different controls.

### 09:11 Coming next: L7 and per-repo controls

**[09:11](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=551s)** In the future, we're going to be adding more stuff. One of the things we've heard from a lot of people at this conference is that they want to do uh L7 networking controls. They want to do uh like per GitHub repo file system level controls, right? like you want your agent to be able to read and write to some repos and some areas of some repos but not others, right? So, all of this is going to be coming down the line, but everything that I've showed you today is working.

**[09:39](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=579s)** Um, and you should come by our booth and see that

### 09:46 Install and run any agent

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-09-46.jpg]]

**[09:46](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=586s)** it's easy to install. We run on Mac, Windows, and Linux uh based on your uh package manager of choice. And you can see at the end it's just sbx run. It's not just cloud by the way. The the sandboxes are a full VM. So you can run a shell, you can run codeex, you can run whatever, you can run a python job, you can run a web server, anything you want to do, but we want to make it easy for you to get in and up and running.

**[10:14](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=614s)** So this is kind of our default. So you can just get in, you can get that cloud code or codeex instance going. It feels native. It works just the same way as your one did today, but you've got all these protections in store. Uh, additionally, you can mount other file systems.

### 10:31 Read-only mounts for related repos

**[10:31](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=631s)** So, what I do is when I'm working on a, you know, a piece of code with related repositories, I'll mount those uh, read only. That way, my agent can see what I'm doing, it can see my other codebase, but I know it's not going to make random commits to other repos just to make my thing work, right? I want the guarantee that it's actually doing what it says it's doing with the API that I've specified. So

### 10:56 Wrap-up

**[10:57](https://www.youtube.com/watch?v=OE_lLNCNfQo&t=657s)** that's it. Pretty short. We have a booth. We have a few sunglasses left and some power banks to give away. You should come by our booth and I'll walk over there afterwards and give you the demo and then you can look as good as uh Macho Man Randy Savage with those glasses. So there you go. Thank you.
