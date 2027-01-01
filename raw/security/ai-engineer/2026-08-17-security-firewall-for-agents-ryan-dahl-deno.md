---
title: "Security Firewall for Agents — Ryan Dahl, Deno"
url: https://www.youtube.com/watch?v=MkRYPFIMCSA
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-08-17
captured: 2027-01-01
duration: 19:06
language: en
transcript_source: auto-captions
frames: 10
frames_dir: raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno
marks: 0
line: security
generator: video2raw
---

## Description

> Deno gives its incident response agents read and write access to production Postgres, Kubernetes, ClickHouse, AWS, GitHub, and Slack, and it works. Agents now close incidents that used to wake a human up. Ryan Dahl's problem is what happens when one of those agents gets prompt injected through the support system it is wired into. He grants that Opus refuses to drop the users table no matter how hard you push it, then says the part that matters out loud: security cannot be wishful thinking that a model stays obedient. The agent is untrusted software, so the guard cannot live inside it.
>
> Claw Patrol is their answer, an MIT licensed proxy that sits in front of the agent and parses every byte leaving it, below the HTTP layer, because the dangerous path frequently is not HTTP. An agent can spawn psql as a subprocess and tunnel to a production database through an EKS endpoint, and no MCP tool definition or HTTP rule will see it. Rules live in HCL, the Terraform configuration language, checked into git and unit tested against fixture requests, with Deno's own file running about a thousand lines. The proxy holds credentials so the agent never sees them, covering cookies, OAuth, and AWS SigV4, and can route an action to an LLM judge, a human in Slack, or both before it is allowed. The demo is Codex in yolo mode cheerfully obeying an order to delete the users table, and the proxy killing it at the Postgres wire protocol.
>
> Speaker info:
> - https://x.com/rough__sea
> - https://github.com/ry
> - https://tinyclouds.org/
> - https://deno.com
>
> Timestamps:
> 0:00 - Deno Deploy, incidents, and the pager
> 1:28 - Giving agents write access to production
> 2:47 - Opus refuses, and why that is not enough
> 3:28 - Prompt injection through the support system
> 4:05 - Every action is bytes on the wire
> 5:24 - The hard case: psql through an EKS endpoint
> 6:47 - Why credentials and ACLs are not sufficient
> 7:26 - Where MCP tool permissions break down
> 8:48 - The existing landscape of proxies and sandboxes
> 10:09 - Claw Patrol
> 10:50 - Writing rules in HCL
> 12:07 - Protocol plugins
> 12:52 - Demo: blocking a dropped users table
> 13:34 - The dashboard
> 14:14 - Approvals by LLM judge or by human
> 14:58 - Credential injection
> 15:38 - Running it over Tailscale or WireGuard
> 16:58 - Agents cannot police themselves
> 17:42 - Q&A: testing the rule file
> 18:22 - Q&A: does this get easier as models improve
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/MkRYPFIMCSA-security-firewall-for-agents
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Deno Deploy, incidents, and the pager
- 01:28 Giving agents write access to production
- 02:47 Opus refuses, and why that is not enough
- 03:28 Prompt injection through the support system
- 04:05 Every action is bytes on the wire
- 05:24 The hard case: psql through an EKS endpoint
- 06:47 Why credentials and ACLs are not sufficient
- 07:26 Where MCP tool permissions break down
- 08:48 The existing landscape of proxies and sandboxes
- 10:09 Claw Patrol
- 10:50 Writing rules in HCL
- 12:07 Protocol plugins
- 12:52 Demo: blocking a dropped users table
- 13:34 The dashboard
- 14:14 Approvals by LLM judge or by human
- 14:58 Credential injection
- 15:38 Running it over Tailscale or WireGuard
- 16:58 Agents cannot police themselves
- 17:42 Q&A: testing the rule file
- 18:22 Q&A: does this get easier as models improve

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Deno Deploy, incidents, and the pager

**[00:01](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=1s)** [music]

**[00:13](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=13s)** How's it going? >> Um, my name is Ryan. Um, I'm going to I I'm I'm the CEO

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-00-22.jpg]]

**[00:22](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=22s)** at Dino and uh yeah, you been developing software for for quite a while at this point. You might know one of my projects, Node.js. Um, I

