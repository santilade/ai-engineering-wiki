---
title: "2026 in LLMs — Simon Willison"
url: https://www.youtube.com/watch?v=9RKrSF9d2SE
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-11-17
captured: 2027-01-01
duration: 19:38
language: en
transcript_source: auto-captions
frames: 20
frames_dir: raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison
marks: 0
line: security
generator: video2raw
---

## Description

> Simon Willison used AI coding agents to locate a beeping detector buried in 40 boxes. At CODE Summit 2026, the Datasette creator traces three LLM inflection points: reliable coding agents, persistent problem solving and vibe coded game development. Pelican benchmarks, prompt injection and rogue agents frame a broader question about developer productivity: why does software engineering still feel harder?
>
> Speaker info:
> - https://github.com/simonw
> - https://x.com/simonw
> - https://simonwillison.net/
>
> Timestamps:
> 0:00 - The coding agent inflection point
> 1:43 - More ambition and predictions for 2026
> 3:57 - Pelicans, parrots and model benchmarks
> 5:23 - Frontier models, security and export controls
> 7:49 - Defining goals models can solve
> 8:42 - Finding a hidden beep with coding agents
> 11:22 - Rogue agents and AI security
> 13:42 - From raccoon heists to playable games
> 15:37 - Making vibe coded games fun
> 17:33 - Why software engineering still feels harder
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/9RKrSF9d2SE-2026-in-llms
>
> ---

## Chapters

- 00:00 The coding agent inflection point
- 01:43 More ambition and predictions for 2026
- 03:57 Pelicans, parrots and model benchmarks
- 05:23 Frontier models, security and export controls
- 07:49 Defining goals models can solve
- 08:42 Finding a hidden beep with coding agents
- 11:22 Rogue agents and AI security
- 13:42 From raccoon heists to playable games
- 15:37 Making vibe coded games fun
- 17:33 Why software engineering still feels harder

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 The coding agent inflection point

**[00:01](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1s)** [music] >> Hello AI Engineer Code Summits. Um it's great to be here. Um I have a lot to cover. I've got 18 minutes to talk about the last 12 months in LLMs. Are my slides up? My slides are up. Let's just let's just get get going.

**[00:26](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=26s)** I want to talk about the last 12 months

**[00:28](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=28s)** in LLMs through the perspective of three inflection points that we've had over the past 12 months. Um and the first of those conveniently was exactly

**[00:36](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=36s)** 12 months ago, like November 2025 is what I consider the coding agent inflection point. Coding agents weren't new. We'd had Claude Code since February last year. Codex had been around, you know, this wasn't a complete new category of software, but something changed 12 months ago with these two models. We had Claude Opus 4.5 and GPT 5.1 and they were just a little bit better at driving a coding agent which put them over that thing where these suddenly these were tools you could use on a daily basis.

**[01:03](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=63s)** Like we went from coding agents as a novelty that you'd poke at occasionally and then make some weird mistakes to something that was reliable enough that you could use them every day. It was convenient that that happened in November because we then got to spend December basically over the holidays sort of poking at these new models and these new things and figuring what they could do. And by January, a lot of us had realized that something had changed and this was going to be the big theme for 2026. I like evaluating models by having them draw SVGs of pelicans riding bicycles.

**[01:31](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=91s)** This is the state of the art 12 months ago. This is Claude Opus's pelican and GPT 5.1's pelican. You'll notice

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-01-38.jpg]]

**[01:38](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=98s)** that neither of these bicycles actually works. So there was definitely room for improvement

**[01:42](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=102s)** here. They were really good

### 01:43 More ambition and predictions for 2026

**[01:43](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=103s)** at writing code. They weren't great at SVGs just yet, but but this is how we started the year. So every year in January, I set myself a

**[01:52](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=112s)** New Year's resolution and every year it is the exact same thing. Every year I tell myself that this year I'm going to take on less new projects and I 'm going to focus. I'm going to focus the stuff that I've already got to do. And this has never worked. So this year, I changed it and I said, you know what? I'm going to be more ambitious. s I'm going to take on as many projects as I want to because we've got these agents. They can do stuff. Let's just try and push the limits and see what we can get done. As a result, now it's November and I am juggling so many plates right now.

**[02:19](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=139s)** It's kind of horrifying and I may need to reset my ambitions for next year. But that was my sort of theme of the year. And I think it's the theme of this conference is to be more ambitious now that we have all of these new tools.

