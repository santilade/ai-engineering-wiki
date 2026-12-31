---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-04-42.jpg]]"]
related: ["[[2026-08-10 How Codex Works]]", "[[OpenAI]]", "[[Codex]]", "[[Dominik Kundel]]", "[[Tool Search]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[Code Mode]]", "[[Harness Engineering]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-09-14 Agents Without Code]]", "[[Gemini]]", "[[Antigravity]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Romain Huet]]", "[[2026-10-09 Building on the Codex Harness]]", "[[Codex App Server]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Self-Hosted Inference]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Will Brown]]", "[[verifiers]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[Ollama]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, openai, llm-agents, self-hosting]
aliases: [OpenAI Responses API, Open Responses, OpenResponses]
---

The Responses API is [[OpenAI]]'s inference API for agents, released in 2025 as a rethinking of Chat Completions "in a more agentic world". It is the protocol between the [[Codex]] harness and the model, and most of Codex's distinctive features (tool search, `apply_patch`, WebSocket mode, server-side compaction) are Responses API features any harness can use ([[2026-08-10 How Codex Works]]).

## Details

- Built-in agent capabilities such as web search and image generation ([[2026-08-10 How Codex Works]]).
- Open Responses: OpenAI worked with partners including Ollama, LM Studio and Nvidia to codify an open Responses schema with a governance body, so any Responses-compatible model provider plugs into the Codex harness ([[2026-08-10 How Codex Works]]).
- Tool search: since GPT-5.4 any tool can be marked `defer_loading`; namespaces group tools; use the built-in `tool_search` tool or your own ([[2026-08-10 How Codex Works]], [[2026-11-30 Tool Engineering Research]]). See [[Tool Search]].
- Computer use: first a specialized `computer` tool with fixed commands, one action at a time, on a computer you implement; recent models do computer use through code execution instead ([[2026-08-10 How Codex Works]]). See [[Code Mode]].
- WebSocket mode: a persistent connection instead of server-sent events over HTTP, with stateful context so a turn sends only what changed, for example just the tool result. Introduced because with GPT-5.3-Codex-Spark at over 1,000 tokens per second the network became the bottleneck ([[2026-08-10 How Codex Works]]).
- Compaction: server-side `context_management` with `compact_threshold`, and a stateless `/responses/compact` endpoint that returns an encrypted compaction item ([[2026-11-30 Context Engineering Research]]); Kundel says the server-side auto-compaction (end of 2025) is trained into the models ([[2026-08-10 How Codex Works]]). See [[Context Compaction]].
- `previous_response_id` carries reasoning between tool calls; OpenAI reports Tau-Bench Retail rising from 73.9% to 78.2% with it ([[2026-11-30 Prompt Engineering Research]]).

- [[Romain Huet]] (July 2026): the Codex app uses the same models through the same API developers get, and when Codex needs a capability OpenAI builds it into the API first; compaction for long-running tasks is his example ([[2026-07-09 The Golden Age of AI Engineering]]).

- Because the Codex harness speaks the Responses API, it works with any Responses-compatible provider, with presets for LM Studio and Ollama; [[Codex App Server]] clients can switch provider and model per thread ([[2026-10-09 Building on the Codex Harness]]).
- Self-hosted endpoints: [[Revolut]] serves GLM behind an OpenAI-compatible API with the Responses API, so OpenCode, Claude Code, Codex and the Codex app can use it ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference]].

- [[Will Brown]] says building RL tooling showed him "why OpenAI Responses decided to be stateful": large-scale agentic rollouts must keep logical text and exact tokens side by side, because re-tokenization is not reversible; [[verifiers]]' interception server supports Responses as one "dialect" ([[2026-07-13 Modern Post-Training Deep Dive]]).

- **An open server for the same contract** (Francisco Javier Arceo, Baseten, November 2026): vLLM Agentic API implements Responses (and Anthropic Messages) in front of open inference engines, including conversations, server-side compaction (a compacted item gets its own ID), file search over vector stores with hybrid search and citations, the shell tool, skills and containers; Arceo calls the server behind Responses "very opaque" and reports file-search retrieval "on par with OpenAI" on NFCorpus, SciFact and ArguAna (self-reported) ([[2026-12-13 Keep the Harness Own Your Inference]]). See [[Self-Hosted Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-04-42.jpg]]

## Relationships

- Made by [[OpenAI]]; used by [[Codex]], whose UI side speaks the separate app-server protocol ([[2026-08-10 How Codex Works]]).

- Inference: Google's Gemini Interactions API (July 2026: typed steps instead of turns, server-side state, hosted agents with sandboxes) is the closest counterpart in this wiki ([[2026-09-14 Agents Without Code]]). See [[Gemini]].

## Open Questions

- Inference: WebSocket mode's stateful context means the server holds the conversation, which may interact with [[Prompt Caching]] and with stateless use of `/responses/compact`; no source in the vault explains how.

- Partly answered (November 2026): Arceo's slide separates the two jobs, retained conversation items (continue the task) and cached prompt computation (reuse prefill), so a stateful session does not by itself guarantee a cache hit ([[2026-12-13 Keep the Harness Own Your Inference]]).
