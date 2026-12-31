---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-07-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-13-12.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]"]
related: ["[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Philipp Schmid]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[Harness Engineering]]", "[[Bash Is All You Need]]", "[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Prompt Caching]]", "[[Model Routing]]", "[[Code Mode]]", "[[Tool Engineering]]", "[[Gemini]]", "[[Grok Bot]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Context Graphs]]", "[[Model Gateway]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[Model Welfare]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Self-Hosted Inference]]", "[[Revolut]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, evaluation, agent-cost, self-hosting, retrieval]
aliases: [Tokens per Solved Task, Tokens per Task, Cost per Task, Harness Efficiency]
---

Measuring how many tokens (and dollars) an agent spends to solve a task, next to whether it solves it. The argument for it: frontier models now score about the same across harnesses, so accuracy alone hides large cost differences between harnesses and between models ([[2026-12-07 I Deleted 90 Percent of My Harness]]; [[2026-10-19 Is the Agent Harness Dead]]).

## Explanation

- [[Philipp Schmid]] (November 2026): four harnesses on Gemini 4 Argon over 350+ coding, terminal and office tasks "land within 6 points" on score but "tokens differ by 39%", and dollars per task range from $2.33 to $5.33. "If we just look all at all of the evals being shown, it's always mostly about score"; his rule is "measure tokens per solved task, not only accuracy", and "2027 is about tokens per solved task" ([[2026-12-07 I Deleted 90 Percent of My Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-07-16.jpg]]

- Both levers are about the same size on his slide: −34% tokens per task from a better model (same bash-only harness, Argon to Carbon) and +39% from the harness alone (same model, heaviest versus leanest harness) ([[2026-12-07 I Deleted 90 Percent of My Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-13-12.jpg]]

- Why the harness shows up only in tokens: "if your harness is more complex to use, the model will work around it ... but needs more turns and more tokens to achieve the same results"; each extra turn re-sends the context ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- [[Jediah Katz]] (October 2026): the two studies that found harness choice barely moved scores both found "a significant difference in cost per task", and efficiency (cache hit rate, token efficiency, model mix) is one of the things he says the harness keeps when models absorb the rest ([[2026-10-19 Is the Agent Harness Dead]]).
- At the level of a single tool, [[Anthropic]]'s tool-writing guide lists token efficiency (pagination, filtering, truncation, a 25,000-token default limit on tool responses in Claude Code) as a design principle ([[2025-09-11 Writing Effective Tools for Agents]]).

## Examples

- Same model, same DeepSWE task: 8 structured tools took 47 model calls and 4.2M tokens; bash only took 18 calls and 1.7M tokens; both passed ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- Gemini 4 Carbon used 1.4–3.0x fewer tokens with bash only than with default tools on six tasks, because it chains more commands per call; Gemini 3.5 Flash gained little on code edits ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Bash Is All You Need]].
- [[Grok Bot]]: routing, caching and dynamic context usage gave 10% more effective usage on average (up to 35% for heavy users) and time to reply down 65% at P50 ([[2026-10-19 Is the Agent Harness Dead]]). See [[Prompt Caching]], [[Model Routing]].

- [[Uber]] (June 2026): MCP caller patterns (Omni MCP, CLI projection, code mode) saved more than 40% fleet-wide; a context graph cut one data question from 94 tool calls, 627 s and $2.75 to 8 tool calls, 44 s and $0.38 with the same correct answer. Its model gateway attributes spend per caller, team and project and sets spend tiers ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Budgets as guardrails ([[Tejas Kumar]], November 2026): his harness caps each task at 25 model calls and 300,000 input plus output tokens, "so a stuck loop ends as a pause and not a bill", prints the dollar cost of every call, and shows caching cutting one run from $0.0247 to $0.0089 on Claude Haiku 5.5 ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Prompt Caching]].
- Code review cost ([[Daksh Gupta]], [[Greptile]], October 2026): a naive coding-agent reviewer costs "$3 and up to $25 per pull request", and still $3 to $20 after the quality fixes. His cuts: small models for exploration and file reads (about 20% frontier share), and a cheap model that filters candidate files so only relevant context enters the frontier model, "in some ways your most expensive and most scarce resource" ([[2026-10-26 How to Build an AI Code Review Agent]]). See [[Model Routing]].
- "Every problem is a fuel problem in disguise" ([[Steve Yegge]], November 2026): higher quality, observability, fleet size and waking crew seats all cost tokens, and "model welfare = money (handoffs cost time and tokens)". At ~5B tokens a day on 22 Claude Max accounts (API equivalent ~$1.5M a year), he moved his factory to "fuel efficiency"; he also claims agents given evidence of trusted predecessors spend fewer tokens validating the environment ([[2026-11-24 Escape from Trash Mountain]]). See [[Model Welfare]].
- AI FinOps ([[McKinsey]], October 2026): cost of the agents being deployed is part of preparing a rollout; its targets include "a token budget with a named owner" and an "ROI floor of 2x value to agent-compute cost", and a couple of clients use AI to score the value of work so tokens go where value is highest ([[2026-11-08 What AI Coding Leaders Do Differently]]).
- Unlimited tokens instead of budgets ([[Revolut]], Oct 2026; self-reported): frontier tools launched with strict budget limits after engineers spent $1,000 to $10,000 a month "with not so much ROI"; self-hosted GLM at a blended $0.30 per million tokens (cache free) cut the invoice to 1/10 and removed rationing, so engineers "no longer have to save your tokens for end of the quarter" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). Inference: with flat GPU cost the marginal token is nearly free, so the efficiency question moves from tokens per task to GPU utilization and latency. See [[Self-Hosted Inference]].
- Memory re-reading (Stephen Chin, [[Neo4j]], July 2026, self-reported): his assistant agents load at least 100k tokens a round because flat markdown memory and skills are loaded "in the hopes that something will be useful"; his slide puts it at 5M tokens a day and calls [[OpenClaw]] "anti-RAG by design — and the token bill shows it". No workload or price given ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Graph RAG]].
- Index vs rediscovery ([[turbopuffer]], AI Engineer Europe 2026, illustrative numbers on a vendor slide): a grep-and-read discovery of "how metadata filtering works" costs 6,314 tokens and is "repeated every session by every agent, across every task"; one query against a prebuilt embedding index returns ranked chunks for 424 tokens, with indexing "a one-time cost, amortized across all sessions" ([[2026-06-09 RAG Is Dead Right]]). Measured the other way in [[Braintrust]]'s eval, where the vector-only arm used about 3x the tokens ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). See [[Agentic Search]].


## Related Ideas

- [[Agent Benchmarks]] and [[Evaluation Engineering]]: score-only leaderboards are where the cost difference disappears ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- [[Prompt Caching]]: in Schmid's table the cheapest harness also had the highest cache hit rate (89%) ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- [[Code Mode]]: keeps intermediate data out of the context so only the result costs tokens ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- [[Harness Engineering]]: Schmid gets efficiency by deleting tools, Katz by adding routing and caching.

## Open Questions

- Fewer tools or more harness? Schmid's lean harness and Katz's tuned one both claim the efficiency gain; neither compares the two approaches. In Schmid's own table plain bash only was the most expensive harness ($5.33) and bash plus one image tool the cheapest ($2.33), so "fewer tools" is not monotonic ([[2026-12-07 I Deleted 90 Percent of My Harness]]; [[2026-10-19 Is the Agent Harness Dead]]).
- Tokens or dollars? The table's ranking by tokens and by dollars differs (Structured tools B uses 1.31x the baseline tokens but costs 1.29x, Bash only 1.39x tokens but 2.29x dollars), so cache hit rate matters as much as raw token count. Inference from the slide.
