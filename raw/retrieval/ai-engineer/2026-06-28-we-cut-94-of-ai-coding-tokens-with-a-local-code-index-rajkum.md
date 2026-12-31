---
title: "We Cut 94% of AI Coding Tokens With a Local Code Index - Rajkumar Sakthivel, Tesco"
url: https://www.youtube.com/watch?v=dRmWYHuIJxM
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-06-28
captured: 2026-12-31
duration: 10:42
language: en
transcript_source: auto-captions
frames: 9
frames_dir: raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum
marks: 0
line: retrieval
generator: video2raw
---

## Description

> Every AI coding tool we tried had the same assumption: send as much context as possible.
>
> In our production codebase, that meant sending 45,000 tokens per query — even when only ~5,000 were actually useful. We didn’t notice how inefficient this was until we saw the cost and latency impact.
>
> We tried improving prompts and tweaking model settings, but nothing addressed the core problem:
> we were optimising the model, not the context.
>
> So we built a local retrieval layer between the codebase and the agent.
>
> Instead of sending full files, we:
>
> Structured code using AST-aware chunks (tree-sitter)
> Combined vector search with keyword matching for better retrieval
> Used a lightweight relationship layer to follow execution across files
> The result: 👉 94% reduction in tokens
> 👉 faster responses
> 👉 more accurate outputs
>
> The hardest problem wasn’t retrieval — it was knowing when retrieval was wrong.
> We experimented with LLM-based scoring and threshold tuning, but a simple heuristic ended up working best.
>
> Everything runs locally, with no data leaving the machine, and one index supports multiple AI tools.
>
> In this talk, I’ll walk through:
>
> What we got wrong initially
> Why context matters more than model tuning
> The architecture behind the system
> Real benchmarks and trade-offs
> The key takeaway: 👉 The biggest optimisation in AI coding isn’t the model — it’s the context.
>
> Speakers:
> - Rajkumar Sakthivel (Tesco): Rajkumar Sakthivel builds LLM infrastructure at scale and co-created Code Context Engine after his team's AI coding bill jumped from £15 to £200 in a single month.
>   X/Twitter: https://x.com/rajkumarsakthi
>   LinkedIn: https://www.linkedin.com/in/rajkumar-sakthivel/
>   GitHub: https://github.com/rajkumarsakthivel
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/dRmWYHuIJxM-we-cut-94-of-our-ai-coding-tokens-with-a-local-code-index-here-s-the-architecture
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 The problem of AI cost
- 01:06 Context bloat analysis
- 01:48 Input vs output optimization
- 02:45 Building a retrieval layer
- 04:40 Hybrid search strategy
- 05:31 Heuristic scoring and speed
- 06:33 Performance benchmarks
- 07:22 System limits and trade-offs
- 08:35 Shared memory across agents
- 09:28 Results and final takeaway

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 The problem of AI cost

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-00-00.jpg]]

**[00:01](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=1s)** Hey, I'm Raj. I want to tell a story. Me and my friend Foss, we are building project together. We are using AI coding tools everyday. Cloud code, cursor, co-pilot, code X, normal stuff. One month our AI bill was fine. Next month, huge. We did nothing different. Same project, same tools, just more of it. We panicked.

**[00:27](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=27s)** We looked what was happening and we found something surprising. Most of the money was not the AI thinking. Most of it was sending too much context. Files the AI don't need. Context is important. Code that was not relevant sent anyway every time.

**[00:52](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=52s)** So, me and my friend Foss, we started to building something to fix it. In this talk, is about what we built and what we learned.

### 01:06 Context bloat analysis

**[01:05](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=65s)** Every

**[01:06](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=66s)** AI coding tools uh do the same thing. It send your code to the model as a context. And the tools thinks more context is better. We measured typical query on our project. It was sending 45,000 tokens of context, but the part of actually mattered is about 5,000 only. Other 40,000 tokens are not useful, but we paid for them every single query.

**[01:38](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=98s)** It's It's like ordering a pizza and paying for extra nine pizzas you don't eat every time.

### 01:48 Input vs output optimization

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-01-48.jpg]]

**[01:49](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=109s)** We tried three things before we found what works. First, we changed our prompt be short, only show relevant code. Sounds good. But, it does not work. The model already got 45,000 tokens before it read the prompt. Cost already happened. Second, we change the model setting like a max token temperature. Same problem. These changes the output, not the input.

**[02:17](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=137s)** Uh money is in the input. Third, uh output compression. This one actually works. We told the model to write short answers. It cut the output 75%. But, output only uh about 10% of the cost. So, 75% of a small number still small number, not enough. We need to fix the input.

### 02:45 Building a retrieval layer

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-02-46.jpg]]

**[02:46](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=166s)** This is the most important slide. 90% of your AI cost is input. Files, search results, context you send in. Only 10% is output. The code the AI writes back. So, if you cut the output by 75%, you can save about eight 8% total. But, if you cut input by 94%, you can save about 61% total.

**[03:13](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=193s)** Same math, but different result. Fix the input. That's where your money goes.

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-03-20.jpg]]

