---
title: "\"I've never seen anything scarier than an LLM with tool calls.\" — Erik Meijer aka @HeadinTheBox"
url: https://www.youtube.com/watch?v=-CnA2lGfymY
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-07-13
captured: 2027-01-01
duration: 21:13
language: en
transcript_source: auto-captions
frames: 9
frames_dir: raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls
marks: 0
line: security
generator: video2raw
---

## Description

> AI agents today execute on blind trust, and the failure modes are already in the headlines: a dealership chatbot agreeing to sell a $76,000 Chevy Tahoe for $1, a coding agent wiping a production database during a code freeze, an "agent skill" quietly installing a keylogger on a developer's machine. 
>
> These are not edge cases. They are the predictable consequence of allowing agents to act without any mechanical guarantee of correctness or safety. Execution is irreversible. You cannot unsend a message, unwire a payment, or un-delete a database. In that regime, permitting an unsafe action costs far more than withholding a safe one, and thus the economically rational choice is to refuse to let agents act on unchecked intent alone. 
>
> Automind is an agent harness that enforces this discipline by construction. Before any action runs, the agent must submit its execution plan together with a machine-checkable proof of safety and correctness, written in Universalis, a literate logic programming language designed to be read by humans and verified by machines. A small, auditable checker decides whether the plan is allowed to execute. By left-shifting the trust boundary, we no longer have to trust the agent's proposal, or even its proof; only the checker. Policy compliance becomes a static property, established before the first side effect. We can finally demand formal proofs, not vibes, from the agents we deploy.
>
> More about Erik: https://x.com/headinthebox
> and automind: https://spawn-queue.acm.org/doi/pdf/10.1145/3676287
>
> Erik Meijer has spent more than three decades designing programming languages and developer tools that help humans express intent more clearly to machines. His work has influenced languages and technologies including Haskell, Mondrian, Cω, C#, Visual Basic, Dart, Hack, LINQ, and Rx. Today, he is building Universalis, the world's first programming language for AI agents. By combining formal verification with large language models, Universalis aims to make agentic systems safe, transparent, and trustworthy enough for real-world knowledge work.
>
> Timestamps
>
> 0:00 Introduction and purpose of the talk
> 1:54 The inherent dangers of AI and accidental file deletion
> 3:39 The history and impact of LLMs (the "Pandora's box")
> 5:36 The problem of prompt injection and model safety
> 7:03 Formal verification and using Lean for safety proofs
> 10:45 The introduction of tool calls and the leap into chaos
> 13:59 The "lethal trifecta" of AI risks
> 14:13 The proposed solution: "air-gapping" the agentic loop
> 16:36 Refying plans into programs and using Free Monads
> 19:17 The concept of proof-carrying code and summary
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/-CnA2lGfymY-i-ve-never-seen-anything-scarier-than-an-llm-with-tool-calls-erik-meijer-aka-headinthebox
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Introduction and purpose of the talk
- 01:54 The inherent dangers of AI and accidental file deletion
- 03:39 The history and impact of LLMs (the "Pandora's box")
- 05:36 The problem of prompt injection and model safety
- 07:03 Formal verification and using Lean for safety proofs
- 10:45 The introduction of tool calls and the leap into chaos
- 13:59 The "lethal trifecta" of AI risks
- 14:13 The proposed solution: "air-gapping" the agentic loop
- 16:36 Refying plans into programs and using Free Monads
- 19:17 The concept of proof-carrying code and summary

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Introduction and purpose of the talk

**[00:01](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1s)** [music] >> Please welcome