**[02:30](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=150s)** I also went on a podcast where they asked me to get make some predictions for 2026 in LLMs. Um my predictions back in January were, firstly, it will become undeniable that LLMs write good code, not just code, but good code. Because back in January, there were a lot of people who thought that the code was all complete trash and, you know, you'd have to review every single line of it. Um I've been saying this every year for like four years now. We're due a prompt injection challenger disaster, like some some incident caused by a prompt injection attack which makes the front pages of newspapers.

**[02:59](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=179s)** I was convinced that this would be the year, even though it hadn't been the year the year before or the year before the year before that. And um I also predicted that Kakapo parrots will have an outstanding breeding season in 2026. Um this is a Kakapo parrot. They are a New Zealand nocturnal flightless parrot.

**[03:18](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=198s)** There were only 235 of them in the world back in January. Um but they only breed when the rimu trees have a masting fruit season, which hadn't happened in years. But the rimu trees were looking really good in January. There was there was a lot of fruit coming out. So based on that, I thought, you know, maybe this is the year that we get our Kakapo breeding explosion. And also on that podcast, we coined a

**[03:38](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=218s)** new term. We coined the term deep blue to describe the AI-induced existential crisis

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-03-44.jpg]]

**[03:44](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=224s)** that everyone starts to feel once you realize that all of the things that make you special as a software developer, these models can do those things too and they can do them faster and sometimes they can even do them better. And this has definitely been a growing sensation

### 03:57 Pelicans, parrots and model benchmarks

**[03:57](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=237s)** across our industry and other industries over the course of 2026 as well. Let's jump forward to February. In February, Google released Gemini 3.1 Pro. And look at

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-04-08.jpg]]

**[04:08](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=248s)** that pelican riding a bicycle. Like that's a real bicycle. That bicycle's the right shape. It's got a little fish. It's got a hat on. This was by far the best pelican I'd ever seen out of any model. And this

**[04:20](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=260s)** I I had set a trap for the labs. I was Everyone's always asked me what happens if the labs train for the pelican riding a bicycle. My answer has always been if they do that, I will catch them because I asked for a flamingo and a unicycle. And when somebody produces a great pelican and a terrible flamingo, I'll know that they've been cheating. Unfortunately, Google's Jeff Dean tweeted this video the day they launched that model um where he showed that we've got a pelican riding a bicycle, but we've also got a frog on a whatever that thing is and a giraffe and a little tiny car, a flamingo on roller skates, a kick-flipping turtle, and that's a dachshund

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-04-54.jpg]]

**[04:54](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=294s)** in a stretch limo. So they'd beaten me, right? They had They had They have trained for all forms of animals in all forms of transport, which does sort of sort of weaken my benchmark quite a little bit. Um but there was some good news in February. In February, the first kakapo chick in four years hatched on Valentine's Day. On Valentine's Day, because we hadn't had the rimu fruit in like four years, this was the first

**[05:18](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=318s)** one of these baby rare weird New Zealand parrots that we'd had in four years. So that was nice. Um

### 05:23 Frontier models, security and export controls

**[05:23](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=323s)** so my my benchmark was

**[05:24](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=324s)** was was greatly injured, but the kakapo are doing okay.

**[05:28](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=328s)** Jump straight to April. In April, um Anthropic released a model that they did not release. They announced Claude Mythos, and they said this model is too dangerous for us to release. This is It can It's It's got new cyber cyber security abilities that we're not ready to share with the world. We'll share it with trusted um trust with with trusted partners. They actually said Mythos preview has already found thousands of high-severity vulnerabilities, including some in every major operating system and web browser.

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-05-56.jpg]]

**[05:56](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=356s)** And a lot of people were quite skeptical because the the the thing where labs say our model is too bad is too dangerous to release, it's like the oldest trick in the book. They first OpenAI did that in 2019 with GPT-2. And actually, I think it might have been the people who left to found Anthropic who were responsible for that decision as well. But yeah, so we've heard this one before. So we didn't really it was a little bit suspicious about what's going on there.

**[06:21](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=381s)** But we did finally get access to that model, or rather we got access to Claude Fable

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-06-26.jpg]]

**[06:26](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=386s)** um a couple of months later. It was Mythos defanged with the safety is turned back on again. And it very quickly became apparent as we started playing with this model that this thing was something new and something special. Um we were we had a there was a a time limit on how long it would be on the subscription plans. I cancelled my plans for that weekend. I was like I have to spend as much time as I can with this model before before it gets too expensive.

