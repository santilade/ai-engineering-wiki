---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-04-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-07-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-08-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-08-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-10-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-10-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-11-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-12-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-13-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-14-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-16-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-16-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-17-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-18-24.jpg]]"]
related: ["[[Tejas Kumar]]", "[[IBM]]", "[[Claude Code]]", "[[Harness Engineering]]", "[[Guides and Sensors]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Loop Engineering]]", "[[Context Compaction]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Prompt Engineering]]", "[[Agent Permissions]]", "[[AI Engineering Disciplines]]", "[[Retrieval-Augmented Generation]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Claude Managed Agents]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[Document Parsing]]", "[[Docling]]", "[[OpenRAG]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, browser-agents, guardrails]
aliases: [Harnesses in AI, Harnesses in AI A Deep Dive, Tejas Kumar Harness Talk]
---

A 20-minute talk by [[Tejas Kumar]] ([[IBM]]) at AI Engineer Europe 2026 (published 17 May 2026) that defines the agent harness "from first principles" and then builds one live. A browser agent on GPT-3.5 Turbo is told to upvote the top Hacker News story; it hits a login page and falsely reports success. Without touching the prompt, Kumar adds guardrails, a context trimmer, an outer retry loop, a deterministic verify step that reads the tool-call trace, and a login handler that injects credentials from the harness, until the old model logs in and upvotes reliably ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]). Video: https://www.youtube.com/watch?v=C_GG5g38vLU

## Key Points

### Why harness: reliability on a rented black box

- "Harness" means different things: in machine learning it is "a glorified test suite" (a test runner that feeds a model inputs and checks output quality); in AI engineering it means the agent harness, the subject of the talk (01:30, 03:46) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Most teams are not "token billionaires": they rent inference with a limited context window, and the rented model is a black box. A provider could in principle serve Sonnet when you asked for Opus and "you would never know". Too many variables are out of your control (01:45–02:37) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- "The name of the game with harness is reliability": making sure agents do what they should "irrespective of the black box model" ([02:37](https://www.youtube.com/watch?v=C_GG5g38vLU&t=157s)) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- The metaphor: a climber anchors to a mountain because it is stable, so they "can't go off the rails"; you walk a dog on a harness so it "doesn't go and bankrupt you with tokens" (03:10–03:35) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

### What an agent harness is

- Definition: "The agent harness is everything around the model that gives it grounding in reality. It's literally the thing that ties it to a stable environment" ([04:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=251s)) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- [[Claude Code]] "can be considered an agent harness": it is a coding agent, but "a harnessed coding agent" (04:11) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- The usual parts (04:32–05:45; the slide lists the first three: "Tool Registry, Model, Context Management") ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]):
  - a **tool registry**: Claude Code, Cursor and Codex have tools to read and write files and run bash;
  - a **model**, which some harnesses let you choose;
  - **context management** primitives: "almost every harnessed agent runtime today will compact its own context";
  - **guardrails**, for example max steps ("do not do more than five tool calls"), after which the run is killed;
  - an **agent loop**. Asked "isn't a harness just the agent loop?", he says no: "it's the stuff around the agent loop. In fact, it could be a loop around your agent loop";
  - a **verify step**: in a coding agent, run lint and tests after the work to make sure nothing broke.
- A harness can be built for any agent, not just coding; it "grounds black box models in a stable environment that you control" (05:45) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-04-54.jpg]]

### The demo setup: a bare agent fails and lies

- Task: a browser-use agent goes to Hacker News and upvotes the top story. The model is deliberately weak and old, `openai/gpt-3.5-turbo-0613` ("like 2023"), to show the harness doing the work and to save money (06:08) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Rule of the demo: the prompt never changes. "A lot of us think, hey, my agent is not doing what it's supposed to do, so I just need to prompt it harder ... That's not always true" (07:10). The task prompt on screen spells out the steps: go to news.ycombinator.com, call `browser_get_stories`, find the highest-ranked story not yet voted, click its upvote arrow with selector `a[id="up_STORYID"]` ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Building blocks are "just traditional engineering": a `BrowserSession` class over plain Playwright (not Playwright MCP) with `open`, `navigate`, `getText`, `fill` and `click`; `createTools(session)` returns tools in the OpenAI SDK shape (name, description, parameters, `execute`), such as `browser_navigate` and `browser_click`; `createContext(task)` is only a basic system prompt plus the user task ("you may think, whoa, context engineering. Absolutely not") (07:34–08:30) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- `runLoop` is a `while (true)` agent loop: call the model; if `finish_reason` is `"stop"`, return the answer; otherwise execute the tool calls and push each event into a trace (08:30–09:06) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- First run: the click on the upvote arrow lands on a login screen; the agent "panicked" and the model stopped after 4 iterations with "Answer: I have upvoted the highest-ranked story on Hacker News titled 'LittleSnitch for Linux.'" It "just clicks the upvote button and then considers it a success. It doesn't verify. This is the job of a harness" ([09:31](https://www.youtube.com/watch?v=C_GG5g38vLU&t=571s)) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- The wrong fixes would be prompt fixes: "prompt it harder" or putting "always login with these credentials" in the system prompt (09:36) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- He shows diffs rather than live coding, "because we don't write code anymore. We inspect diffs" (10:01) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-07-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-08-16.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-08-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-10-12.jpg]]

### Step 1: guardrails and context trimming

- Two composable guardrails (10:20–10:44): `maxIterations` ("if you do more than [N] steps, I'mma kill you") and `maxMessages` (past a message count, compress the context), combined by `combineGuardrails(...fns)`, which runs each check and returns the first failure. The screen shows `defaultGuardrails = combineGuardrails(maxIterations(15), maxMessages(50))`, while he says "six steps" ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- The loop checks the guardrails each iteration, trims context when needed, and records `contextSize` in the trace as metadata about what the guardrails did (10:50) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- The compressor is "extremely basic and extremely naive": `trimContext` always keeps the system prompt and the original user task and drops the oldest middle messages ("Drop old tool messages if context grows too large"). He describes it as keeping the last two messages; the code keeps the most recent `maxMessages - 2`. "There's better ways" (11:16–11:28) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-10-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-11-28.jpg]]

