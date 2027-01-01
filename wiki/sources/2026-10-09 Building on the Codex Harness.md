---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-00-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-02-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-03-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-04-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-06-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-09-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-10-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-10-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-13-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-13-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-14-42.jpg]]"]
related: ["[[Dominik Kundel]]", "[[OpenAI]]", "[[Codex]]", "[[Codex App Server]]", "[[Responses API]]", "[[Claude Code]]", "[[Romain Huet]]", "[[Harness Engineering]]", "[[Tool Search]]", "[[Prompt Engineering]]", "[[Agent Sandboxing]]", "[[2026-08-10 How Codex Works]]", "[[2026-10-06 Cooking with Codex]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[Thariq Shihipar]]", "[[2026-07-06 Field Guide to Fable]]", "[[Charlie Guo]]", "[[Gabriel Chua]]", "[[Agent Tool Protocols]]", "[[Agent Client Protocol]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, coding-agents, openai]
aliases: [Building on the Codex Harness, Codex App Server Talk, Dominik Kundel App Server Talk]
---

An 18-minute talk by [[Dominik Kundel]] ([[OpenAI]], Codex developer experience) on the Expo Stage of AI Engineer World's Fair 2026 (1 July 2026, per the slide banner; posted 9 October 2026). His pitch: instead of building your own agent harness, build your interface on the one that powers [[Codex]], through the [[Codex App Server]], the open-source JSON-RPC protocol that wraps the harness. He covers what a client controls (120+ client messages, sign in with ChatGPT, developer instructions, deferred dynamic tools, per-thread config), how to ship it, when to use `codex exec` instead, and demos Codex running inside Doom ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). Video: https://www.youtube.com/watch?v=9WiBJRO84yY

## Key Points

### What the app server is

- The app server "is actually the protocol that wraps the Codex harness", similar in concept to the Agent Client Protocol (ACP): a protocol for building directly on top of the harness and integrating deeply with it (01:12) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). See [[Codex App Server]].
- Both the harness and the app server are open source under Apache 2: "feel free to fork it ... make it your own", or ask Codex to read the repo (01:37) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- It works with any model provider that has a [[Responses API]]-compatible API, with convenience settings for LM Studio and Ollama (02:03) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- It is JSON-RPC style and powers all of OpenAI's first-party interfaces (the Codex app, the IDE and VS Code extension) and third-party ones: Xcode, JetBrains IDEs, and open-source projects such as Theo's T3 Code and "Remote X" [?] (02:17) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). The slide's first-party list is Codex Desktop App, Codex TUI/CLI and Codex SSH Connection; third-party: JetBrains IDEs, VS Code (Codex), Xcode (02:46, slide) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Earlier in 2026 OpenAI used it to put Codex into [[Claude Code]] as a plugin (slide: `/plugin install codex@openai-codex` in Claude Code v2.1.85), so Claude Code users can have Codex review code or take tasks (02:47) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Client and server exchange messages: the client (your application) sends actions, the server (the Codex app server) performs them and emits events (03:09) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-02-46.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-03-08.jpg]]

### Live events and the client surface

- Kundel built an inspector ("Codex Wire") that intercepts all traffic between the real Codex app and its app server. A single "Hello" turn shows requests, responses and notifications such as `config/read`, `configRequirements`, `model/list`, `thread/start` and a `thread/started` notification carrying the thread id, `forkedFromId`, `parentThreadId`, `ephemeral` and `modelProvider`, followed by streamed delta messages (03:32–04:38, screen) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- The protocol is flexible because it exposes "anything that is really in the app, a key functionality": streaming, file search and the rest pass between app and server, so your own client can use the same capabilities (04:38–05:10) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- There are "over 120" client messages, growing continuously: initialization (client-specific setup), thread modifications and turns, setting a goal ("if you want to implement your own version of goal mode"), listing plugins, file search and file-system modification (05:31) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Difference from ACP: ACP is "a more generic protocol"; the app server gives "more control over the individual parts of the harness" (06:09) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Sign in with ChatGPT: users of your app can bring their own ChatGPT subscription, and use counts against their Codex usage limits; T3 Code works this way (06:32) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-04-38.jpg]]

### Customizing the agent