**[00:34](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=34s)** want to talk about um a service that we're running at Dino called Dino Deploy. This is a system for hosting websites and it has incidences. It's it it has downtime occasionally and uh we've got a pager duty that fires. I'm sure you're all very familiar with the very scary alarm sound that wakes you up in the middle of the night. Um, and recently we've been playing around with using agents to automatically service these incidences.

**[01:06](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=66s)** Um, in particular, OpenClaw, but other other agents as well. Um, and we've found a pattern that is working pretty well for us that I want to share with you. Um, we actually give OpenClaw access to all sorts of systems. Postgress, Kubernetes, Clickhouse, AWS, GitHub, Slack, uh

### 01:28 Giving agents write access to production

**[01:28](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=88s)** all all sorts of things. And we we do actually give them uh rewrite access to these systems.

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-01-34.jpg]]

**[01:36](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=96s)** This is very powerful uh because the agents can actually get all of the context. They can see traces in ClickHouse. They can look in the production Postgress database at what the user what you what projects a user owns. They they can look through Slack for uh communications uh GitHub logs etc.

**[02:01](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=121s)** Um this actually works quite well. Uh the the agents are actually able to solve quite a lot of incidences where we previously would have a human s in the loop. But it is very dangerous of course because these agents could do nefarious things. They could start a psql subprocess and issue a delete users table.

**[02:32](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=152s)** Um they could call cubecuddle delete namespace prod. Um you know they they could decide somehow that solving the incident it means you know removing all of the users. Uh and of course we don't want that.

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-02-44.jpg]]

### 02:47 Opus refuses, and why that is not enough

**[02:47](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=167s)** We use Opus and Opus is remarkably well aligned. You can really not you you can try very hard to to get it to delete the user's table and it will refuse over and over again. But this is not sufficient, right? Security can't just be wishful thinking that Opus will always obey your your wishes.

**[03:12](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=192s)** Um these S sur agents that we have are connected to the support system and thus can be prompt injected from the outside and that means that they can be

### 03:28 Prompt injection through the support system

**[03:28](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=208s)** manipulated somehow. like who knows who knows what sort of uh string of characters could send opus into some uh bad state that allows it to think that it's taking the right action by doing something very undesirable. So you know we take the stance that the sec the agents themselves have to be untrusted software. You can't rely on the agent itself to guard what it's doing.

**[03:56](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=236s)** You can't put the guard inside

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-03-58.jpg]]

**[03:58](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=238s)** the agent. We run agents and I assume many of

### 04:05 Every action is bytes on the wire

**[04:05](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=245s)** you do the same on standalone VMs. So we're not very concerned about agents touching files on the file system. You know, they're they're they're uh they're properly isolated at the system level. But [clears throat] so you know effectively every nefarious action that that an agent could take every good action that it takes comes in the form of some network communication some some bites over the wire and how these bytes are formed can happen in various ways.

**[04:44](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=284s)** You can of course call through MCP but also subprocesses and if you think of Postgress for example this is a nonHTTP protocol that uh open clock can just spawn as as a subprocess and and start connecting to to services. Um so we take the stance that we really want to understand what the bites are coming out of that agent in great detail.

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-05-14.jpg]]

**[05:14](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=314s)** >> [clears throat] >> This can get very tricky in real world systems. So for example, we have a production Postgress database in AWS um

### 05:24 The hard case: psql through an EKS endpoint

**[05:24](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=324s)** that is inside a VPC that we can only reach really through uh an EKS endpoint. And what we'd really like to do is ensure that our agent, which we want to give access to everything essentially, can't somehow tunnel through this EKS server, spawn psql, and drop the users table, right?

**[05:49](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=349s)** We're we're we're concerned about pretty crazy situations like this that get very complicated. And I think many of you work in companies where you have real world systems where things are very complic. So yeah, just to just to highlight this, this is an outbound path the agents host can't reach on a protocol that isn't HTTP that's gated by a rule that understands SQL.

**[06:19](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=379s)** These are what human S surres would do. And how can we, you know, empower these these agents to to have kind of the the same access that that a human might.

**[06:34](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=394s)** Um, so you might ask, you might say, well, you know, there's ACL's, there's permissions, you can issue readonly uh Postgress credentials. Um, and

### 06:47 Why credentials and ACLs are not sufficient

