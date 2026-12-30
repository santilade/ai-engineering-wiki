---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-01-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-04-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-04-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-05-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-07-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-08-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-10-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-10-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-11-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-14-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-15-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-15-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-16-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-17-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-18-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-19-50.jpg]]"]
related: ["[[Mike Chambers]]", "[[Amazon Bedrock AgentCore]]", "[[Kiro]]", "[[Birgitta Böckeler]]", "[[Agentic AI Foundation]]", "[[Philipp Schmid]]", "[[Harness Engineering]]", "[[Memory Engineering]]", "[[Agent Sandboxing]]", "[[Evaluation Engineering]]", "[[Model Context Protocol]]", "[[2026-09-14 Agents Without Code]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Agent Observability]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, agent-memory, aws, vendor-talk]
aliases: [Harness Engineering Building the Production Cage for Powerful Domain Agents, Mike Chambers Harness Talk, Production Cage for Domain Agents]
---

A 20-minute talk by [[Mike Chambers]] (senior AI specialist developer advocate, AWS) at AI Engineer World's Fair (the on-screen clock reads "Thu 2 Jul", so given 2 July 2026; posted 14 September 2026). He splits agents into the ones we use (coding assistants), whose harness is memory, skills, tools, MCP servers and team "harness standards", and the ones we build for many users, whose harness must also cover loop, scaling, payments, identity, runtime, context management, observability and evaluations, each scaled on its own. Then he live-codes up from a bare Strands agent to a deployment on [[Amazon Bedrock AgentCore]] with managed memory, and ends with AgentCore's "harness" option: a JSON file naming a model and a system prompt, with no agent code ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]). Video: https://www.youtube.com/watch?v=gxVZ_1tuuq4

It is a vendor talk (AWS presenting AWS products); the demos run a hello-world agent, and no numbers are given beyond the speaker's own projects.

## Key Points

### Two kinds of agents

- "There are two different types of agents": the agents we use (Claude Code, Cursor, [[Kiro]], and productivity tools that do not generate code) and the agents we build, which is what the talk is about. They chain together ("I might build an agent that you use"). "Token maxing, all that kind of stuff, go for it" with an agent you use; with an agent you build, "think about it carefully", for the audience who will use it ([02:45](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=165s)–03:38) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]). [[Philipp Schmid]] uses the same split for skills ([[2026-07-14 Don't Ship Skills Without Evals]]).

### Defining a harness

- Dictionary slide: "A harness is a set of straps and fastenings used to control an animal" (Merriam-Webster); replace "animal" with "model" and "that's kind of what a harness is" (03:52) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- He points to a LangChain article and to the martinfowler.com article "Harness engineering for coding agent users" by [[Birgitta Böckeler]] ("Martin didn't write it"), slide quote: "The term harness has emerged as a shorthand to mean everything in an AI agent except the model itself - Agent = Model + Harness. That is a very wide definition" (04:17–04:26) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- His working version is subtraction, slide "agent − model = harness": "you take an agent, remove the model part from it, and everything that you have left, that's the harness" ([04:48](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=288s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]). See [[Harness Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-04-26.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-04-48.jpg]]

### The harness of an agent we use

- A coding assistant on your machine with access to your files gets a harness (from you or from your employer) that sets how it uses memory, which skills it uses, and tools and MCP servers to reach documentation servers. "Well set up engineering teams ... had coding standards for decades, but now they have basically harness standards, the things that they want to deploy to everybody's coding [assistants]" (05:16–05:44, slide: memory, skills, tools/mcp) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- His QR code is `agent-toolkit-for-aws` on GitHub, free, with install instructions for most coding assistants, to point an agent in the right direction when deploying on AWS (05:50) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-05-50.jpg]]

### No more slop ops

- "I don't want to see any more slop ops." Professional cloud teams pushed back against click ops: clicking around the console helps you find out what is going on, "but it's not how you deploy things into production". Likewise, ask an agent what is going on, but do not ask it to "spin up an S3 bucket, get me an EC2 instance"; have it build infrastructure as code "so that we still own our deployments in the cloud" ([06:07](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=367s)–06:57) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

### The harness of an agent we build

- The same as an agent we use "to a point" (memory, skills, tools and MCP, which "belies a lot of stuff" because tools can extend an agent to almost anything), but deployed "out to the masses" at cloud scale it needs more. Slide: loop, scaling, memory, identity, skills, tools/mcp, runtime, payments, security, context mgmt, observability, evaluations. "I have left it to the last thing but it should be the first thing that I say. Observability and evaluations [are] super super important" (06:58–07:42) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- "Do I write all of this code down into one container and just deploy it and scale that? Not really. If I want to be scaling to thousands of users, I need to think about each individual of these components and how I'm going to scale them out individually. And that to me is harness engineering" ([08:07](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=487s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]). See [[Harness Engineering#Production infrastructure for agents you build (Chambers)]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-07-42.jpg]]

### Demo 1: a bare agent with tools

- In [[Kiro]] ("my IDE of choice") he shows a Strands Agents SDK agent he wrote by hand: `Agent` and the `@tool` decorator, a system prompt, the `calculator` tool from `strands_tools` and a custom `get_time` tool. "Is this a harness? Sort of": the framework manages the loop, but it runs on his laptop, at no scale, and lacks attributes he wants in deployed agents (08:48–10:05) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-08-48.jpg]]

### Demo 2: a session manager and a remember tool

- A second Strands agent, written by Kiro for the session (frame docstring: file read/write tools, "Session persistence so it remembers conversation history across restarts", "A custom 'remember' tool for lightweight local memory"). It uses `FileSessionManager` and a `remember` tool backed by a local `.agent_memory.md` file; the longer system prompt is there "because [Kiro] couldn't help itself" (10:10–10:50) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- The session manager keeps session state between invocations and "is going to rehydrate the conversation history when I come back"; he calls it "medium-term short-term memory ... not proper long-term memory", while the remember tool stores long-term memories in files ([10:20](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=620s)–11:12) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]). See [[Memory Engineering]].
- Asked "who will win the world cup?", the agent says it has no idea (no live data, knowledge cutoff) but jokes it could say Australia; he credits the preference to earlier conversations (11:32–11:40, frame) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- The limit: memory and the loop are bundled into one local process. The goal is to deploy memory separately "so it can scale separately", take the loop out "so it can scale separately", and "bolt in all kinds of other things" (12:07–12:35) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-10-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-10-50.jpg]]

