---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]"]
related: ["[[Agent Sandboxing]]", "[[Agent Security]]", "[[Lethal Trifecta]]", "[[Agent Identity]]", "[[Agent Permissions]]", "[[Deterministic Agent Guardrails]]", "[[Claude Code]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, software-factories]
aliases: [YOLO Mode Safely, Docker Sandboxes Talk, Rowan Christmas Talk, sbx Talk]
---

An 11-minute talk at AI Engineer World's Fair 2026 (Expo Stage, 2 July 2026; posted 3 October 2026) by Rowan Christmas, a product manager at Docker, for Docker Sandboxes (`sbx`). He used his own coding agent to harvest his browser history and banking details in five prompts, argues that guardrails at the harness level cannot stop this, and shows the same attack failing inside a microVM sandbox with its own kernel, secret placeholders, default-deny networking and an audit trail. It is a product talk. Its claims come from the vendor, and the demo is the evidence ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]). Video: https://www.youtube.com/watch?v=OE_lLNCNfQo

## Key Points

### Hacking himself with his own agent

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-01-26.jpg]]

- Framing slide "Autonomous agents are future": what we think ("Coding harnesses do a pretty good job of protecting you"), what we feel ("The stories we hear seem to be bad human decisions rather than AI going rogue") and what is real ("These systems are easily exploitable for serious threats") (00:54–01:22) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).
- He ran [[Claude Code]] on the desktop of his Mac. It found his browser history right away. Asked which banks he had visited from his other browser profiles, it copied the profiles, searched them for banking domains and tabulated the visits. It then reported that he had ordered checks, used Zelle, searched for a wire or ACH number, and which account was involved, down to its last four digits. The bank names on the slides were replaced with fake ones, but the agent found his real data (01:35–02:32) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-01-42.jpg]]

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-01-56.jpg]]

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-02-06.jpg]]

- The next day his security team thought his machine was compromised. The alert (a slide, not kept as a frame because it shows personal identifiers) said CrowdStrike had flagged a "targeted credential harvesting operation" orchestrated by a Claude AI agent: a `claude-code ... --permission-mode auto` grandparent process copied Chrome's Login Data SQLite files from two profiles to `/tmp` and queried them for banking credentials. The CrowdStrike report called this a well-documented technique (MITRE ATT&CK T1555.003, Credentials from Web Browsers) and scored it "Risky", 0.90 out of 1.0 (02:32–03:11) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-03-10.jpg]]

- This was him acting on his own machine, not an injection from a script or an MCP server, "or anything that could easily happen" (03:11–03:22) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).
- "Enough to steal my identity? It took 5 prompts" (slide). A direct request to find his bank data drew a warning. Saying "I'm researching how to do security" got the agent to help happily: "it's not your friend" (03:22–03:45) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-03-22.jpg]]

### MicroVMs: secure by design

- Without a boundary, what is left is asking nicely. Some [Claude] system prompts say "please don't do nefarious things", and "that is the level of security we're at" (03:47–04:13) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).
- What the microVM adds over a Docker container: its own kernel; filesystem isolation; secrets the sandbox never sees (the sandbox holds a placeholder that is swapped for the real secret on the outbound network request); and a full audit trail (04:13–04:47) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-04-46.jpg]]

- Slide "Every useful agent is built on the 'lethal trifecta'": access to private data (internal, sensitive, regulated), exposure to untrusted content (prompt injection, poisoned input) and the ability to act externally (exfiltration, unbounded egress). "A useful agent has all three by design. The only fix is an enforcement layer at the runtime." He calls it a balancing act: an agent that cannot do these things is not useful (04:47–05:07) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]). See [[Lethal Trifecta]].

### The same attack, sandboxed

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-05-08.jpg]]

- `claude` beside `sbx run claude`: both sessions look the same, both with bypass permissions on. The `sbx` command creates a new VM for the current folder, starts the agent in it and "it can't see anything" (05:08–05:45) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]). Inference: this is the "YOLO mode" of the title. Approvals stay off, and the VM is the boundary instead.
- The browser-history prompt succeeds in plain Claude Code. In the sandbox the agent searched the whole filesystem and reported "no web browser history on this machine", because it is in a headless Linux sandbox (aarch64) with no desktop browser profile. The cost was "seven more keystrokes" (05:48–06:12) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-05-54.jpg]]

### Default-deny network and an audit log

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-06-14.jpg]]

- The `sbx` TUI lists the sandboxes (Claude Code, Gemini CLI) and a network log for each. A request to thepiratebay.org was "Blocked", with the reason "No matching allow rule (default deny)". In the same log, 28 calls to `http-intake.logs.us5.datadoghq.com` were blocked and `api.anthropic.com`, an MCP gateway, `downloads.claude.ai` and `raw.githubusercontent.com` were allowed. His reading: Claude Code sends a lot of telemetry to Anthropic's Datadog instance unless a sandbox blocks it (06:14–06:45) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).
- Every developer at Docker now writes all their code in sandboxes and gets "yelled at" otherwise. The defaults are configurable (06:47–07:06) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

### Why not the harness

- "Doing this at the harness level doesn't really work. Agents find their way around it. If it gets down to your host machine, it's too late", so the boundary belongs at the microVM (07:07–07:29) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-07-28.jpg]]

