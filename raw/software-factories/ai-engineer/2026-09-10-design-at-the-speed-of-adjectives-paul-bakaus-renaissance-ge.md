---
title: "Design at the Speed of Adjectives — Paul Bakaus, Renaissance Geek, Inc."
url: https://www.youtube.com/watch?v=v42opQpCy60
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-10
captured: 2026-12-30
duration: 15:59
language: en
transcript_source: auto-captions
frames: 11
frames_dir: raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge
marks: 0
line: software-factories
generator: video2raw
---

## Description

> The instruction Impeccable loads when you type "bolder" ends with a challenge: show someone your work, say AI made this bolder, and if they believe you, you failed. Bakaus has built tools for more than twenty years. Impeccable is a design skill that rides on top of a coding harness rather than replacing it, working across Claude Code, Copilot, Cursor, and Codex. He opens by running the same prompt on the same bland page twice, with the skill and without, and lets the room judge. His observation is that the tells of generated design keep moving. The purple gradients are gone from frontier models. What replaced them is a beige palette, Instrument Serif, and italics, which he calls Claude beige, and which is not bad design so much as identical design.
>
> His hot take is that you cannot oneshot design, maybe not ever, because good design is context rich, iterative, and full of people with opinions. Someone still has to decide the emotional territory, what this should never feel like, who it is for. So rather than automate the decision, Impeccable hands you vocabulary to steer it: bolder, quieter, distill, polish, denser, harden. Each word is loaded with a specific meaning for your project, so bolder resolves to hierarchy, scale, and decisive type instead of gradients, glass, and neon. He maps the messy workflow, from shaping through crafting and iterating to hardening and design debt cleanup, then picks injection points along it. He also refuses his most requested feature: there will be no automatic mode, and a pull request adding one is getting closed, because the point is steering rather than abdication.
>
> Speaker info:
> - https://x.com/pbakaus
> - https://linkedin.com/in/paulbakaus
> - https://www.paulbakaus.com/
>
> Timestamps:
> 0:00 - Impeccable, and a cold open you can compare
> 2:46 - Blurring roles and a broken handoff
> 3:51 - Direct manipulation versus fully agentic
> 5:15 - Slop moved on: Claude beige, not purple gradients
> 5:58 - You cannot oneshot design
> 8:16 - Steering with adjectives and verbs
> 9:40 - What bolder means in your context
> 12:02 - Mapping the messy design workflow
> 14:05 - No auto mode, and why taste is not lab grown
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/v42opQpCy60-design-at-speed-adjectives
>
> ---

## Chapters

- 00:00 Impeccable, and a cold open you can compare
- 02:46 Blurring roles and a broken handoff
- 03:51 Direct manipulation versus fully agentic
- 05:15 Slop moved on: Claude beige, not purple gradients
- 05:58 You cannot oneshot design
- 08:16 Steering with adjectives and verbs
- 09:40 What bolder means in your context
- 12:02 Mapping the messy design workflow
- 14:05 No auto mode, and why taste is not lab grown

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Impeccable, and a cold open you can compare

**[00:01](https://www.youtube.com/watch?v=v42opQpCy60&t=1s)** [music] Cool. Uh, let's

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-00-14.jpg]]