### Demo 3: the AgentCore CLI

- `agentcore create` ("Add Agent") steps through Name, Type, Language, Build, Protocol, Framework, Model, Memory, Advanced, Confirm and writes a hello-world agent to customise. He does not pick the harness type yet. Choices shown: Python or TypeScript; build "Direct Code Deploy - Upload code directly to AgentCore" or "Container - Build and deploy a Docker container"; protocol HTTP, MCP or AG-UI ("so we can make nice interactive chat agents"); any framework (he uses Strands; "you could write your own framework") (12:50–14:34) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- Model: "Any model is supported ... we don't have to use the ones from Amazon Bedrock". The picker (frame) lists Amazon Bedrock (`us.anthropic.claude-sonnet-4-5-20250514-v1:0`, "AWS managed model inference"), Anthropic (`claude-sonnet-4-5-20250514`, via the Anthropic API), OpenAI (`gpt-4.1`) and Google Gemini (`gemini-2.5-flash`); he keeps the default, Sonnet 4.5 ([14:42](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=882s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- Memory (frame): "None - No memory", "Short-term memory - Context within a session", "Long-term and short-term - Persists across sessions". Choosing it creates "cloud infrastructure which is going to manage those memories for us separately from our running agent, running asynchronously from our agent and connected" ([15:04](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=904s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-14-42.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-15-04.jpg]]

### Scaling without multi-tenant code

- The generated agent (`agent-scale/myagent/app/MyAgent/main.py`) is a Strands agent plus `BedrockAgentCoreApp` from `bedrock_agentcore.runtime`, a streamable HTTP MCP client, and a memory session manager. "Pretty much apart from that, that's all you need in order to be able to scale this agent out at runtime and do multi-tenant isolation. So you can write an agent that works for one user and then scale that out without you having to write all the multi-[tenant] code"; from a security and identity perspective "it makes it so much simpler" ([15:34](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=934s)–16:03) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]). See [[Agent Sandboxing]].
- Frame detail (16:22): an `agent_factory()` caches one `Agent` per `f"{session_id}/{actor_id}"` key, each built with `load_model()`, `session_manager=get_memory_session_manager(session_id, actor_id)`, a `NullConversationManager`, the default system prompt and the tools ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-15-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-16-22.jpg]]

### Local and deployed

