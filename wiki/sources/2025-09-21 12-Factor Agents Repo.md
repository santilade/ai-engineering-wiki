---
type: source
created: 2026-11-29
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/repos/humanlayer-12-factor-agents/SNAPSHOT]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/README]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-01-natural-language-to-tool-calls]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-02-own-your-prompts]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-03-own-your-context-window]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-04-tools-are-structured-outputs]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-05-unify-execution-state]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-06-launch-pause-resume]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-07-contact-humans-with-tools]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-08-own-your-control-flow]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-09-compact-errors]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-10-small-focused-agents]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-11-trigger-from-anywhere]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-12-stateless-reducer]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/appendix-13-pre-fetch]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/drafts/a2h-spec]]"]
related: ["[[12-Factor Agents]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Agent Loop]]", "[[Context Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Inner Loop and Outer Loop]]", "[[Progressive Autonomy]]", "[[One-Way and Two-Way Doors]]", "[[Harness Engineering]]", "[[Agent Orchestration Patterns]]", "[[Assistance vs Automation]]", "[[Run Record]]", "[[Andrej Karpathy]]", "[[Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agents, context-engineering, human-in-the-loop]
---
Snapshot of humanlayer/12-factor-agents (commit d20c728, 2025-09-21): [[Dex Horthy]]'s guide of twelve principles, plus a thirteenth, for building LLM software reliable enough for production customers. Its core claim is that good agents are mostly deterministic software with LLM steps at chosen points, not "a prompt, a bag of tools, loop until done" ([[raw/software-factories/repos/humanlayer-12-factor-agents/SNAPSHOT]], [[raw/software-factories/repos/humanlayer-12-factor-agents/README]]).

## Summary

The guide is written "in the spirit of 12 Factor Apps". Dex Horthy, founder of [[HumanLayer]], says he tried every agent framework (crew, LangChain, smolagents, LangGraph, griptape) and talked to many founders, and found that most production "AI agents" are mostly deterministic code with LLM steps "sprinkled in at just the right points" ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]). The twelve factors are small, modular patterns that skilled engineers can add to an existing product without a framework or an AI background ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]). Content is CC BY-SA 4.0, code Apache 2.0 ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]).

## Key Points

### Why the guide exists

- The usual journey: pick a framework, reach a 70-80% quality bar, find that 80% is not enough for customer-facing features, find that going past 80% means reverse-engineering the framework's prompts and flow, start over from scratch ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]).
- The fastest way to good AI software in customers' hands is to take small, modular concepts from agent building and add them to an existing product ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]).
- The README says it is not a criticism of framework authors and leaves MCP out on purpose; examples are mostly TypeScript, but the ideas work in any language ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]).

### Agents as loops, and why the loop fails

- Software is a directed graph; DAG orchestrators (Airflow, Prefect, Dagster, Inngest, Windmill) added observability, retries and modularity; then ML steps were sprinkled into DAGs. The promise of agents was to throw the DAG away and let the LLM find the path from a goal and a set of transitions ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]).
- The naive agent loop: the LLM picks the next step as structured JSON, deterministic code runs it, the result is appended to the context, repeat until "done" ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]).
- Its one problem: agents get lost when the context window gets too long and "spin out trying the same broken approach over and over". Most builders dropped the pure tool-calling loop once they saw that more than 10-20 turns becomes a mess the LLM cannot recover from; 90% right is far from good enough, like a web app that crashes on 10% of page loads ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]).
- What works: micro agents, small agent loops inside a broader deterministic DAG ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]).
- Example, HumanLayer's own deploybot: a person merges a PR; code deploys to staging and runs e2e tests; code hands the agent "deploy SHA 4af9ec0 to production"; each deploy call the agent proposes goes to a person for approval; a rejection with feedback ("deploy the backend first") changes the plan; code runs e2e tests on production and passes failures to a rollback agent. The LLM's main value is parsing the person's plaintext feedback into a new plan, in a 5-10 step workflow ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]).
- An agent is four parts: a prompt (outputs JSON for the next step), a switch statement (decides what to do with the JSON), accumulated context (steps and results), a for loop (until a terminal tool call) ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]).

![[raw/assets/software-factories/12-factor-agents/040-4-components.png]]

### The 12 factors

