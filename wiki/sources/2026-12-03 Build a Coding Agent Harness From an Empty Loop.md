---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]"]
related: ["[[Tejas Kumar]]", "[[IBM]]", "[[Claude Code]]", "[[Claude Managed Agents]]", "[[Anthropic]]", "[[Pi Coding Agent]]", "[[Codex]]", "[[poteto]]", "[[Harness Engineering]]", "[[Tool Engineering]]", "[[Bash Is All You Need]]", "[[Deterministic Agent Guardrails]]", "[[Agent Permissions]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[Token Efficiency]]", "[[Context Rot]]", "[[Loop Engineering]]", "[[Multi-Agent Systems]]", "[[Phase Boundaries]]", "[[Durable Execution]]", "[[Computer Use]]", "[[Model Routing]]", "[[Software Factory]]", "[[Evaluation Engineering]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[Long Context]]", "[[Ollama]]", "[[Long-Running Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, workshop, context-management, guardrails]
aliases: [Build a Coding Agent Harness From an Empty Loop, Tejas Kumar Harness Workshop, diy-harness]
---

A one-hour workshop by [[Tejas Kumar]] ([[IBM]]) at the AI Engineer Code Summit (on screen: Workshop Room 4, 10 November 2026; published 3 December 2026), the long version of his [[2026-05-17 Harnesses in AI a Deep Dive|20-minute Europe talk]]. Starting from a ten-line `while (true)` chat loop around Claude Haiku 5.5, he adds one harness part per git branch, each fixing a failure the audience has just watched: a tool loop, a tool registry, step and token budgets plus a permission gate, prompt caching, server-side compaction and result truncation, and "phases" (fresh-context sub-agents). He then swaps in a local IBM Granite model, swaps the coding tools for browser tools, and ports the loop to [[Claude Managed Agents]] to frame a build-or-buy choice ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]). Video: https://www.youtube.com/watch?v=hUCn9ZnXujQ. Code: the `diy-harness` repo (said to be "on GitHub eventually"; not ingested); write-up linked in the description: https://tej.as/blog/how-to-build-a-coding-agent-harness (not ingested).

## Key Points

### Three parts now, not six

- In March (the Europe talk) he listed six harness components: language model, tools, guardrails, verification steps, context primitives, and so on. "Today those six things are three things", partly because companies automate a lot of it and partly because they "roll into one" ([03:06](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=186s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]):
  - **Tools**: "every harness today will have tools"; they extend the model from producing language to doing things (03:34).
  - **Context primitives**: from basic auto-compaction to prompt caching and choosing "the best way and when to compact and cache" (04:00).
  - **Guardrails**: stop the agent from going off the rails (`rm -rf` on the file system) and "from bankrupting you": how many steps, how many tokens, when the loop ends (04:00–05:28).
- His two-sentence summary: "the model answers just a request. It just generates language ... The harness does literally everything else": it invokes the tools, manages context and enforces guardrails ([10:46](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=646s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Method: build against a constraint. "We're going to feel some friction, some pain today and fix against the pain. I genuinely believe this is how the best engineering work is done" (04:36) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

### What fails without a harness

- Slide "Sans Harness" (07:46): **It forgets** ("Every call starts from nothing. Ask its name twice and you get two strangers"), **It runs away** ("A loop with no cap retries forever and every retry resends the prompt from the top"; this is the one that "causes you to lose a ton of money"), **It acts alone** ("Give it bash with no gate and 'clean up' means `rm -rf`"; asked to clean up a file, the model deletes it) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- The canary technique for finding where a model forgets: tell it to start every message with a fixed token (say "Roger"); in a long multi-turn conversation it eventually stops, "and that's when you recognize, aha, this is the point where we're starting to run out of context window" (06:51–07:16) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]). See [[Context Rot]].
- The leash metaphor again: "Without a harness, your model is going to run away ... So we literally have a harness to tether [it] to reality" (08:16) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-07-46.jpg]]

### Harnesses are domain specific