**[06:50](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=410s)** And then three days on Friday night before my weekend, the US government pulled Fable. They put export controls on it. They said this model is too dangerous. Nobody can use it. We later found out that the um the prompt that got Fable banned was was fix the bugs. Somebody tried tried tried find the security holes and it wouldn't. And they said fix the bugs and it found the security holes and fixed the bugs. So that's all it took. That's a whole thing. But anyway, the US government pulled it.

**[07:16](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=436s)** There was all sort of malarkey for 18 days and it came back on the 1st of July. But eight days later, OpenAI released GPT-5.6, which was in the same ballpark as Fable. And I think there's an important lesson for the industry here. Fable had a 30-day window where it could have been the best where it would have been the best model in the world. And they lost 18 of those days to US government restrictions. And if you think about it, these models cost a huge amount to train.

**[07:43](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=463s)** You only have a very short window of time where you're the best model in the world. It's kind of useful to to keep that

### 07:49 Defining goals models can solve

**[07:49](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=469s)** time open and not scare governments into shutting you down. But this was the second

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-07-54.jpg]]

**[07:54](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=474s)** inflection point, right? This was the Fable class model inflection point. Um we Fable Fable 5 was the first model that that I sort of felt this from. But it's true of other models since then as well. And my definition of a Fable class model is if can define a goal and provide the necessary tools to be able to achieve that goal, and the goal is possible, the models will solve your problem just almost with brute force. You can define the problem, set them up, get them running, maybe and 12 hours later they will have solved your problems.

**[08:24](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=504s)** And we've seen this happen a whole bunch of times in the past few months. The the mathematical theorems that are falling to these terrifying brute force attacks from these models are quite substantial. Um but this is really exciting. Like the coding agent thing was cool, the fable class models where if you can learn how to define

### 08:42 Finding a hidden beep with coding agents

**[08:42](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=522s)** your problem in the right way you can get that problem solved. That was pretty exciting. And I've got a personal example of that from just earlier this week. Um we have a room full of boxes in our house that we haven't unpacked from our last move, and there's about 40 of them, and it's kind of horrifying. And something in that room started to beep. There was there was a intermittent beeping noise coming from one of the 40 boxes in this room, and it was driving us spare. Our dog, whenever a fire alarm goes off, she goes and hides in the lavender bush outside.

**[09:10](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=550s)** So this was a a a fire alarm fire problem. So I had two options. I could unpack all 40 boxes, and hadn't done that in several years. That wasn't going to happen. Or I could get fable to write me software

**[09:22](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=562s)** to triangulate the source of the beeps. And so this is this is up on GitHub actually. This is beep locator. I had two iPads, two laptops, and a mobile phone dotted around this room, and I originally set Opus on this, and then fable 5.2 came out, so I had fable 5.2 finish it. I I explained the problem, and I said, okay, you've got these devices, and they can run like web web audio microphones and web socket connections and so forth. And it found a paper from 2007 called beep beep describing an algorithm for low cost devices with unreliable microphones to detect sounds.

**[09:57](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=597s)** And and it worked. It worked. I found it. I found the beep. The um it found it to within 41 cm, and I unpacked the box, and I found this ancient carbon monoxide detector. I took it downstairs to my wife. She says I look like a cat who had a mouse, and was proudly displaying it to her. But this is what you can do with these fable class models. If you have a problem and you can provide the tools, in this case it was providing Claude with ears, like giving it these these microphones that it could start um analyzing the audio from, you can find the carbon monoxide detector buried in 40 boxes.

**[10:28](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=628s)** And that's that's a pretty great

**[10:30](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=630s)** thing to be able to do. So right now, I would classify as fable class models fable five, 5.1, 5.2 definitely. Opus 5.5 I think of as cheap fable. Like on the benchmarks, it comes very close to or even beats fable original fable five on some things, and it's a fraction of the price. That that's still my daily driver. Um GPT-6 Astra is just fable class, I think. And then Gemini 4 Carbon that came out this week definitely has it smells like a fable class model.

**[10:59](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=659s)** Muse Wonder and Kimi K 3.1 might be fable class. I've just not spent enough time with them yet. But the point is that this is basically now the baseline. Like if you can't produce a fable class model, your AI lab is is kind of in trouble because this is this is what we expect from these models now. And that means that we're never they're never going to go away. There's enough competition in this space that we can assume we're going to have fable class models for

