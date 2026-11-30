# +1 for "context engineering" over "prompt engineering" (X post)

- URL: https://x.com/karpathy/status/1937902205765607626 (x.com returned HTTP 402 to the fetcher; text fetched from the public fxtwitter mirror API, api.fxtwitter.com/karpathy/status/1937902205765607626)
- Author / org: Andrej Karpathy (@karpathy). Quote-posts Tobi Lutke (@tobi), https://x.com/tobi/status/1935533422589399127
- Published: 2025-06-25 (Tobi Lutke's quoted post: 2025-06-19)
- Fetched: 2026-11-29
- Note: an X post has no title; the heading uses the post's first line.

## Key points
- Tobi Lutke (quoted post) prefers "context engineering" over prompt engineering because it better describes the core skill: providing all the context needed for the LLM to plausibly solve the task.
- Karpathy agrees (+1) with "context engineering" over "prompt engineering".
- People associate "prompts" with short task descriptions given to an LLM in day-to-day use.
- In industrial-strength LLM apps, context engineering is filling the context window with just the right information for the next step.
- It is a science because it involves task descriptions and explanations, few-shot examples, RAG, related (possibly multimodal) data, tools, state and history, and compacting.
- Too little context, or the wrong form, and the LLM lacks what it needs for optimal performance; too much or too irrelevant, and costs may go up and performance may go down. Doing it well is highly non-trivial.
- It is an art because of the guiding intuition around LLM psychology.
- Beyond context engineering, an LLM app must break problems into control flows, pack context windows, dispatch calls to LLMs of the right kind and capability, handle generation-verification UI/UX flows, and handle guardrails, security, evals, parallelism, prefetching and more.
- Context engineering is one small piece of an emerging thick layer of non-trivial software that coordinates LLM calls into full LLM apps; calling these "ChatGPT wrappers" is wrong.

## Quotes
- "+1 for "context engineering" over "prompt engineering"."
- "People associate prompts with short task descriptions you'd give an LLM in your day-to-day use."
- "context engineering is the delicate art and science of filling the context window with just the right information for the next step."
- "Too much or too irrelevant and the LLM costs might go up and performance might come down."
- "The term "ChatGPT wrapper" is tired and really, really wrong."
- Tobi Lutke: "It describes the core skill better: the art of providing all the context for the task to be plausibly solvable by the LLM."
