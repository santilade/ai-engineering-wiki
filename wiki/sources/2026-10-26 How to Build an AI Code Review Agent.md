---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-00-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-02-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-05-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-06-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-07-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-09-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-13-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-13-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-14-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-15-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-16-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-17-34.jpg]]"]
related: ["[[Daksh Gupta]]", "[[Greptile]]", "[[Code Review Agents]]", "[[Model Routing]]", "[[Agentic Search]]", "[[Token Efficiency]]", "[[Computer Use]]", "[[Evaluation Engineering]]", "[[Agent Readiness]]", "[[Feature Map]]", "[[Agent Sandboxing]]", "[[Retrieval-Augmented Generation]]", "[[Validation Engineering]]", "[[OpenCode]]", "[[Pi Coding Agent]]", "[[Codex]]", "[[Claude Code]]", "[[Model Context Protocol]]", "[[Arize AI]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Matt Pocock]]", "[[Laurie Voss]]", "[[Theory of Constraints]]", "[[LLM Wiki]]", "[[Eval Datasets]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, validation, model-routing, computer-use]
aliases: [How to Build an AI Code Review Agent, Daksh Gupta Code Review Talk, Greptile Build Your Own Reviewer]
---

An 18-minute expo-session talk by [[Daksh Gupta]], co-founder of [[Greptile]], at AI Engineer New York (13 Oct 2026; posted 26 Oct 2026). He gives the advice Greptile gives companies that build their own review agent: the naive sandbox-plus-webhook setup misses bugs, lacks context, costs $3–25 per PR and floods the PR with nitpicks, and six fixes address that: targeted prompts, a dataset of historical incident PRs, model inversion, codebase context and a living wiki, autonomous testing with computer use, and cheaper models for most subtasks ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). Video: https://www.youtube.com/watch?v=4UtrRVtUN_g. It is a vendor talk: the numbers are Greptile's own and not shown with methods.

## Key Points

### Why Greptile, and who the talk is for

- Greptile builds agents that review and test pull requests "with the full context of the code base", mainly to catch bugs, logic errors and quality issues in AI-generated code. Slide: "More than 1% of GitHub PRs go through Greptile each day", with logos of NVIDIA, Coinbase, Scale, Vanta, Decagon and PostHog; he names the CUDA codebase at Nvidia and the wallet codebase at Coinbase (00:12–00:32) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- When a company's needs are "so specialized and so esoteric" that it should build its own reviewer, Greptile helps for free, to learn how to serve such customers later (00:47–01:02) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Slide "Why Greptile": codebase context, "It runs your code" and "The right model for each task" feed "Review + test the pull request". Greptile began as a codebase-context company in 2023, teaching models to understand very large codebases, and only later moved into code validation (01:22–02:02) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- The talk is for people building their own review agent and for people choosing a review or testing tool who want to know "what makes a good one and what makes a great one" (02:22) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-02-02.jpg]]

### The basic workflow

- The problem it answers: everyone is vibe coding (engineers, marketing people), and "the new problem is the review bottleneck, the validation bottleneck" (02:38) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Theory of Constraints]].
- Recipe: get a sandbox (bought, or Firecracker), put an agent in it (Codex or Claude Code; he recommends going model independent with an open-source harness such as [[OpenCode]] or [[Pi Coding Agent|Pi]]), send each opened PR to it through a GitHub or GitLab webhook, prompt "review this and send back some feedback", and post the result through GitHub's review APIs. About five minutes later the PR gets feedback (03:04–03:32) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Agent Sandboxing]].

### What goes wrong

