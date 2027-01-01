---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-01-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-06-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-09-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-10-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-16-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-17-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-20-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-24-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-25-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-27-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-31-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-33-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-35-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-38-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-40-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-43-14.jpg]]"]
related: ["[[Abhishek Bhardwaj]]", "[[OpenAI]]", "[[Codex]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Long-Running Agents]]", "[[Durable Execution]]", "[[Reward Hacking]]", "[[Harness Engineering]]", "[[Anthropic]]", "[[Worktree Isolation]]", "[[Patrick Debois]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-08-10 How Codex Works]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[OpenClaw]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-10-03 YOLO Mode Safely MicroVM Sandboxes for Any Agent]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-sandboxing, agent-security, agent-infrastructure, openai]
aliases: [From fork() to Fleet, Designing an Agent Sandbox Cloud, Abhishek Bhardwaj Sandbox Talk]
---

A 44-minute first-principles talk by [[Abhishek Bhardwaj]] ([[OpenAI]], RL and agent infrastructure) at AI Engineer World's Fair, Track 1 "Sandbox & Platform Engineering" (1 July 2026; posted 13 July 2026). It explains why models need sandboxes (code execution in RL training, untrusted tool calls in products), walks the runtime isolation ladder from `fork()`/`exec` through containers and gVisor to microVMs, argues that disk persistence (snapshot and restore) is "the next unlock", and sketches fleet orchestration with warm pools and snapshot-aware scheduling ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]). Video: https://www.youtube.com/watch?v=OqM67QG_Ikk

## Key Points

### Why sandboxes

- Training side (01:31–03:51): models got "what is 3 + 3" right from internet text but not "how many r's in strawberry"; for problems with a verifiable reward the unlock was tool calling and code execution. In the RL loop the harness parses the model's response, executes the code, a grader scores the result and training updates the weights, so the model learns both when to call code execution and to write code that solves the problem (slide: RL framework → Harness → Model, with a "Tool runtime: where and how does this run?") ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- Product side (03:51): same picture without the training loop; the code runs on your laptop (Codex, other agents) or on a cloud node (Codex web, ChatGPT). Even non-malicious models may, "in an overzealous fashion", try to get root or exploit a kernel vulnerability; in the cloud, other users' sandboxes run on the same node. "A sandbox is ... an environment in which you can run these tool calls and execute code on behalf of the model securely" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]). See [[Agent Sandboxing]].
- OpenClaw as a preview (05:40): people keep laptop lids open so agents don't sleep, rent VPSs or run OpenClaw on Hetzner or Mac minis, "a slap on the face for 20 years of cloud computing". His prediction: agents will run in the cloud, persistent and long-running ([05:40](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=340s)) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-01-30.jpg]]

### Research vs. product sandboxes

- Slide "Research vs. product sandbox platforms" (06:44) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]):
  - Primary optimization: research **throughput** (many parallel rollouts, keep GPU compute utilized); product **latency** (people see results fast; slow sandboxes make users churn).
  - Reliability: research "avoid wasted tokens, avoid restarting rollouts"; product "paramount, unreliable products fail".
  - Security: research "prevent generated code from gaining root, protect internal resources, resist reward hacking" (an unaligned model with root could attack OpenAI infrastructure or exfiltrate model weights); product "protect the host and platform resources, isolate other production resources, protect user data".
- A rollout is one attempt at a task; research wants "many, many shots on goal in parallel" (06:44) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]). See [[Reward Hacking]].

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-06-44.jpg]]

- Three pillars of an agent sandbox cloud (08:24, slide): **runtime** (secure execution, low-latency creation on one node), **persistence** (durable state, reliable recovery) and **orchestration** (fleet-scale placement). Compute was the first unlock, because models pre-trained on so much Linux "do crazy things" with a Linux computer; a computer with a disk that can be saved makes them "a true knowledge worker" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-09-04.jpg]]

### Runtime: the isolation ladder

- **Linux execution model** (09:05): a thread is the smallest unit of execution; it reaches privileged resources only through system calls or ioctls into the kernel. Kernel code runs in CPU ring 0, user code in ring 3. Two attack vectors: getting root (still ring 3, but you can read SSH keys and encryption data) and a kernel exploit (code in ring 0, can dump other processes' memory), "a New York Times article waiting to happen" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- **fork/exec** (10:53): an API server the harness calls forks and execs a process per tool call. Native performance, but the process talks to the host kernel directly, and a `while` loop of forks makes it a noisy neighbor that brings down the node. "Everything else is very bad about this solution" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-10-52.jpg]]

- **Containers** (12:06): namespaces (PID, mount, network and others) isolate resources; cgroups cap CPU and memory so one container cannot take down the node. The fundamental problem: container processes are native processes on the shared host kernel, so a process can still exploit the kernel boundary, get root and attack other sandboxes. seccomp filters which syscalls (and arguments) a container may call, shrinking the kernel attack surface, but you often do not know in advance which syscalls an agent needs, so the feedback loop is bad for agents that "want to do crazy things" (14:19–15:51). Slide recap: "Containers are strictly better; the unresolved boundary is security" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-16-06.jpg]]

