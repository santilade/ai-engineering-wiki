---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-35-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-43-14.jpg]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]", "[[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]", "[[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]", "[[raw/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu]]", "[[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]", "[[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]", "[[raw/enterprise/ai-engineer/2026-11-03-your-ai-agents-shouldnt-care-where-they-run-nikhil-harithas]]"]
related: ["[[Agent Sandboxing]]", "[[Durable Execution]]", "[[Long-Running Agents]]", "[[Worktree Isolation]]", "[[Abhishek Bhardwaj]]", "[[OpenAI]]", "[[Codex]]", "[[Patrick Debois]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[OpenHands]]", "[[2026-04-26 Collaborative AI Engineering]]", "[[GitHub Ace]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[Cognition]]", "[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]", "[[2026-05-12 Give Your Agent a Computer]]", "[[Vercel]]", "[[2026-11-19 What It Takes to Set Intelligence Free]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-sandboxing, agent-infrastructure, long-running-agents, product, enterprise]
aliases: [Sandbox Snapshots, Sandbox Checkpointing, Disk Snapshots, Snapshot and Restore]
---

Sandbox persistence saves an agent sandbox's disk (and sometimes memory) state so it can be restored later, on the same node or another one. [[Abhishek Bhardwaj]] ([[OpenAI]], July 2026) calls it "the next unlock" after compute: a sandbox without a saved disk is like "a computer without a disk", where closing the lid loses the work ([[2026-07-13 From Fork to Fleet]]). It is durability at the machine level, below the run-state checkpoints of [[Durable Execution]].

## Explanation

- Why: sandboxes accumulate valuable state (installed packages, generated presentations, whole repos); sessions end on node failure, inactivity, resource limits or cluster overload; restarting repeats token, GPU and sandbox compute, and generated artifacts may not be reproducible ([[2026-07-13 From Fork to Fleet]]).
- Three uses ([[2026-07-13 From Fork to Fleet]]):
  - **Reliability and scale**: checkpoint periodically and restore on another node after a failure, or deliberately for cluster upgrades and A/B tests.
  - **Longer tasks**: runs such as Codex `/goal` (his record is about 3 days) move across nodes and survive infrastructure failures. See [[Long-Running Agents]].
  - **Exploration**: checkpoint, branch, backtrack, Monte Carlo tree search style, so rollouts can run for days.
- Requirements at scale: incremental snapshots (only the diff since the last one), a snapshot API cheap enough to call often, and fast restore, since restore is creation from a snapshot ([[2026-07-13 From Fork to Fleet]]).

### Design choices

- Snapshot shape: full (simple, largest transfer) vs. incremental (smaller, needs a base plus lineage; "favored at scale"). Scope: entire root FS vs. selected mounts with an explicit contract. Granularity: filesystem (changed files, larger artifact) vs. block device (changed blocks, smaller artifact) ([[2026-07-13 From Fork to Fleet]]).
- Explicit persistence: the harness calls `save`, gets a snapshot ID, and restores by ID. Bhardwaj's reference design uses copy-on-write on XFS with reflink (base image, writable reflink copy, reflinked checkpoint, FIEMAP to find changed extents, a block diff uploaded asynchronously to object storage) ([[2026-07-13 From Fork to Fleet]]).
- Always-on persistence: no save call; every block write goes through NBD to node-local and cluster block caches and on to object storage. He prefers this block-level design to NFS, which he calls less performant and not POSIX-compliant ([[2026-07-13 From Fork to Fleet]]).
- Block devices (virtio-blk) beat shared folders (virtiofs) inside microVMs, because the guest can cache and exits to the host less often ([[2026-07-13 From Fork to Fleet]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-35-58.jpg]]

### Snapshots in orchestration

- Memory snapshots of a paused microVM start a sandbox "in milliseconds", faster than cold boot without the idle cost of a pre-booted pool; a hybrid keeps a small warm pool refilled from snapshots in the background ([[2026-07-13 From Fork to Fleet]]).
- The scheduler can route a restore to the node that already holds most layers of the snapshot's lineage ([[2026-07-13 From Fork to Fleet]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-43-14.jpg]]

## Examples

- [[Patrick Debois]] (December 2026): each agent gets its own world by forking the machine from a snapshot of disk and memory (E2B, forkd), with copy-on-write database branches and API twins alongside ([[2026-12-14 Multiplayer Software Factories]]).
- [[OpenHands#Robert Brennan|Robert Brennan]] ([[OpenHands]], July 2026) treats persistence as one axis for comparing sandbox setups. A dedicated VM or Mac Mini is persistent by default, "which is good and bad": agents can change the system and find it the same two days later, but the machine can get into a bad state you must debug. Local Docker, GitHub Actions and a Kubernetes pod per session are ephemeral, and he prefers the pod because "you don't have to worry about it getting into a bad state"; ephemeral setups can still persist work by saving files out or writing to external systems ([[2026-10-12 Sandboxes Aren't Optional]]).
- [[GitHub Ace]] ([[Maggie Appleton]], April 2026): close the laptop and the session's microVM keeps running while teammates keep prompting; "I don't need to go buy a Mac Mini to keep things available. I just talk to my always-on agent in the cloud" ([[2026-04-26 Collaborative AI Engineering]]).

- [[Cognition]] (Nov 2026) goes the other way: the test VMs are rebuilt every hour from the latest code, Devin is first responder when a rebuild breaks and fixes the VM snapshot, and every agent started from Slack gets a fresh machine on the latest code ([[2026-11-18 40x More Merged PRs at Cognition]]).
- Spectre ([[Harvey]], Nov 2026): git checkout with submodules averaged 13 s per task (worst 700+ s), the slowest step, slower than the model. Fix: a bare clone of each repo on every node, a background job publishing immutable generations, and tasks that clone by reference and fetch only their branch (about 5 s) ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).
- Stateful validation loops (Namespace, May 2026): "if you're starting things from scratch all the time, you're just going to delay things"; CI acceleration relies on warm, content-addressed caches (dependencies, Docker layers, compiled outputs, test results) and runners routed to them ([[2026-05-13 CI CD Is Dead Agents Need Continuous Compute]]).

![[raw/assets/software-factories/ai-engineer/2026-05-13-cicd-is-dead-agents-need-continuous-compute-and-computers-hu/00-04-40.jpg]]
- Vercel Sandbox persistent named sandboxes (beta, April 2026): code references a sandbox by name; Vercel routes to a live session or starts one, snapshots the file system after an inactivity timeout and restores it on the next request, so it "effectively feels like the exact same machine". Albanese had previously tarred the whole file system to blob storage after every request ([[2026-05-12 Give Your Agent a Computer]]).
- [[Lovable]] (Fabian Hedin, November 2026): a golden checkpoint (OS, services, tools, a dev server ready to start; disk, memory and running processes) is copied for each new project in about 230 ms; a checkpoint is saved after every agent turn and resumed in under a second, so idle VMs spin down unnoticed; the Drafts feature forks a computer from one snapshot with copy-on-write RAM, and memory streams in so the VM boots before all of it arrives. Around 1M sandboxes a day (all self-reported) ([[2026-11-19 What It Takes to Set Intelligence Free]]).
- Factory at Blackstone: AWS micro-VMs cap sessions at 8 hours (ARM64 only, EFS too slow on metadata), while Missions run for days, so a sandbox must be snapshotted and a new one rehydrated in place; forks hand sub-tasks to other agents, and snapshots could live in the customer's S3 and be hydrated with secrets from its own store ([[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]).


## Related Ideas

- [[Agent Sandboxing]]: persistence is the second pillar of a sandbox cloud after the isolation runtime ([[2026-07-13 From Fork to Fleet]]).
- [[Durable Execution]]: saves run state (steps, event history); sandbox persistence saves the machine. Inference: a long run needs both, since replaying a workflow does not bring back files the agent built.
- [[Worktree Isolation]]: Inference: a copy-on-write disk snapshot is the machine-level analogue of a worktree, a cheap branch of state that can be thrown away.

## Open Questions

- Persistent or ephemeral? [[Abhishek Bhardwaj]] calls persistence "the next unlock" and designs snapshots so sandboxes survive for days ([[2026-07-13 From Fork to Fleet]]); [[OpenHands#Robert Brennan|Robert Brennan]] calls a fresh Kubernetes pod per session the most robust setup because long-lived machines drift into bad states ([[2026-10-12 Sandboxes Aren't Optional]]). Inference: snapshots that restore a known state may give both, but neither source says so.
