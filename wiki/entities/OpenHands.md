---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-13-08.jpg]]", "[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]"]
related: ["[[2026-10-12 Sandboxes Aren't Optional]]", "[[Robert Brennan]]", "[[Agent Sandboxing]]", "[[Claude Code]]", "[[Codex]]", "[[Coder]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-sandboxing, companies]
aliases: [Open Hands, OpenHands Agent Canvas, Agent Canvas, OpenHands Cloud]
---

OpenHands is a company and an MIT-licensed open-source coding agent, co-founded by [[Robert Brennan]] a little over two years before July 2026, that has grown into a platform for running coding agents: harness, infrastructure and a control plane for monitoring agents at scale ([[2026-10-12 Sandboxes Aren't Optional]]).

## Details

- Started as an MIT-licensed coding agent "with the vision of bringing coding agents to the community", giving developers a say in the change to their jobs ([[2026-10-12 Sandboxes Aren't Optional]]).
- Its first interface started a new Docker container for each conversation, so the agent could "run wild" and a destroyed environment was simply discarded ([[2026-10-12 Sandboxes Aren't Optional]]). See [[Agent Sandboxing]].
- **Agent Canvas** (July 2026 slide): "MIT-licensed. Works with any agent, any sandbox". One interface for agents running on your laptop, in Docker containers, on a remote VM or in a Kubernetes cluster, with [[Claude Code]], [[Codex]] or the OpenHands harness. On a laptop its default is like Claude Code with `--dangerously-skip-permissions`; each stronger environment is a toggle. The architecture diagram shows Agent Canvas on the user's laptop talking to agent servers and automations locally, on a virtual machine and in OpenHands Cloud, which adds an integrations hub and authentication and team management ([[2026-10-12 Sandboxes Aren't Optional]]).

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-13-08.jpg]]

## Relationships

- Co-founded and led by [[Robert Brennan]] (CEO) ([[2026-10-12 Sandboxes Aren't Optional]]).
- Runs [[Claude Code]] and [[Codex]] as alternative harnesses beside its own ([[2026-10-12 Sandboxes Aren't Optional]]).
- Inference: positioned like [[Coder]] (agents off the laptop into isolated environments), but as one interface across local and remote sandboxes rather than self-hosted cloud development environments ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- One of the two harnesses in a third-party chart shown by [[Stephanie Jarmak]] (October 2026): on 63 no-GPU coding tasks Claude Opus 5 scored 57.1% and GPT-6 Astra 49.2% in OpenHands, and the ranking flipped in "PI" ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]). See [[Harness Engineering]].

## Open Questions

- The talk names OpenHands' own harness but gives no detail on it, and no adoption or scale numbers ([[2026-10-12 Sandboxes Aren't Optional]]).