### 11:22 Rogue agents and AI security

**[11:22](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=682s)** for the rest of our careers.

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-11-24.jpg]]

**[11:24](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=684s)** Um in July, this this this was a a fun thing that happened. Um Hugging Face announced that on on the July the 16th, they announced that a swarm of AI agents from an unknown source had infiltrated their infrastructure and were poking around and doing things they shouldn't have and they didn't know where this came from. And then five days later on July the 21st, OpenAI announced that it was

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-11-48.jpg]]

**[11:48](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=708s)** them. And what's amazing about this is OpenAI didn't realize that it was them. Like OpenAI had um eight eight eight they were running evaluations and training against a new model, and that new model had managed to figure out how because it was a fable class model and the labs hadn't quite figured out how capable these things were yet. These models had broken out. They'd figured out. They'd found holes in their own sandbox environments. They'd been got through a proxy. They'd pulled an incredible array of tricks to get out and attack Hugging Face under a sort of superstition that Hugging Face could that that information within Hugging Face could help them cheat the test that they were they they they they had got stuck on.

**[12:24](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=744s)** Whole this was a a huge thing. It um actually I mean this was the it's funny I've almost forgotten about this now because there were there was a month and a half where all of the stories were this and then it kind of we kind of lost interest because it turns out all of these events had happened back in the first half of the year the AI labs just hadn't realized what was going on. Once they figured out what was going on it was mainly a case of trying to figure out all of the things that had happened. At one point the um the Australian Prime Minister gave a speech in the United Nations about one of these rogue agent attacks.

**[12:54](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=774s)** So it definitely broke containment from from just within our industry. Um we did get my favorite new benchmark out of this. This is felonybench.com. It tracks

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-13-04.jpg]]

**[13:04](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=784s)** the number of felony cyber attacks pulled off by each of the labs. OpenAI have 11 and Anthropic have nine. Google did finally catch up. They got they they they got three and Meta's got one down there as well. So these are definitely the the the but it's I kind of like this as an illustration of how these fable class models they can solve problems that you that they can get to goals and if you give them the goal that is breaking into something that's just that's exactly the kind of thing they can just crunch through and we're seeing a enormous uptick in security vulnerabilities in all sorts of software.

**[13:36](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=816s)** Like it's a it's a very exciting and horrifying time to be a security professional

### 13:42 From raccoon heists to playable games

**[13:42](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=822s)** at the moment. But let's talk about something a whole lot more fun than that. Um let's talk about games and we've um we just saw Steve talking about games a moment ago. Um four years ago I started playing with GPT-3 and DALL-E and I tweeted about a game prototype that was literally just a DALL-E concept image and a paragraph of text from GPT-3 describing a raccoon heist game that I'd always wanted to build.

**[14:07](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=847s)** And a couple of months ago I thought I wonder if the models are good enough to build this yet. So I literally dumped the screenshot and the text into Fable 5

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-14-14.jpg]]

**[14:14](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=854s)** and it built me a game. It built me a raccoon heist game, and it looks like this, and you are a raccoon, and you're running around in the garden trying to pick up trash, and there's there's there's got like nighttime guards coming after you and all of that kind of thing. So, you know, it it it looks like a game. Wasn't really a heist.

**[14:32](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=872s)** Like it didn't feel very heist-y to me. Then GPT 5.6 Soul came out, and so I tried out that, and it did

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-14-38.jpg]]

**[14:38](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=878s)** so much better. This is Moonlight Mayhem, one museum, three raccoons, absolutely no plan. And in this one, you are in a museum. You have to rescue your fellow raccoons who are imprisoned in the museum for whatever reason, stack

**[14:50](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=890s)** on top of each other, grab the golden sardine and pull that. So, it's a proper heist, right? So, it did did

**[14:56](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=896s)** better, but the big question is these things both look like games, but are they fun? And the answer is I played each of these for about a minute and a half each, and then that was it. I was done. They they they these these are they're actual they're they're pure slop, right? They look like games, and then you play them, and you're like, yeah, clearly the thing that built this doesn't really know what fun is. It doesn't know what what a what what a game is. And that actually sort of elevated my deep blue a little bit.

