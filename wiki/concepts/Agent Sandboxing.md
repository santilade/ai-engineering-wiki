---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/assets/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl/00-07-30.jpg]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-09-10.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-16-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-19-12.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-16-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-27-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-43-14.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-08-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-11-02.jpg]]"]
related: ["[[Harness Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Permissions]]", "[[Deterministic Agent Guardrails]]", "[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Code Mode]]", "[[Worktree Isolation]]", "[[Claude Code]]", "[[Codex]]", "[[Orca]]", "[[Warp Factories]]", "[[Simon Willison]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 Warp Factories Talk]]", "[[Prompt Injection]]", "[[Tool Engineering]]", "[[Helios vs Warp Factories]]", "[[12-Factor Factories]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Concurrent Delivery]]", "[[StrongDM]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[Ralph Loop]]", "[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Coder]]", "[[Michael Patterson]]", "[[Shadow AI]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Abhishek Bhardwaj]]", "[[Sandbox Persistence]]", "[[2026-07-13 From Fork to Fleet]]", "[[Jediah Katz]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[OpenAI]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[Robert Brennan]]", "[[OpenHands]]"]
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
- Least privilege decides what goes in the sandbox: [[Robert Brennan]] ([[OpenHands]], July 2026) says to "isolate agents according to their purpose" and decide precisely which secrets, MCP servers, memory, skills and network access each agent needs, then build a sandbox with exactly those, so the blast radius of a prompt injection or a confused agent is what the agent can reach. Cloud agents make this urgent because "there's not necessarily going to be a human there to babysit them" ([[2026-10-12 Sandboxes Aren't Optional]]). See [[Agent Permissions]].
- Training needs sandboxes too: in RL on verifiable tasks the harness executes model-written code and a grader scores it, so research sandboxes optimize for throughput (many parallel rollouts) and must stop generated code from gaining root, reaching internal resources or reward hacking; product sandboxes optimize for latency and protect the host and other users' data ([[Abhishek Bhardwaj]], [[OpenAI]], July 2026) ([[2026-07-13 From Fork to Fleet]]).

## Isolation technologies

Where the boundary sits, from weakest to strongest. Each layer below lists what it isolates, what it costs and what still gets through, by source.

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-16-06.jpg]]

### Threat model

- [[Abhishek Bhardwaj]]: untrusted code reaches privileged resources only through syscalls into the kernel, so there are two attack vectors: getting root (ring 3, but can read SSH keys and secrets) and a kernel exploit (ring 0, can read other processes' memory). On a cloud node, the stakes are other users' sandboxes on the same host ([[2026-07-13 From Fork to Fleet]]).
- [[Robert Brennan]]: with no sandbox and `--dangerously-skip-permissions`, a local agent has "basically everything that you have access to": the whole file system, secrets in environment variables and the home directory, and any production database or Kubernetes cluster you are connected to. The local alternative is to babysit and approve every action ([[2026-10-12 Sandboxes Aren't Optional]]).
- Brennan on escapes: "sandboxing is not a panacea". When [[Anthropic]] was testing Mythos, one instance broke out of its sandbox and gained internet access, and container escape attacks exist, some known for old Docker versions; a sandbox is "a good first pass" ([[2026-10-12 Sandboxes Aren't Optional]]).

### Plain processes (fork/exec)

- Bhardwaj: an API server that forks and execs a process per tool call has native performance but no isolation; the process talks to the host kernel directly, and a fork loop takes down the node as a noisy neighbor ([[2026-07-13 From Fork to Fleet]]).

### OS-level sandboxes

- Process-level policies such as macOS Seatbelt and Linux bubblewrap are what [[Claude Code]] and [[Codex]] use locally (see Examples below) ([[2026-11-30 Harness Engineering Research]]; [[2026-08-10 How Codex Works]]).

### Containers

- Bhardwaj: namespaces isolate resources (PID, mount, network) and cgroups cap CPU and memory, but container processes still share the host kernel, so a kernel exploit or root escape reaches other sandboxes. seccomp narrows the syscalls a container may make, but agents' syscall needs are hard to predict, so filters block users and need constant tuning. Slide: "Containers are strictly better; the unresolved boundary is security" ([[2026-07-13 From Fork to Fleet]]).
- [[Robert Brennan]], local Docker: [[OpenHands]] first launched with a new container per conversation. It is ephemeral ("if it runs rm -rf and deletes everything, you just kill the container and start again"), and you mount only what you choose: the git repo, ports to view the app, specific secrets and environment variables, MCP servers inside or outside. The agent edits your local copy and you decide when to push. Limits: a laptop runs only a few containers and cannot listen for Slack or Datadog events ([[2026-10-12 Sandboxes Aren't Optional]]).
- Brennan, Kubernetes pod per session, "really like the most robust strategy": the pod spins up, works on its own copy of the repo, opens a PR and is destroyed, so no state goes bad between runs; it scales to thousands of agents and runs from cron jobs or HTTP events (Slack, GitHub, Jira). His table rates both Docker and Kubernetes "Full" isolation in the sense that agents do not share files or secrets ([[2026-10-12 Sandboxes Aren't Optional]]). See Open Questions for the kernel-sharing view.

### Application kernels (gVisor)

- Bhardwaj: gVisor's Sentry (a user-space kernel in Go) services syscalls and its Gofer handles files, so a first exploit lands in user space. But both run on the host kernel, so a two-step chain still reaches it: "the chain is harder ... but it's still reachable", especially with models that chain exploits ([[2026-07-13 From Fork to Fleet]]).
- Anthropic runs claude.ai code in an ephemeral gVisor container ([[2026-11-30 Harness Engineering Research]]). See Open Questions.

### MicroVMs

- Bhardwaj: hardware virtualization runs the guest kernel in a separate processor context (VMX non-root), so root or even a kernel exploit in the guest does not directly expose the host; an escape must chain through KVM and an emulated device. "Micro" means a smaller VMM, not a smaller guest: purpose-built Rust VMMs (crosvm, Firecracker, Cloud Hypervisor) support few devices, boot fast, use less memory and jail each device (Minijail, seccomp) ([[2026-07-13 From Fork to Fleet]]).
- Costs: VM exits add latency, memory reclaim needs a balloon driver, and GPUs are hard (virtio-gpu is high-level emulation; VFIO passthrough is exclusive to one microVM) ([[2026-07-13 From Fork to Fleet]]).
- His recommendation: "Systems tricks can recover performance; they cannot undo a security breach." Teams go through "seven stages of sandboxing" (containers, gVisor, V8 isolates) before wanting a whole, secure Linux box, so "just please use microVMs from the start" ([[2026-07-13 From Fork to Fleet]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-27-14.jpg]]

### Full VMs and remote machines

- Anthropic's Claude Cowork uses a full local VM that mounts only the chosen folder ([[2026-11-30 Harness Engineering Research]]); cloud development environments and cloud agent sessions put the agent on a separate machine entirely (see [[Coder]] and [[Lydia Hallie]] in Examples) ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]; [[2026-11-12 Rethinking Claude Code Best Practices]]).
- [[Robert Brennan]], Claude Code in GitHub Actions (or GitLab runners): an ephemeral CI runner clones the repo, does the work and disappears; it scales to what you pay for, has a built-in secrets registry and supports scheduled and event-driven agents (a Monday dependency update, review on every new PR). But it is a proprietary standard you cannot port, triggered only by GitHub events ([[2026-10-12 Sandboxes Aren't Optional]]).
- Brennan, dedicated VM or Mac Mini ("Remember OpenClaw?"): an isolated, long-lived machine with persistence, schedules and webhooks (Twilio, Slack, Datadog, GitHub). It separates agents from your environment but not from each other: co-located agents "all have access to the same stuff", so a code-review agent can reach Datadog and even edit an incident-triage bot's memory ([[2026-10-12 Sandboxes Aren't Optional]]). See [[Sandbox Persistence]].

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-08-22.jpg]]

### Comparing deployment strategies

- Brennan's "Considerations" table rates five setups on local vs remote ("your copy" of the codebase or a cloned one), scale, isolation between agents, persistence and triggers: no sandbox (local, 1s, none, persistent, manual), local Docker (local, 1s, full, ephemeral, manual), GitHub Actions (remote, 100s, full, ephemeral, scheduled and partial events), separate VM (remote, 10s, shared, persistent, manual, scheduled and events), Kubernetes (remote, 1000s, full, ephemeral, manual, scheduled and events) ([[2026-10-12 Sandboxes Aren't Optional]]).
- [[OpenHands]] Agent Canvas switches between these environments with a toggle: local for quick iterative work on your own copy, a VM or Kubernetes for event-fired agents running for hours in the background ([[2026-10-12 Sandboxes Aren't Optional]]).

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-11-02.jpg]]

## Sandbox clouds

Running sandboxes for many users at once. [[Abhishek Bhardwaj]] splits an agent sandbox cloud into three pillars: runtime (secure execution on one node, above), persistence and orchestration ([[2026-07-13 From Fork to Fleet]]).

- **Runtime as an API**: the harness forks a VMM process (for example Cloud Hypervisor), calls create (root FS, kernel, CPU, memory) and start over a Unix socket; inside, a PID 1 API server takes requests from the harness over vsock or IP ([[2026-07-13 From Fork to Fleet]]).
- **Persistence**: disk snapshots let a sandbox survive node failure, run for days and branch for exploration. See [[Sandbox Persistence]] ([[2026-07-13 From Fork to Fleet]]).
- **Orchestration**: a global control plane picks a cluster by region and load, near the harness; a per-cluster scheduler picks a healthy node. Fast creation comes from a pre-booted pool (lowest latency, high idle cost), paused-VM restore from memory snapshots (milliseconds, low idle cost) or a hybrid; restores go to the node that already holds most snapshot layers ([[2026-07-13 From Fork to Fleet]]).
- Why the cloud: people keep laptop lids open so agents don't sleep, or rent VPSs and Mac minis for OpenClaw; Bhardwaj expects agents to run persistently in the cloud instead ([[2026-07-13 From Fork to Fleet]]). [[Jediah Katz]] makes the same argument for long-running work ([[2026-10-19 Is the Agent Harness Dead]]). [[Robert Brennan]] adds event triggers: a laptop cannot listen for Datadog or Slack events, and "if you've ever been biking home with your laptop open cuz you didn't want [Claude Code] to shut down, this is a great reason to start moving your agents to the cloud" ([[2026-10-12 Sandboxes Aren't Optional]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-43-14.jpg]]

## Examples

- [[Claude Code]] sandbox (Anthropic, 2025-10-20): read and write only in the working directory; network only through a proxy outside the sandbox that allows listed domains and asks for new ones; built on Linux bubblewrap and macOS Seatbelt; covers all child processes; open-sourced as `sandbox-runtime` ([[2026-11-30 Harness Engineering Research]]).
- Anthropic's three isolation patterns ("How we contain Claude", 2026-05-25): an ephemeral gVisor container (claude.ai), an OS-level sandbox with human approval (Claude Code), and a full local VM that mounts only the chosen folder (Claude Cowork) ([[2026-11-30 Harness Engineering Research]]).
- [[Codex]] sandbox modes: `read-only`, `workspace-write` (default for version-controlled folders, with on-request approvals) and `danger-full-access`; network is off by default; `.git` stays read-only even inside writable roots ([[2026-11-30 Harness Engineering Research]]).
- Codex subagents inherit the parent sandbox ([[2026-11-30 Orchestration Engineering Research]]).
- Codex sandbox backends ([[Dominik Kundel]], July 2026): Seatbelt on macOS ("similar to most agents"), bubblewrap on Linux, and a custom open-source Windows sandbox OpenAI had to build, explained in David Wiesen's article "Building a safe, effective sandbox to enable Codex on Windows" (13 May 2026). Before it, Windows users had to approve nearly every command, even reads, or turn on Full Access ([[2026-08-10 How Codex Works]]). All filesystem interactions go through the sandbox layer; escalations go to an auto-review subagent (see [[Agent Permissions]]) ([[2026-08-10 How Codex Works]]).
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

- [[Addy Osmani]] (October 2026) names control, permissions and the sandbox as the three biggest concerns of the companies he talks to: "how are we making sure that the agent isn't jumping out of the sandbox and doing things that it shouldn't be doing?" [[Sonar]] calls its version "guiderails": guide agents along a specific path and keep them inside the sandbox ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).

## Related Ideas

- [[Agent Permissions]]: the action layer (which calls run, which need approval). Sandboxing is the environment layer that bounds damage when a permitted call goes wrong ([[2026-11-30 Harness Engineering Research]]).
- [[Lethal Trifecta]] and [[Agents Rule of Two]]: a sandbox with no session data is how Meta's [AC] browsing configuration removes the private-data leg ([[2026-11-30 Harness Engineering Research]]).
- [[Worktree Isolation]] separates parallel agents' files but is not a security boundary ([[2026-11-30 Orca Repo]]).
- [[Sandbox Persistence]]: snapshots and restores of the sandbox's disk, the second pillar of a sandbox cloud ([[2026-07-13 From Fork to Fleet]]).
- [[Deterministic Agent Guardrails]]: sandboxes, proxies and hooks hold regardless of what the model decides ([[2026-11-30 Harness Engineering Research]]).

## Open Questions

- Isolation hides monitoring: endpoint detection cannot see inside an agent VM, so teams fall back on after-the-fact log exports ([[2026-11-30 Harness Engineering Research]]).
- Match isolation to the user: developers can judge a bash command; typical knowledge workers cannot, so they need always-on boundaries ([[2026-11-30 Harness Engineering Research]]).
- gVisor or microVMs? [[Abhishek Bhardwaj]] (OpenAI, July 2026) argues gVisor still leaves a reachable chain to the host kernel and recommends microVMs from the start ([[2026-07-13 From Fork to Fleet]]); Anthropic uses an ephemeral gVisor container for claude.ai ([[2026-11-30 Harness Engineering Research]]). No source compares them on the same workload or threat model.
- Are containers "full" isolation? [[Robert Brennan]] ([[OpenHands]], July 2026) rates local Docker and Kubernetes pods as full isolation and calls a pod per session the most robust strategy, though he concedes container escapes exist ([[2026-10-12 Sandboxes Aren't Optional]]); [[Abhishek Bhardwaj]] says containers share the host kernel, so the security boundary is "unresolved", and recommends microVMs ([[2026-07-13 From Fork to Fleet]]). Inference: Brennan measures isolation between agents' files and secrets, Bhardwaj measures escape to the host kernel; the claims may not conflict, but a reader choosing Kubernetes for untrusted code should weigh Bhardwaj's view.
- Local agents use process-level sandboxes (Seatbelt, bubblewrap) that share the host kernel, the boundary Bhardwaj calls reachable; he argues for cloud nodes shared by many users ([[2026-07-13 From Fork to Fleet]]; [[2026-08-10 How Codex Works]]). Inference: the threat models differ (one user's laptop vs. a multi-tenant node), so both choices may be right in their setting.
- Custom glue code is the weak point: standard hypervisors and syscall filters held, while Anthropic's custom proxy and allowlist code had the flaws; allowing `api.anthropic.com` let an attacker upload files to their own account ([[2026-11-30 Harness Engineering Research]]).