- Slide "Then you run it": 1. missed bugs, 2. missing context, 3. expensive reviews, 4. nitpicky comments, 5. new bugs on every rerun (03:55–05:48) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]):
  - Missed bugs: bugs are "fractally infinite", you never run out of them in a piece of code; the one job is to stop catastrophic outages and incidents.
  - Missing context: the agent misreads how parts of the codebase or a library work, or where the codebase is heading; worse for companies with thousands of repos after "the microservices apocalypse of the 2010s".
  - Cost: people who try this spend "between $3 and up to $25 per pull request" with coding agents.
  - Nitpicks, comments "technically correct but overly pedantic", hurt twice: humans stop reading them (the boy who cried wolf), and coding agents "are not discerning", address every review comment and leave "extremely painfully defensive code".
  - Each rerun on the same PR finds new bugs.

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-05-48.jpg]]

### Fix 1: better prompts, fewer nitpicks

- Two themes for the prompt: look for specific bug types, and skip the nitpicks. Do "internal data science" on your past outages and incidents to find the bug types you are most prone to, catalog them, and have the prompt look for those; and say explicitly what a nitpick is (for example asking for three layers of defense, or about slightly shoddy error handling) and not to raise them (06:02–06:33) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Small prompt changes have "a weirdly big impact" on the number of comments, and you cannot see the counterfactual: a reviewer can show the presence of bugs, not their absence (06:54) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Bugs are rare: by Greptile's data about one in a thousand PRs (or one in a thousand lines; he gives both) has a catastrophic bug (slide "Bugs are rare": 1,000 dots, one bug, labeled an illustration). So a worse agent version can ship and its misses go unnoticed for a long time (07:21) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).

### Fix 2: a dataset of historical PRs

- Slide: "Different bug types. The same evaluation." Historical PRs with known bugs → run the review agent → compare with the known bugs → tune the prompt. If your company catalogs incidents, list the PRs that caused outages and run every agent version over them to measure the catch rate (07:48) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Evaluation Engineering]].
- The "topology and ontology of bugs changes over time", so the dataset must update continuously. About 80–90% of bugs repeat prior mistakes, but as coding agents improve they make novel mistakes, and without millions of PRs coverage of bug types stays low. Greptile tests across a large corpus from many companies, which he gives as its edge over internal reviewers (08:17–08:50) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-07-48.jpg]]

### Fix 3: model inversion

- From his earlier AI Engineer talk in San Francisco on how coding agents fail: Claude and Codex models produce different bugs. Claude models are "something like three times more likely" to make off-by-one errors than GPT models; GPT models are "significantly more likely" to produce auth bypasses; he attributes this to post-training. A model reviewing its own code fails in the same ways it did when writing it (09:02–09:50) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Slide "Different author, different reviewer": a "Model inverter" sends Claude-written code to a GPT/Codex reviewer and GPT/Codex-written code to Claude (09:54) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Detecting the author works about 80% of the time from fingerprints: Codex names branches `codex/<branch-name>`, Claude writes "Co-Authored-By: Claude" in the PR description and commits. The last 20% (hand-made branches, other agents) need heuristics, an internal catalog of which agents people use, or telemetry from dev machines (09:54–10:20) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- "We found that there's a 10% higher catch rate if you flip models", which he calls a lot when counted in incidents and outages (10:20–10:46) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-09-54.jpg]]

### Fix 4: codebase context

- "People consider grep to effectively [have] solved all of code base context. I actually think that's not true": grep is imprecise and expensive. His scale argument: inference was single-digit percentage points of last year's GDP growth, much of it coding agents, and most coding-agent tokens are the same three things, "grep, file read, cache write"; he adds that companies paid by the token may have adverse incentives (11:04–11:56) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Agentic Search]], [[Token Efficiency]].
- Greptile's surgical alternative is an internal knowledge base: crawl the whole codebase, catalog each part ("this is authentication. Here's how it works. Here are the flows. Here's a diagram of the flows. Here's every file that's involved") and index it. Example: deciding whether an auth bypass happened needs to know whether that part of the code runs in an authenticated context (12:04–12:29) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).

### Docs, tickets and a living wiki

