---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]"]
related: ["[[Vercel]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Bash Is All You Need]]", "[[Memory Engineering]]", "[[Tool Engineering]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[Multi-Agent Systems]]", "[[Self-Improvement Loop]]", "[[Harness Engineering]]", "[[Durable Execution]]", "[[OpenCode]]", "[[OpenClaw]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, sandboxes, memory, vercel]
---

A 69-minute workshop by Nico Albanese ([[Vercel]], AI SDK team) at AI Engineer Europe 2026 (posted 12 May 2026). He builds an agent with AI SDK v6 from scratch: a `ToolLoopAgent`, a provider-executed web search tool, end-to-end typed UI messages, then a Vercel persistent named sandbox, a single bash tool, a `memories.md` file injected into the instructions, and instructions to turn repeatable tasks into saved Python scripts. His thesis from Vercel's internal agents: giving an agent a file system changed its behavior, so it followed through on long tasks. He also argues against compaction in his own coding agent ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). Video: https://www.youtube.com/watch?v=wflNENRSUb4

## Key Points

### Building blocks

- Core building blocks for agents in 2026: an agent runtime (the harness: loop and context between steps), tools, and a computer (a sandbox file system to persist state and run code), all steered by instructions, which people wrongly "scoff" at as 2023 (17:20–18:40) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Harness Engineering]].
- AI SDK history: v4 centred on `generateText`, `streamText`, `generateObject`, `streamObject`; route handlers ballooned to 2,000 lines with inline tools and prompts, so v6 added `ToolLoopAgent`, an agent defined once and reused anywhere; a global provider defaults to the AI Gateway so plain model strings work (`openai/gpt-5.4-mini`). OpenCode is built on the AI SDK (09:02–13:40) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]).

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/00-13-42.jpg]]

- Three tool types: custom tools (your description, input schema and execute function), provider-defined tools (the provider post-trains the model on the description and schema, e.g. Anthropic's bash and computer-use tools; you write the execution), and provider-executed tools (run on the provider's servers, e.g. web search; no code, but tied to one provider) (19:10–21:22) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Tool Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/00-19-52.jpg]]

- End-to-end types: `InferAgentUIMessage<typeof myAgent>` makes the agent definition the source of truth for tool parts in the route handler and the `useChat` UI (25:20–27:42) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]).

### Why a computer

- Vercel's internal data agent d0 (access to the Vercel back end, admin panel, Salesforce) used five or ten tools at a time and returned "somewhat hallucinated" answers until it got a file system and instructions to keep a plan file (objective at the top, "follow this plan file to a T, check things off") and a research directory per session. It then followed through on whole tasks, stayed on track by re-reading its objective, and left an artifact of its work. The pattern now backs Vercel's go-to-market, data and support agents; the support agent "pushed our customer support tickets down by like 90%" (vendor-reported) (27:43–30:47) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Memory Engineering]].
- Persistent named sandboxes (Vercel Sandbox, beta): sandboxes are "fundamentally ephemeral"; now each has a name and sessions; you reference it by name and Vercel routes to a live instance or starts one, snapshots the file system after an inactivity timeout and restores it on the next request, "so it effectively feels like the exact same machine". He had previously tarred the whole file system to blob storage after every request (30:47–33:08, 45:11–45:42) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Sandbox Persistence]].

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/00-31-02.jpg]]

### Context between steps

- `useChat` sends the full history by default; the common pattern is to send only the latest message and load history on the server. `prepareStep` runs before every step and can return new messages, model or tools, e.g. keep only the last five messages after step 20; it is a pure function each step, so the full history is still persisted at the end (33:45–44:39) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]).

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/00-44-10.jpg]]

- His own coding agent runs without compaction: one turn ran 104 minutes with 316 tool calls, changed 29 files and used 32% of the context window. He used to strip old tool calls to stay at 40–60% of a 400K window, but that invalidated the input cache each time; with million-token windows he instead pushes work into sub-agents that return about a thousand tokens and uses a handoff tool (as in Amp) to start a fresh thread. Summarization "is lossy": he cites the case of a Meta AI lead whose OpenClaw agent deleted her inbox after auto-compaction dropped her "don't do this" instruction. After four months at 14 hours a day, "compaction has not been an issue" and his cache-read ratio is about 95% (39:38–43:43) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Context Compaction]] and [[Prompt Caching]].