**[00:14](https://www.youtube.com/watch?v=-CnA2lGfymY&t=14s)** to the stage the research scholar at Live Nets Labs, Eric Meyer. >> Well, um can you go back one slide?

**[00:42](https://www.youtube.com/watch?v=-CnA2lGfymY&t=42s)** Sorry. All right. Good afternoon, everybody. Thanks for being here after a long day of talks, exhibits, side effects. Oh, sorry, that was the side events. Um I hope that um you have as much fun watching this talk as I had uh creating it. Um let me first get this out of the way.

**[01:07](https://www.youtube.com/watch?v=-CnA2lGfymY&t=67s)** This is not a product pitch or announcement or anything. It's a 20-minute tutorial of how you can use elementary type systems and compiler knowledge to make AI provably safe. And I'm sharing all my secrets with you today. Um hopefully to kind of inspire some of you that next year you will have a booth downstairs where you have kind of like, you know, created a provably safe agentic harness.

**[01:39](https://www.youtube.com/watch?v=-CnA2lGfymY&t=99s)** Um or who knows, maybe some of you have already solved it. Let me know, and then, you know, we can grab a coffee instead of doing this talk. Um with that out of the way, let's get going. Um while

### 01:54 The inherent dangers of AI and accidental file deletion

**[01:54](https://www.youtube.com/watch?v=-CnA2lGfymY&t=114s)** I was preparing these slides, and I'm sorry that I was multitasking, but I was site five coding on the side. Um and then, when my attention waned for a second

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-02-06.jpg]]

**[02:06](https://www.youtube.com/watch?v=-CnA2lGfymY&t=126s)** because I was trying to convince the model to draw some pictures that it didn't want to do, and you will see some of these pictures later. You can guess which ones were rejected. Suddenly, wham! Claude code deleted one of my files. And I'm sure this has happened to you before. Um or maybe not. Maybe you always kind of like, you know, run everything with no permissions, and then you say yes, yes, yes.

**[02:34](https://www.youtube.com/watch?v=-CnA2lGfymY&t=154s)** But I like to live dangerously. Um but I'm convinced that if there's anything between the model's goal and where the model currently is, it will do everything that it can to reach that goal, including killing us or deleting your files or deleting your database. So, I think that these models are intrinsically very, very dangerous, and we have to tame them.

**[03:02](https://www.youtube.com/watch?v=-CnA2lGfymY&t=182s)** So, that's what my talk is about. Um So, let's kind of like, you know, start this story. Um and it's, I think, a very, very sad story, but also a scary story of how we as an industry got to this point where we are about to let normal people, the general public, give control of their computers, their finances, their whole personal lives over to AI agents.

**[03:31](https://www.youtube.com/watch?v=-CnA2lGfymY&t=211s)** And we don't have any protection in place. Um I think that's very sad and very scary. Um so, let

### 03:39 The history and impact of LLMs (the "Pandora's box")

**[03:39](https://www.youtube.com/watch?v=-CnA2lGfymY&t=219s)** me tell you the story how we got there, and I will kind of like have some characters uh like Claude, and we will see Dario, Daniela, Sam, Bernie. Uh but um the main character is is our friendly pit cloud here. Um

**[03:58](https://www.youtube.com/watch?v=-CnA2lGfymY&t=238s)** I think you can all remember um November 30, 2022. This was a kind of like a very special day in in history because this is the first time that you could speak to your computer. You could say, "Hey, summarize my emails." And it would you know, um answer you in perfect English. Um I think for me at least that was magic, but I think most of us didn't realize that by introducing this innocent-looking function here, LLM, that takes a question and returns an answer, that that would open Pandora's Box and that would change our history forever.

**[04:39](https://www.youtube.com/watch?v=-CnA2lGfymY&t=279s)** Um but before we go continue the story, this conference is called AI Engineer. All right, so we are engineers and maybe we're the last generation of engineers that still understand what this is, what code is. Um or maybe most of you have already forgotten what code is because all your code is written by agents. But if we look at this signature here, it says it the LLM takes a question and returns an answer.

**[05:09](https://www.youtube.com/watch?v=-CnA2lGfymY&t=309s)** The question and answers are not strings. They are very complicated JSON structures and they get more complicated every day, every time a new release of APIs comes out. But for this talk, we can just assume that question and answer are just opaque types. We we don't care about how they look like. We do care about what they represent. Um Now, anyway, the euphoria of like these

### 05:36 The problem of prompt injection and model safety

**[05:36](https://www.youtube.com/watch?v=-CnA2lGfymY&t=336s)** LLMs as being great tools didn't last very long. And just when we thought that we have eradicated the smallpox of computer science,

**[05:46](https://www.youtube.com/watch?v=-CnA2lGfymY&t=346s)** SQL injection, it came back with a vengeance because the bad guys discovered that you can trick LLMs using prompt injection and LLMs have no distinction make no distinction between code and and and text and so they're very very easy to trick and this I think is a bigger problem than SQL injection ever was.

**[06:11](https://www.youtube.com/watch?v=-CnA2lGfymY&t=371s)** Um but it was not prompt injection only that made LLMs kind of like have a bad rap. LLMs are trained on the whole internet and there's like a lot of good stuff on the internet but also a lot of bad stuff like how do you create a bomb? How do you synthesize drugs? How do you hack into people's systems? And the leaders of the big foundation labs they got a little bit worried that the that the government would interfere and regulated the industry so they told their PhD researchers go find a solution for this problem right now AND QUICK.

**[06:48](https://www.youtube.com/watch?v=-CnA2lGfymY&t=408s)** COME ON, SOLVE IT BEFORE YOU KNOW the the government steps in. Um and here the PhD types since they're PhD types they thought long and hard about the safety problem and they came

### 07:03 Formal verification and using Lean for safety proofs

**[07:03](https://www.youtube.com/watch?v=-CnA2lGfymY&t=423s)** up with a new interface for LLMs. That's this kind of scary on the right. Look at that. What does it say? There's like some sigma Greek symbols, there's proofs, whatever. Well, that is Lean. Probably you have heard of Lean. Anyone here heard of Lean? Lean is now like the hot thing, right? Like VCs are are writing like multi-billion dollar checks if you just say that you're doing something with Lean.

**[07:32](https://www.youtube.com/watch?v=-CnA2lGfymY&t=452s)** And of course these PhD types researchers are using Lean and you have to suffer because of that. Um now let's first look at the signature in a slightly simpler language called um Daphne. And what this thing says is that

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-07-50.jpg]]

**[07:50](https://www.youtube.com/watch?v=-CnA2lGfymY&t=470s)** the LLM takes a question, returns an answer. It requires this question to be proper, which means that it's not an offensive question, and then the model returns a safe uh answer. And this thing is proved automatically. So, if you give it a proper question, it gives you a safe answer. Um Now, I think there's too much attention for Lean. I'm a recovering type-a-holic and math addict.

**[08:18](https://www.youtube.com/watch?v=-CnA2lGfymY&t=498s)** Um I love Lean, but there's many, many other theorem provers and uh model checkers out there like Isabelle, Rock, PVS, TLAPlus. Um but Lean is the grease that got like, keeps the VC money pumps going. So, I will use Lean um today. So, here here's the got like, you know, the the uh interface again in Lean.

**[08:44](https://www.youtube.com/watch?v=-CnA2lGfymY&t=524s)** And now in Lean, you don't do automatic theorem proving. If you're like a Lean expert, you will say, "Eric, well, we have grind in Lean, but let's got like, you know, put that aside for a minute." Um but in Lean, you have to both show that the how to compute the the result type, and you have to do the proof by hand. Um so, it's it's slightly different than um the Daphne example.

**[09:12](https://www.youtube.com/watch?v=-CnA2lGfymY&t=552s)** But if you think about this thing for just a single nanosecond, you will realize that it's impossible to write a formal proof that an answer

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-09-23.jpg]]

**[09:23](https://www.youtube.com/watch?v=-CnA2lGfymY&t=563s)** is safe or a question is proper. Um and that is why there are at least a hundred startups down here in the exhibition hall that are using LLMs as a judge, because this is not something that you can formally specify. What does it mean that an answer is safe? That's not a mathematical property. Um And of course, if you own a foundation model like these guys, you don't need external LLMs as a judge. You just um bake it into the weights and you call it the model is aligned.

**[09:52](https://www.youtube.com/watch?v=-CnA2lGfymY&t=592s)** Um But unfortunately, trying to bake alignment into the model is not foolproof and models get routinely jailbroken. So, they had to go to the Pope and ask it to get like, you know, um bless their model that it's safe. Um Now, I think it's terrible if like a model says something offensive, but those are just words. And ultimately, the words are are like they just like, you know, they drip off your body.

**[10:21](https://www.youtube.com/watch?v=-CnA2lGfymY&t=621s)** They don't do anything. Some human has to act on words to make them dangerous. Um and so, maybe that is what they mean by broadly safe um when Anthropic uh uh talks about safety um because it's still a human involved. But then something terrible happened. Something really terrible happened that changed the world forever.

### 10:45 The introduction of tool calls and the leap into chaos

**[10:45](https://www.youtube.com/watch?v=-CnA2lGfymY&t=645s)** And that is in June 2023, OpenAI announced tool call support in GPT-4. And of course, all the other vendors

**[10:56](https://www.youtube.com/watch?v=-CnA2lGfymY&t=656s)** rushed out to copy this. This is called the principle of minimum differentiation and that is why all these APIs uh look the same. Um Now, the act of adding tool calls changes AI safety from a philosophical debate to something that causes real danger. You could say tool calls give the model claws in addition to a mouth. Or you can say tool calls is like handing a gun a loaded gun to them.

**[11:25](https://www.youtube.com/watch?v=-CnA2lGfymY&t=685s)** But of course, nobody listens to me. Everybody ignores what they say. And these guys just went ahead and have shipped tool calls. They just, yeah, just just do it. Now, let's go back to like this is AI engineering conference. So, let's look at what is the difference in the signature of LLMs when they add the tool calls.

**[11:50](https://www.youtube.com/watch?v=-CnA2lGfymY&t=710s)** And it's just that little IO there, and of course it messes up the the formatting of of the the um uh signature. But, if you look at the picture, there what you show, now suddenly Claude goes from like a nice puppy to a dangerous thing. Look, it has all these dangerous tools.

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-12-10.jpg]]

**[12:10](https://www.youtube.com/watch?v=-CnA2lGfymY&t=730s)** And now it becomes scary, right? I've never seen anything scarier than an LLM with tool calls. Um now, if you look at this, this is like a like a small step for a type, but a giant leap for chaos. Why is that? And that is because this IO says that in order to compute the answer, the agent has to go through the agentic loop, and it's doing side effects. So, while it's producing the answer, it might empty your bank account, it might delete your files, and then it gives you a safe answer.

**[12:42](https://www.youtube.com/watch?v=-CnA2lGfymY&t=762s)** But, who cares about the safe answer when all my files are gone? Right? So, that's why I say it, it's a giant leap for for chaos. Um again, sorry, this is an engineering conference. Let's look at this type IO. And you don't have to understand it, but just see that there's a type there called real world. Yes, Lean, this is a direct thing, has a type called real world. And why is that?

**[13:08](https://www.youtube.com/watch?v=-CnA2lGfymY&t=788s)** Because something of type IO will mutate the real world. So, it warns you, don't use this because it can make irreversible side effects. Um like deleting your files. >> [snorts] >> So, Solomon Heikes um last year this conference called an AI agent, an LLM that's wrecking its environment in a loop. And I think he's a hero. I don't know if Solomon is here this year, but I think he should he deserves uh deserves a round of applause.

**[13:39](https://www.youtube.com/watch?v=-CnA2lGfymY&t=819s)** Um because I think this is the right definition of an AI agent. Um by the way, this was one of the pictures that I had trouble to generate because it it clearly depicts violence. And so it's a kind of an unsafe thing, right? I have a picture that depicts violence. Um

### 13:59 The "lethal trifecta" of AI risks

**[13:59](https://www.youtube.com/watch?v=-CnA2lGfymY&t=839s)** so are we doomed? Well, our agents have access to private data. They have untrusted content like the prompt injections. And now we give them tools. Simon Willison calls this the lethal trifecta. Um what can we

### 14:13 The proposed solution: "air-gapping" the agentic loop

**[14:13](https://www.youtube.com/watch?v=-CnA2lGfymY&t=853s)** do about this? Well, um I don't know if you've seen the Dutch soccer fans, they have the famous march where they say to the left left left or to the left left left to the right right right. This is actually the secret to solving this problem. The Dutch team got eliminated yesterday, so you have to see me do the dance. Um but all that we're doing is we're pushing this IO to the right to the right.

**[14:40](https://www.youtube.com/watch?v=-CnA2lGfymY&t=880s)** And what you now see is that the tool belt of Claude goes to the left to the left. And suddenly Claude is a nice puppy again. Because instead of executing the agentic loop, it creates a plan and

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-14-54.jpg]]

**[14:54](https://www.youtube.com/watch?v=-CnA2lGfymY&t=894s)** says here is a plan to do the agentic loop. And now Bernie will take that plan and will execute it. And we all trust Bernie, right? Bernie is a good guy. All right. So just to kind of like show it here. So in some sense what we're doing, we're air gapping the agentic loop from the agent. So we don't let the agent run the agentic loop. Before the agent run it, we want to be able to check it.

**[15:22](https://www.youtube.com/watch?v=-CnA2lGfymY&t=922s)** All right. Now, the problem is that if you get the value of type IO of A, um that's a really a black box. And the Lean manual says that if it's a black box, you cannot reason about it. So, even though Claude now gives us this plan, there's we cannot look into this plan. Lean doesn't allow us to do it. By the way, this is another picture, right? That's that's promotes drugs use and the model let me do it.

**[15:49](https://www.youtube.com/watch?v=-CnA2lGfymY&t=949s)** I'm a good hacker, yeah. I can just make it do forbidden pictures. Um So, if we look at the Lean again, what you see here is that the model now computes an answer, but it doesn't compute the answer, right? It creates an an IO of answer. So,

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-16-06.jpg]]

**[16:06](https://www.youtube.com/watch?v=-CnA2lGfymY&t=966s)** this is a plan to generate the answer, and then it creates a proof that this um that that plan is safe. And the the nice thing is here that you can get at that proof without having to run the agentic loop. But, unfortunately, as I said, like this proof, if it's like something of type IO, it's useless. Ah, What can we do about that? So, I keep like moving you guys forward, and then we never get to the final answer.

### 16:36 Refying plans into programs and using Free Monads

**[16:35](https://www.youtube.com/watch?v=-CnA2lGfymY&t=995s)** But,

**[16:37](https://www.youtube.com/watch?v=-CnA2lGfymY&t=997s)** there's one last trick, and you see the the researchers here are becoming more much more sophisticated instead of the flat 2D ones in the past. Now, they're like real people. Um And what is better than creating a plan of type IO of A is creating a program that represents an expression of type IO of A.

**[16:58](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1018s)** Ooh, that sounds very meta, right? Um Not meta in terms of meta. I don't think they're very meta, but um meta in the terms of like you know, like meta. You You know, you know what I mean. Um And again, it's a small step for a signature, but a giant leap for safety. Because now the model returns an expression, a program that represents a computation.

**[17:27](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1047s)** If you know link or C#, you will recognize that this is one of the tricks that I always use. If you know Lisp, this is of course second nature for you. I cannot

**[17:38](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1058s)** have like you know, have a talk without talking about monads. So, if you ask yourself, what is this expression thing? Well, that's just a monad, but it's not just a monad, it's a free monad. What is a free monad? It's a monad that loves tie dyes. Um And now if you look at the the signature of the the property to prove that something is safe, you see

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-18-02.jpg]]

**[18:02](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1082s)** that it takes an expression of a computation that returns an answer. Um and if you have taken any compiler course in college, you know that it's trivial to do data flow analysis, type checking, and so on on programs. Right? So, now we're safe, we're home safe. And Jeff Huntley wanted to remind you that we can solve the drive factor problem just by doing taint analysis on these expression on these programs.

**[18:30](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1110s)** Okay, this is the last code I will show you because I'm running out of time, but just want to show you here that, you know, you now have a simple

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-18-38.jpg]]

**[18:38](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1118s)** inductive recursive interpreter for this language and you have a simple inductive proof. And the models can generate these proofs. So, to um recapitulate like the summarize, what we did is we went from unhinged LLMs that were like you know, could give bad answers to ones that were aligned, then we saw how tools wrecked it, then we solved that by deferring execution, so by air gapping the LLM from the tools, and then the real solution was to rewrite the plan into a program and a program that we could prove to be safe.

### 19:17 The concept of proof-carrying code and summary

**[19:17](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1157s)** Now, you would say, "Eric, oh, you're a genius." No, I'm my brain is the size of a peanut. This is something that's called proof-carrying code and it was

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-19-26.jpg]]

**[19:26](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1166s)** invented by academics in the 1990s and I'm just stealing it. Um, all right. At the higher level, if you didn't understand the code, three points. Agents are dangerous until proven safe, so you should never ever let your agents do something unless you can absolutely prove that it's safe. And the language that this agents generated was not designed like normal users don't understand free monads.

**[19:53](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1193s)** Doesn't matter. It's a machine that consumes it. It's a machine that generates it. It's a machine that proves it. So, we should stop designing languages for humans and it's all basic, only requires programming 101. Um, there we go. All right. That's it. Um, the end of the story.

**[20:12](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1212s)** If you're curious to play with this, a bunch of academics, in particular Nada Amin from Harvard, have implemented this. It's it's there on GitHub. It uses a slightly different language than what I use. It uses also a slightly different language than free monads, but the idea is the same. The language doesn't matter. It's it's the the principle that matters. So, hopefully, you've learned tonight that it is actually possible to have mathematically proven safe agentic compute and it only requires very elementary type systems and programming language machinery.

**[20:53](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1253s)** Thank you so much. >> [music] >> Oh.