- "Correct code can still do the wrong thing" (slide): code can be bug-free and still bad quality, or miss the author's intent, especially when the request was a sentence in Slack ("people were increasingly using Slack as their IDE") (12:38–13:06) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Slide "Two pieces of context": docs and tickets (Jira, Linear, docs) through an "MCP gateway" to the review agent, plus the code from the indexer. Giving the agent Jira, Linear, Confluence or Notion goes "remarkably far", because people underestimate the tribal knowledge behind their own code (13:24) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Model Context Protocol]].
- Slide "A wiki the agent can use": periodic crawls of the codebase, reverts and incidents, and telemetry feed a "Living wiki", which the review agent in a sandbox reads. Greptile uses it to "disintermediate all of these context sources": a world model of how the company works (code, production telemetry and logs, roadmap from docs and tickets) that makes the agent context-aware and its code search precise, "because it will never read a file that it didn't need to read" (13:51) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[LLM Wiki]].

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-13-50.jpg]]

### Fix 5: autonomous testing with computer use

- Reading changed React files can show nothing wrong while the rendered button is hidden on an iPhone. Slide "Does the button work on an iPhone?": PR branch → dev server → browser agent (localhost:3000, mobile viewport, "Click through the flow") → bug report (14:26–14:52) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Computer Use]].
- Greptile builds "dependency-rich sandboxes", fully configurable VMs where it spins up the customer's stack, and its agent tests end to end with vision. Vision is "far better in these new generation of GPT models and Opus models": "For the first time, I think end to end QA is nearly solved" (14:52–15:19) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Slide "Two things to build": 1. a dev box (PR branch plus dependencies → running app), which needs a build script simple enough for an agent; 2. a flow map from code to flows ("Auth code → Sign-in flow", "Checkout code → Purchase flow"). Greptile has four deployed engineers to help customers with this, "one of the trickier parts", unless you already have good dev boxes, "in which case congratulations on working at Stripe" (15:19–15:43) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Agent Readiness]], [[Feature Map]].

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-14-52.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-15-42.jpg]]

### Fix 6: cheaper models for most subtasks

- With all of the above a review still costs "anywhere from three bucks to 15 to 20". Frontier models remain more capable than open-source ones, "even though the rubber band is tightening", so Greptile spends about 20% on frontier models for the most critical tasks and uses smaller models for the long tail of exploratory tokens and file reads (16:05–16:31) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Model Routing]].
- Slide "A model for each subtask": PR diff → plan review → find context (small model), test user flows (browser agent), analyze bugs (frontier model) → submit review. In practice Greptile has about 20 subtasks, each with its own models, and a small research team iterating on the assignment; swapping simple tasks to simple models gets "70 to 80% of the way there" (16:44) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Without a good dataset you may "trigger happily" swap subagents to smaller models and only learn the agent got worse when it misses a bug that causes an outage (17:15) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]).
- Slide "Fewer irrelevant file reads": candidate files → cheap model (filter) → relevant context → frontier model (review + reason). A cheap re-ranking model decides what enters the frontier model's context, "in some ways your most expensive and most scarce resource" (17:34) ([[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]). See [[Token Efficiency]].

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-16-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-17-34.jpg]]

## Entities

- [[Daksh Gupta]] (speaker), [[Greptile]], [[Codex]], [[Claude Code]], [[OpenCode]], [[Pi Coding Agent]], [[Model Context Protocol]] (MCP gateway on a slide), [[Arize AI]] (banner sponsor of the session; no content).
- Passing mentions: NVIDIA, Coinbase, Scale, Vanta, Decagon, PostHog (customer logos), Firecracker, GitHub, GitLab, Jira, Linear, Confluence, Notion, Stripe (dev boxes), React, iPhone.

## Concepts

- [[Code Review Agents]], [[Model Routing]], [[Agentic Search]], [[Retrieval-Augmented Generation]], [[Token Efficiency]], [[Computer Use]], [[Evaluation Engineering]], [[Validation Engineering]], [[Agent Readiness]], [[Feature Map]], [[Agent Sandboxing]], [[LLM Wiki]], [[Theory of Constraints]].

## Notable Quotes

