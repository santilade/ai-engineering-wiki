---
title: "Your Code Has Bugs. Lean4 Has Proofs: Formal Verification for Engineers — Varun Pant, AWS"
url: https://www.youtube.com/watch?v=lRa9sPaMyy4
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-08-28
captured: 2026-12-31
duration: 10:06
language: en
transcript_source: auto-captions
frames: 10
frames_dir: raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for
marks: 0
line: software-factories
generator: video2raw
---

## Description

> An AI spent about a week rewriting zlib in Lean and emitted 32,000 lines of proof. Not tests, proof. It decomposed the job into lemmas, closed each one with tactics, assembled them into a single theorem, and a small independent kernel checked the result. Varun Pant opens on the gap that makes this worth caring about now. Coding agents are producing hundreds or thousands of pull requests a week, and none of the usual checks actually clear them. A model grading code is probabilistic, tests cover the inputs someone thought of, and human review does not scale to agent throughput. None of the three can say the code is correct for every input.
>
> His division of labor is the memorable part: humans own the specification, machines own the code and the proof. That puts all the weight on the spec being right, which is why he insists on validating it before anything downstream runs, whether a person reviews it or it gets tested against real inputs. The chess analogy carries the rest, with tactics as moves, a theorem as checkmate, and backtracking when a branch will not close. AWS runs this in production on Cedar, whose authorization semantics live in Lean while the shipping code is Rust, reconciled by roughly 100 million differential tests nightly. Nothing ships until they agree.
>
> Speaker info:
> - https://x.com/varun_pant_
> - https://www.linkedin.com/in/varunp1/
>
> Timestamps:
> 0:00 - Why none of the usual checks clear agent output
> 1:06 - Specifications humans own, proofs machines own
> 2:00 - Lean as one language for code and proof
> 3:01 - Tactics, theorems, and the chess analogy
> 3:58 - A small kernel you can independently rebuild
> 4:52 - Rewriting zlib into Lean, and 32,000 lines of proof
> 6:44 - Cedar: Lean semantics, Rust in production
> 7:40 - Solvers, preconditions, and code erased at runtime
> 8:37 - Bringing any language into the same core
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/lRa9sPaMyy4-youtube-a4fdf8b98776965fc286
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Why none of the usual checks clear agent output
- 01:06 Specifications humans own, proofs machines own
- 02:00 Lean as one language for code and proof
- 03:01 Tactics, theorems, and the chess analogy
- 03:58 A small kernel you can independently rebuild
- 04:52 Rewriting zlib into Lean, and 32,000 lines of proof
- 06:44 Cedar: Lean semantics, Rust in production
- 07:40 Solvers, preconditions, and code erased at runtime
- 08:37 Bringing any language into the same core

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Why none of the usual checks clear agent output

**[00:01](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=1s)** [music]

**[00:12](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=12s)** >> Coding agents are generating more code than ever. Builders are generating hundreds and thousands of PRs every week. How do you know that this is correct? Using LM as a judge for the code? Well, that's probabilistic. Tests? They only check some inputs, not all. Human code review doesn't scale to match agent speed.

**[00:37](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=37s)** None of these can say for all inputs the code is correct.

**[00:42](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=42s)** Formal verification can. Hi, I'm Varun Pant. I build AI products at AWS leading teams at in formal verification.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-00-50.jpg]]

**[00:51](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=51s)** Formal verification provides mathematical proof that code is correct. For all inputs. You write what correct means, which is the specification, and a formal verification tool proves that your code satisfies it. If

### 01:06 Specifications humans own, proofs machines own

**[01:06](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=66s)** the proof passes, it holds for every possible input. How do you use this? Well,

**[01:14](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=74s)** one way is back driven development, for example, with Kiro. You write what the specification is, which is what correct means. Either you write it formally, for example, directly in Lean, or you write it in natural language, and you let the AI auto formalize it. Now, this is really important. You then validate the specification. So, either the human reviews it, or you test that it holds on some inputs.

**[01:41](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=101s)** And this is important because the specification is upstream. It's a living, breathing artifact that the builder interacts with. You want this to be correct. Everything else is downstream from this. The AI coding agent then goes and implements from the specification. And the formal verification tool proves

### 02:00 Lean as one language for code and proof

**[02:00](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=120s)** that the implementation matches the specification. So, humans own the specification and machines own the code and proof. Lean is a programming

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-02-12.jpg]]

**[02:12](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=132s)** language and a proof assistant. It is the same language for the definitions and proofs. There's no translation layer. It is implemented in Lean, which means it's very extensible. And this is important. It has a small trusted kernel. Proofs can be exported and independently checked.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-02-32.jpg]]

**[02:33](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=153s)** So, here's an example of a Lean file which has both the code and proof in the same language. At the top, you'll see the code, which is a function that reverses a list in Lean. So, reverse of one, two, and three gives three, two, and one. And right in the middle, you'll see a theorem. This is the proof. And this theorem prover approves a property which says that reverse of A plus B is in fact reverse of B plus reverse of A.

### 03:01 Tactics, theorems, and the chess analogy

**[03:00](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=180s)** And

**[03:01](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=181s)** this holds for every possible input. How do you do this? You have something called as tactics which do the work, which we'll get to in a second. And the kernel, remember the small trusted kernel? That checks the work.