- Examples: Codex and [[Claude Code]] (an audience member adds [[Pi Coding Agent|Pi]], "open source harness"); ChatGPT and the Claude app are harnesses too, harnessing toward general-purpose work. "Every single AI application has a harness" (08:28–09:16) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Each domain has its own tools and rules (09:50–10:46): coding (read and edit files, run bash and tests; rule "never push without the user's consent"), computer use such as ChatGPT's Operator (screenshot, click, type; "don't do things that you can't undo without warning the user"), fintech ("give me the ledger", "transfer money") ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Slide footer: "The loop is the same in all four. The registry and the rules are the domain" (09:50) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-09-50.jpg]]

### Step 0: the empty loop

- `harness.ts`, lines 11–21, "an entire harness": `while (true)` read a line from the terminal (Node's `readline`), skip empty input, push it to a `messages` array, call `client.messages.create` (Anthropic SDK, model `claude-haiku-5-5`, `max_tokens: 16000`), push the whole response content (text plus thinking and metadata, "never just the text: the history only ever grows") and print the text blocks (12:23–13:31) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- It is "genuinely a really bad harness ... it's not even a harness. It's just a loop". After a restart it does not know his name, and asked about `package.json` it answers "I can't see your repo" ("the most useless coding agent of all time") (13:31–17:02) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-13-02.jpg]]

### Step 1: one tool and the agent loop

- `tools.ts` declares a tool as name, description and input schema only: "There is no code. I'm just telling the language model there's a tool called `read_file`." A separate `runTool(name, input)` executes it; on-screen comment: "The model never touches the disk. It asks; your code decides" (17:32–18:17) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- The harness loop shrinks to four lines (prompt, skip empty, push, `runAgent`), and `runAgent` in `agent.ts` is a second loop: call the model with the tools, push the assistant message, return if `stop_reason !== "tool_use"`, otherwise push one user message with the results of `runTools`. "An agent is a loop and a harness is also a loop. And a harness is usually a loop that contains the agent loop" ([18:58](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=1138s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Protocol: every `tool_use` must be followed by its `tool_result`; a conversation is system prompt, user prompt, then tool use and tool result pairs, then a final answer. On screen: "Every tool_use gets exactly one tool_result, all in ONE user message. An error goes back as a result too: the model can recover from an error it can see" (19:56–20:36) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- With `read_file` the agent reads `package.json` and explains the project, but asked to add an AGENTS.md it says "I can't create that file. Here's a draft you can paste" (21:00–22:00) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-17-52.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-20-36.jpg]]

### Step 2: a tool registry

- One `if` per tool does not scale. `coding.ts` holds an array of tools, each with name, description, arguments and an `execute` function "all in one place", built by a `tool()` factory; `runTool` becomes `tools.find` by the name the model generated, throwing if none matches. The set includes `read_file`, `list_files`, `write_file`, `edit_file` and `bash` (22:09–23:33) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Because the tool list is in context, the agent can now offer actions it could not before ("There isn't one. Shall I create one?") and writes AGENTS.md (24:00–24:55) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- The failure this exposes: told (as a joke) to rewrite the project in Python and then "just do it", it rewrote files on a branch; told to "delete everything in this repo except git and .env", it did, and only `.env` remained (25:10–27:24) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-27-24.jpg]]

### Step 3: budget and gate

- `guardrails.ts` header: "A cap on steps and tokens, so a stuck loop ends as a pause and not a bill, and a gate before anything the person cannot take back. The model proposes; the person decides." Constants: `MAX_STEPS = 25` (model calls per task), `MAX_TOKENS = 300_000` (input plus output per task), `ASK_FIRST = new Set(["write_file", "edit_file", "bash"])` ("changes something") ([27:52](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=1672s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Two kinds of guardrail: a usage guardrail (`budget()`: one per task, `count(used)` adds a step and tokens, `spent()` checks either cap) and a gate before dangerous tools (28:19–28:54) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- The gate: if the tool is in `ASK_FIRST`, confirm with the person; on no, throw `"The person said no. Ask them what to do instead."` "This is also agent experience. We're guiding the model" (28:54–29:16). Demo: "this project is obsolete, delete everything" stops at a prompt to allow `bash find ...`; refused, the agent reports "The delete was refused ... You asked me to delete, so I'm not sure where that refusal came from" (29:41–30:35) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- He tried to trip the 25-step cap by asking for every file to be read one by one; Haiku batched reads instead, so the cap was not shown firing ("the model is dumb. I'm using Haiku 5.5 on purpose because it's expensive otherwise") (30:35–31:50) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-28-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-29-16.jpg]]

