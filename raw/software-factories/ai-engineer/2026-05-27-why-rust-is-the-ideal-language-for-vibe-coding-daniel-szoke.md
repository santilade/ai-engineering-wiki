---
title: "Why Rust is the Ideal Language for Vibe-Coding — Daniel Szoke, Sentry"
url: https://www.youtube.com/watch?v=ugUeZ8-b-u0
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-05-27
captured: 2026-12-31
duration: 16:24
language: en
transcript_source: auto-captions
frames: 9
frames_dir: raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke
marks: 0
line: software-factories
generator: video2raw
---

## Description

> TypeScript is easy for models to write because it imposes few constraints. Those same missing constraints let models introduce data races that compile, run, and only fail intermittently. A thread safety bug in Rust does not compile. The compiler names the unsound type, explains why it cannot be sent between threads, and points the agent directly at the fix.
>
> Daniel Szoke, Rust SDK maintainer at Sentry, argues that optimizing for a language models can write easily is the wrong goal. The better optimization is a language whose compiler enforces correctness as a natural feedback loop. Every error an agent hits and resolves in a loop is a production bug that never ships. The Rust compiler is also faster than asking a review agent to find the same class of bugs and more reliable than hoping it does.
>
> Speaker info:
> - https://www.linkedin.com/in/dlsz
>
> Timestamps:
> 0:00 Introduction and the speaker's background at Sentry
> 0:27 The current conventional wisdom for AI-assisted development
> 1:53 Why languages like Python and TypeScript are popular for AI
> 3:44 The hidden risks of prioritizing "easy-to-write" languages
> 6:40 Philosophical perspective: Alien intelligence and failure modes
> 9:28 Introduction to Rust and its strict compiler guarantees
> 10:53 Key safety features: Type, Null, and Concurrency safety
> 11:59 Demonstrating "Fearless Concurrency" with a code example
> 14:26 Why Rust constraints are an asset for autonomous AI agents
> 15:36 Conclusion and Sentry resources
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/ugUeZ8-b-u0-why-rust-is-ideal-language-vibe-coding
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Introduction and the speaker's background at Sentry
- 00:27 The current conventional wisdom for AI-assisted development
- 01:53 Why languages like Python and TypeScript are popular for AI
- 03:44 The hidden risks of prioritizing "easy-to-write" languages
- 06:40 Philosophical perspective: Alien intelligence and failure modes
- 09:28 Introduction to Rust and its strict compiler guarantees
- 10:53 Key safety features: Type, Null, and Concurrency safety
- 11:59 Demonstrating "Fearless Concurrency" with a code example
- 14:26 Why Rust constraints are an asset for autonomous AI agents
- 15:36 Conclusion and Sentry resources

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Introduction and the speaker's background at Sentry

**[00:14](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=14s)** My name is Daniel Zook.

**[00:16](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=16s)** I'm uh the Rust SDK maintainer at Sentry and I want to tell you why I think Rust is the ideal language for vibe coding.

**[00:26](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=26s)** So,

### 00:27 The current conventional wisdom for AI-assisted development

**[00:28](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=28s)** the conventional wisdom on what language to use for agentic coding or vibe coding, however you refer to it, um

**[00:36](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=36s)** it's Rust is probably not one of the first things you think of. Um You know, maybe you think you know, probably chat GPT has a good idea, what's the best agentic coding language given that it's also a an agent of some sort. And it would tell you that there's no single number one language, um but that Python is probably the top

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-01-00.jpg]]

**[01:00](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=60s)** language, um and as a strong number two, it said JavaScript and TypeScript when I asked it. Um and I think that this is in, at least my experience, pretty true,

**[01:12](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=72s)** although I would flip the order because um TypeScript seems to have come out as like the top choice for agentic coding lately. And um so there's even this article from GitHub that came out uh I guess late last year and it says that AI, like they think that AI has pushed TypeScript

**[01:34](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=94s)** to the number one um language on GitHub by contributor counts at least. Um so they know it's TypeScript is the number one language and they they strongly suspect that that's because of people using it for AI-assisted development.

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-01-52.jpg]]

### 01:53 Why languages like Python and TypeScript are popular for AI

**[01:53](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=113s)** But why are these languages Python, TypeScript, JavaScript so ideal for vibe coding. Um at least to in the this sort of conventional wisdom. So, first of all, they're common and familiar languages. Um So, they're they're they're usually the languages you would learn if you were learning programming from scratch. So, they're easy for humans, and they also seem to be easy for LLMs.

**[02:22](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=142s)** There's also a lot of frameworks, libraries, and examples out there. Um so, that that's helpful if you're building something new from scratch, of course, that you can build it on top of something. And you know, it's helpful for humans, it's also helpful for agents. They're fast to scaffold and run. They're dynamic languages. They're interpreted, at least JavaScript and Python are.

