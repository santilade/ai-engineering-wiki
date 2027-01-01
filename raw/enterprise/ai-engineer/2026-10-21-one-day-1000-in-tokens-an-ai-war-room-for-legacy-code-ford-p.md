---
title: "One Day, $1,000 in Tokens: An AI War Room for Legacy Code — Ford Prior, GEICO"
url: https://www.youtube.com/watch?v=DouK81O8R3o
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-21
captured: 2027-01-01
duration: 18:42
language: en
transcript_source: auto-captions
frames: 15
frames_dir: raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p
marks: 0
line: enterprise
generator: video2raw
---

## Description

> At GEICO, coding got fast but everything around it (decisions, sign-offs, context) stayed slow. Ford Prior's fix was a multiplayer, AI-native war room: the right decision makers, one driver, and fleets of agents wired into GEICO's knowledge, tools and code. His bet was that one day and $1,000 in tokens could map a legacy claims domain end to end and ship one real change. He ran it three times across rentals, damages and salvage. He covers FleetKit, the markdown rulebook that steers the agent fleet, plus the worksheets and diagrams it produced and what he'd change next.
>
> Chapters:
> - 00:00 Inner loop vs. outer loop
> - 02:05 Claims tech at GEICO
> - 04:37 The AI-native war room
> - 05:23 The one-day, $1,000 experiment
> - 06:33 Three modernization missions
> - 08:29 What the vendor brings vs. what GEICO brings
> - 09:47 FleetKit: running an agent fleet
> - 11:55 Inside the war room
> - 15:58 Lessons and what's next
>
> Ford Prior, GEICO: https://www.geico.com
>
> Join us in SF for the second annual AIE CODE summit: https://aie.codes our last flagship summit of 2026. Applications live now!

## Chapters

- 00:00 Inner loop vs. outer loop
- 02:05 Claims tech at GEICO
- 04:37 The AI-native war room
- 05:23 The one-day, $1,000 experiment
- 06:33 Three modernization missions
- 08:29 What the vendor brings vs. what GEICO brings
- 09:47 FleetKit: running an agent fleet
- 11:55 Inside the war room
- 15:58 Lessons and what's next

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Inner loop vs. outer loop

**[00:01](https://www.youtube.com/watch?v=DouK81O8R3o&t=1s)** [music] For the past couple years, feels like all we've been talking about is how to increase the velocity of our SDLC. Y'all know

**[00:20](https://www.youtube.com/watch?v=DouK81O8R3o&t=20s)** what I'm talking about. And specifically this big fat build chunk in the middle, okay? Where we've been doing a lot of our coding and intellectual work. And sure enough, at least where I work, that step has basically been obliterated,

**[00:34](https://www.youtube.com/watch?v=DouK81O8R3o&t=34s)** right? And we've reclaimed a bunch of time. But I think and I'm no prophet in imagining some future where agents are doing the work and humans are there in the middle

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-00-46.jpg]]

**[00:47](https://www.youtube.com/watch?v=DouK81O8R3o&t=47s)** as exec or as executives signing off on each stage. But

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-00-52.jpg]]

**[00:52](https://www.youtube.com/watch?v=DouK81O8R3o&t=52s)** I work at Geico and we're not a tech company. We're a risk management company and risk management is baked into everything that we do, including the way we develop and deliver software. So while we've seen this inner loop speed up to use Gene Kim's concept, we find ourselves seemingly stuck within the bounds of this outer loop, which is to say everything else that happens other than the coding and the building.

**[01:18](https://www.youtube.com/watch?v=DouK81O8R3o&t=78s)** [snorts] And we find ourselves wondering what life might be like outside of these walls in a world where the outer loop keeps pace with the inner loop. So this is a story of how we broke free, as it were, and my intention with this talk is to power you guys to do the same.

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-01-36.jpg]]