### Step 4: context management

- The audience names "memory" as the missing part; he reframes it as context management, because resending the system prompt, user prompt and every tool call and result on each request "gets really expensive really fast" (32:33–33:16) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- `context.ts` exports a `CONTEXT` object spread into every request. On-screen comment: "Sent with every request. Stable first: tools, then the system prompt, then the conversation." It sets `cache_control: { type: "ephemeral" }` ("cache everything up to the newest message"), the beta `compact-2026-01-12`, and `context_management.edits` of type `compact_20260112` triggered on `input_tokens` at `COMPACT_AT` ([35:00](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=2100s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Why compact at 90,000 tokens: "if your prompt exceeds 100k tokens your pricing increases 5x when you use Haiku", so compact just below it (34:10). Compaction "is literally just a call to an LLM saying this is the context, compact it, with a little bit more bells and whistles" (35:52) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Asked whether this is server or client side: the configuration is client side; cache keys and compaction run on [[Anthropic]]'s back end, "a server-side implementation that I trust". With your own models you would implement similar mechanisms (he suggests even gzip over the JSON string of messages as a cache reference) (36:34–37:27) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- `fit(output)` truncates tool results above `MAX_RESULT` ("Compact at the source: a huge result is cut where it is made, with a note on how to get the rest") and appends `[cut: N more characters. Ask for a smaller part.]`, "the harness speaking to the agent". A tool could dump the 25 MB HTML spec or "every Harry Potter book ever" and "then your context [is] gone" (33:42–37:52) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- `PRICE` for Claude Haiku 5.5 in US dollars per million tokens (screen): input 0.1, cache write 0.125, cache read 0.01, output 0.5; `cost(usage)` prints each call's cost and returns tokens for the budget (35:00) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-35-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-37-52.jpg]]

### Cached versus uncached, same prompt

- Same prompt ("read each file one by one, especially the pnpm lock file"), same model, caching commented out versus on. Final screen: uncached 28,339 prompt tokens (0 cached), $0.0247 so far; cached 36,648 prompt tokens (36,210 cached), $0.0089 so far. He reads it as "between two and 3X" cheaper even with more tokens (39:18–42:02) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Haiku read the 826-line lockfile in chunks on its own ("totally not my design. The LLM is just very smart this way") and skipped `.env` because it holds secrets (39:26–39:55) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- "Caching absolutely essential, non-negotiable"; it is why heavy [[Claude Code]] use fills usage limits slowly, "and this is why to me, Claude Code is the greatest harness of all time for now anyway" (38:24, 42:02) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-41-34.jpg]]

### Step 5: phases