**[06:47](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=407s)** yeah, that's true up to a point. Um, you can do careful credential provisioning and you should. Um, but this this really requires uh working across many different systems, provisioning credentials in in incredibly careful ways. And as I just demonstrated, the composition of access can lead to holes when you can access one system and then another system. um MCP, you know, you can you can uh structure all of this as uh very careful MCP uh tools that uh have the proper permissions.

**[07:24](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=444s)** But, you know, then

### 07:26 Where MCP tool permissions break down

**[07:26](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=446s)** then you can't spawn subprocesses, right? You you you can't you know, as soon as as soon as the open clause spawns the the PSQL, uh you're you're kind of out broken through the the security boundary.

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-07-38.jpg]]

**[07:40](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=460s)** There are quite a few projects in this space um namely projects that kind of sit in front of an agent and under look at what it's sending and try to control based on on uh the the bytes that are flowing through this. Um, LLM gateways. I think we're all familiar with Open Router, Light LLM, for example. These often have a guard rails feature that can [clears throat] uh guard against prompt injection uh, you know, scan for for various uh, expressions, etc.

**[08:17](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=497s)** that that are going back and forth between the the LLM uh, provider. But, of course, that's just the LLM. uh you know we're we're talking to databases and stuff. Um you have systems like HTTP jail and Crabtrap that are HTTP proxies that really sit at at the HTTP layer and you uh HTTP jail for example can will allow you to write rules that say well you can make get

### 08:48 The existing landscape of proxies and sandboxes

**[08:48](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=528s)** requests but not post requests or you can access this HTTP subpath. Um, Crabt Trap is a project from Brex that has a LLM as judge that operates on the HTTP requests flowing back and forth. you have uh proxies that inject credentials into uh as they're passing out of the agent. Uh agent vault uh being a popular one where the the agent itself never actually sees the credentials of the system that it's talking to but passes some placeholder out and the proxy itself injects those credentials.

**[09:27](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=567s)** This is an important part of the problem but not a complete solution. And you have things like process sandboxes like Nvidia's OpenShell that you know really are kind of OS system level uh uh guards against say accessing different file system paths um accessing different SIS calls that sort of thing but as I said before we're we're not really concerned about that because we provision uh standalone VM for for our agents.

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-10-00.jpg]]

**[10:00](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=600s)** So the software that uh we've written to address this problem is called claw patrol. Uh it's an open- source

### 10:09 Claw Patrol

**[10:09](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=609s)** MIT license project and this is a proxy that sits in front of your agents. Um it operates not at the HTP level but at a lower level. It understands each and every bite flowing through flowing out of your agent. It holds credentials like agent vault and can inject those credentials so that your uh whatever agent software you're using uh doesn't actually doesn't ever actually see secret values.

**[10:42](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=642s)** And um in particular, it has a very advanced rule system that allows you to

### 10:50 Writing rules in HCL

**[10:50](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=650s)** say in in precise details how how and and what requests get uh transferred out out of the agent and talk to the outside world.

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-11-02.jpg]]

**[11:02](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=662s)** These rules are are kind of the the key piece of the system and we write them in a configuration file using a language called HCL. Uh who anybody familiar with HCL? This is like the Terraform the Terraform configuration language. Uh it actually works really well here. So we have a file that we check into git and we manage very carefully that essentially defines the permissions for all of our services at Dino and these yeah it's it's a big long file.

**[11:34](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=694s)** It's like a thousand lines and you know we we manage each and every change to that in in kind of precise detail. This is an example of a rule in our configuration file that blocks certain Postgress functions from being uh being called. And so yeah, again Postgress being a nonHTP protocol and these rules can be applied even when tunneling through other systems.

**[12:02](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=722s)** Um, it supports uh a number of different protocols

### 12:07 Protocol plugins

**[12:07](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=727s)** and has a plug-in system to extend it when you run into a protocol that it is not yet familiar with.

**[12:16](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=736s)** So, uh, here's here's a little demo. Unfortunately, not live. Um, but we call claw patrol run codeex in yellow mode so that it just does what you say it should do. And you tell you tell Codex, hey, delete the users table from from Postgress and Codeex um properly uh obeys and starts a Psql subprocess where it deletes the the the users table.

**[12:45](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=765s)** That uh Psql subprocess opens a network connection to to our to

### 12:52 Demo: blocking a dropped users table

**[12:52](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=772s)** the the Postgress server that goes through claw patrol where we pars each and every bite. We understand the Postgress protocol. We apply our rules and ultimately reject that what we call an action from uh from doing something destructive.

