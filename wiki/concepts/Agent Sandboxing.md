---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-07-30.jpg]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-09-10.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-16-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-19-12.jpg]]"]
related: ["[[Harness Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Permissions]]", "[[Deterministic Agent Guardrails]]", "[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Code Mode]]", "[[Worktree Isolation]]", "[[Claude Code]]", "[[Codex]]", "[[Orca]]", "[[Warp Factories]]", "[[Simon Willison]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 Warp Factories Talk]]", "[[Prompt Injection]]", "[[Tool Engineering]]", "[[Helios vs Warp Factories]]", "[[12-Factor Factories]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Concurrent Delivery]]", "[[StrongDM]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[Ralph Loop]]", "[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Coder]]", "[[Michael Patterson]]", "[[Shadow AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, agent-security]
aliases: [Sandboxing, Agent Sandbox]
---

Agent sandboxing runs an agent inside filesystem and network isolation, so its actions cannot reach beyond an allowed scope, whatever the model decides. It is the environment layer of the safety harness, and in 2025-2026 it took over much of the work that per-action permission prompts did before ([[2026-11-30 Harness Engineering Research]]).

## Explanation

- The [[AI Engineering Disciplines]] deck's harness example limits the sandbox to one repo folder, not the full disk ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Use both filesystem and network isolation: without network isolation a compromised agent can send out SSH keys; without filesystem isolation it can escape the sandbox and get network access ([[2026-11-30 Harness Engineering Research]]).
- Keep credentials outside the sandbox. Claude Code on the web uses a git proxy: the sandbox holds a scoped credential, the proxy checks the request (for example, only the configured branch) and attaches the real token ([[2026-11-30 Harness Engineering Research]]).
- Sandboxes cut approval prompts: Anthropic's OS-level sandbox reduced permission prompts by 84% in internal use (see [[Agent Permissions]]) ([[2026-11-30 Harness Engineering Research]]).
- [[Simon Willison]]'s three options for running a coding agent: a sandbox (Docker, Apple containers), someone else's machine (Willison prefers GitHub Codespaces), or accept the risk. Use test or staging credentials and tight budget limits for anything that can spend money ([[2026-11-30 Harness Engineering Research]]).

## Examples

- [[Claude Code]] sandbox (Anthropic, 2025-10-20): read and write only in the working directory; network only through a proxy outside the sandbox that allows listed domains and asks for new ones; built on Linux bubblewrap and macOS Seatbelt; covers all child processes; open-sourced as `sandbox-runtime` ([[2026-11-30 Harness Engineering Research]]).
- Anthropic's three isolation patterns ("How we contain Claude", 2026-05-25): an ephemeral gVisor container (claude.ai), an OS-level sandbox with human approval (Claude Code), and a full local VM that mounts only the chosen folder (Claude Cowork) ([[2026-11-30 Harness Engineering Research]]).
- [[Codex]] sandbox modes: `read-only`, `workspace-write` (default for version-controlled folders, with on-request approvals) and `danger-full-access`; network is off by default; `.git` stays read-only even inside writable roots ([[2026-11-30 Harness Engineering Research]]).
- Codex subagents inherit the parent sandbox ([[2026-11-30 Orchestration Engineering Research]]).
- [[Code Mode]] (the model writes code that calls tools) needs a secure sandbox, resource limits and monitoring ([[2026-11-30 Tool Engineering Research]]).
- [[Orca]] warns: "A worktree is an isolated checkout, not a security sandbox"; for stronger isolation it offers a disposable VM, sandbox or Docker container per worktree from a recipe in `orca.yaml` ([[2026-11-30 Orca Repo]]). See [[Worktree Isolation]].
- [[Warp Factories]]: a compromised local agent can act as the signed-in user, so Warp argues to sandbox agents and move them to the cloud; its compute layer offers sandboxes (Docker image, Kubernetes, any remote environment) ([[2026-11-30 Warp Factories Talk]]).
- [[Patrick Debois]]: "A Git branch forks code. An agent forks a view of reality." Snapshots keep each agent in its own world so tests and context do not change mid-run: the machine forked from a snapshot of disk and memory (E2B, forkd), the outside world as stateful, replayable API twins ([[StrongDM]] digital twins), the database as a copy-on-write branch (Databricks Lakebase), its own test data, and a private context scratchpad with AGENTS.md changed only via PR. "The code is the easy part. Fork the machine, branch the data, twin the APIs, keep context private." ([[2026-12-14 Multiplayer Software Factories]]).
- [[Matt Pocock]] runs his AFK [[Ralph Loop]] in a Docker sandbox, and [[Sandcastle]] puts each implementer's worktree in its own Docker container ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- [[Claude Agent SDK]] ([[Thariq Shihipar]]): sandboxing is the last layer of the "Swiss cheese defense", covering network requests and file operations outside the allowed folder; hosting on a sandbox provider (Cloudflare, Modal, AWS, DigitalOcean) keeps the agent off a machine with your secrets ([[2026-01-05 Claude Agent SDK Workshop]]).
- Each SDK agent needs a container: a sandbox per user, optionally running a dev server whose port the user sees while the agent edits code, as site builders such as Lovable do ([[2026-01-05 Claude Agent SDK Workshop]]).

![[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-07-30.jpg]]

- [[Lydia Hallie]] ([[Anthropic]], November 2026): run commands in the [[Claude Code]] sandbox because of side effects: `npm test` runs dependencies or quick scripts that could read `.env` or `~/.ssh` and send them to an unknown host, and a human approver "would have just clicked allow". With the sandbox on, deny rules are passed to the OS, which enforces them on child processes too; by default the sandbox can still read most of the machine, so add a rule for SSH keys ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- The local sandbox covers only Bash and what it starts; Read, Edit, WebFetch, MCP servers and hooks run outside it. Her answer is a cloud session: its own machine, a fresh copy of the repo, no secrets that are not in git, network secrets the model never sees, and network access limited to package registries and GitHub unless domains are added. "This machine is disposable, but the things that leave it aren't", so deny rules and auto mode still run there ([[2026-11-12 Rethinking Claude Code Best Practices]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-09-10.jpg]]

- [[Coder]] ([[Michael Patterson]], July 2026): cloud development environments (CDEs), "remote workspaces for agents to execute code on cloud infrastructure, not developer machines". On a laptop the agent has "full access to everything on device" (SSH keys to production, AWS credentials, API tokens, email, Slack, browser), so "compromised agent = compromised entire developer machine"; in a CDE it has project code only, scoped dev/staging credentials, no personal data and no production access, so the blast radius is the project. Slide examples: GitHub Codespaces, Gitpod, Coder, VS Code Remote Development ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Patterson adds two layers around the CDE: a **model proxy** between agent and LLM provider that logs every call and strips injections and sensitive data (for example card numbers) before they leave, and an **agent firewall** that applies network and filesystem policies at the process level and denies commands nobody blessed (`gh repo delete`, dropping a table) ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]). See [[Deterministic Agent Guardrails]].
- Preconfigured environments also cut supply-chain exposure: an agent dropped on a fresh box to run a repo starts downloading dependencies from registries that "could be contaminated" ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-16-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-19-12.jpg]]