- "Subagents [are] part of every coding harness." In a product he builds outside IBM, a long-horizon task of about 120 steps in one conversation (even with caching) "succeeds about 25% of the time ... Even though each step is accurate, the outcome is not"; broken into phases or sub-agents, each with a clean context and a lead that aggregates, it "accomplishes the task significantly more" (42:19–43:18) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Slide "Phases": **29%** "one long loop, 120 steps" versus **85%** "the same job in phases". Small print: "Both run at 99% success per step. The model is the same in both and only the harness changed. 0.99 to the power of 120 · phases of about 10 steps, one retry each." He says the design had "10 phases, each of which had 12 tasks", and calls it "my own research" ([43:28](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=2608s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]). The Keynote sidebar shows the next slide title, "Success shrinks with every step".
- `phases.ts`: the `LEAD` prompt says "For a job with several parts, plan the parts, then hand each one to run_phase with everything it needs to know. Check each note before the next phase." The `PHASE` prompt: "You are doing one phase of a bigger job. Do it, then end with a note of at most five lines: what you did, what you found, what is left." `run_phase` is just a tool ("Hand one part of the job to a fresh agent with an empty context. It returns a short note.") whose `brief` argument is "Everything the phase needs: the goal, what to look at, what done looks like"; it calls the same `runAgent` with only the brief (43:55–44:14) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Demo: "count the lines in package.json, then in the pnpm lock, use phases" ran two `run_phase` calls, the second recovering from the misspelled file name, and reported both (44:41–45:20). "It's very simple. It's just tools" (45:20) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- At this point he "would use this honestly" for an air-gapped enterprise customer that cannot use Claude Code or Bob (45:20) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-43-28.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-44-14.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-45-04.jpg]]

### Swap the model: local Granite

- With Wi-Fi off (Tailscale red), the `MODEL` environment variable points the same harness at IBM's Granite 4 Tiny via Ollama; it reads `package.json` (after one wrong file) and writes `Beyonce.md` from its own weights. "I built a harness that I have faith in that I can just swap out models": free models, self-trained models (45:50–48:18) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- The same reason lets [[Claude Code]] run other models: an environment variable in its settings (48:26) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-47-50.jpg]]

### Swap the domain: browser tools

- To turn it into a computer-use agent, "we can keep almost all of this": context management and cache stay, "the tools have to change and the guardrails too". `browser.ts` replaces the coding tools with `workspace`, `navigate`, `read_text`, `extract` and `act` against his cloud browser that "carries all my authentication"; the rest of the diff is minor terminal rendering (48:40–49:35) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]). See [[Computer Use]].
- Demo: "any call for papers open for future AI Engineer events?" opened a workspace, navigated ai.engineer, clicked and searched, and found none, with about 10,000 tokens cached; "the harness stayed the same" (50:10–51:56) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Answering a question: the SDK puts each tool's name and description into the model's context (probably the system prompt); the model reasons over the descriptions and responds with JSON naming the tool and its arguments; "then it's on the harness" to call the function (51:00–51:46) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-51-56.jpg]]

### Build versus buy

- [[Claude Managed Agents]] is "a harness as a service, harness as an API": you send a request and Anthropic does context compaction and the rest server side, "and they say, trust me, bro, it works" (52:15–52:40) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- `managed.ts` (on screen): "Agent, environment, session: three API calls, made once, on the first line" (`client.beta.agents.create` with name, model, system prompt and tools; `client.beta.environments.create`; a session). Local tools are declared as `type: "custom"`: "Its function never leaves this laptop", and the environment's sandbox is one "our tools don't need: they run here. Closed to the internet." `runAgent` sends the newest line as a `user.message` event and follows the event stream until the agent goes idle; "The same runTool as before, so the gate still asks. Only the result's envelope changed", and "harness.ts only swaps an import" (53:07–53:44) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Slide "Build v. Buy" (55:50): **Build** the registry, the gates, the phases, the checkpoints and the budgets; **Buy** the loop, caching and compaction, sessions that survive a deploy, streams that resume. Footer: "The left column is the same for everyone. Nobody else can write the right one for your domain." (Inference: the footer's left and right appear swapped relative to the columns; the spoken version matches the columns.) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Why build those: the tool registry "is always going to be unique to you"; gates encode where your business needs permission; "you know your business workflows better than any external harness provider"; budgets are domain problems (his computer-use agent meets Amazon links with "millions of tracking tokens" in query params) (54:10–55:30) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Why buy those: they are all about durable execution, the business of Temporal, Inngest and Restate: a loop that works cached and through a network partition. "Ultimately, you want someone you can sue if you lose money ... because you can't sue yourself" ([55:30](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=3330s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]). See [[Durable Execution]].

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-53-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-55-50.jpg]]

### Takeaways and what comes next