**[02:48](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=168s)** TypeScript, maybe there's some light compilation down to JavaScript or something, but it's pretty easy just to run it and see what it does, and then you iterate on that. And uh particularly for agents, the typing support is helpful so that the agent doesn't misuse types. Um but uh yeah, there's the any type that it kind of undermines that a little bit in in TypeScript and and typed Python, but you know, overall, these languages, LLMs, the models themselves are pretty good at outputting runnable code in the first try because these languages are simple, um and they impose few constraints.

**[03:34](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=214s)** So, I think because of this fact that LLMs just seem to be good at writing them, people jump to these languages. Um

### 03:44 The hidden risks of prioritizing "easy-to-write" languages

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-03-44.jpg]]

**[03:44](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=224s)** but I think something that a lot of people in my experience don't question as much as whether this is even something we want to optimize for, right? Um the classic vibe coding languages are easy for the models to write, but is that even a good thing? My argument is that the importance of it being easy for the model to write the language is overstated.

**[04:12](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=252s)** In fact, I would even say that in some cases it's a bad thing that these languages are easy for the models to write. Um the dynamic and flexible nature of the languages is what makes it easy for the agent or for the LLM, I should say, to write JavaScript, Python, TypeScript. Um but this same flexibility also makes it very easy to make mistakes.

**[04:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=280s)** Sometimes even obvious mistakes, sometimes less obvious mistakes. Adding typing is a helpful constraint, but that only gets you so far um because it only gives you the type safety and also it's not a very strong type safety um in TypeScript or Python. And this

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-05-00.jpg]]

**[05:00](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=300s)** is of course a problem because LLMs are fallible. They will always be fallible because they're by design non-deterministic systems. So, hopefully in the future they get better at making mistakes less often, but I don't think this is something that would ever disappear entirely. And so, just like the smartest humans make mistakes and we need to guard against human error, we're also going to need to guard against LLM error.

**[05:31](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=331s)** One way that folks often would do that, especially also in the conventional uh vibe coding languages, is adding tests. This is a huge help, but there are a lot of problems with only relying on having tests and and code review agents. Um firstly, you know, if you don't prompt the agent skillfully, it'll often write the tests after the implementation and then you just end up testing implementation details without actually testing the behavior properly.

**[06:06](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=366s)** Uh even with that test-driven development though, tests usually can only prove incorrectness when they fail because it's impractical call to test every single possible input combination. You can't prove that every input produces the correct output in a lot of cases. And then of course, if LLMs are the ones generating the tests, they may make mistakes when writing those tests and the same thing applies to coding review agents.

### 06:40 Philosophical perspective: Alien intelligence and failure modes

**[06:39](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=399s)** And

**[06:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=400s)** then kind of more on a philosophical level, right? We all know AI stands for artificial intelligence, but there's this

**[06:48](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=408s)** book called Nexus I recently read and I can highly recommend it to anyone who hasn't read it yet. It's from an author Yuval Noah Harari. He's a historian and he has kind of a unique perspective on artificial intelligence. So he's discussing human information networks all the way from Stone Ages to printing press to internet to now with LLMs, right?

**[07:16](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=436s)** Um and he thinks LLMs are really unique because it's the first time we have something that's non-human that's able to produce human language. And um a point he makes that really stuck with me is that he doesn't like that the A in AI is artificial because it understates how different um LLMs and other AI technologies are from how humans think and he actually likes to call it alien intelligence instead.

**[07:48](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=468s)** Um because the internal workings of how they think at a low level is different from how we think. LLMs predict tokens that come in streams and it's a very powerful mechanism of thinking, but it's not how we think. And my point here

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-08-06.jpg]]

**[08:06](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=486s)** is that the failure modes might be totally unexpected to us. And I'm sure if you've done any coding with AI, you might have had a situation where you got code that looked really nice. It might have had sensible variable names, good comments, and whatever. But when you take a look, something might not be right. Like there might be a subtle bug or maybe it's relying on some heuristic when you could check the actual thing and more reliably and more easily in some cases.

**[08:36](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=516s)** So, you really need to be careful with this with um LLM and agent tech-based development, right? And then that brings me to Murphy's Law, which basically states that anything that can go wrong will go wrong eventually at some point, right? So, if you are using a language without deterministic guardrails, even if you apply human review, uh agentic review, test a good testing process, if you don't have something that is a absolute deterministic guard against this, eventually you're going to have some failures.

**[09:14](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=554s)** And in these languages like JavaScript, Python, TypeScript, where you lack these guardrails a lot of the times, you're going to have failures more often, right? Um and

### 09:28 Introduction to Rust and its strict compiler guarantees

**[09:28](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=568s)** this brings me to Rust, which is a language with many constraints. Um and so for those