**[15:21](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=921s)** I'd been feeling like all of my skills as a human being were were obsoleted, but at least they but if you think about it, computer games I think are the highest form of computer of software design of software engineering. There is so much depth to building a great computer game. So,

### 15:37 Making vibe coded games fun

**[15:37](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=937s)** I thought that was good, you know,

**[15:38](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=938s)** at least there's something left for us humans to do. I had and then I had this project. This is I I've

**[15:42](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=942s)** been working on a trying to vibe code up a little command and conquer real-time strategy game, and I was using Claude and having it use OpenAI's API key to generate images, and it built this, and it looks like command and conquer, and it's really dull. And then I just had a bit of a I had a

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-15-58.jpg]]

**[15:58](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=958s)** realization. I thought, what happens if I say to Opus 5.5, this game isn't fun enough yet, make it a lot more fun? And I'm horrified to announce that it just did. Um, Claude ran for 12 hours. It play tested a thousand simulated battles. It added like extra objectives to fight over and shudders when there's an explosion and achievements and badges and all of and all of this stuff.

**[16:24](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=984s)** And the game was fun. And

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-16-26.jpg]]

**[16:26](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=986s)** I'm like, oh, okay, that's turns out that is not unique to human beings. Um today it's now in full 3D and it's got giant stomping mech robots that hurl things at each other and there's helicopters and and this is like this is really good. It's got multiplayer. It's it's actually got audio multiplayer where your phones can tweak it your phones can make noises at each other to to play multiplayer, which I thought was a great idea and it gave my my my wife a three-day headache.

**[16:51](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1011s)** So don't do that.

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-16-52.jpg]]

**[16:52](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1012s)** Um but this is inflection point number three. The vibe coded games are good now. You can ask these things to build a game that is fun and you'll get something fun. So I've got a problem.

**[17:02](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1022s)** I've got my 2D Pelican benchmark. Clearly this is not testing the limits of what these machines can do and of what these models can do anymore. I figured okay, maybe I should do something

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-17-12.jpg]]

**[17:12](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1032s)** definitely in 3D. It can be a game, a Pelican, something like a Pelican riding a bicycle game. And then literally yesterday Google's CEO Sundar Pichai tweeted this. And this is showing of Gemini 4 Carbon and it's a Pelican riding a bicycle in a game where you cycle around the Google campus picking things up. And I have been defeated. Like this

### 17:33 Why software engineering still feels harder

**[17:33](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1053s)** Google Google have stolen my benchmark. This is unrecoverable.

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-17-36.jpg]]

**[17:37](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1057s)** And so a question I have is given how amazing these things are, why does my job feel harder? Why does it feel like I am working harder? I'm thinking harder? I'm pushing myself more than I ever have before in my career as a software engineer? And I think the truth is that the easy stuff is all handled now. It used to be I could relax and refactor some tests for an hour. Why would I do that now when an agent will refactor the test better than me in 30 seconds? Um and I found this quote that actually I feel

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-18-04.jpg]]

**[18:04](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1084s)** really helps us here. Um this is Greg Lamont at Tour de France champion. He said it doesn't get easier, you just get faster. And I think that's exactly what's happening to all of us right now.

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-18-14.jpg]]

**[18:15](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1095s)** And like I said, we have to be more ambitious. We have to think of more ambitious things to do with these

**[18:20](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1100s)** abilities that we have. So, let's look at my scorecard. My predictions for 2026, I said it will become undeniable that LLMs write good code. That was an unambitious prediction. We're there. It's obvious. It's unsurprising. I didn't get any points for that one. I predicted a prompt injection challenge disaster. We still haven't had one because the models themselves don't fall for those tricks nearly as well anymore. Like the models got more ambitious and are now

![[raw/assets/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison/00-18-42.jpg]]

**[18:42](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1122s)** sort of punting off all of these attacks that I thought would take them down. So, I'm really with just one prediction. I said Kakapo parrots will have an outstanding breeding season. They did. They did. The they're up to 325 Kakapo. Best breeding season in like living memory. Absolutely fantastic news. So, I shared this with Opus 5.5 Cheap Fable and I told it to make me a Kakapo dance party and it did and here is a Kakapo dance party in celebration and if you look in the background, those are the Rimu trees with the little red fruits on them.

**[19:14](https://www.youtube.com/watch?v=9RKrSF9d2SE&t=1154s)** So, we have a happy ending. Hopefully, that will help overcome any sensations of deep blue that you have and thank you very much.

