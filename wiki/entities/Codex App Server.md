---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]"]
related: ["[[Codex]]", "[[OpenAI]]", "[[Dominik Kundel]]", "[[Romain Huet]]", "[[Charlie Guo]]", "[[Gabriel Chua]]", "[[Responses API]]", "[[Claude Code]]", "[[Harness Engineering]]", "[[Tool Search]]", "[[Prompt Engineering]]", "[[Agent Sandboxing]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-08-10 How Codex Works]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-10-06 Cooking with Codex]]", "[[Agent Tool Protocols]]", "[[Agent Client Protocol]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, coding-agents, openai, tools]
aliases: [App Server, Codex app-server, app-server protocol, Codex App Server Protocol]
---

The Codex App Server is the open-source JSON-RPC protocol that wraps the [[Codex]] harness. Every Codex interface, OpenAI's own and third-party ones, talks to the harness through it, and developers can use it to build their own clients on the same harness instead of writing one ([[2026-10-09 Building on the Codex Harness]], [[2026-08-10 How Codex Works]]).

## Details

### What it is

- One of two protocols behind Codex: the app server carries UI-to-agent traffic, the [[Responses API]] carries agent-to-inference traffic ([[2026-08-10 How Codex Works]]).
- It powers the Codex Desktop App, TUI/CLI, IDE extensions and (per different versions of the slide) the Web Runtime or SSH connection, plus JetBrains IDEs, VS Code and Xcode; community clients include Theo's T3 Code, Codex Monitor and RetroDex ([[2026-10-09 Building on the Codex Harness]], [[2026-08-10 How Codex Works]], [[2026-07-09 The Golden Age of AI Engineering]], [[2026-10-06 Cooking with Codex]]).
- Why it exists: OpenAI needed one way to drive the harness from both the VS Code extension and the Codex app and to let people sign in with an existing subscription; "it's really the path that we use for our own products", not a community adapter ([[Romain Huet]], [[2026-07-09 The Golden Age of AI Engineering]]).
- Compared with the Agent Client Protocol (ACP), which is "a more generic protocol", the app server gives "more control over the individual parts of the harness" ([[Dominik Kundel]], [[2026-10-09 Building on the Codex Harness]]).
- Open source (Apache 2) with the harness, and model-agnostic: any Responses-compatible provider works, with presets for LM Studio and Ollama ([[2026-10-09 Building on the Codex Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai/00-02-46.jpg]]

### What a client controls

- More than 120 client messages, from initialization and thread and turn handling to goals, plugin listing, file search and file-system changes; events stream back (thread started, deltas) ([[2026-10-09 Building on the Codex Harness]]).
- Sign in with ChatGPT: users bring their own subscription and usage limits ([[2026-10-09 Building on the Codex Harness]], [[2026-10-06 Cooking with Codex]]).
- `developerInstructions` append to Codex's system prompt; `baseInstructions` replace it, which OpenAI advises against because the base prompt is tuned per model ([[2026-10-09 Building on the Codex Harness]]). See [[Prompt Engineering]].
- Dynamic tools defined by the client, which can be marked `deferLoading` so Codex finds them through [[Tool Search]] instead of carrying them in context ([[2026-10-09 Building on the Codex Harness]]).
- Per-thread config: model provider, model and sandbox rules such as network access and writable files ([[2026-10-09 Building on the Codex Harness]]). See [[Agent Sandboxing]].
- Same features as the Codex app (for example compaction and steering), but not features that must run on the user's computer, such as computer use ([[2026-10-06 Cooking with Codex]]).

### Shipping it

- It is the same binary as the Codex CLI (`codex app-server`, marked "[experimental]"); the Codex app bundles its own copy per version, and on Windows ships Linux and Windows builds for WSL and native modes ([[2026-10-09 Building on the Codex Harness]]).
- The protocol "regularly changes between versions", so generate TypeScript bindings or a JSON Schema for the version you ship and bundle it rather than rely on the user's install. Transports are stdio and WebSockets ([[2026-10-09 Building on the Codex Harness]]).
- Integration paths: the Python SDK (life-cycle management, sign in with ChatGPT), or asking Codex to implement the protocol from the docs ([[2026-10-09 Building on the Codex Harness]]).
- Use `codex exec` for scripted, non-interactive runs such as a CI step that auto-fixes a PR; use the app server for full clients and for many parallel threads (eval harnesses, `/goal`) ([[2026-10-09 Building on the Codex Harness]]).

### Examples

- A Codex plugin for [[Claude Code]] (`/plugin install codex@openai-codex`) so Claude Code users can hand tasks or reviews to Codex ([[2026-10-09 Building on the Codex Harness]], [[2026-08-10 How Codex Works]]).
- Codex inside Doom: an Electron app renders a Codex terminal in the game engine and exposes game actions as dynamic tools ([[2026-10-09 Building on the Codex Harness]]).
- RetroDex, a custom UI built overnight and shown in [[Charlie Guo]] and [[Gabriel Chua]]'s workshop, with model and reasoning-effort pickers whose threads also appear in the Codex app ([[2026-10-06 Cooking with Codex]]).

## Relationships

- Part of [[Codex]] by [[OpenAI]]; explained by [[Dominik Kundel]] and [[Romain Huet]]; demoed by [[Charlie Guo]] and [[Gabriel Chua]].
- Sits above the [[Responses API]] in OpenAI's layered stack (Models, Responses API, Codex Harness, App Server, App, Plugins) ([[2026-07-09 The Golden Age of AI Engineering]]).
- A "build on a harness" option in the build-versus-buy debate on [[Harness Engineering]].
- The generic alternative is the [[Agent Client Protocol]], which Block's goose team argues for so one client can drive any harness ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).

## Open Questions

- Community client names: "Remote X" [?] is heard in both Kundel talks; Codex Monitor is named by Huet. Whether they are the same is unknown ([[2026-10-09 Building on the Codex Harness]], [[2026-07-09 The Golden Age of AI Engineering]]).
- No versioning or deprecation policy is shown for a protocol described as experimental and changing between versions ([[2026-10-09 Building on the Codex Harness]]).
