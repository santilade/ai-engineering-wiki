---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]", "[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]", "[[raw/self-hosting/ai-engineer/2026-05-30-how-we-built-zeta2-training-an-edit-prediction-model-in-prod]]"]
related: ["[[Agent Client Protocol]]", "[[2026-07-08 Building an ACP-Compatible Agent Live]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]", "[[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]", "[[Small Language Models]]", "[[goose]]", "[[Agent Tool Protocols]]"]
supersedes: []
superseded_by: []
tags: [tools, self-hosting, agent-harness]
aliases: [Zed Industries, Zed Editor]
---

Zed is an AI code editor written in Rust. In the wiki it matters for two things: it co-created the [[Agent Client Protocol]] (ACP) so users can bring any coding agent into one editor interface, and it trains its own small edit-prediction model, Zeta2 ([[2026-07-08 Building an ACP-Compatible Agent Live]]) ([[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]).

## Details

- ACP origin: after the 2025 wave of terminal coding agents (Claude Code, Codex, Gemini CLI), Zed wanted users to bring their agent of choice to a unified interface, and designed ACP, a JSON-RPC protocol "similar to like MCP or LSP" (Bennet Fenner, Zed) ([[2026-07-08 Building an ACP-Compatible Agent Live]]). Alex Hancock credits Zed and JetBrains together ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- Client features for agent builders: an external agent is configured as a command to launch; an ACP debug view shows every message; Zed renders tool-call icons from the tool `kind`, computes diffs from old and new text, serves file reads that include unsaved buffer contents, and hosts terminals for the agent ([[2026-07-08 Building an ACP-Compatible Agent Live]]).
- Edit prediction: Zeta2 predicts the next edit on every keystroke under a 300 ms budget, trained by distilling opt-in production snapshots through a frontier teacher (Ben Kunkle) ([[2026-05-30 How We Built Zeta2 Training an Edit Prediction Model]]). See [[Small Language Models]].

## Relationships

- [[goose]] runs inside Zed over ACP ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).
- See also: [[Agent Tool Protocols]].