1. Natural language to tool calls: turn a request into a structured object (for example a Stripe payment-link call) that deterministic code acts on ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-01-natural-language-to-tool-calls]]).
2. Own your prompts: do not outsource prompt engineering to a framework's black box; treat prompts as first-class code you can test, eval and change (example in BAML) ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-02-own-your-prompts]]).
3. Own your context window: "Everything is context engineering"; LLMs are stateless functions, so give them the best inputs. Standard message formats are optional; a custom, dense format (for example the whole history as XML-like events in one user message) can be more token- and attention-efficient. Hide resolved errors and filter sensitive data ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-03-own-your-context-window]]).
4. Tools are just structured outputs: a tool call is JSON that triggers deterministic code; the LLM decides what, your code decides how, and need not run the same function the same way each time ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-04-tools-are-structured-outputs]]).
5. Unify execution state and business state: infer current step, waiting status and retries from the event thread where possible. One source of truth gives trivial serialization, debugging, resume, forking and human-readable views ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-05-unify-execution-state]]).
6. Launch, pause, resume with simple APIs: users, pipelines and other agents launch agents easily; agents pause for long operations; webhooks resume them. Many orchestrators cannot pause between tool selection and tool execution ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-06-launch-pause-resume]]).
7. Contact humans with tool calls: always output JSON and express "ask a person" as an intent such as `request_human_input` (with urgency, format, choices). The loop saves state, notifies the person and returns; a webhook later appends the answer and resumes. This enables agent-to-human (outer loop) workflows started by crons or events, multiple humans, and agent-to-agent requests ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-07-contact-humans-with-tools]]).
8. Own your control flow: some intents continue the loop (fetch data), others break it to wait (clarification, high-stakes calls needing approval). Add your own summarization, LLM-as-judge, compaction, tracing, rate limits and durable sleep. The top feature request is to interrupt between tool selection and invocation; without it you must hold the task in memory, restrict the agent to low-risk calls, or "yolo" ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-08-own-your-control-flow]]).
9. Compact errors into the context window: feed a formatted error back so the LLM can self-heal; cap consecutive errors (about 3) and then escalate to a person or reset context. Restructure or remove old errors instead of piling raw traces ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-09-compact-errors]]).
10. Small, focused agents: 3-10, maybe 20 steps max, because "as context grows, LLMs are more likely to get lost". If models get smarter, grow agent scope slowly while quality holds; aim at the edge of model capability ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-10-small-focused-agents]]).
11. Trigger from anywhere, meet users where they are: Slack, email, SMS, events, crons, outages. Agents may work for 5-90 minutes and contact a person at critical points; fast human loop-in lets agents use higher-stakes tools with auditability ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-11-trigger-from-anywhere]]).
12. Make your agent a stateless reducer: the agent as a fold over events (mostly a diagram, "mostly just for fun") ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-12-stateless-reducer]]).

### Factor 13: pre-fetch context

- If the model will very likely call tool X, call it deterministically first and put the result in the context, saving a round trip and removing that intent from the prompt: "let the model do the hard part of figuring out how to use their outputs" ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/appendix-13-pre-fetch]]).

### Context engineering

- Dex Horthy says "context engineering" became a popular term about two months after the guide was published, citing posts by [[Andrej Karpathy]] and the X user @tobi ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-03-own-your-context-window]]).
- The guide leaves out sampling parameters, training and fine-tuning; it is about getting the most out of today's models ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-03-own-your-context-window]]).

### A2H draft protocol

- A draft "Agent-to-Human" (A2H) protocol, motivated by "MCP and A2A are not enough": an agent-side API to request human interaction and an optional admin side to manage humans and channels, so agents can find people without seeing their contact details ([[raw/software-factories/repos/humanlayer-12-factor-agents/drafts/a2h-spec]]).
- Objects: `HumanContact` (message, channel, response options, status with the reply) and `FunctionCall` (function and kwargs awaiting approval, status with `approved`, comment, user info); channels include Slack and email. Endpoints include `POST /human_contacts`, `POST /function_calls` and `GET` by `call_id` ([[raw/software-factories/repos/humanlayer-12-factor-agents/drafts/a2h-spec]]).

## Entities

- [[Dex Horthy]]: author; writes "The Outer Loop" newsletter and runs webinars on LLM performance with @hellovai ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]).
- [[HumanLayer]]: his company; deploybot, A2H draft.
- [[Andrej Karpathy]]: cited as a voice for "context engineering".
- Passing mentions: BAML (prompt language used in examples), got-agents/agents (HumanLayer's OSS agents), kubechain (HumanLayer's Kubernetes framework for distributed agents, "we ignored all our own advice"), Mailcrew ([[raw/software-factories/repos/humanlayer-12-factor-agents/README]]).

## Concepts

- [[12-Factor Agents]]: the methodology itself.
- [[Agent Loop]]: the naive loop and its spin-out failure; error caps.
- [[Context Engineering]]: factors 3, 9, 10 and 13.
- [[Deterministic Agent Guardrails]]: deterministic code around small LLM steps; pre-fetch.
- [[Inner Loop and Outer Loop]]: "outer loop agents" started by events, which contact people.
- [[Progressive Autonomy]] and [[One-Way and Two-Way Doors]]: human approval of high-stakes tool calls.
- [[Harness Engineering]]: owning control flow, pause and resume instead of a framework.
- [[Agent Orchestration Patterns]]: micro agents inside a deterministic DAG.
- [[Run Record]]: the unified event thread as the full record of a run.
- [[Assistance vs Automation]]: related view on where LLMs are reliable.
- [[Software Factory]]: the guide is about single production agents, not factories.

## Notable Quotes

- "Even as models support longer and longer context windows, you'll ALWAYS get better results with a small, focused prompt and context" ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]).
- "If you already know what tools you'll want the model to call, just call them DETERMINISTICALLY" ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/appendix-13-pre-fetch]]).
- "I don't know what's the best prompt, but I know you want the flexibility to be able to try EVERYTHING" ([[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-02-own-your-prompts]]).

## Open Questions

- The guide's examples are general LLM applications (deploys, payments, support), not coding agents. Inference: its limits (10-20 turns) may not carry over to coding agents with tests as feedback, which other wiki sources run for much longer.
- The A2H protocol is a draft; its current status is unknown.
- Factor 12 has no text beyond two diagrams.
