---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-05-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-19-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-26-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-38-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-42-10.jpg]]"]
related: ["[[Open-Weight Models]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[User Simulation]]", "[[Agent Benchmarks]]", "[[Retrieval-Augmented Generation]]", "[[Tool Engineering]]", "[[Automatic Prompt Optimization]]", "[[Prompt Engineering]]", "[[Harness Engineering]]", "[[Ralph Loop]]", "[[Geoffrey Huntley]]", "[[Hamel Husain]]", "[[Anthropic]]", "[[Microsoft Agent Framework]]", "[[LangChain]]", "[[Ollama]]", "[[AI Sovereignty]]", "[[2026-10-14 How to Actually Tokenmaxx and Save Millions]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, evals, open-weight-models, agents, tool-calling]
aliases: [The Model Swap Workshop, Model Swap Workshop]
---

A 52-minute workshop at the AI Engineer World's Fair (29 June 2026, posted 19 October) by Pamela Fox, principal cloud advocate at Microsoft. She runs the same scenarios against GPT-5.5, Kimi K2.6, DeepSeek V4 Flash and Mistral Large 3 deployed on Microsoft Foundry, from letter counting through RAG groundedness, image input, tool calling, tool loops and a LangChain v1 travel agent, then shows evals (string checks, LLM-as-a-judge, Microsoft Research's ASSERT) and DSPy prompt optimization for the weakest model. Her case: benchmarks will not tell you how a model behaves in your app, and "the US government at any point could cut off access to a model", so apps must be able to swap. All results are single live runs. Video: https://www.youtube.com/watch?v=UGjk3Uk0MxM

## Key Points

### Why swap, and why test

- Many new models ship constantly and access can be cut off, "so we need to have options": point the app at a different model and have it still work, or know how to fix it (02:23–02:51) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[AI Sovereignty]].
- Foundry's compare view gives quality, safety, cost and throughput benchmarks (gpt-5.5 quality 0.82, throughput 50; DeepSeek-V4-Flash quality 0.72, estimated cost 7.51 against 543.79; Kimi-K2.6 quality 0.79, throughput 135; DeepSeek is text-only), but "you don't really know how good a model is until you use it for your particular scenario" (05:14–05:18) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[Agent Benchmarks]].

![[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-05-14.jpg]]

### Scenario results (one run each)

| Test | GPT-5.5 | Kimi K2.6 | DeepSeek V4 Flash | Mistral Large 3 |
|---|---|---|---|---|
| Count the e's (answer 13) | 13 | 13 | 6 | 8; 13 after a per-word chain-of-thought prompt |
| RAG: carpenter bees vs honey bees, sources only on carpenter bees | says honey-bee info is missing | good | says sources lack it | answers from its weights; with "say no source provided" it labels the gap but still gives the info |
| Image input (aurochs, crocodiles, cheapest plant in a small-font table) | all right | all right | not multimodal | misses the aurochs, says alligators, picks a $2.30 plant instead of $0.58 |
| Single tool call (calendar event) | adds the user as attendee | not shown | adds "You", location "Virtual (Microsoft Teams)" | not shown |
| Tool loop (calculator word problem) | 1 call | usually 1; once re-checked with 4 extra | 4 calls | not shown |
| Travel agent (LangChain v1) | parallel flights and hotels, then budget, then activity: most efficient | no parallel calls, 2 extra calls | no parallel, 4 calls | searched flights and hotels, then stopped |

Source for the table: narration 05:38–29:57 and screens ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]).

- Prompting closes some gaps: chain-of-thought fixed Mistral's counting (07:48–08:18). Grounding is where models differ most in RAG: "the smaller models, the less powerful models are actually much more likely to go to their weights and pretend it was part of the context"; evaluate whether a model admits what it does not know (09:03, 12:44) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[Retrieval-Augmented Generation]].
- Image understanding cannot be prompted much: "the model either understands an image or it doesn't"; domain hints may help for particular charts. Language matters too: asked in Spanish ("caimanes o cocodrilos"), the model failed the crocodile question it passed in English (15:20–16:54) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-19-56.jpg]]

- A tool's JSON schema "is prompt engineering": names, types and descriptions decide how the model calls it; wrong arguments signal ambiguity to remove from the descriptions (for example "named attendees only") (17:50–20:58) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[Tool Engineering]].
- In loops the difference is efficiency: the same answer with one tool call or four, each a network request; judge the path as well as the final answer (21:53–23:00) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-26-20.jpg]]

- Parallel tool calls let the server run independent requests at once; GPT-5.5 parallelized flight and hotel search, the others did not. Agent frameworks ([[LangChain]] v1, Pydantic AI, [[Microsoft Agent Framework]]) are "more similar than they are different", but each has its own loop, "we also call it the harness", so compare models and harnesses together. Mistral "often forgets the very last step"; a stricter loop such as [[Geoffrey Huntley]]'s Ralph loop can force persistence (26:17–30:25) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[Harness Engineering]], [[Ralph Loop]].

### Evals

- String checks for single tool calls (right tool, right arguments) across edge cases: date math ("give them a tool to do date math"), ambiguous durations, Spanish, slang. Feed production inputs back into the cases so evals do not drift from users. Evals are slow and costly, so keep them out of the normal test suite (30:30–33:42) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[Eval Datasets]].
- Framework options named in Q&A: built-in evals in observability tools (Langfuse, LangSmith, Arize), Azure AI Evaluation SDK, OpenAI evals, DeepEval, promptfoo (33:42–34:41) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-38-18.jpg]]