### Bash, memory, self-extension

- Call options (a typed schema of per-call inputs, e.g. customer tier choosing the model) and `prepareCall` inject the sandbox into the runtime context, which tools read in `execute`. One tool, bash ("bash is all you need in a lot of cases"), returns stdout, stderr and exit code; the description is what the model uses to decide (45:42–55:54) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Bash Is All You Need]].

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/00-53-18.jpg]]

- Memory "is a file that you store in your sandbox", read deterministically and injected into the system prompt each run: a core `memories.md` always sent, other files (e.g. `conversations.jsonl`) found with find, grep and glob. Live, "always add any facts" saved greetings, and adding "don't share greetings" made it wipe the file ("the pink elephant"); a prepared prompt ("do not save trivial interactions like greetings, small talk, or information that can be derived from the code base") worked (57:15–01:02:26) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Memory Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/00-59-12.jpg]]

- Self-extension: instructions say to check saved scripts before any task and, after a task, consider a reusable Python script and list it in `memories.md`. The agent wrote `get_weather.py` and reused it for a second city (first resolving the wrong San Francisco), in one turn with only bash. Coding is where this took off first because compilers and type checkers give the build-run-evaluate loop (01:02:26–01:05:40) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Self-Improvement Loop]].

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/01-03-46.jpg]]

### The scaled version

- His background coding agent (to be open-sourced; "like Cursor background agents"): AI SDK, AI Gateway, Vercel Workflow so each LLM step is a durable, retried step, resumable streams, sub-agents (one used 30,000 tokens and returned about 500, keeping the main thread near 7,000). Used by 23 people at Vercel, about 3.8 billion tokens in a month or two, 91% cache-read ratio, close to 350 PRs (self-reported) (01:05:58–01:08:17) ([[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]). See [[Durable Execution]] and [[Multi-Agent Systems]].

![[raw/assets/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel/01-07-52.jpg]]

## Entities

- [[Vercel]] (speaker's company; AI SDK, AI Gateway, Sandbox, Workflow), [[OpenCode]] (built on the AI SDK), [[OpenClaw]] (the inbox story). Nico Albanese: no page (single source). Amp: passing mention.

## Concepts

- [[Agent Sandboxing]], [[Sandbox Persistence]], [[Bash Is All You Need]], [[Memory Engineering]], [[Tool Engineering]], [[Context Compaction]], [[Prompt Caching]], [[Multi-Agent Systems]], [[Self-Improvement Loop]], [[Harness Engineering]], [[Durable Execution]].

## Notable Quotes

- "Memory is a file that you store in your sandbox" (57:20).
- "Compaction has not been an issue to me" (43:16).

## Transcript Corrections

- 01:03 "nicoappadaze.com", 08:39 "nicoalbanese.com" → nicoalbanese.com (description; second mention)
- 13:00 "GPT-5-4-Mini", "GPT-5 for mini" → `gpt-5.4-mini` (code on screen)
- 19:10 "provider a tool" → "provider-defined tool" (docs on screen)
- 27:43 "D0" → d0 (Vercel's data agent; spelling inferred)
- 40:03 "GPT-4's context window" → unclear [?]; he later says he moved to GPT-5.4 (frames show `openai/gpt-5.4`)
- 40:54 "GPT-53 codex" → "GPT-5.3 Codex" (context; Inference)
- 42:16, 01:01:51, 01:03:01 "open call", "open claws", "open claw" → "OpenClaw" (wiki page)
- 01:07:30 "Versel" → "Vercel"

## Open Questions

- Compaction vs none: Albanese runs his coding agent without compaction and relies on sub-agents, handoffs and million-token windows to protect the cache; Anthropic's harnesses lean on server-side compaction ([[Context Compaction]]). His evidence is one engineer's agent (self-reported).
- The 90% support-ticket drop and the d0 behavior change are told as anecdotes without data.
- The OpenClaw inbox-deletion story is secondhand ("the infamous Twitter thread").