- `agentcore dev` opens a browser UI (frame: "AgentCore agent inspector") connected to the agent running locally; code edits show up live, and a Local/Deployed switch talks to the deployed version. The Resources tab lists `MyAgent` (Deployed, CodeZip) and `MyAgentMemory` (Deployed) with the memory strategies SEMANTIC, USER_PREFERENCE, SUMMARIZATION and EPISODIC; other tabs show Traces and Memories, "so that you can debug and see what's going on" (16:47–17:36) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- `agentcore deploy` "will use infrastructure as code like I talked about before to deploy your agent out at scale with the memory, with the agent, with runtime and with many other components" ([17:36](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=1056s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-17-06.jpg]]

### The harness option he skipped

- His deployed agents needed only "a system prompt and some tools and go", and "there's an argument to be made that ... maybe 80% of agentic use cases, 80% of agent development is kind of solved already. We don't need to do much more than system prompt, connect to some MCP tools". For that case "we have harness built into [AgentCore]" ([18:12](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=1092s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- The configuration (frame, `agent-scale-fast/myharness/app/MyHarness/harness.json`): `"name": "MyHarness"`, `"model": {"provider": "bedrock", "modelId": "global.anthropic.claude-sonnet-4-6"}`, `"tools": []`, `"skills": []`, `"memory": {"mode": "managed"}`, next to a `system-prompt.md` ("You are a helpful assistant"). It also deploys with `agentcore deploy`: "at this point we don't have even any agentic code" ([18:40](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=1120s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-18-12.jpg]]

### AgentCore as composable parts

- Closing slide (19:20–19:50; a QR code covers its middle): "Agent - Any framework, any model, all popular protocols", across Build, Deploy and Assess; a bar "Harness - Models, tools, skills, memory | CLI - Strands, models, tools, skills, memory | SDK - Strands, models, tools, skills, memory"; boxes for Built-in tools (Browser, Code interpreter, Knowledge Base, Search), Gateway (APIs, Lambda, configuration ...), a box ending "...licy" (Inference: Policy, "...ion control"), Runtime (Agents, tools), Identity (Inbound and outbound authentication), Payments ("...microtransactions"), a box ending "...istry" listing MCP servers, Tools, Skills (Inference: Registry), Memory (Short & Long term memory), Observability and Evaluations (Batch evaluations, online evaluation configurations, custom evaluators) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).
- Every component on his harness slide maps to something in AgentCore, and the capabilities are "composable ... use any of them together or separately": an agent already running happily in production can adopt only serverless long-term memory ([19:20](https://www.youtube.com/watch?v=gxVZ_1tuuq4&t=1160s)) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]). See [[Amazon Bedrock AgentCore]].
- Strands Agents: open source, "a model first framework for putting together agents", the one he uses all the time (20:00) ([[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu/00-19-50.jpg]]

## Entities

- [[Mike Chambers]] (speaker), [[Amazon Bedrock AgentCore]] (the product demoed; Strands Agents is covered there), [[Kiro]] (his IDE), [[Birgitta Böckeler]] (cited definition), [[Agentic AI Foundation]] (AWS a founding member, per the speaker), [[Model Context Protocol]], [[Philipp Schmid]] (same agents-we-use split). LangChain (cited article), Claude Code and Cursor (agents we use) are passing mentions.
- Passing mentions: AWS, Amazon AGI, Andrew Ng, DeepLearning.AI, Antje Barth (Inference), the Linux Foundation, Martin Fowler, AG-UI, S3, EC2, Docker, OpenAI `gpt-4.1`, Google Gemini `gemini-2.5-flash`, AI Engineer Melbourne.

## Concepts

- [[Harness Engineering]], [[Memory Engineering]], [[Agent Sandboxing]] (multi-tenant isolation), [[Evaluation Engineering]] (observability and evaluations first).

## Notable Quotes

- "A harness, you take an agent, remove the model part from it, and everything that you have left, that's the harness." (04:48)
- "They've had coding standards for decades, but now they have basically harness standards." (05:16)
- "I don't want to see any more slop ops." (06:07)
- "Observability and evaluations [are] super super important." (07:42)
- "I need to think about each individual of these components and how I'm going to scale them out individually. And that to me is harness engineering." (08:07)
- "At this point we don't have even any agentic code either." (18:40)

## Transcript Corrections

- 01:04 "Antia" → "Antje [Barth]" (Inference: context, a colleague on the DeepLearning.AI course "Generative AI with LLMs" who now works at Amazon AGI; the slide photo shows her but no name)
- 01:04 "Dr. Andrew Ing" → "Andrew Ng" (VOCABULARY.md, slide "DLAI: Generative AI with LLMs")
- 01:04 "playing Transformers with Android" → "with Andrew" (context: the slide photo shows Transformers toys)
- 01:30 "MCP Lambda handler" → `mcp-lambda-handler` (slide)
- 01:30 "Aentka Foundation" → "Agentic AI Foundation" (slide)
- 02:45 "kirao"; 08:32, 10:10, 10:50 "Kira"; 08:48 "Curo" → "Kiro" (VOCABULARY.md, frames show the Kiro menu bar)
- 04:17 "Lang Chain" → "LangChain" (wiki page)
- 04:24 "Pitta wrote this" → "Birgitta [Böckeler] wrote this" (slide "(Birgitta Böckeler 2026)")
- 06:57 "swap ops" → "slop ops" (description; he says "slop ops" at 06:07)
- 08:48, 10:10 "Strand agent", 14:34 "Strand's agents SDK" → "Strands agent", "Strands Agents SDK" (frame "Demo Agent - Strands Agents SDK", `from strands import Agent`)
- 12:35 onward "agent core", "bedrock agent core" → "AgentCore", "Amazon Bedrock AgentCore" (VOCABULARY.md, frames)
- 14:08 "AGUI" → "AG-UI" (Inference: context, a protocol for interactive chat front ends offered next to HTTP and MCP)
- 14:42 "Sonic 4.5" → "Sonnet 4.5" (frame `claude-sonnet-4-5`, VOCABULARY.md "Sonic" for Sonnet)
- 15:34 "Amazon Bedrock agent core app" → `BedrockAgentCoreApp` (frame)
- 15:34 "multi-tenented code" → "multi-tenant code" (context)
- 16:47 "agentcore dev", 17:36 "agent core deploy" → `agentcore dev`, `agentcore deploy` (frames show `agentcore create`)

## Open Questions

- Model mismatch: the CLI default he keeps is Sonnet 4.5 (`claude-sonnet-4-5-20250514`, 14:42), while the harness JSON names `global.anthropic.claude-sonnet-4-6` (18:12). The two demos may simply have been made at different times; the talk does not say.
- "Maybe 80% of agent development is kind of solved already" with a system prompt plus MCP tools (18:12) is an argument, not a measurement. Other sources keep more on the builder's side: [[Tejas Kumar]] builds the registry, gates, phases and budgets as domain work ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]); [[Philipp Schmid]] keeps instructions, skills and evals ([[2026-09-14 Agents Without Code]]); [[Jediah Katz]] says new frontiers need new harness work ([[2026-10-19 Is the Agent Harness Dead]]). See [[Harness Engineering#Open Questions]].
- A third meaning of "harness": for agents you build, Chambers's harness is production infrastructure (scaling, identity, payments, runtime, observability), next to the safety meaning of the deck and the steering meaning of most 2026 writing ([[2026-11-30 Harness Engineering Research]]). Closest is the runtime layer in Katz's two-layer slide ([[2026-10-19 Is the Agent Harness Dead]]). Recorded on [[Harness Engineering#Open Questions]].
- One store or separate services? Chambers argues each component (memory, loop) should scale on its own and puts memory in a managed service beside the agent; [[Ignacio Martinez]] ([[Oracle]]) builds memory and the harness inside one database ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). Both are vendors selling their own shape. See [[Memory Engineering#Open Questions]].
- The memory strategies shown in the inspector (SEMANTIC, USER_PREFERENCE, SUMMARIZATION, EPISODIC, 17:06) are not explained in the talk; how AgentCore extracts and retrieves them is not shown.
- The closing slide is half covered by a QR code; the names "Policy" and "Registry" and the Gateway and Payments descriptions are partly inferred. Observability carries the caption "Authorization control" on the slide, which looks misplaced.
- "Multi-tenant isolation" (15:34): the talk does not say what isolates sessions (process, container or microVM) or how identity flows to tools; see [[Agent Sandboxing]].
- Same posting day, same idea from another vendor: [[Philipp Schmid]]'s [[2026-09-14 Agents Without Code]] (Google) also ends with an agent defined by files and no agent code, on a hosted runtime. Inference: AWS and Google converge on a hosted harness configured by a model, a prompt, tools and skills.
- Speaker numbers from the bio slide (01:04): 439,910 enrollments in the DeepLearning.AI course "Generative AI with LLMs" (2023) and about 35,000 downloads a month of his `mcp-lambda-handler` (2025); self-reported.