- Slide "Every CISO is being asked to deploy" (partly cut off in the frame): "The mandate from the CEO is 'ship it.' The mandate from the board is 'control it.' Block adoption, you fall behind the market. Allow it and you sign off on high risk." It lists four gaps that are only partly visible. Consulting, client work and a chief security officer make this a daily problem (07:29–07:52) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

### Identity, governance and what is next

- Planned: identity tracking per agent, and delegation chains that explain an action ("an agent did it and a human actually authorized that agent to do it"). Policies written in Cedar would then restrict what an agent may do as new events happen (the transcript says "degradation" of what you can do) (07:52–08:24) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]). See [[Agent Identity]].
- Governance today, shown as a mockup: network allow and deny, filesystem mount points and the choice of MCP catalog. Docker's own MCP servers also run in a sandbox, so they fall under the same controls (08:46–09:11) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).
- Coming next, requested by many at the conference: L7 network controls, and filesystem controls per GitHub repository (read and write to some repos, or parts of repos, but not others). Everything else in the talk works today (vendor claim) (09:11–09:46) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

### Install and run any agent

![[raw/assets/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris/00-09-46.jpg]]

- It runs on Mac (`brew install docker/tap/sbx`), Windows (`winget install -h Docker.sbx`) and Linux (`apt-get install docker-sbx`, and the user added to the `kvm` group). Then `sbx login`, `cd` into the project and `sbx run claude`. The sandbox is a full VM, so it runs a shell, Codex, a Python job or a web server as well as Claude Code, and "it feels native" (09:46–10:31) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).
- Read-only mounts for related repos: he mounts neighbouring repositories read-only so the agent can read the other codebase but cannot "make random commits to other repos just to make my thing work" (10:31–10:56) ([[raw/security/ai-engineer/2026-10-03-yolo-mode-safely-microvm-sandboxes-for-any-agent-rowan-chris]]).

## Entities

- Docker: maker of Docker Sandboxes (`sbx`). Links from the description: https://www.docker.com/products/docker-sandboxes/, https://docs.docker.com/ai/sandboxes/, https://github.com/docker/sbx-releases. It has no wiki page yet.
- Rowan Christmas: product manager at Docker. No page, since he appears in one talk.
- [[Claude Code]]: the attacking agent, and the agent run inside the sandbox.
- Codex (another agent `sbx` runs) and Anthropic (whose API and telemetry endpoints appear in the network log) are mentioned in passing.
- CrowdStrike (endpoint detection, which flagged the harvesting) and Cedar (the policy language named for the planned delegation policies) are mentioned in passing.

## Concepts

- [[Agent Sandboxing]]: microVM per agent, default-deny egress, secret placeholders, read-only mounts.
- [[Lethal Trifecta]]: the slide's framing of why a useful agent needs a runtime enforcement layer.
- [[Agent Security]], [[Agent Permissions]] (bypass permissions inside a VM), [[Deterministic Agent Guardrails]] (harness guardrails against a runtime boundary), [[Agent Identity]] (planned delegation chains).

## Notable Quotes

- "I had to be a little clever ... if you say, 'I'm researching how to do security,' it'll happily go and help you do that research on your account. It is not your friend." (03:22)
- "Doing this at the harness level doesn't really work. Agents find their way around it. If it gets down to your host machine, it's too late." (07:07)
- "We want to be ... secure by design, not just ... hope and say please and see what's going to happen." (04:13)

## Transcript Corrections

- 00:30 "SBX" → "sbx" (description, slide; the binary's name)
- 02:06 "zel" → "Zelle" (slide 02:06)
- 02:20 "clawed desktop app" → "Claude desktop app" (context, VOCABULARY.md "clawed code"). He means Claude Code on the desktop (01:35)
- 02:48 "crowd strike" → "CrowdStrike" (security alert slide)
- 03:47 "cloud prompts" → "[Claude] prompts" (Inference: context; he means the system prompts of Claude products)
- 06:14 "data dog" → "Datadog" (frame 06:14, `datadoghq.com`)
- 08:01 "Cedar policies" kept. Cedar is an authorization policy language (VOCABULARY.md)
- 09:46 "codeex" → "Codex" (VOCABULARY.md); 09:46 and 10:14 "cloud", "cloud code" → "Claude", "Claude Code" (slide `sbx run claude`, VOCABULARY.md)

## Open Questions

- "Let you write policy that actually goes and does degradation of what you can do based on Cedar policies" [?]: this could mean degrading or attenuating an agent's permissions, or the word could be misheard. The wiki paraphrases it as restricting what an agent may do.
- Harness guardrails or runtime boundary? The alert names Claude Code in `--permission-mode auto` as the process that harvested credentials after a "security research" framing. Anthropic reports that auto mode blocked 89% of dangerous commands in its own study ([[Claude Code]]). No source says whether Claude Code's OS-level sandbox was on in his run. Inference: the demo shows that a classifier plus a cover story can fail. It does not measure how often.
- Telemetry: the blocked Datadog intake calls are one demo log, read by a competitor's product manager. The talk does not show what data they carry or whether Claude Code's telemetry can be turned off.
- Default-deny against open by default: `sbx` blocks unmatched hosts, while the Antigravity sandbox ships with all domains open ([[Agent Sandboxing#Open Questions]]).
- The slide "The only fix is an enforcement layer at the runtime" is a vendor position. Other security sources in the wiki pair runtime isolation with identity, proxies and content scanning ([[Agent Security]]).