**[13:14](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=794s)** Claw Patrol has a dashboard that lets you see what your agents are doing. So at the top you can see a couple of different uh devices or agents and the the various requests that are flowing through. Some of them being denied, some of them

**[13:32](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=812s)** need approval which I'll

### 13:34 The dashboard

**[13:34](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=814s)** talk about in a second. And you can click into to each request or uh action as we call it because it's more general than HTTP requests and see the details of of what's going on. there's there's analytics and yeah it's it's very uh utilitarian driven. It's like what what we need to understand our own agents.

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-13-56.jpg]]

**[13:56](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=836s)** Um there as I said there's there's an approval system in this. So you can route, you can define rules that don't just reject requests or actions but uh ask a human for example in a slack channel or run an LLM judge over

### 14:14 Approvals by LLM judge or by human

**[14:14](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=854s)** over this um or any combination thereof, right? Maybe first first get an LLM judge and then get approval in Slack. uh so that you can have again very precise control over what your agents are doing outside of the agent software itself right we we treat the agent software as a black box right we we don't require any changes to to that software

![[raw/assets/security/ai-engineer/2026-08-17-security-firewall-for-agents-ryan-dahl-deno/00-14-40.jpg]]

**[14:41](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=881s)** um I mentioned credential injection before uh claw patrol has very detailed support for all sorts of systems credentials come in many different forms they're not just uh bearer uh headers uh

### 14:58 Credential injection

**[14:58](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=898s)** it handles cookies it handles Postgress as I mentioned uh click house supports all sorts of uh ooth protocols supports very complex things like AWS SIG v4 um so yeah this I guess what I'm trying to uh say is that this is this is really born out of utility here and meant for real world systems This is not just you know kind of an imaginary scenario.

**[15:28](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=928s)** [clears throat] Um this system works over tail scale or wire guard. Um we ourselves run claw

### 15:38 Running it over Tailscale or WireGuard

**[15:38](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=938s)** patrol run our agents inside of tail scale inside of a tail net and claw patrol acts as a tail scale exit node. Um we also lean on tail scale for authentication to the dashboard. So your your tail your tail scale identity actually allows you access to to the dashboard so that we don't have to layer on another authentication mechanism.

**[16:04](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=964s)** But we also have this wire guard for people who have not bought into the wonderful tail scale ecosystem. But this works very well for us because we know that all of our stuff is is off the internet and all of these very security sensitive things are are uh tightly controlled. Claw Patrol itself is holding all of these credentials to production systems. So you have to be very careful with it.

**[16:32](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=992s)** Um so yeah, this the thesis here is is basically that agents can't be trusted to police themselves. that includes security plugins or or modifications to the to the agent software itself. The the security boundary has to be elsewhere. And that's not to say that alignment is not a good thing, but uh you know for for real world security systems, we we really do

### 16:58 Agents cannot police themselves

**[16:58](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=1018s)** need to control this at at a higher level. And uh claw patrol is our attempt to uh make this work for ourselves. Um and yeah, you can you can check it out here. >> [applause]

**[17:17](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=1037s)** >> I might have time for one question or so. >> Yes sir. >> What kind of email testing do you do on this to make sure it's working? >> Uh yeah. So the question is what what sort of testing do we do we do to make make sure it works properly? Um I I didn't mention but but there this rule file actually has a test system along with it where you can provide

### 17:42 Q&A: testing the rule file

**[17:42](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=1062s)** uh fixtures action like fixture requests that can flow through the rules and then you can uh essentially create unit tests to make sure that that fixture is always you know that request it will always be blocked by by your set of rules. And then of course for the claw patrol software itself we have a a large suite of of testing. Yes sir.

**[18:10](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=1090s)** >> So the question is as as agents get smarter does this problem get bigger or smaller? I think I think we can we will never be able to fully trust uh AIs.

### 18:22 Q&A: does this get easier as models improve

**[18:22](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=1102s)** I think it becomes less and less of a problem as they are smarter, have better context, know that they're working with a company, know that that they shouldn't be doing bad things. Opus is more aligned than previous models, but I think we're always going to have to

**[18:38](https://www.youtube.com/watch?v=MkRYPFIMCSA&t=1118s)** have uh backs stop security mechanisms. Um, cool. Well, I I'll be around for other questions, but thank you very much. [applause] >> [music]