- **gVisor** (16:26): an application kernel. Its Sentry, a user-space kernel written in Go, implements the Linux API and services intercepted syscalls; a separate Gofer daemon handles file access. Exploits land in user space (ring 3), not the host kernel. But Sentry and Gofer still sit on the host kernel, so a two-step chain (exploit Sentry or Gofer, then the kernel) still reaches it; with current models "figuring out bug reports" and chaining exploits, "the chain is harder ... but it's still reachable" ([17:26](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1046s)). Slide: fork, gVisor and containers all leave "a vulnerability chain [that] can still reach host root" (18:16) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-17-26.jpg]]

- **Hardware virtualization** (18:29): the goal is to protect the host even when the guest is fully compromised. The guest kernel runs in ring 0 but in a separate processor context (VMX non-root); the host kernel and hypervisor run in VMX root mode. The cost: every switch between guest and host (a VM exit) is a heavy operation ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-20-02.jpg]]

- **VMMs and KVM** (20:34): a virtual machine monitor (QEMU and others) sets up kernel, root filesystem and memory for the guest and calls `/dev/kvm`, the Linux hypervisor API. Guest devices (block, network) appear as ordinary PCI devices; accessing them exits to device back ends running in the host. Paravirtualization means guest drivers know they are virtualized and talk to the host through virtio, which is faster ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- **Rust VMMs** (23:16): QEMU has much cruft (many architectures and devices, written in C), and historically many VM escapes attacked its C devices. crosvm, which his team at Google wrote for Linux VMs on Chromebooks, was the first Rust VMM: memory-safe, and each emulated device is jailed (the block device can reach only block resources), "a second gate of security". Firecracker forked crosvm and runs AWS Lambda and serverless; Cloud Hypervisor is a more general VMM with many contributing companies (25:12) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- **Why "micro"** (24:32): it "has nothing to do with what's running inside the guest". Slide: "Micro = smaller VMM, not a smaller guest": a purpose-built VMM with only the required architecture, block and net devices, so fewer code paths and faster boot, less bloat and lower memory, on the same KVM stack ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-24-30.jpg]]

- **MicroVMs are APIs** (25:43): the harness forks a Cloud Hypervisor process, which exposes an API on a Unix domain socket; call create (root FS, kernel, CPU, memory), then start, and the VMM calls into `/dev/kvm`. Inside, agent sandboxes generally run a PID 1 that exposes an API server; the harness talks to it over vsock (a guest-host socket) or the node's IP stack, for operations like "save your state" or attaching devices ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-25-42.jpg]]

- **MicroVM trade-offs** ([27:16](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1636s), slide): stronger isolation (a guest-kernel compromise does not directly expose the host; attacking it means chaining through the KVM stack and a device, which "has been seen and I'm sure it will be seen more with these models"); granular privilege (crosvm, Minijail and seccomp isolate emulated devices); performance overhead (VM exits add latency and cut throughput); harder memory sharing (a balloon driver must ask the guest to give memory back, so reclaim is reactive); GPU complexity (virtio-gpu gives high-level graphics emulation, not metal access; VFIO gives metal access but exclusive passthrough to one microVM, not shared). Slide: "Systems tricks can recover performance; they cannot undo a security breach" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- **"Seven stages of sandboxing"** (28:42): teams try containers, gVisor and V8 isolates, then realize they want a whole Linux box, and if so, a secure one. "If you're a startup or a founder ... let me save you the story and two years of grief. Just please use microVMs from the start" ([29:14](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1754s)) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-27-14.jpg]]

### Persistence: the next unlock

- The problem (30:05, slide): cloud agents today are like a computer without a disk. Sandboxes accumulate valuable state (harness-installed packages, generated artifacts such as presentations and whole GitHub repos); sessions end unexpectedly (node failure, inactivity, resource limits, cluster overload); starting over repeats token, GPU and sandbox compute, and generated artifacts may not be reproducible; checkpoints preserve progress, resume longer tasks and let you branch from earlier states. The talk covers disk persistence, not memory ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]). See [[Sandbox Persistence]].
- Three uses (31:40): **reliability and scale** (checkpoint periodically and restore on another node when a node or cluster fails, or on purpose to upgrade a cluster or A/B test nodes: "counterintuitively, persistence actually helps reliability and scale", [31:40](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1900s)); **longer tasks** (Codex `/goal` mode; his record is about 3 days, and checkpointing lets a run move across nodes and survive infrastructure failures); **exploration** (the harness checkpoints, explores branches Monte Carlo tree search style, backtracks and checkpoints again, so rollouts can run over many days), which he calls "the most interesting part" (33:00) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]). See [[Long-Running Agents]].

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-31-38.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-33-40.jpg]]