**[01:39](https://www.youtube.com/watch?v=DouK81O8R3o&t=99s)** Now, when Geico manages America's fleet of automobiles, or the risk therein, and something happens on the road, like an accident, we incur what we call loss, which is typically reported by one of our policy holders and it becomes a claim. And claims technology is where the policy comes to life and gets the customer back on the road as quickly as possible with minimal disruption, which we call a resolution.

### 02:05 Claims tech at GEICO

**[02:05](https://www.youtube.com/watch?v=DouK81O8R3o&t=125s)** And I'm I'm [snorts] Ford Prior. I'm a senior staff engineer and tech evangelist embedded in the claims tech group at GEICO. And I think I'm the only tech evangelist at Berkshire Hathaway, but basically what that means is within our 300 engineer group, we have like 32 pizza teams as we used to call them with a tech lead and counterpart for each business counterpart for each. And my job is to find and implement best practices in our SDLC.

**[02:34](https://www.youtube.com/watch?v=DouK81O8R3o&t=154s)** I run a claims innovation lab, and I share stories like this one to attract the best engineers in the world to our problem space, which we find very interesting, not to mention important part of the American economy. So,

**[02:46](https://www.youtube.com/watch?v=DouK81O8R3o&t=166s)** a little bit more context in how we develop software. Um as many organizations do, we conceive of our work in terms of semantic versioning. And about 6 months ago, we looked at our backlogs and found that our engineers, after they finished their latest patch or chased down the latest minor upgrade, had only 25% on a good day, or less, of their bandwidth to dedicate towards the major changes that keep us competitive, step ahead of the competition.

**[03:14](https://www.youtube.com/watch?v=DouK81O8R3o&t=194s)** That's like V1 to V2 to V3. So, we began strategically investing in GEICO managed AI agents on a variety of harnesses, using a variety of models, to offload that work all the way from spec to deployment for our patches and minor work, um, with the goal of redirecting or rerouting that work so that our engineers can stay our our brilliant engineers can stay focused on the stuff that matters and that they find most joyful, which is to do the major work.

**[03:42](https://www.youtube.com/watch?v=DouK81O8R3o&t=222s)** Which again, as I mentioned, is key to our competitive

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-03-44.jpg]]

**[03:44](https://www.youtube.com/watch?v=DouK81O8R3o&t=224s)** edge. Okay, so this is current state.

**[03:48](https://www.youtube.com/watch?v=DouK81O8R3o&t=228s)** But as we look at this major work, we find ourselves rate limited by our ability to collaborate in rooms full of the right individuals summoned at the right time to make the right decisions at every interval in whatever life cycle would need to happen in order

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-04-04.jpg]]

**[04:04](https://www.youtube.com/watch?v=DouK81O8R3o&t=244s)** to get get get the major work to prod. And not only are we missing the ability to collaborate, but we're also missing this intelligence: this ability to weave together all the variables relevant to the problem space as we learn it and deepen our understanding of it, including the fact-checking, the code crunching, basically everything that needs to happen to serve up the insights as quickly as the decisions come up. And that's what ultimately gives us the confidence to bring those major changes to market.

**[04:32](https://www.youtube.com/watch?v=DouK81O8R3o&t=272s)** Okay, so it's collaboration and intelligence. We're missing both of those at

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-04-36.jpg]]

**[04:36](https://www.youtube.com/watch?v=DouK81O8R3o&t=276s)** the major change scale.

### 04:37 The AI-native war room

**[04:38](https://www.youtube.com/watch?v=DouK81O8R3o&t=278s)** So, to solve for this, we created a multiplayer AI-native war room. And it consists of a roster of key decision-makers and subject matter experts relevant to the topic, a driver to wield these expensive AI tools, and an AI-native productivity suite, um which includes our comms channels for all the chatter, an interactive design studio. I can't mention the vendor name, but y'all can take a wild guess. Um to uh for all of our our collaborative elements, and then obviously we have our code repositories.

**[05:09](https://www.youtube.com/watch?v=DouK81O8R3o&t=309s)** And all of these are wired into a powerful combination of workflows, agent skills, MCPs, enterprise MCPs, um and these agent fleets to do the heavy lifting, back-checking, synthesis, etc.

### 05:23 The one-day, $1,000 experiment

**[05:23](https://www.youtube.com/watch?v=DouK81O8R3o&t=323s)** So, my question was, how might we accelerate the delivery of agent-callable APIs for our legacy core capabilities? [snorts] And for context, our legacy claim systems is like millions of lines of code, okay? So, um and the deep context that we're trying to build here um gets built once and then can be reused. So, that's just some additional context. But my bet was that, with a thousand dollars in hand of AI tokens, in one day we could map out one domain end-to-end, including like graph representations of the business topology, all of the complex code, um, in our legacy systems and everything in between; and we can have the agent find and propose one serious change, um, which in our case we scoped down to an agent callable API into our legacy claim systems, and have the whole thing deployed to our skills agent platform and running for a a a

**[06:23](https://www.youtube.com/watch?v=DouK81O8R3o&t=383s)** a demo to my boss at 4:00 p.m. So, I put the pressure on myself um

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-06-28.jpg]]

**[06:28](https://www.youtube.com/watch?v=DouK81O8R3o&t=388s)** but we ran this experiment three different times across three different code modernization missions.

### 06:33 Three modernization missions

**[06:33](https://www.youtube.com/watch?v=DouK81O8R3o&t=393s)** Um and this little taxonomy here uplift transform reimagine is from the Anthropic code modernization plugin which I'll touch on in a minute. Um but the story is um that we first we looked at our rentals domain which is a relatively simple one um that is like all the tech behind getting you guys your rental cars when your your primary car gets in an accident. And we implemented a newer version of the same tech which is again the definition of uplift and we extended an existing API.

**[06:58](https://www.youtube.com/watch?v=DouK81O8R3o&t=418s)** And in this case it was an interesting story because the agent used some uh interesting um uh process to find and distill data to figure out that we could connect a couple dots and save ourselves eight and a half thousand calls per month by giving the customer up-to-date rental information. Um so that was the first experiment that we ran um and then the second one was transformation of our damages domain.

**[07:24](https://www.youtube.com/watch?v=DouK81O8R3o&t=444s)** And damages is like arguably our most complex No, sorry. Damages I'm meaning from notes here. Um damage domain is how we put dollar signs on a reported loss. And so for this case we built in a set of new agent callable APIs to unlock a larger workflow that needed damages data. [snorts] And then lastly, we reimagined our salvage domain, which is arguably the most complex of the three. Um it's basically everything that happens when your car's totaled.

**[07:51](https://www.youtube.com/watch?v=DouK81O8R3o&t=471s)** Um and in this case, we produced a fully vetted migration plan with API specs and design mock-ups. Ratified, and this is the most important part, green-lit by product and tech at every level. Okay, so it's like a fully vetted project plan that's ready to be implemented, which is like as you guys know is like that's like a a milestone unto itself, getting everybody on the same page. Um including the technical details. Um and honestly, like in this case, it understood the domains really well.

**[08:16](https://www.youtube.com/watch?v=DouK81O8R3o&t=496s)** And um in this and the the story with the salvage work was that it found a prod bug. I can't talk about more, but it was Um so

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-08-24.jpg]]

**[08:24](https://www.youtube.com/watch?v=DouK81O8R3o&t=504s)** anyways, uh you may be curious about kind of what like a little bit more detail into how this all worked.

### 08:29 What the vendor brings vs. what GEICO brings

**[08:29](https://www.youtube.com/watch?v=DouK81O8R3o&t=509s)** Um really like we had our friends at Anthropic who provided a bunch of stuff, and then we had us that provided a lot of stuff. So on the left here, we have um [snorts] the harness, the model, this thing called Fleet Kit, which I'll explain in just a moment, and this plug-in that did code modernization tasks. That's on the left, brought by the vendor. Okay, we could replace any of that, by the way, with another vendor, another model, another framework, etc. And on the right was the stuff that we can't replace.

**[08:55](https://www.youtube.com/watch?v=DouK81O8R3o&t=535s)** This is everything GEICO, and we need a ton of it. We had context in our knowledge base, including software standards and all of this past decision archaeology we had to do, list of tools that the agent could access on my machine, and instructions for the agents on how to use it. We had the methods. I'm doing these out of order here, but we had methods, which is essentially like all of our skills and all of the the the kind of the quirky domain-specific, highly optimized way that we develop software, probably different from the way you guys do it.

**[09:21](https://www.youtube.com/watch?v=DouK81O8R3o&t=561s)** Um and um and lastly, judgment, which is like who can decide what and at what gate, right? So both from the subject matter expert point of view and from the um the uh decision-maker leadership point of view. Um and um we grouped them into two repos. and why in a minute, But, that allowed us to allowed us to have the agents add to it and correct it, um and also humans do the same.

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-09-42.jpg]]

**[09:43](https://www.youtube.com/watch?v=DouK81O8R3o&t=583s)** Um but, that AI, and this is kind of one of the interesting parts, uh is is expensive,

### 09:47 FleetKit: running an agent fleet

**[09:47](https://www.youtube.com/watch?v=DouK81O8R3o&t=587s)** right, to run at scale. And so, we needed a fleet manager, like a PhD-level fleet manager. And this was a bit of a collaboration with uh with Anthropic, and it isn't open source yet, but I can share how it works today and hope that you guys can construct your own version cuz it's not rocket science. So, FleetKit is this tight structured collection of rules, protocols, and instructions, all written in markdown. Optimized for the Claude harness, specifically Fable, and designed around the core task of architecture transformation.

**[10:17](https://www.youtube.com/watch?v=DouK81O8R3o&t=617s)** Um and as you guys can kind of guess, like this type of thing doesn't really work with some of the previous iterations of models. I think like Opus 48 and beyond, I I I would I would guess is like something that could handle this type of like uh steering. Um cuz it's like one level above um the actual system prompting, right? This is like rules that it has to follow, the agent has to follow. Um and um it's pretty simple.

**[10:43](https://www.youtube.com/watch?v=DouK81O8R3o&t=643s)** Takes a goal, breaks it down, dispatches leaders to do all the research, and decide about the approach. It puts everything into this like human-in-the-loop queue. You could use GitHub issues, for example, something that the humans can comment on and improve, or that other agents can add more context to. And then when everything looks tight from a approval standpoint, it dispatches builders to do the rest. And in this case, we use beads. I'm not sure if y'all know about beads, but beads kind of helps the agents keep track everything um within their own agent space.

**[11:12](https://www.youtube.com/watch?v=DouK81O8R3o&t=672s)** Um and um ultimately, the goal is to produce what we call a material change, which is like a change request into our systems or code change into our code repositories. And the ultimate like idea with this though is that like developing software looks less like playing in a canvas and

**[11:28](https://www.youtube.com/watch?v=DouK81O8R3o&t=688s)** more like working in a factory. Um Okay, I need to go faster. Uh so ultimately on the left here you see these three repositories. They contain everything that Fleet Kit needs to run including the Fleet Kit source. Um and by the way, all of these slides are available on the blog post that I'll link at the very end. I can't tell with these lights who's taking pictures, but I just want to let you all know that if you want to look at the uh the visualizations that I'm showing here, they're all in a blog post that was released today.

**[11:53](https://www.youtube.com/watch?v=DouK81O8R3o&t=713s)** And I link it at the end of the slides.

### 11:55 Inside the war room

**[11:55](https://www.youtube.com/watch?v=DouK81O8R3o&t=715s)** So anyway, um so anyway, all this boots up, gets pulled into a Cloud Code session with a plugin, gets invoked, and you give it a mission. It adopts or creates a Slack channel um or in our comms platform. And um and then that's that that that mission channel is where everyone communicates. All the war room members, the people who are relevant to the decisions in the project are invited. And um every time the agent reaches a milestone um as it follows its nine-step process, it creates one of two artifacts.

**[12:24](https://www.youtube.com/watch?v=DouK81O8R3o&t=744s)** Um and by the way, on the right there where it says war room, that's where it like it can ping individual people based on the roster. So for example, if it's missing missing some product details, it'll figure out who owns that from product perspective and mention that individual person. Um but other than that, it creates these worksheets that are like actually really well-done HTML using Cloud Artifacts. People can fill them out. They're automatically saved. Um and that's to fill the gaps. And then it also creates design documents including like these like complex visualizations of our architecture that didn't exist before.

**[12:54](https://www.youtube.com/watch?v=DouK81O8R3o&t=774s)** Um and that teams were delighted to get cuz they kept them afterwards um that we can then edit and then the agent can then reread our edited like uh design document like a draw.io or Figma. And then all that gets that all that gets slurped back up into the the um the session. Okay. Um and if you had stumbled into our war room in Richmond [snorts], Virginia, which is where I'm from um uh this summer, you would have seen either a big Cloud Code screen um with a bunch of people huddled around it or one of these two

**[13:24](https://www.youtube.com/watch?v=DouK81O8R3o&t=804s)** screens here. On the left is like a product worksheet that we had to fill out and then on the right um there it's like one of our our diagramming tools. And so like the big gist with this and the thing that was so delightful for me is that these were really high-quality artifacts. So, there wasn't

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-13-40.jpg]]

**[13:40](https://www.youtube.com/watch?v=DouK81O8R3o&t=820s)** like ever a question of like why is the agent asking me dumb questions? It was like, "Wow, that's actually a great question that we've never thought about identifying an edge case either in the business or with the technology." Um and then the design artifacts, like I said, the teams could keep them afterwards and oftentimes they were mapping stuff that just no one had taken the time to do cuz as you all as you all know, not every engineer loves doing diagrams. Okay, I'm skipping stuff here, but we're going to keep

**[14:02](https://www.youtube.com/watch?v=DouK81O8R3o&t=842s)** moving cuz I got like 3 minutes. Um these war room tools um just really simply uh basically there's two types of agents, the code dives that we called them um where it did lots of code crunching and graphing over of our legacy legacy domain-specific languages. Um that happened in the cloud and then we had local agents running that had access to all of my laptop all the MCPs on my laptop, uh many of which were not in production yet, in enterprise-specific, highly optimized for our problem space um and that could surface really viable data including like chunked versions of the code bases that were being dived.

**[14:37](https://www.youtube.com/watch?v=DouK81O8R3o&t=877s)** So, um there's there's a bindings file that I gave the agent to basically describe

**[14:42](https://www.youtube.com/watch?v=DouK81O8R3o&t=882s)** what's on my machine, how it works, and how to map it to the fleet kit work. Um and you can see the built-ins, MCP

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-14-50.jpg]]

**[14:50](https://www.youtube.com/watch?v=DouK81O8R3o&t=890s)** servers. The really quick, the code monetization plugin, um this is at the heart of the whole thing and what's inside of it uh I think uh you guys will find somewhat interesting um and I would encourage you to to look into it after the fact after this presentation to get more information. Um and I'm going to I'm

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-15-06.jpg]]

**[15:06](https://www.youtube.com/watch?v=DouK81O8R3o&t=906s)** going to keep moving here. Um ultimately, the driver's laptop, my laptop, was the runtime, okay? So, I had to run nine steps that are that are um started with the booting step, so eight steps after that. And what I want you all to to take from this super busy slide is that on the left here, those were all steps forked from the code mod plugin. Okay, so we adapted it to our needs as I would would encourage anyone to do. And on the right, those orange colored elements are worksheets that were created.

**[15:33](https://www.youtube.com/watch?v=DouK81O8R3o&t=933s)** So that was going to require human approval. And so as we did this like modernization journey, you can see how there's a lot of human input in the beginning, less than on the on the end, and how the core of it was this code modernization plugin. And uh just an interesting detail, and this is something that the code modernization plugin does is it does like a deterministic analysis of like did the previous step create the artifacts that it needed to, including a file.

### 15:58 Lessons and what's next

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-15-58.jpg]]

**[15:58](https://www.youtube.com/watch?v=DouK81O8R3o&t=958s)** So, some interesting lessons. Um obviously I burned a lot of uh burned a lot of tokens. [laughter] Um and um one of just as a little takeaway, do not let uh Claude running Fable set up crons to check on work uh because you'll it'll launch a Claude uh a Fable session each time and burn your budget immediately. Um but um some other interesting takeaways we had were relevant to prompt caching, um which was way higher than I thought it would be.

**[16:25](https://www.youtube.com/watch?v=DouK81O8R3o&t=985s)** And then some quirky subagent behavior. But one of the interesting things was is like after we did all the context building and how these agents dispatched to like write our complex legacy code, we ran benchmarks um against like using our existing code recently written as the golden data and found out that Fable or uh Sonnet 5.5 wrote it just as good as if not better than Fable. So, um model

**[16:48](https://www.youtube.com/watch?v=DouK81O8R3o&t=1008s)** selection for the win. Um and then looking forward, um I think you know, uh enhanced gate enforcement is going to be the biggest win that we have um in my mind at least. Um we also have some interesting updates to make with decision models within our harness um and within the our model selection harness framework. And then um our our like our context was just like markdown files, y'all. Like we didn't really have any complex way to graph things out.

**[17:14](https://www.youtube.com/watch?v=DouK81O8R3o&t=1034s)** Like we weren't using anything fancy with a um like um like graphify or um Obsidian. I mean any of these I mean honestly if you guys find me afterwards, I love your input on this, but like a more optimized way to do search and uh and look at all that context that we're using to inform this war room. Um and then lastly um audio as a data source. Like I want to turn a recorder on and have these conversations we have like automatically transcribed, but I had to like instead sit there and furiously write down all the notes that were happening during these meetings.

**[17:44](https://www.youtube.com/watch?v=DouK81O8R3o&t=1064s)** Um and so that was kind of like a distracting thing that I think and I'm sure I lost a bunch.

**[17:48](https://www.youtube.com/watch?v=DouK81O8R3o&t=1068s)** Um so a less lossy way to incorporate the um inputs from the war room. And then lastly, how can we deploy this thing across the organization?

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-17-56.jpg]]

**[17:56](https://www.youtube.com/watch?v=DouK81O8R3o&t=1076s)** Um y'all find some group in your organization that doesn't know how to make decisions, deploy this, drive it, control the cost, make it yours.

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-18-04.jpg]]

**[18:04](https://www.youtube.com/watch?v=DouK81O8R3o&t=1084s)** And at GEICO, we're like trying to figure out how as these agents are hill climbing and figuring out better ways to do things, where can we put humans in the loop? And right, how can we like put our best, brightest engineers who are receiving genius divine intervention as it were and have them pick the next hill as the agents climb the first one. All right, and that is

**[18:24](https://www.youtube.com/watch?v=DouK81O8R3o&t=1104s)** it. Um we broke free of our outer loop. Now it's your turn. [laughter] Uh and that's the blog that you guys can take a picture of um if you'd like. All right, thanks for your time. [applause]

