---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]"]
related: ["[[Orca]]", "[[Memory Engineering]]", "[[Agent Permissions]]", "[[2026-11-30 Orca Repo]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Jason Liu]]", "[[OpenClaw]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[2026-08-12 Lessons from Studying Every Memory System]]", "[[2026-06-26 Turn 10994 Notes Into Memory]]", "[[2026-10-08 Giving AI Agents Memory That Learns]]", "[[2026-08-07 Compression at the Edge]]", "[[Agent Client Protocol]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, self-hosting, retrieval]
aliases: [Hermes]
---

Hermes Agent is an agent with a CLI and a per-profile gateway process. In this wiki it appears only through [[Orca]]'s documentation, which supports it as an agent and as a source for bot imports ([[2026-11-30 Orca Repo]]).

## Details

- Orca runs Hermes in a terminal or in its Chat view through `hermes acp` (Agent Client Protocol), which needs Hermes 0.23.0 or later; Orca never starts Hermes with `--yolo` ([[2026-11-30 Orca Repo]]).
- Hermes runs conversations and their tools in a per-profile gateway process, which stays up about ten minutes after the last client leaves ([[2026-11-30 Orca Repo]]).
- Orca can import a Hermes bot: `SOUL.md`, `memories/MEMORY.md`, `memories/USER.md`, skills under `skills/` (except bundled ones) and cron jobs from `cron/jobs.json`; imports are read-only, never read secrets, and create automations paused ([[2026-11-30 Orca Repo]]). Inference: Hermes keeps its memory and persona as plain files, like Orca's own bots. See [[Memory Engineering]].
- Inference: Orca's docs link to `hermes-agent.nousresearch.com`, so Hermes Agent appears to come from Nous Research ([[2026-11-30 Orca Repo]]).
- Asked how his Codex setup differs from OpenClaw or Hermes Agent, [[Jason Liu]] (July 2026) said he had not tried them deeply and expects them to become "very very similar very quickly" ([[2026-07-24 Setting Yourself Up for Success]]).

- [[NVIDIA]]'s pre-existing DGX Spark playbook used Hermes Agent; [[EXO Labs]]' work reached about 10x the performance of that setup (July 2026, self-reported) ([[2026-07-11 State of the Union Why Local Why Now]]).

- Named on the July 2026 open-models panel as one of the harnesses Nemotron is tuned to work in, and in Chris Alexiuk's prediction of a DGX Spark sold "preloaded with Hermes"; Nous Research post-trains models for its own harness (Inference: Hermes) ([[2026-08-07 Local Models Trust Control Optimization]]).
- Stephen Chin ([[Neo4j]], July 2026) says Hermes has "a much better memory system" than [[OpenClaw]]: at the end of each task it reflects and adds back new skills; his slide says Hermes' skills hub "alone ships ~700", which makes choosing the right skill "its own hard problem" ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]). See [[Agent Skills]].

- Runs on local quantized models: Merve Noyan used it with Qwen 3.6 quants on long-horizon tasks (August 2026) ([[2026-08-07 Compression at the Edge]]).
- Gopal names fear of leaking company secrets as what holds back deploying Hermes and OpenClaw across companies; a Hermes in Slack that auto-saves memory is his example of a team-brain silo ([[2026-09-03 Your Company Brain Will Leak Secrets]]).

## Relationships

- Supported agent and bot-import source in [[Orca]].

## Open Questions

- The wiki has no primary source on Hermes Agent itself; facts come from a third-party integration doc ([[2026-11-30 Orca Repo]]) and from talks by others ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).