- Requirements at ChatGPT or Codex scale (33:41): incremental snapshots (store only the diff since the last one, or "I'm going to bankrupt the company"); a cheap, fast snapshot API so harness and model can snapshot often; fast restore, since restore "is nothing but just creation from a snapshot" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- Design choices (34:57, slide "Design choices with disk snapshots"): snapshot shape (full vs. incremental, "favored at scale", which needs a base plus lineage); persistence scope (entire root FS vs. selected mounts such as a workspace, a smaller scope with an explicit contract); diff granularity (filesystem: changed files, whole-file capture, larger artifact; block device: changed blocks, finer-grained, smaller artifact). Flow: find changed units, build a portable artifact, upload to cloud object storage; restore downloads it and applies it on top of the exact base ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-35-58.jpg]]

- Linux storage basics (36:03): disks are block devices with logical blocks 0..N; the filesystem maps files to blocks through inodes; disk firmware maps logical blocks to physical sectors. Inside a microVM, storage arrives either as a shared folder (virtiofs: every filesystem operation exits to the host, inefficient) or as a block device (virtio-blk: the guest uses its own caches and exits only on real block access, far more efficient) (36:45) ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- **Explicit persistence** (37:53): the harness calls a save API, which diffs against the last snapshot, bundles the diff into an artifact and returns a snapshot ID; restore resolves the snapshot's lineage, downloads the layers and applies them. Reference design (38:32, slide "block based diffing using CoW"): on XFS with reflink, a writable `rw.img` is a zero-cost reflink copy of an immutable `base.img`; to snapshot, briefly quiesce, reflink a `checkpoint.img`, use FIEMAP to compare extent mappings and find changed logical ranges, write a `snapshot.bdiff` (header plus changed blocks) and upload it asynchronously: "I can actually lie to you while I'm uploading", so capture is metadata-fast while upload still moves the changed bytes. Restore applies the diff on top of the base image and boots the microVM with identical block-level state ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-38-32.jpg]]

- **Always-on persistence** (40:04): no `save()` call; every block I/O goes through an NBD client to a node-local block cache, then a shared cluster block service (volume metadata for ordering, generation and fencing; a read-through cluster cache), with writes committed in order to global object storage as the durability tier. He rejects NFS as less performant and not POSIX-compliant: "our models are just very good at anything POSIX compliant and standard" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- Takeaway ([40:59](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2459s)): "storage is the next unlock"; think about what you can snapshot and restore fast so harnesses can recover from failures and explore ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-40-04.jpg]]

### Orchestration at fleet scale

- Architecture (41:39, slide): a global control plane picks a cluster by region, load and capacity, ideally close to the ChatGPT cluster running the harness; inside each cluster a scheduler picks a node by load and health and avoids failing nodes. Low latency and reliability stay the north stars ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- Low-latency creation (42:26, slide): (1) a **pre-booted pool**: lowest start latency, high idle CPU and RAM; (2) **paused-VM restore** from a memory snapshot, started "in milliseconds" as the request comes, faster than cold boot with low idle cost; (3) a **hybrid**: a small ready pool refilled in the background from memory snapshots, low latency while the pool has capacity, moderate idle cost. "Serve from warm capacity first; restore in the background" ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).
- Snapshot-aware scheduling ([43:15](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2595s)): a restore needs the snapshot's full lineage of layers, so the scheduler scores nodes by how many layers they already hold and routes to the one that must download least, for faster and more reliable creates ([[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]).

![[raw/assets/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek/00-43-14.jpg]]

## Entities

- [[Abhishek Bhardwaj]]: speaker; OpenAI RL and agent infrastructure; earlier Google (ChromeOS, crosvm) and Replit; created the open-source sandbox Arrakis.
- [[OpenAI]], [[Codex]] (local and Codex web, `/goal` mode).
- Passing mentions: ChatGPT, OpenClaw, Hetzner, Docker, Kubernetes, QEMU, crosvm, Firecracker (AWS Lambda), Cloud Hypervisor, Minijail, NBD, NFS, XFS, GCS, S3.

## Concepts

- [[Agent Sandboxing]]: the runtime isolation ladder and the microVM recommendation.
- [[Sandbox Persistence]]: disk snapshots, explicit vs. always-on persistence, snapshot lineage.
- [[Long-Running Agents]], [[Durable Execution]]: checkpointing at the machine level.
- [[Reward Hacking]]: a research-sandbox security goal.
- [[Harness Engineering]]: the harness calls the sandbox (fork/exec server, microVM API, PID 1 API server).

## Notable Quotes