**[03:16](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=196s)** A good analogy to understand the Lean proof assistant is that of chess. So, in chess, your goal is to checkmate the opponent. And you make a bunch of moves. You move the knight, you move the bishop. Similarly, in Lean, you have a bunch of tactics which are your moves.

**[03:32](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=212s)** And it's the same chess board. It's interactive. You want to prove the goal, the theorem, checkmate. And you're kind of going down a tree. So, you're traversing the tree, you're trying different tactics. Maybe for some goals, you're not able to prove it, so you backtrack and then you try another a branch of the tree. Very similar to chess. And finally, you get a goal that hopefully proves the theorem, and then that

### 03:58 A small kernel you can independently rebuild

**[03:58](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=238s)** small independent kernel confirms and checks it.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-04-02.jpg]]

**[04:03](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=243s)** The kernel catches the mistake. So, here's an example at the top where an incor- incorrect proof is rejected immediately. And you only need to trust the small kernel. The good thing is that you can have multiple independent kernels. You yourself can actually go write one. It's completely open source. You have kernels in C++, Rust, Lean. That's uh a link to the Arena Lang where you can go and add a kernel.

**[04:30](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=270s)** So, let's look at some examples where you can put this to practice. The first one is having the specification and code both being in Lean.

**[04:41](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=281s)** Now, this is open source Andreo. AI converted zlib, which is a C compression library, to Lean. Now, granted this happened over a week or so.

### 04:52 Rewriting zlib into Lean, and 32,000 lines of proof

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-04-52.jpg]]

**[04:52](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=292s)** But, kind of going back to our specification methodology that we mentioned where you had specification at the top and then verification for the code, we'll kind of see the same thing here. So, the natural language specification says that you decompress the output of compress returning the original data. And then, you have an AI that generates the formal spec. Now, remember this is important. Checking the specification is key.

**[05:19](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=319s)** After you do that, the AI goes and writes your code in Lean, and then generates these helper lemma subgoals, and proves the theorem. And at the bottom, you can see that it's verified with that small independent kernel.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-05-34.jpg]]

**[05:34](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=334s)** So, what you just saw was that AI decomposed the problem into lemmas, which are subgoals. It proved each of them using tactics. Remember the chess moves that we were making? And it assembled it into a final theorem. Checkmate. And the kernel checked it. And this particular example had 32,000 lines of proof. So, it was pretty big. Let's take another example.

**[05:59](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=359s)** What if you have code in Rust? Well, you can write the functional specification of it or the model in Lean.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-06-06.jpg]]

**[06:06](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=366s)** An example of that is Cedar. Cedar is an open-source authorization policy language, which is used by AWS verified permissions and access. The specification of Cedar is written in Lean. The production code runs in Rust. Why is this important? Because let's take an example. You have forbid Trump's permit. You want to make sure that for any forbid policy being satisfied, the request is always denied.

**[06:32](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=392s)** This is key.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-06-36.jpg]]

**[06:36](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=396s)** Here you can see the example of what I was talking about, which is you have the Rust production code and you have the functional specification in Lean, and you run

### 06:44 Cedar: Lean semantics, Rust in production

**[06:44](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=404s)** differential random testing to check that both of those for the same inputs give the same output. And there's about 100 million differential random tests uh run nightly. No version ships until this is satisfied. Let's take another example. What if you have code in Rust and you want to deductively verify with Lean or solvers? Before we go there, let's quickly talk about this new term solvers.

**[07:10](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=430s)** So, remember we spoke of Lean being this chessboard interactive where you're making a bunch of moves trying to checkmate. A solver is a calculator, a very powerful one. You feed in a formula and it returns an output. In this case, satisfiable or unsatisfiable.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-07-30.jpg]]

**[07:30](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=450s)** So, an example of this is Verus, also an open-source tool. It uses this solver, this very powerful calculator, Z3. And

### 07:40 Solvers, preconditions, and code erased at runtime

**[07:40](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=460s)** if folks are familiar with adding annotations, it's kind of similar to that where you can add specifications in the form of that. And the code is in line. So, you see these two requires and ensure keywords, that's what we call a pre and post condition. What must be true before and what must be true after. And this is a static check. It's enforced by the verifier and erased at runtime.

**[08:05](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=485s)** So, almost like ghost code. Another example of this is Eneus, which uses the mid-level intermediate representation for Rust and does a functional translation to Lean. And right after that, you use the same theorem prover, the same chessboard that we spoke of.

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-08-24.jpg]]

**[08:26](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=506s)** Now, you may be asking, well, what if I have any programming language? We at AWS have been working on an open-source tool called Strata.

### 08:37 Bringing any language into the same core

**[08:37](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=517s)** This is work in progress, but the idea is that you can have any programming language and you yourself can create what we call a dialect. Think of this like a compiler. You have a high-level intermediate representation and you lower it down to a low-level intermediate representation, which is what Strata core is. Now, this is written in Lean. After you have all of these programs talking in the same language, which is the Strata core, you can dispatch it to any of the engines.

**[09:05](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=545s)** For example, the Lean proof, remember the chessboard, or the very powerful calculator, SMT solvers, or model checkers. So, you can get started with this today. You can go to Lean in in your browser with the link I pasted, and you can pick your most critical code, write what correct means, which is the specification, which is very important, and then you can let your coding agent implement it and your formal verification tool prove it.

**[09:38](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=578s)** So, hopefully in this brave new world, we have software and systems that are not probably correct, but probably correct. Thank you. >> [music]