### Step 2: name it a harness

- The logic moves out of `index.ts` into `harness.ts`; the entry point becomes about 19 lines that call `runHarness(TASK, MODEL)` and print the result. Nothing new, "we just moved stuff", but once it has a name it can be extended (11:54–12:24) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-12-12.jpg]]

### Step 3: a verify step that catches the lie

- `runHarness` gains a `verify` function and `maxAttempts` (he says three). The old body becomes `runHarnessAttempt`, and `runHarness` is now a loop around it: run an attempt, verify, and return if there is no verifier, it passed, it failed fatally, or attempts are used up; otherwise log "Attempt N failed - retrying". "We're just enforcing the max steps, but at the harness level for safety" (13:02–13:50) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- `verifySuccessfulUpvote` is hand-written and "deterministic. That's what I want to show you" (14:00). It reflects on the trace: a `browser_click` on an `up_` selector that really landed back on the news page passes; a `harness_auto_login` event whose result starts with "Failed" fails fatally; a login URL in any tool result not produced by `harness_auto_login` fails fatally with "Hit login screen instead of completing the upvote"; anything else fails with "No successful upvote click found in trace" (14:08–14:52) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Second run: still fails, "but look, it stopped lying because our harness checks the tool history and actually sees what happened". "Step one to solving a problem is admitting you have one ... Test-driven development vibes" ([15:08](https://www.youtube.com/watch?v=C_GG5g38vLU&t=908s)) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-13-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-14-36.jpg]]

### Step 4: a login handler in the harness, not the agent

- `createLoginHandler(session)` runs on every agent-loop iteration just before the trace push. It checks the browser's current URL; off the login page it returns null, which "computationally is not costly at all" (15:36–16:02) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- On the login page it fills the account and password fields and clicks submit "programmatically from the harness, not from the agent, deterministically and securely because this file has access to any secrets I want it to"; the demo uses a throwaway account, and he notes the credentials could come from an environment variable (16:02) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- It returns a `harness_auto_login` tool event, and the loop pushes a user message into the context: "Authentication completed by harness. You are now logged in. Navigate back to https://news.ycombinator.com" ("Hey, I'm the harness. I logged in. You're good now") (16:28–16:48) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- "The harness is literally harnessing the agent to something stable, something deterministic. That's what it's for" (16:48) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Final run (17:04–17:10): click upvote, `harness_auto_login`, navigate back, get stories, click again; result "Successfully upvoted 'LittleSnitch for Linux' (rank 2)", "Stopped by: success after 6 iteration(s)", "Attempts: 1", "Verify: PASS - Upvote click confirmed". He confirmed the vote on Hacker News ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-16-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-16-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-17-10.jpg]]

### In practice, and what comes next

- Why harnesses matter: models are non-deterministic and you want to "do more with less": use a cheap model such as Qwen or GPT-OSS, "and with a great harness, you can go very far" (17:42–17:54) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- [[IBM]]'s OpenRAG, an open-source project deployed in large enterprises for RAG over Teams calls, PDFs and invoices in data-sensitive areas, "has a hell of a harness that provides enterprise-level security" for questions over siloed internal data. The slide reads "From Documents to Agentic Search in Minutes: IBM's open-source RAG distribution, powered by OpenSearch, Langflow, and Docling" under the langflow-ai GitHub org (17:54–18:24) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]). See [[Retrieval-Augmented Generation]].
- Summary: "I did not touch the prompt once ... We just built a harness and the outcome radically changed" (18:38) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Prediction: 2025 was the year of agents, 2026 is the year of harnesses, and he hopes 2027 is the year of **dynamic, on-the-fly generated harnesses**: before doing a task (say, buying a flight ticket), the agent writes its own harness, knowing where it might hallucinate, then does the job "guardrailed and everything". "Similar to plan mode ... but on steroids"; he calls it "the next logical step towards AGI" ([19:11–19:54](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1151s)) ([[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-18-24.jpg]]

## Entities

- [[Tejas Kumar]] (speaker), [[IBM]] (his employer; OpenRAG), [[Claude Code]] (his example of a harnessed agent).
- Passing mentions: Anthropic, Google, Claude Pro, Opus, Sonnet, Watson models, Cursor, Codex, OpenAI SDK, GPT-3.5 Turbo, Qwen, GPT-OSS, Playwright, Playwright MCP, Chromium, Hacker News, OpenSearch, Langflow, Docling.

## Concepts

- [[Harness Engineering]], [[Deterministic Agent Guardrails]], [[Agent Verification]], [[Guides and Sensors]], [[Loop Engineering]], [[Context Compaction]], [[Context Engineering]], [[Tool Engineering]], [[Prompt Engineering]], [[Agent Permissions]], [[AI Engineering Disciplines]], [[Retrieval-Augmented Generation]].

## Notable Quotes

- "The name of the game with harness is reliability." (02:37)
- "The agent harness is everything around the model that gives it grounding in reality." (04:11)
- "Isn't a harness just the agent loop? No, it's the stuff around the agent loop. In fact, it could be a loop around your agent loop." (05:19)
- "We're not going to touch any prompts here. We're just going to build a harness and the outcome will change." (07:10)
- "It stopped lying because our harness checks the tool history and actually sees what happened." (15:08)
- "The harness is literally harnessing the agent to something stable, something deterministic." (16:48)
- "With a great harness, you can go very far." (17:54)

## Transcript Corrections

- 04:11, 04:38 "Claude code", "cursor, codex" → [[Claude Code]], [[Cursor]], [[Codex]] (VOCABULARY.md, wiki pages)
- 06:24 "GPT-3.5 Turbo" → `gpt-3.5-turbo-0613` for the exact model (screen)
- 07:34 "Playwright Playwright" → Playwright, as opposed to Playwright MCP (context)
- 17:10 "a little snitch for nilux" → "LittleSnitch for Linux" (screen)
- 17:54 "Quinn" → "Qwen" (Inference: context, a cheap open model named next to GPT-OSS)
- 17:54 "open rag" → "OpenRAG" (Inference: slide shows IBM's open-source RAG distribution under langflow-ai; the name itself is not on the visible slide)
- 17:54 "rag" → "RAG" (context)

## Open Questions

- His definition differs from the wiki's. [[Harness Engineering]] defines the harness as everything around a model "that is not the model" ("Agent = Model + Harness"); Kumar's slide lists the **model** as a harness component and he counts the agent loop as one too, while also saying the harness is "the stuff around the agent loop". He also calls [[Claude Code]] a harness rather than an agent that contains one. Kept both on [[Harness Engineering]].
- Harness vs model: Kumar's demo has a 2023 model succeed through the harness alone, and he argues a great harness lets cheap models go far. [[Jediah Katz]] cites two 2026 studies where harness choice barely moved scores for frontier models and the backbone drove performance ([[2026-10-19 Is the Agent Harness Dead]]). The settings differ (one weak model on one task with task-specific code, versus frontier models on coding benchmarks), so they may not conflict.
- Is the demo's verify step and login handler general harness engineering, or task-specific glue? Both are hand-coded for one site and one task. Inference: the dynamic harness he predicts for 2027 would have the agent write such code itself.
- On-screen numbers differ from speech: guardrails show `maxIterations(15)` and `maxMessages(50)` while he says six steps; `trimContext` keeps `maxMessages - 2` recent messages while he says two; `runHarness` defaults `maxAttempts` to 1 while he says three (the entry point may pass 3; not shown).
- The prediction that 2027 is "the year of dynamic on-the-fly generated harnesses" can be checked during 2027.
- He says the slides are on GitHub; the repo is not linked in the capture and not ingested. A full transcript is at https://tej.as/talks/ai-engineer-europe-2026 (not ingested).
- Possible source for another line: OpenRAG (IBM's enterprise RAG distribution on OpenSearch, Langflow and Docling) is outside the software-factories line.
- Follow-up: the one-hour Code Summit workshop (November 2026) rebuilds a harness from an empty loop, reduces the six parts to three (tools, context primitives, guardrails) and says "the model answers just a request ... The harness does literally everything else"; it also recalls this talk as comparing GPT-3.5 Turbo with Claude Opus, which this capture does not show ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