- Slide "Customize the agent" (06:50): **Override prompts**: "Append guidance using `developerInstructions` or override the full instructions using `baseInstructions`." **Bring your own tools**: "Define dynamic tools for your client and control exposure by deferring discovery." **Control any config**: "Change the model provider, control sandbox behavior, and more." The example is a `thread/start` request with developer instructions ("Use get_build_status ... user asks about a build") and a dynamic tool `get_build_status` marked `"deferLoading": true` with a JSON input schema ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Developer instructions append to Codex's system prompt (which is in the repo). OpenAI recommends appending rather than replacing, so you keep "all of the work that we put into tweaking the prompts for the individual models"; the Codex app itself does this for app-specific functionality (06:56–07:41) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). See [[Prompt Engineering]].
- Dynamic tools: expose your own functions directly (MCP also works). Marked as deferred loading, they are not injected into the system prompt; Codex finds them through its tool search tool "rather than polluting the overall context window" (07:41) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). See [[Tool Search]].
- Per thread, a client can change any other configuration: model provider, model, and fine-grained sandbox control such as network access and which files the agent may modify (08:19) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]). See [[Agent Sandboxing]].

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-06-50.jpg]]

### Shipping and integrating

- The app server is the same binary as the Codex CLI. The Codex app bundles its own copy, updated with every app version (slide: `/Applications/Codex.app/Contents/Resources/codex --version` → `codex-cli 0.142.4`). On Windows the app ships two binaries, Linux and Windows, so WSL mode uses the Linux one and otherwise the app server runs Windows-native (08:46–09:35, slide) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- For a given version, Codex generates TypeScript bindings or a JSON Schema for the protocol, which matters because "this protocol regularly changes between versions", which is also why to bundle it. Transports: stdio or WebSockets (09:46). The `codex app-server --help` slide marks the command "[experimental]" and lists `daemon`, `proxy` (stdio to a running app-server control socket), `generate-ts` and `generate-json-schema`, plus `-c key=value` overrides of `~/.codex/config.toml` (examples: `model="o3"`, `sandbox_permissions=["disk-full-read-access"]`, `shell_environment_policy.inherit=all`) (10:24, slide) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Two easy ways to integrate (10:25): the recently released **Python SDK**, which handles life-cycle management and makes sign in with ChatGPT easier; or **"just ask Codex"**, which is "incredibly good at implementing this protocol", given the docs if needed. The slide prompt combines the Build macOS Apps plugin with the docs to make a menubar chat app styled like iMessage; Kundel built a Visual Basic client for a native Windows app "largely in one shot" (10:31–11:25) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Clients need not be chat UIs: trigger the agent from inside an existing app, run it in the background, or put it on unusual hardware (11:34) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-10-24.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-10-50.jpg]]

### Codex inside Doom

- "Run Codex inside of Doom rather than running Doom inside of Codex": an Electron app using Cloudflare's Doom WebAssembly port with the Freedoom game data, where Codex changed the game files so an in-game terminal ("CDXTERM-101 | GPT-5.5", "booting fresh Codex thread for this run...") renders natively in the engine and talks to the app server over Electron's IPC (12:02–13:20, screen) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- Dynamic tools change the game: asked for all armor and health, or all weapons with full ammo, Codex calls the tools. It is still the real app server on his machine, so "what's the directory?" makes it call zsh, and it has its own workspace where it could write code (13:41–14:32) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-13-14.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-13-20.jpg]]

### App server versus `codex exec`

- `codex exec` runs Codex non-interactively and is "great for scripting", for example a CI/CD step that auto-fixes a PR (slide: `codex exec --help` with `resume` and `review` subcommands) (14:50) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- The app server "really shines" for a fuller client that shows the agent, or for running many Codex threads at once, such as your own eval harness or `/goal`: you send new-thread events instead of finding your own way to parallelize `codex exec` calls (15:17) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-14-42.jpg]]

### Three tips