- "The new problem is the review bottleneck, the validation bottleneck." (02:38)
- "Coding agents are not discerning. They're going to look at review comments and just address all of them." (05:30)
- "[A reviewer] can tell you about the presence of bugs, but it unfortunately can't tell you about the absence of bugs." (06:54)
- "We found that there's a 10% higher catch rate if you flip models." (10:20)
- "A non-trivial percentage of GDP growth is grep, file read, cache write." (11:30)
- "For the first time, I think end to end QA is nearly solved." (15:12)

## Transcript Corrections

- 00:12 onward "Griptile", "Reptile" → "Greptile" (description, slide, VOCABULARY.md)
- 00:12 "Daksh" → "Daksh Gupta" (description, title)
- 01:47 "using computer user through pressure testing API endpoints" → "using computer use [and] pressure testing API endpoints" (context)
- 03:04 "firecracker" → "Firecracker" (context: microVM sandbox)
- 03:04 "Code X or Cloud Code" → "Codex or Claude Code" (VOCABULARY.md)
- 03:04 "Open Code or Pi" → "OpenCode or Pi" (VOCABULARY.md, wiki pages)
- 03:55 "bugs are interactively large" → "fractally large" (Inference: context, he then says "fractally infinite")
- 06:54 "it fortunately can't tell you" → "unfortunately" (context)
- 09:18 "one-off errors" → "off-by-one errors" (Inference: context, a bug type compared between model families)
- 09:18, 12:04 "off bypasses" → "auth bypasses" (context; slide "Auth code")
- 13:24 "Jira and linear" → "Jira and Linear" (slide "Jira, Linear, docs")
- 13:24 "MCP gateway" (slide; not spoken)
- 18:03 "daksh@propel.com" → not reproduced; Inference: probably a Greptile address, left out

## Open Questions

- "something like Java, or the Decisions API" [?] (17:34): the re-ranking model or API he names for filtering context is unclear; the slide only says "Cheap model".
- "iPhone duo" [?] (15:43): unclear device name; the point (a button below the first fold on a phone) does not depend on it.
- One in a thousand PRs or one in a thousand lines? He gives both for catastrophic bugs (07:21); no method is shown.
- Model inversion vs same-family review: Gupta reports a 10% higher catch rate from crossing model families; [[Matt Pocock]] implements with Sonnet and reviews with Opus, the same family ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). The workbook and [[Luke Alvoeiro]] also recommend a different family or provider. See [[Code Review Agents#Open Questions]].
- Grep or index? Gupta says grep is imprecise and costly and Greptile indexes the codebase into a living wiki; [[Thariq Shihipar]] says semantic search is brittle and expects custom indexes to "go away" ([[2026-01-05 Claude Agent SDK Workshop]]). Kept both on [[Agentic Search#Open Questions]]. Gupta sells an index, which bears on how to weigh his claim.
- Build or buy? Gupta helps companies build their own reviewer only when their needs are esoteric and otherwise sells Greptile; [[Matt Pocock]] says "Don't outsource automated review. Build your own" ([[2026-09-26 Fixing the PR Bottleneck]]); [[Laurie Voss]] says to build a review harness ([[2026-09-30 The Death of the Code Review]]).
- Nitpicks and agents that fix everything: Gupta says coding agents address every comment and leave defensive code, an argument for a quiet reviewer; Pocock's reviewer "should commit" fixes itself ([[2026-09-26 Fixing the PR Bottleneck]]). Both want fewer comments for humans; they differ on who acts on them.
- [[Laurie Voss]] described Greptile as building "a graph of the whole repository" ([[2026-09-30 The Death of the Code Review]]); Gupta describes an indexed knowledge base and living wiki. Inference: the same system seen from outside and inside.
- The $3–25 per PR, 10% catch-rate and 20% frontier-share figures are vendor statements; the earlier San Francisco talk on how coding agents fail, the source of the Claude-vs-GPT bug-type numbers, is not in the wiki.