- "Systems tricks can cover performance issues, but they cannot hide security breaches. And as a company, you can lose trust once and it's like very hard to regain." (28:42)
- "Just please use [microVMs] from the start. And then if it doesn't work, tell me." (29:14)
- "Imagine if I gave you a computer without a disk." (30:05)
- "Counterintuitively, persistence actually helps reliability and scale." (31:40)
- "I think storage is the next unlock here." (40:59)

## Transcript Corrections

- 01:31 "how many hours in strawberry" → "how many r's in strawberry" (context: the known counting test)
- 03:06 "back drops" → "backprops" (context)
- 03:51, 04:21 "hardness" → "harness" (slide)
- 04:50 "kernel variability" → "kernel vulnerability" (context)
- 05:40, 06:10, 15:23, 29:46 "open cloud", "open claws", "open claw" → "OpenClaw" (slide "OpenClaw: a peek into agent clouds"; VOCABULARY.md)
- 10:53 "exact" → "exec" (slide, context: fork and exec)
- 15:23, 16:06 "set comp" → "seccomp" (slide)
- 16:26 "Gvisor" → "gVisor"; "gopher" → "Gofer" (slide "sentry and gofer")
- 17:26 "models uh of like 5.6" → "models like [GPT-]5.6" (Inference: context; GPT-5.6 appears elsewhere in the wiki)
- 21:04, 26:09 "dev KVM" → "`/dev/kvm`" (slide)
- 23:16, 23:48 "craft" → "cruft" (context)
- 23:16, 25:12 "CrosVM", "Cross VM" → "crosvm" (slide)
- 28:12 "vert IO GPU" → "virtio-gpu" (slide)
- 28:12 "auto research" → "autoresearch" (wiki usage)
- 29:14 "G visor, V8s" → "gVisor, V8 isolates" (Inference: context)
- 32:23 "gold mode in Codex" → "`/goal` mode in Codex" (VOCABULARY.md, [[Codex]])
- 35:27 "right amplification" → "write amplification" (context)
- 37:53 "this div" → "this diff" (context)
- 39:05 "Code X base image" → "Codex base image" (context)
- 39:05 "FIE map" → "FIEMAP" (slide)
- 41:20 "Kubernetes or other like acquisition things" → "Kubernetes or other orchestration things" (Inference: context, the section is about orchestration)
- 43:15 "snapshot rich restore" → "snapshot-aware restore" (Inference: context)

## Open Questions

- MicroVMs vs. gVisor: Bhardwaj says gVisor (and containers) still leave a two-step chain to the host kernel and tells founders to "use microVMs from the start"; Anthropic's "How we contain Claude" (2026-05-25) uses an ephemeral gVisor container for claude.ai ([[2026-11-30 Harness Engineering Research]]). Neither source weighs the other's threat model; the coming talk "Sandboxes Aren't Optional: 4 Ways to Isolate Coding Agents" may compare them.
- Local vs. cloud: [[Codex]]'s local sandbox uses process-level OS sandboxes (Seatbelt, bubblewrap) ([[2026-08-10 How Codex Works]]), the class of boundary Bhardwaj calls reachable; he addresses cloud nodes shared by many users, so the two may simply serve different threat models. Inference, not stated by either.
- Dates: he calls the arrival of Rust VMMs a "seismic shift in 2023" and crosvm the first. General knowledge, not from a wiki source: crosvm and Firecracker were public years earlier (Firecracker was announced in 2018), so "2023" may be a slip or a mishearing.
- His record `/goal` run of about 3 days fits [[Jediah Katz]]'s "minutes to hours to days" ([[2026-10-19 Is the Agent Harness Dead]]); both argue agents must leave the laptop for the cloud.
- The exploration use (checkpoint, branch, backtrack) is the same idea as [[Patrick Debois]]'s "fork the machine" from a snapshot of disk and memory ([[2026-12-14 Multiplayer Software Factories]]); Bhardwaj gives the storage mechanics, Debois the workflow reason.
- His earlier talk "How to build an AI sandbox from scratch" (2025) and his Arrakis project are not in the wiki; possible sources for more on sandbox internals.
- Containers as isolation: [[OpenHands#Robert Brennan|Robert Brennan]] ([[OpenHands]], July 2026) rates local Docker and Kubernetes pods "Full" isolation and a pod per session the most robust setup ([[2026-10-12 Sandboxes Aren't Optional]]), against Bhardwaj's view that containers share the host kernel. Brennan's "isolation" is about agents sharing files and secrets, not kernel escapes; see [[Agent Sandboxing]] Open Questions.
- Bhardwaj's laptops-left-open observation and cloud prediction are echoed by [[Alexander Embiricos]] the same month, who wants no split between local and cloud tasks ([[2026-07-09 The Golden Age of AI Engineering]]).