- **Ship your own version of the harness.** Relying on the user's installed CLI brings breaking changes ("even though we are trying to minimize them"), especially with experimental features, and users who have not updated (16:04) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- **Expose new functions, but mark them deferred**, so they are available without "polluting the context window" or confusing the agent. The Codex app does this so the agent can control the app itself, such as spinning up automations (16:35) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).
- **Start with developer instructions, not base instructions.** Writing your own system prompt loses the work that keeps "the actual prompt [in] distribution" so the agent performs well (17:06) ([[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]).

## Entities

- [[Dominik Kundel]] (speaker), [[OpenAI]], [[Codex]], [[Codex App Server]], [[Responses API]], [[Claude Code]] (Codex plugin), [[Romain Huet]] (the previous day's keynote, as "Roman").
- Passing mentions: Agent Client Protocol (ACP), LM Studio, Ollama, Xcode, JetBrains IDEs, VS Code, Theo's T3 Code, "Remote X" [?], Python SDK, Build macOS Apps plugin, Visual Basic, Electron, Cloudflare (Doom WebAssembly port), Freedoom, GPT-5.5, WSL, zsh.

## Concepts

- [[Harness Engineering]] (build on a harness rather than write one), [[Tool Search]] (deferred dynamic tools), [[Prompt Engineering]] (append developer instructions, keep the system prompt in distribution), [[Agent Sandboxing]] (per-thread sandbox config).

## Notable Quotes

- "The app server is actually the protocol that wraps the Codex harness." (01:12)
- "We can actually give you more control over the individual parts of the harness as well through the protocol." (06:09)
- "Codex is incredibly good at implementing this protocol." (10:51)
- "Run Codex inside of Doom rather than running Doom inside of Codex." (12:02)
- "Ship your own version of the harness. This will eliminate so many headaches for you." (16:04)
- "It might feel like you want to immediately rush to I'm going to write my own system prompt ... you're losing out on all of that." (17:06)

## Transcript Corrections

- 00:56 "Roman" → [[Romain Huet]] (wiki page; context: he spoke about the app server in the previous day's keynote, [[2026-07-09 The Golden Age of AI Engineering]])
- 01:12 "agent client protocol" → Agent Client Protocol (ACP) (description "compares to ACP")
- 02:17 "Theos T3 Code" → "Theo's T3 Code" (VOCABULARY.md, [[2026-08-10 How Codex Works]]; still an inference there)
- 02:47 "Cloud Code" → "Claude Code" (slide, VOCABULARY.md)
- 06:32 "chat GPT" → "ChatGPT" (description "sign in with ChatGPT")
- 10:51 "build macOS apps" → Build macOS Apps plugin (slide)
- 12:54 "Doom Wasm render" → Doom WebAssembly port (Inference: context); "FreeDoom" → Freedoom
- 13:20 "using 5.5" → GPT-5.5 (screen "GPT-5.5")
- 14:06 "Z shell" → zsh (context)
- 15:17 "Codex exact calls" → `codex exec` calls (context, chapter "App Server vs codex exec")
- 15:17 "slash goal" → `/goal` (VOCABULARY.md)
- 17:06 "the actual prompt is in distribution" kept as heard (meaning: the prompt the model was tuned on)

## Open Questions

- "Remote X" [?] (02:17): heard again as a third-party client of the app server, as in [[2026-08-10 How Codex Works]]; no slide names it. Whether it is Codex Monitor, named by [[Romain Huet]] ([[2026-07-09 The Golden Age of AI Engineering]]), or another project is unknown.
- Slide difference: this talk's app-server diagram lists "Codex SSH Connection" as a first-party client, while the next day's talk and the Guo and Chua workshop list "Codex Web Runtime" ([[2026-08-10 How Codex Works]], [[2026-10-06 Cooking with Codex]]). Probably two versions of the same slide; the wiki keeps both.
- Timing: the slide banner dates this talk 1 July 2026, the day before "How Codex Works" (2 July), which confirms the inference on [[Dominik Kundel]] that this is the Doom talk he mentions there. In this talk he says the behind-the-scenes session (tool search and more) is "tomorrow".
- Build or buy the harness: Kundel says to build interfaces on the Codex harness and not to rewrite its system prompt; [[Tejas Kumar]] (November 2026) says to build the registry, gates, phases and budgets yourself and buy only the loop, caching, compaction and durability ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). Inference: they agree on buying the loop; they differ on who owns the prompt and tool policy. Kept on [[Harness Engineering#Open Questions]].
- Protocol stability: the app server is marked "[experimental]" on the help slide and "regularly changes between versions"; the talk shows no versioning or deprecation policy.
- "In distribution" system prompts versus deleting them: Kundel warns against replacing Codex's system prompt because it is tuned per model; [[Thariq Shihipar]] describes Claude Code cutting 80% of its system prompt for newer models ([[2026-07-06 Field Guide to Fable]]). Not a contradiction (both are the vendor tuning its own prompt), but it means a custom base prompt may need retuning with each model.