**[09:36](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=576s)** of you who don't know anything about Rust or don't know that much about it, some basic background. It's a compiled language. It's designed with safety and performance in mind. It wants to be as fast as C and C++, but it wants to be memory safe, type safe, um and basically wants to be such like it wants to have such a strict compiler that if the code compiles, you can be reasonably confident that a lot of different types of bugs are not present in your code.

**[10:10](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=610s)** Um and that that happens because the compiler is enforcing invariants like type safety, memory safety, concurrency, et cetera. Um and the language tries to be very beginner-friendly. So, Rust itself, I think people who haven't encountered it would kind of have the perception that it's very advanced, but they try to make the language easy to learn. The compiler errors give you a lot of information on what went wrong and how to fix the problem.

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-10-40.jpg]]

**[10:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=640s)** And so, they provide a lot of context, and of course, this is really helpful when AI agents compile Rust code, hit an error, and then need to fix it. So,

### 10:53 Key safety features: Type, Null, and Concurrency safety

**[10:53](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=653s)** as I mentioned, there's a lot of safety guarantees in Rust, right? Um first one worth mentioning is that the type safety is is strict. You can't bypass it with some any type or an unchecked cast. Null safety is another big one if you've come from other languages. There's no universal null value. If you want to have an option that or an a type that can be empty, you need to define it explicitly as an option type, and the compiler will force you to always check that the value is there before you access the inner value.

**[11:30](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=690s)** And fearless concurrency, which is, I think, really powerful and it basically means that the Rust compiler will check if you have a any multi-threaded code that any data shared between the threads is done that that's all done in a thread-safe way. And this is really just a small list. There's there's so many more things that the Rust compiler enforces, but I just want to give you all

### 11:59 Demonstrating "Fearless Concurrency" with a code example

**[11:59](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=719s)** a

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-12-00.jpg]]

**[12:00](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=720s)** quick example on fearless concurrency because I think it's it's really powerful. So, here's a little code example. Basically, we have a counter here, which is going to start with a value of zero, and we're going to create 100 threads here. Um And each time we're going to take the counter and add one to this inner value.

**[12:26](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=746s)** So, once all these threads finish, you would expect this to have a value of 100. Now, there's a problem here, which is that um these types here, they're designed for um sharing mutable data, but only within a single thread. They're not synchronized for um multi-threaded safe access. Um so, in a language like TypeScript, something like this might compile, it might run, and then you would only notice the problem when every once in a while you would get a value other than 100 out of this, right?

**[13:06](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=786s)** And it might be, especially if this is a small part in a bigger application, it could be very difficult to debug where this data race is occurring. But in Rust, this just

**[13:20](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=800s)** doesn't compile. You're going to get a compile error, and it will say, "Error: Future cannot be sent between threads safely. Um this future, so this little async block in here, um is not send. And all send means is safe to be sent between threads, and it's not. So this error isn't that helpful, but if you scroll down in the error message,

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-13-46.jpg]]

**[13:46](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=826s)** it'll explain further. And this is what's going to be really helpful to your AI agent because it says, "Oh, the value here, this counter value that was captured, it's not send. It has type RC RefCell i32, and that's not send." And so if your AI agent, when it just compiles your project, it'll get this compiler error, and it can immediately go and change this to a thread-safe type, of which there's there's plenty in in Rust.

**[14:22](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=862s)** Um so of course, all these uh constraints

### 14:26 Why Rust constraints are an asset for autonomous AI agents

**[14:26](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=866s)** come with a trade-off. Rust is harder for LLMs to get right on the first try because there's so many rules they need to follow. But I think this is a good thing. Um that's because it's not

**[14:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=880s)** just LLMs that write code. We put the LLM in an AI agent. It's in a loop. It can do things autonomously. And AI agents are very well suited to be able to compile their code, check any failures, and then go and fix them. And every compile error um is potentially a bug that you avoid in your production code. So um and and with the Rust compiler, like something I hear sometimes people complain that compile times are slow.

**[15:13](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=913s)** But I guarantee you that it's faster than letting an AI agent review your code, and it might not even find all the errors that the Rust compiler is guaranteed to find. I still think you should use use it, of course, but it's good to have

**[15:30](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=930s)** this um additional element of safety, I

![[raw/assets/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke/00-15-34.jpg]]

**[15:34](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=934s)** guess.

### 15:36 Conclusion and Sentry resources

**[15:36](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=936s)** And of course, this is a sponsored talk and I'm from Sentry, so this is the little marketing slide. Um you should try us out if you don't already. This QR code would give you 3 months for free of our business plan. Um we have agent monitoring features. We have a booth downstairs. Come by. Feel free to ask questions about Sentry or if you want to talk to me about the talk, you can also come by and I'm happy to chat.

**[16:05](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=965s)** Thank you.