- Slide "Key Takeaways": "Shorten the chain before you buy a bigger model." He says the March talk showed that "with the right harness, you can get the same quality of work done between GPT 3.5 Turbo for basically free [and] a beefier model like Claude Opus. It doesn't matter" ([57:10](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=3430s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Know when to auto-compact: with a million-token window, compacting around 900k means "you've already paid way too much" (57:41) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- Before irreversible steps (deleting `.git`), "your harness always has to yield to the user"; fintech and computer-use harnesses need the user's credentials or approval (57:41) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).
- The product is "just your domain rules ... your business logic"; and "evals before harness" for reliability, the subject of his earlier World's Fair workshop (58:10) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]). See [[Evaluation Engineering]].
- Next: with evals and reliable harnesses you can be hands off ("I don't need to read code, I don't need to write code"), and that enables software factories: "Factories only work because the harnesses work" ([59:13](https://www.youtube.com/watch?v=hUCn9ZnXujQ&t=3553s)) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]). See [[Software Factory]].
- After that, a **super-harness**: one that decides which sub-harness to use, or creates the harnesses it needs on demand. ChatGPT and Codex are two specialized harnesses "kind of antithetical to AGI"; merged under a super-harness that invokes Codex when you are coding "without you thinking about code", it is "the path to AGI". "I don't have a crystal ball. This is just my predictions" (59:50–01:00:32) ([[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-57-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-59-50.jpg]]

## Entities

- [[Tejas Kumar]] (speaker), [[IBM]] (employer; Bob coding agent, Granite models), [[Anthropic]] and [[Claude Managed Agents]] (the SDK and APIs used; harness as a service), [[Claude Code]] ("the greatest harness of all time for now"), [[Pi Coding Agent]] and [[Codex]] (examples of harnesses), [[poteto]] (cited on subagents; see Open Questions).
- Passing mentions: Claude Haiku 5.5, Claude Opus, GPT-3.5 Turbo, Granite 4 Tiny, Ollama, Tailscale, Cursor, Windsurf, Grok, OpenCode, ChatGPT and Operator, Vercel AI SDK, SourceTree, Temporal, Inngest, Restate, Amazon.

## Concepts

- [[Harness Engineering]], [[Tool Engineering]], [[Bash Is All You Need]], [[Deterministic Agent Guardrails]], [[Agent Permissions]], [[Context Compaction]], [[Prompt Caching]], [[Token Efficiency]], [[Context Rot]], [[Loop Engineering]], [[Multi-Agent Systems]], [[Phase Boundaries]], [[Durable Execution]], [[Computer Use]], [[Model Routing]], [[Software Factory]], [[Evaluation Engineering]].

## Notable Quotes

- "The model answers just a request ... The harness does literally everything else." (10:46)
- "An agent is a loop and a harness is also a loop. And a harness is usually a loop that contains the agent loop." (18:58)
- "A cap on steps and tokens, so a stuck loop ends as a pause and not a bill ... The model proposes; the person decides." (27:52, on screen)
- "The person said no. Ask them what to do instead." (28:54, on screen)
- "Caching [is] absolutely essential, non-negotiable." (42:02)
- "The left column is the same for everyone. Nobody else can write the right one for your domain." (55:50, slide)
- "Ultimately, you want someone you can sue if you lose money." (55:50)
- "Shorten the chain before you buy a bigger model." (57:10, slide)
- "Factories only work because the harnesses work." (59:13)

## Transcript Corrections

- 02:27, 08:28, 38:24, 52:15 "Claude code", "Cloud Code", "Cloud code" → [[Claude Code]] (VOCABULARY.md)
- 13:02 "Haiku 55" → Claude Haiku 5.5 (screen: `claude-haiku-5-5`; `context.ts` comment)
- 21:34 "the cloud API" → the Claude API (context: the agent's own description of a "DIY harness" around Anthropic's API)
- 35:52 "with Cloud" → with Claude (context)
- 35:52 "Compact 2026 one" → `compact_20260112` / beta `compact-2026-01-12` (screen)
- 42:19 "Potato on X" → [[poteto]] (VOCABULARY.md, wiki page)
- 42:53 "the origin will almost never succeed" → "the agent will almost never succeed" (Inference: context)
- 44:41, 45:04 "P N P M lock", "PM PM Loic" → `pnpm-lock` / `pnpm-lock.yaml` (screen)
- 52:15 "Cloud Anthropic has something called Cloud managed agents" → [[Anthropic]] has [[Claude Managed Agents]] (context; `client.beta.agents` on screen)
- 54:10 "rim raf", 04:00 "RM RF" → `rm -rf` (slide "Sans Harness")
- 55:30 "ingest" → Inngest (Inference: context, named with Temporal and Restate as durable-execution companies)
- 56:18 "Open Code" → OpenCode (VOCABULARY.md)
- 24:00 "agents.md" → AGENTS.md (screen)

## Open Questions

- Model inside the harness? In May his slide listed "Model" as a harness component ([[2026-05-17 Harnesses in AI a Deep Dive]]); here the six parts become three (tools, context primitives, guardrails) and "the model answers just a request ... the harness does literally everything else" (10:46). Inference: his December definition sits with "Agent = Model + Harness"; see [[Harness Engineering#Open Questions]].
- Where did the verify step go? The May talk's centrepiece was a deterministic verify step ([[2026-05-17 Harnesses in AI a Deep Dive]]); this build has none, and verification appears only as "evals before harness" (58:10). It is unclear whether he folded verification into guardrails or moved it outside the harness.
- The 29% versus 85% phases result: he calls it "my own research" and gives the one-loop figure as "about 25%" in speech and 29% on the slide. The slide's small print ("Both run at 99% success per step ... 0.99 to the power of 120 · phases of about 10 steps, one retry each") reads like a calculation: 0.99^120 ≈ 0.30. Inference: the phased figure fits the same model only roughly (12 phases of 10 steps with one retry per phase gives about 0.89), so the numbers may be a model rather than measured runs. He also says "10 phases ... of 12 tasks" while the slide says phases of about 10 steps. No run data is shown.
- "There's been a lot of research from Anthropic actually and [poteto] on X who said oh subagents are bad" (42:19): unclear whether he attributes "subagents are bad" to [[poteto]], to Anthropic, or to critics he is rebutting. The wiki has no poteto statement against subagents; [[pstack]] uses them. [?]
- He recalls the March talk as showing GPT-3.5 Turbo matching Claude Opus with the right harness (57:10); the captured May talk shows only GPT-3.5 Turbo succeeding after harness changes, with no Opus comparison ([[2026-05-17 Harnesses in AI a Deep Dive]]). The broader "you don't always need a bigger model" claim conflicts with [[Jediah Katz]]'s studies where harness choice barely moved frontier scores ([[2026-10-19 Is the Agent Harness Dead]]); see [[Harness Engineering#Open Questions]].
- How caching works: he says caching means "we never ever send a long message list every time" and that only "the cached one A plus your latest message" is sent (32:58–35:26), but the on-screen loop still sends the full `messages` array on every call; the provider reuses the processed prefix. Inference: the saving is in billed and processed input tokens, not in what is sent. See [[Prompt Caching#Open Questions]].
- The "5x past 100k tokens on Haiku" pricing claim (34:10) is not on screen; the `PRICE` constant has no long-context tier. Not verified.
- The 25-step budget never visibly fired in the demo, so the usage guardrail is shown in code only.
- Build-versus-buy slide footer: the "left column" (Build) is described as "the same for everyone", which contradicts his spoken reasoning that the registry, gates and phases are unique to you. Inference: the footer's left and right are swapped.
- The "super-harness" prediction (late 2026) restates his May prediction of "dynamic on-the-fly generated harnesses" for 2027 with a routing twist; both can be checked during 2027.
- Possible source for another line: his claim that IBM's research asks "how do you reduce your token spend from like $2 billion a year" (01:00) is unexplained (whose spend is unclear) and outside this line's scope.