**[03:20](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=200s)** We built a local search layer. It sits between your code base and the AI. Instead of sending whole files, the AI search and index. It gets back only small piece of code actually it needs. Here how it works. Five steps. Step one, we read the code and break into small pieces, functions, classes, methods. Not a random chunks, proper piece that makes sense.

**[03:47](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=227s)** Step two, we run two searches at at the same time. One such find the code by meaning. One such find the code by exact words. Then combine the results. This is where big saving comes from. Steps three, we can shrink their results even more. Keep only the function name and the description. Cut 50-line function down to five lines.

**[04:14](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=254s)** Step four, uh we track the connection with the which function called which. So, if you find one piece of code, you can find everything connected to it. Step five, every results get score. If the score is too low, we don't send it. No bad context. Everything runs on your machine. Nothing goes to the cloud. This is the beauty.

### 04:40 Hybrid search strategy

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-04-40.jpg]]

**[04:40](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=280s)** Why do we run two searches instead of one? Because each one has a weakness. Meaning-based search is good at finding related ideas, but it misses exact names. You will search for um authenticate user function, and it might show you different auth function instead, because they are similar meaning.

**[05:05](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=305s)** The word-based search is good at exact names, but it misses related ideas. You search for login flow, and it misses everything that says sign in. By themselves, both searches miss about one in four results. Together, they miss about one in 10. They fix each other weakness spots.

### 05:31 Heuristic scoring and speed

**[05:31](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=331s)** Here is the hard part Foss and I spend most of the time on. The search finds results, but they actually relevant? Sometimes search results returns 10 results, and none of them are right. If they use the bad results, it gives confident wrong answer. The worse than no answer. We tried asking AI to judge its own results, too slow.

**[05:57](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=357s)** Add 2-3 seconds every time. We tried to fix the score limit, too simple. Short questions score low even when the match is perfect. It worked. Some simple formula, 50% meaning score, 30% keyword score, 20% how the recent code is. And the limit adjust based on the current result. It runs 0.4 milliseconds, no extra AI calls needed.

**[06:26](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=386s)** The lesson we learned, simple formula beats the complex model most of the time.

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-06-32.jpg]]

### 06:33 Performance benchmarks

**[06:33](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=393s)** We need numbers, not just stories. So, here are ours. We tested an open-source real project, FastAPI, 53 files, 20 real questions a developer would ask. Without using our tool, 83 uh K tokens per questions. With our tools, uh 4.9 K tokens per questions. That is 94% less.

**[07:00](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=420s)** With the extra compression on top, 523 tokens per question. And the accuracy still um find the right code 90% of the code. These numbers are real. Test is public. You can run it yourself. The command is on screen.

### 07:22 System limits and trade-offs

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-07-22.jpg]]

**[07:22](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=442s)** I want to be honest about the limits. The 94% again the worst case, reading full files every time. In a real life, the tools like a cloud code already smarter than that. Real savings are lower than 94%. We use full file base because it is the only one we can measure the same way every time.

**[07:49](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=469s)** Big mixed code base are hard. We tested on large projects with 396 files. The recall dropped almost zero. If your files each do one thing, it works well. If your files do many things, it struggles. We use a small fast model for search. It's quick. Re-indexing takes under a second.

**[08:14](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=494s)** But the bigger model would find more. We chose speed over perfection. Simple choices work better than complex one. Small database instead of big infrastructure. Two searches instead of one fancy one. Local instead of cloud. Simple one.

### 08:35 Shared memory across agents

**[08:36](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=516s)** Here is something Foss pointed out earlier on. We use many tools. Cloud code for hard problems. Cursor for quick edits. Copilot for small completions. Each tool starts fresh every time. They do not share anything. You explain the same code base to three different days. We built one shared index so all your tools connect to it.

**[09:03](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=543s)** Same search, same results for all of them. And we added memory. When one tool learns something about your project, that knowledge stays. Next session, different tool, same project, the context is already there. We explain the code base once. Every tool remembered.

### 09:28 Results and final takeaway

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-09-28.jpg]]

**[09:29](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=569s)** This is the saving report on real project. 247 queries. 12.4 million tokens saved. Nearly 186 not spent. Most of the savings, 84% came from search layer. The rest of them, compression. This is not an estimate. The tool tracks every query. It compares what would have been sent against what was sent.

**[09:57](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=597s)** Then it multiplies by the model price. Run it on your project for a week. See your own

![[raw/assets/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum/00-10-04.jpg]]

**[10:04](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=604s)** number. Me and Foss built this because we had a huge bill and no good answer. The answer was not a better model. The answer was sending less. We argue about which model is best, Opus or Sonnet. But the models may be 30% of the cost, but other 70% is what you feed it. Fix the input, the model choice matters less than you think.

**[10:29](https://www.youtube.com/watch?v=dRmWYHuIJxM&t=629s)** One command to try it, CCE. It's free, open source. You will see the code on screen. Try it, see the number, tell us what you saved. Thanks. Happy coding.