## Related Ideas

- [[Agent Permissions]]: the action layer (which calls run, which need approval). Sandboxing is the environment layer that bounds damage when a permitted call goes wrong ([[2026-11-30 Harness Engineering Research]]).
- [[Lethal Trifecta]] and [[Agents Rule of Two]]: a sandbox with no session data is how Meta's [AC] browsing configuration removes the private-data leg ([[2026-11-30 Harness Engineering Research]]).
- [[Worktree Isolation]] separates parallel agents' files but is not a security boundary ([[2026-11-30 Orca Repo]]).
- [[Deterministic Agent Guardrails]]: sandboxes, proxies and hooks hold regardless of what the model decides ([[2026-11-30 Harness Engineering Research]]).

## Open Questions

- Isolation hides monitoring: endpoint detection cannot see inside an agent VM, so teams fall back on after-the-fact log exports ([[2026-11-30 Harness Engineering Research]]).
- Match isolation to the user: developers can judge a bash command; typical knowledge workers cannot, so they need always-on boundaries ([[2026-11-30 Harness Engineering Research]]).
- Custom glue code is the weak point: standard hypervisors and syscall filters held, while Anthropic's custom proxy and allowlist code had the flaws; allowing `api.anthropic.com` let an attacker upload files to their own account ([[2026-11-30 Harness Engineering Research]]).