- LLM-as-a-judge for groundedness (GPT-5.5 as judge): pass or fail plus a reason, given query, response and context; pass only if every factual claim is supported or the gap is stated, "using outside knowledge counts as a failure". Every case is at least two LLM calls; RAG evals want 200 to 800 cases; pre-run the app's answers so the judge can change independently, and calibrate the judge against domain-expert labels ("is the problem my app or is the problem my judge?"). Results: GPT-5.5, Kimi and DeepSeek 2/3, Mistral 1/3. She recommends [[Hamel Husain]]'s resources (35:12–39:43) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[LLM-as-Judge]].
- Do not run generic coherence and fluency evaluators ("LLMs are great at being coherent"); groundedness and relevance sometimes help for RAG, but most of the time you want custom evaluators (44:42–45:09) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]).

### ASSERT: evals from a spec

![[raw/assets/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra/00-42-10.jpg]]

- ASSERT (Microsoft Research, github.com/responsibleai/ASSERT, about a week old at the talk): write a behaviour spec in YAML (context, judge model, dimensions such as budget pressure, optionally pre-stratified; a skill helps write it), and it generates behaviour categories, simulated-user scenarios ("Red-eye before the installer walkthrough", "The coach with six parent texts") and judging rubrics, then scores the traced agent (40:07–43:19) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[User Simulation]], [[Eval Datasets]].
- On the travel planner (violation rates, lower is better; README on screen, 42:10): tool routing correctness 7% / 35% / 33%, grounded recommendations 35% / 62% / 64%, overrefusal 7% / 15% / 18%, with GPT-5.5 best on every dimension and Kimi-K2.6 and DeepSeek-V4-Flash "roughly comparable, with DeepSeek weaker on constraint satisfaction". The README itself warns: one run per model and a single GPT-5.5 judge pass, "so self-grading bias is possible". Fox was surprised Kimi trailed, after it matched GPT-5.5 in the earlier demos (43:32–44:08) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]).

### DSPy prompt optimization

- Instead of hand-tuning prompts per model, declare the program and its constraints, write checks, and let DSPy's GEPA optimizer hill-climb with a student and a reflection model until it finds instructions that satisfy them; on a multi-constraint task (numbered lines with exact word counts whose first letters spell a word) it took about six minutes and produced a system prompt that works with Mistral, the weakest model. "Your spec is your code. The prompt is an output." She cites Dropbox and Shopify talks on moving to smaller, possibly self-hosted models this way (45:16–48:56) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[Automatic Prompt Optimization]].

### Anthropic and local models

- Anthropic models need the Messages API rather than Responses, but have built-in citations: pass sources as structured document blocks, enable citations, and get text blocks with citations back for front ends; Fox likes this for RAG (49:22–50:17) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]). See [[Anthropic]].
- The repo also runs against a local [[Ollama]] server by changing the endpoint and model names, since it is the same API (50:58) ([[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]).

## Entities

- [[Anthropic]], [[LangChain]], [[Microsoft Agent Framework]], [[Hamel Husain]], [[Geoffrey Huntley]], [[Ollama]]. Pamela Fox, Microsoft Foundry and ASSERT are named in plain text.

## Concepts

- [[Open-Weight Models]], [[Evaluation Engineering]], [[LLM-as-Judge]], [[Eval Datasets]], [[User Simulation]], [[Agent Benchmarks]], [[Retrieval-Augmented Generation]], [[Tool Engineering]], [[Prompt Engineering]], [[Automatic Prompt Optimization]], [[Harness Engineering]], [[Ralph Loop]], [[AI Sovereignty]].

## Notable Quotes

- "You don't really know how good a model is until you use it for your particular scenario." (05:18)
- "Either the model understands an image or it doesn't." (15:46)
- "LLMs are great at being coherent. You never have to check if an LLM is coherent." (44:42)

## Transcript Corrections

- 03:10 "GPT-5 5", 05:38 and 06:30 "GPT-3.5", 10:16 "GB55", 43:32 "GBD 5.5" → "GPT-5.5" (screen: `MODEL = "gpt-5.5"`)
- 03:10 "Kimmy K2.6" → "Kimi K2.6"; "Deep Seek V4 Flash" → "DeepSeek V4 Flash" (screen)
- 01:00 "EMB file" → ".env file" (context)
- 01:32 "get clone", "UV sync" → "git clone", "uv sync" (context)
- 27:56 "paralyze" → "parallelize" (context)
- 29:57 "route loop", "Jeff Huntley" → "Ralph loop", "Geoffrey Huntley" (wiki pages)
- 34:13 "Prompt foo" → "promptfoo"; "LangFuse" → "Langfuse" (context, wiki page)
- 34:13 "Vali", "V A L L Y" → unclear [?] (an eval framework named by an audience member)
- 38:52 "Mr. Owl" → "Mistral" (screen)
- 39:18 "Hamel.dev" → hamel.dev ([[Hamel Husain]])
- 40:07 "Assert", 43:32 "a search evaluation" → "ASSERT" (description)
- 43:32 "Deep Sea" → "DeepSeek" (context)
- 45:52 "Dspy", 46:34 "Jeppa, genetic credo algorithms" → "DSPy", "GEPA" (Inference: "genetic-Pareto"; wiki page)

## Open Questions

- The ASSERT table's column order is not visible on the kept frame; the README text fixes GPT-5.5 as best on all three, and the wiki assumes the first column is GPT-5.5.
- The eval framework spelled "V A L L Y" by an audience member is not identified [?].
- Every comparison is one run per model; compare OutRival's finding that a production model disagrees with itself about 7% of the time ([[2026-10-14 How to Actually Tokenmaxx and Save Millions]]).