**[00:14](https://www.youtube.com/watch?v=v42opQpCy60&t=14s)** get this going. Welcome everyone. Thanks for coming. Um, my name is Paul and,

**[00:20](https://www.youtube.com/watch?v=v42opQpCy60&t=20s)** uh, I'm going to try to save you from the midday slump. So, let's, uh, let's see if we can do that. Um, okay. So this talk, this cold open of this talk will make a lot more sense if you know uh what impeccable is. Uh but if you don't know what it is, it's a design, it's a design skill that turns your coding harness into a better designer and hopefully you into a better designer. Um and you can try it out. It works across all harnesses, cloth code, github, copilot, cursor, codex, etc.

**[00:49](https://www.youtube.com/watch?v=v42opQpCy60&t=49s)** Um, and this talk is really about uh my approach to how to building this tool

**[00:56](https://www.youtube.com/watch?v=v42opQpCy60&t=56s)** as opposed to the tool itself. Um, but let's get started with a pretty typical website. So, this is a intentionally very basic website and I want to give you that one as context to what I'm going to show you next. So, you know, it's it's a it's it's an okay website.

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-01-12.jpg]]

**[01:12](https://www.youtube.com/watch?v=v42opQpCy60&t=72s)** It's not great. It's pretty bland. Um but it at least it has some color some something. Um so now

**[01:20](https://www.youtube.com/watch?v=v42opQpCy60&t=80s)** here is um the command make it bolder make the workflow section bolder with impeccable. Um so this is with impeccable

**[01:30](https://www.youtube.com/watch?v=v42opQpCy60&t=90s)** installed. So now there are it's not perfect. There are some problems with this. for example, the um the section numbers that you have there, that's a very typical AI slop tail uh that uh that GPT loves to do and I mean Claude actually loves to do as well and it sometimes creeps in. So I wouldn't say this is perfect by any means but I think it's I would say bolder than before. Um now a lot of people install impeccable try it out uh and then they ask me well I don't know like maybe it could be placebo maybe the model is good enough in itself right uh not sure if it actually works well let's compare it to this is exactly the same project GPD55 on extra high um same exact prompt without impeccable

**[02:20](https://www.youtube.com/watch?v=v42opQpCy60&t=140s)** so there is a slight difference I would say but you be the judge of Um,

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-02-26.jpg]]

**[02:26](https://www.youtube.com/watch?v=v42opQpCy60&t=146s)** so the before and after is pretty different and I'm going to talk about why that is and um and and what the approach is.

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-02-36.jpg]]

**[02:36](https://www.youtube.com/watch?v=v42opQpCy60&t=156s)** So designing at the speed of adjectives and um to get the elephant out of the room, they are not just adjectives, they're also verbs. Uh but

### 02:46 Blurring roles and a broken handoff

**[02:46](https://www.youtube.com/watch?v=v42opQpCy60&t=166s)** some of them are adjectives. First off, the role of the engineer and the design are blurring. Um, I've seen more people become design engineers than ever. Designers are moving into code, engineers are moving into design and vice versa. Some of the best comments I get from people who walk up to me and say like, well, impeccable gives me this shared language of design that everybody can communicate now in.

**[03:11](https://www.youtube.com/watch?v=v42opQpCy60&t=191s)** But really, these worlds are all colliding in my opinion and the typical handoff is kind of broken. like the the waterfall process of I start with design, maybe I start with like the what on the PM side, then it goes into design and then there's like this handoff and this critique process and then ultimately the engineer builds it. That thing is just not real anymore. I don't know about you, but um I think that's starting to collapse very quickly in small and large companies.

**[03:41](https://www.youtube.com/watch?v=v42opQpCy60&t=221s)** And when it comes to the actual work of design, I feel like there's right now kind of like two worlds that you can play in. Either it's direct manipulation

### 03:51 Direct manipulation versus fully agentic

**[03:51](https://www.youtube.com/watch?v=v42opQpCy60&t=231s)** sort of like in the pixel space, right? So you're in Figma and you're manipulating margins, paddings, whatever it is. Um or you're in web flow or you're in some other tool where you directly manipulating the final output uh or the design. Now that's fine, but then you feel like you're getting behind because everybody else is like agentic and going crazy with loops and loop maxing, right? And now you're going on the other extreme, which is simply telling your agent, please design this for me or please build this.

**[04:19](https://www.youtube.com/watch?v=v42opQpCy60&t=259s)** But it feels like to me at least there's this there's this middle ground that we haven't explored enough like what is the exact level of control? How can we insert the human in the loop at the exact right time?

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-04-32.jpg]]

**[04:32](https://www.youtube.com/watch?v=v42opQpCy60&t=272s)** Uh and so this this came to mind then it's pretty popular tweet a while ago. Um so centering a diff with opus. Yes. Uh not a great use of opus. Uh but you know it kind of speaks to that problem. It's like okay well when do we use which tool? When is which tool adequate to do what job? In my opinion right now for most work the direct manipulation of padding, margins, spacing and so on is actually at a elevation that's too low.

**[05:08](https://www.youtube.com/watch?v=v42opQpCy60&t=308s)** And on the other hand

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-05-10.jpg]]

**[05:11](https://www.youtube.com/watch?v=v42opQpCy60&t=311s)** um if you go fully agentic you get web pages like

### 05:15 Slop moved on: Claude beige, not purple gradients

**[05:15](https://www.youtube.com/watch?v=v42opQpCy60&t=315s)** this now that you would you would get this in like 2022 I would say. So everybody here can point out the typical AI slot patterns. Um but the purple gradients were actually way beyond that. there are no purple gradients anymore uh in most frontier models. Um now we just get this and it's kind of wears a different suit as Claude would say. Um but uh but it really is slop as well. It's just a moving target. So now we have I call this claude beige.

**[05:41](https://www.youtube.com/watch?v=v42opQpCy60&t=341s)** We have these instrument serif fonts. We have italics. And it's not necessarily a bad design. It's just everything that comes out of claw design looks that way. And when everything looks the same, you kind of get algorithmic unilo as I call it. Uh so also not great.

### 05:58 You cannot oneshot design

**[05:58](https://www.youtube.com/watch?v=v42opQpCy60&t=358s)** Now here's my first hot take of today's session. You cannot oneshot design. Um now many people want to and maybe we'll get there eventually. I just don't think it's possible at the current moment. Uh maybe not ever. Um, I think in order to build something that really looks and

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-06-18.jpg]]

**[06:18](https://www.youtube.com/watch?v=v42opQpCy60&t=378s)** feels great and is effective design, you need to have something that's context context rich which has been informed by what you're trying to do, what your audience is, what you're trying to build. And also it will have to be multi-shot. You will have to iterate on your design. Uh, and you I mean even if you're a soloreneur, but if you're not a soloreneur, you might have different people who have different opinions. Users have opinions. I mean design is messy.

**[06:43](https://www.youtube.com/watch?v=v42opQpCy60&t=403s)** it's process and wishing it away and just saying like solve this problem for me agent will not unfortunately solve your problem.

**[06:52](https://www.youtube.com/watch?v=v42opQpCy60&t=412s)** Um now the other problem is if you don't know the language of design or if your stakeholders don't know the language of design gets really frustrating really quickly too. So if you've ever designed something um you kind of know like this kind of experience um and then you know the inner feeling builds up of like

**[07:11](https://www.youtube.com/watch?v=v42opQpCy60&t=431s)** and at some point you're like uh so really what you have to ask first is what's the emotional territory? What should this never feel like? What's what's the reference? What's the audience? These are all really important questions to figure out. Like you can't go to a human design studio even if it's the best design studio in the world. You go to design director and you say like you know what I want to design for my brand and a design dire not nods.

**[07:40](https://www.youtube.com/watch?v=v42opQpCy60&t=460s)** It's like got it and then walks away. That doesn't make any sense. Like they obviously have to figure out what it is that you're trying to build and what you're trying to get out of it.

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-07-50.jpg]]

**[07:50](https://www.youtube.com/watch?v=v42opQpCy60&t=470s)** Importantly on this example even sort of like the 2026 version of AI slop you know quickly vibe coded page nobody decided anything here like you just oneshotted this nobody decided anything on this page this was just I mean it's maybe competent but completely empty so my uh thesis that I make here and what I've been trying

### 08:16 Steering with adjectives and verbs

**[08:16](https://www.youtube.com/watch?v=v42opQpCy60&t=496s)** to build over the last couple months is a tool that gives you just the amount of control needed to steer your agent in the right direction with adjectives and verbs.

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-08-26.jpg]]

**[08:26](https://www.youtube.com/watch?v=v42opQpCy60&t=506s)** And these are the types of words I'm talking about. Talking about words like make this bolder, make this quieter, uh distill this. So basically simplification, um polish this, um make it denser or harden this. Um harden for instance would mean uh make sure that this design works across the board. Maybe the performance is bad on certain devices. Maybe it's not responsive. Um, and so these are these are words that we use in the world of design.

**[08:54](https://www.youtube.com/watch?v=v42opQpCy60&t=534s)** And I noticed when seeing two people attempt the exact same task and one is an engineer who's never really touched design at all and the other one is a designer um there's a stark difference even when they use the same model and same harness everything in the output that they're getting based on the language that they use. So, I've been trying to put that language basically compress it into a skill uh and into a system to be able to express yourselves better.

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-09-22.jpg]]

**[09:22](https://www.youtube.com/watch?v=v42opQpCy60&t=562s)** And so, for example, you could have like a baseline um over here, but then you make it bolder and the agent actually knows what bolder in your context means. You make it quieter, it knows what it means. You distill and it knows what it means.

### 09:40 What bolder means in your context

**[09:40](https://www.youtube.com/watch?v=v42opQpCy60&t=580s)** Um, but then bolder how what does bolder mean in the context of your project? That's a really important question because as you could tell at the beginning of the demo uh in the cold open uh when you just ask GPT or claude whatever make this bolder it doesn't know anything about what you mean. Uh now it has its own sense of reference of like what boulder could mean but it will do whatever it wants right it will invent new colors it will invent new gradients.

**[10:07](https://www.youtube.com/watch?v=v42opQpCy60&t=607s)** it will I mean it doesn't matter um what it actually means in impeccable not gradients not glass not neon but actually hierarchy scale decisive type so uh things that uh don't break your design system and adequately raise the attention that the user would put on it uh and this is an actual sentence from the the file that is loaded when you say bolder impeccable um show someone your work and say AI make this bolder made this bolder if they believe you you failed this is something that we actually instruct the agent to do for themselves and then the agent oftent times reflects and like I don't know think I did some bad work here an adjective is a light wart and a light wart such a German term and Matt Puk actually talked about this recently uh who also makes some

**[11:07](https://www.youtube.com/watch?v=v42opQpCy60&t=667s)** really excellent skills. And so this is uh stolen by one of his tweets, but I really think uh um it makes a lot of sense. Um these are words that h that you basically imbue with meaning that you infuse with meaning and they mean something. They already mean something to the model, but then you translate this into the area that you're interested in and the right altitude really shifts.

**[11:34](https://www.youtube.com/watch?v=v42opQpCy60&t=694s)** Um, now I don't think you can solve any problems at that altitude. That's super important too. Uh, there is still room for the very beginning. For instance, if you just want exploratory work and you just want to get something on the screen or you just want the last amount of polish. I don't think right now uh AI is good enough to replace humans for the last 5, 10, maybe even 20% of the work to get it from good to great.

**[11:59](https://www.youtube.com/watch?v=v42opQpCy60&t=719s)** Uh but it

### 12:02 Mapping the messy design workflow

**[12:02](https://www.youtube.com/watch?v=v42opQpCy60&t=722s)** does actually make it better. Now I've built tools for more than 20 years. I guess I'm dating myself here. Uh but whenever I build a tool, I actually map the workflow first. I think about what is the actual workflow of the target user that I'm trying to help. And the workflow of design is not linear. It's messy. Has many different stages. Uh there are different people involved. And so I kind of mapped every part of the process and thought about well what are the injection points along that route and how can we help along that route.

**[12:35](https://www.youtube.com/watch?v=v42opQpCy60&t=755s)** And so you start with initialization with the shaping process of design uh you go over to uh crafting to iterating uh with all these verbs and adjectives and then to the actual harden and polish phase and finally you kind of bring it back to your design system. You do some tech debt cleanup design deck cleanup. Um, now here's one example of a command that I wasn't actually sure about shipping and it's called overdrive.

**[13:00](https://www.youtube.com/watch?v=v42opQpCy60&t=780s)** Um, I basically built this uh built this command in Impeccable that uh tries to create something completely over the top and it was kind of like a a half of a joke maybe. Um, but people absolutely are rabbit about this about this thing. Um, and they love it. Um, and so this is just one example of I mean this is not oneshotted. Uh this is a um sort of realistic event horizon shader um that I've built

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-13-26.jpg]]

**[13:26](https://www.youtube.com/watch?v=v42opQpCy60&t=806s)** for my shader library radiant shaders. But I did actually use the overdrive command for this to uh overdrive it even more uh and make it more ridiculous. So sometimes I come up with these uh commands I'm actually not sure about and I test them with the community and once it sticks uh I realize okay well there are more people who are getting joy out of this. Um oh here we go. Here we go. Okay.

**[13:51](https://www.youtube.com/watch?v=v42opQpCy60&t=831s)** Um, an adjective with nothing behind is just a nicer prompt. So, you really have to tell the agent what you mean by the word that you're using. Uh, it it has so many different meanings uh within its training materials that you

### 14:05 No auto mode, and why taste is not lab grown

**[14:05](https://www.youtube.com/watch?v=v42opQpCy60&t=845s)** really have to tell it. Um, now here's another thing. I've gotten so many requests for an automatic way of using Impeccable. So many. It's so frustrating. Like so at least once a week somebody tweets at me say like you know what would be cool just let impeccable do all the work by itself. I don't have to decide on any command anymore. That's not the point. The point is to give you a way to steer what you want to end up with.

**[14:32](https://www.youtube.com/watch?v=v42opQpCy60&t=872s)** It's never going to be a tool to oneshot design. That's not the intent. And I'll never I mean there's a pull request standing uh standing out right now that I'm going to close because of that. There is no auto and there will be no auto in my opinion and uh this is a bit awkward maybe for some of the next speakers but I think taste cannot be amplified uh sorry I think taste can be amplified I think I call this amplified craft uh and I think you can work with tools to sharpen your taste and bring out more of your taste I really do not think it can be lab ground lab grown I think it is uh taste by definition sort of is uh contextual It's cultural.

**[15:14](https://www.youtube.com/watch?v=v42opQpCy60&t=914s)** It's scars. And once everybody replicates the same thing, it starts to become really muddy and we don't think of it as taste anymore. That's my opinion. And I know this is like a hotly contested topic. Uh, but I'm not trying to solve taste with my tools. Um, that's what I got. Uh, this was about finding the right level of control for design. Thank you very much. And, uh, I think I have time for a few questions if you have any.

**[15:40](https://www.youtube.com/watch?v=v42opQpCy60&t=940s)** Thank you. >> [music]
