---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-02-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-03-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-04-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-05-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-08-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-09-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-10-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-11-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-13-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-14-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-14-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-16-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-17-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-20-10.jpg]]"]
related: ["[[Peter Steinberger]]", "[[OpenClaw]]", "[[OpenAI]]", "[[Codex]]", "[[Simon Willison]]", "[[Lethal Trifecta]]", "[[Prompt Injection]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Agent Skills]]", "[[AI Slop]]", "[[Dark Factory]]", "[[Taste]]", "[[Offline Memory Consolidation]]", "[[LLM Wiki]]", "[[Andrej Karpathy]]", "[[Orchestration Engineering]]", "[[Agent Instruction Files]]", "[[Theory of Constraints]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[2026-09-10 Design at the Speed of Adjectives]]", "[[NVIDIA]]", "[[Agent Supply Chain]]"]
supersedes: []
superseded_by: []
tags: [software-factories, openclaw, agent-security, open-source, personal-agents]
aliases: [State of the Claw, OpenClaw Update, Peter Steinberger State of the Claw]
---

A 44-minute session from AI Engineer Europe (posted 17 April 2026): an 18-minute keynote by [[Peter Steinberger]], creator of [[OpenClaw]], on the project's first five months (growth, the "security DDoS" of 1,142 advisories in 69 days, misinformation, the burden of maintenance and the planned OpenClaw Foundation), then a Q&A moderated by swyx on OpenAI, local models, his coding workflow, the [[Dark Factory]], [[Taste]], agent personality, prompt injection and "dreaming". His security message: most "critical" reports are noise or require breaking the documented trust model, but the real risk, the [[Lethal Trifecta]], is not special to OpenClaw ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). Video: https://www.youtube.com/watch?v=zgNvts_2TUE

## Key Points

### Growth and who maintains it

- At five months old OpenClaw is, in his words, "the fastest growing project in GitHub's history": a straight-line star graph rather than a hockey stick, about 30,000 commits, close to 2,000 contributors and soon 30,000 PRs (01:19–01:45) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Slide "Commit velocity: the ramp": 288 commits in Nov 2025, 2,151 in Dec, 6,117 in Jan 2026, 7,006 in Feb, 8,710 in Mar and 5,076 in the first 9 days of April (02:10, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Running a foundation is "running a company on hard mode" because volunteers cannot be directed; one goal is improving the bus factor (who makes commits) (02:36) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Slide "Who showed up to maintain a lobster": NVIDIA (security ops, infra hardening, HPC/RAG), Microsoft (Windows node, A365 integration, M365 Copilot DevEx), Red Hat (Kubernetes, OpenShift, connecting them with the vLLM team), Tencent and ByteDance (local model benchmarks, inference optimization, CJK ecosystem; Chinese users outnumber any other continent), OSS veterans (creators of Jest, Yarn, Pi) and a worldwide community (03:24, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- He admits that in the previous two or three months "there's been a lot of releases where things broke", because he was consumed by security work (04:08) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-02-10.jpg]]

### The security DDoS

- Slide "1,142 security advisories since Jan 31": 16.6 per day, 99 critical, 469 published, 647 closed or resolved. "Each advisory takes 2–8 hours to triage. 1,142 × 5h avg = 5,700 hours of security work in 69 days." For comparison he says the Linux kernel gets eight or nine a day and curl has had about 600 reports in total (04:08–04:44, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- **"The 87% Rule: the more dramatic the claim, the less likely it's valid"** (slide). Rejection rates by filed severity: Critical 99 filed, 13 published, 87% rejected; High 472/151, 65%; Medium 440/254, 40%; Low 120/51, 58%. "The Bullshit Taxonomy": "Agent runs commands" = RCE (~180), opt-in feature reported as vuln (~120), AI-generated spray reports (~100), requires pre-existing access (~80), "Plugins run code" = vuln (~60), duplicates and re-files (~50), misconfiguration = vulnerability (~40) (05:18, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[AI Slop]].
- "We are very fast moving into a world where we have to change how we build software because all these AI tools are getting so good at identifying even the most weird multi-chained exploits" (05:18) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- NVIDIA's NemoClaw, "a plug-in and a security layer for OpenClaw" that puts it in a sandbox: invited the day before the launch keynote, he pointed Codex Security at it and "it found like five different ways how to break out of ... their secure sandbox within half an hour", because that product gives access to a less restricted model that is "quite a bit smarter in terms of cyber" than the public one (05:44–06:11) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Agent Sandboxing]].
- Slide "AI agents are both the product and the attack vector": "Claude Opus 4.6 found 500 real zero-days in testing. Now anyone can point an agent at your repo and auto-submit GHSAs. Our command obfuscation detection had a 90% bypass rate. The agent found 18 ways around it in one session." (10:18, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Typical reported attack surfaces: remote code execution, approval bypass, code injection, path traversal; "literally like hundreds of people firing up their clankers trying to break OpenClaw" (06:38) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-05-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-10-18.jpg]]

### Anatomy of a "Critical"

- GHSA-4jpw, CVSS 10.0, "Pairing token → mint admin → RCE": `device.token.rotate` validated requested scopes against the device's approval, not the caller's current scopes; a one-line fix intersects both. To exploit it you first need gateway auth, a human-approved device pairing, the `operator.pairing` scope and a target device approved for `operator.admin` (08:06, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- "Why CVSS says 10.0": CVSS rates "worst-case impact at the point of exploitation, not likelihood of the full attack chain", so the score is "correct by the spec", and he plays by those rules. "Why it doesn't matter for 99% of users": single user, single device on a Mac Studio or personal cloud; with the gateway password you already have admin (07:54–08:36, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- "Honest backstory" (slide): he added the scope system late, as a "nice to have" for passive listening devices; it spawned 6 related CVEs. **"Lesson: If you build a permission system, *finish* it. Half-built auth boundaries are worse than no boundaries — they create severity without providing protection."** (08:06, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Agent Permissions]].
- Real threats are elsewhere: nation-state attackers (GhostClaw [?], likely North Korean, a look-alike npm package that installs a rootkit from the wrong website) and the Axios supply-chain attack, which reached OpenClaw through the unpinned MS Teams and Slack dependencies even though it does not use Axios itself (09:04) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-08-06.jpg]]

### How to survive 1,142 advisories

- Handling the queue alone "is absolutely impossible"; the fastest help came from companies (09:56) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). The slide's five measures:
  - **Triage fast path**: require exact file and line, tested version, a working PoC against latest main and a demonstrated boundary bypass; "No repro = closed".
  - **20+ documented false-positive patterns**: "Our SECURITY.md is now 320 lines of 'stop filing this'": prompt injection without boundary bypass, operator-intended features reported as vulns, scanner-only claims against stale paths.
  - **Strict trust model**: "One user per gateway. Plugins are trusted code. Exec approvals are guardrails, not authorization boundaries. We defined what we *don't* protect against."
  - **NVIDIA engineer running daily triage**: processing 6–12 new advisories a day, closing duplicates, routing to maintainers.
  - **No bug bounty**: "OpenClaw is a labor of love. There is no budget for paid reports."

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-09-56.jpg]]

### Misinformation, and the honest assessment

- "Agents of Chaos" (arXiv 2602.20021, Feb 2026; 38 researchers from Northeastern, Stanford, Harvard, MIT, CMU, Hebrew University): six autonomous agents on OpenClaw with persistent memory, email, Discord, shell and cron, red-teamed by 20 researchers for two weeks; 11 successful attacks (agents obeyed strangers, leaked PII, nuked their own email server, accepted spoofed identities, one spread a "constitution" that shut down other agents) (11:48, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
  - His objection: the paper describes OpenClaw's architecture over four pages but not its security page; the setup had unrestricted shell plus sudo, exec approvals disabled and multi-user Discord for a single-user design, "Every security recommendation we wrote: ignored" (slide). His analogy: "Remove seatbelts, ABS, and airbags from a car. Drive it into a wall. Publish paper: 'Cars are dangerous.'" Running in sudo mode required changing code, so "they actually fought the setup" (11:11–12:09).
  - What he calls useful (slide): agents also rejected 14+ prompt-injection attempts; the paper names three structural problems in all LLM agents, "no stakeholder model (who do I serve?), no self-model (what are my limits?), no private deliberation (everything leaks)", and concludes the failures are "structural to any LLM agent with autonomy, memory, and real-world tools". The paper was later updated with a one-liner acknowledging the guardrails were disabled.
- His deployment rule: "it's your personal agent. Don't put it in a group chat. If you put it in a group chat, turn on sandboxing because if anyone can talk to your agent, they can [exfiltrate] anything that the agent can do"; a team agent "should only know what the team can know" (11:11) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- "The 1-click RCE that panicked Belgium" (slide): CVE-2026-25253, CVSS 8.8, auth token exfiltration via `gatewayUrl` (Belgium CNCERT emergency advisory, 17,500+ vulnerable instances). Chain: a crafted link makes the Control UI auto-connect to the attacker's WebSocket and send the gateway token. Why it sounds worse than it is: it is social engineering; the gateway runs on localhost, and the "135K exposed instances" are misconfigured setups; the token was in the URL, so URL-based token auth was deprecated. The fix was a confirmation dialog for new gateway URLs plus origin enforcement on all WebSocket connections, two PRs merged the same day; the person who found the exposed servers was hired as Security & Trust lead, "Critic → team member" (12:42–13:24, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- "To be very honest, yes, there's absolutely risk": the big one is the lethal trifecta, an agent with access to your data, to untrusted content and the ability to communicate. "That's not anything special to OpenClaw ... The more powerful you make it, the more it can do for you, but the more you also have to understand what it does" (13:49–14:32; slide shows [[Simon Willison]]'s post) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Lethal Trifecta]].
- Slide "The honest assessment: people keep mixing three separate things together" (14:32, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]):
  - **Unsolved LLM risk**: "Prompt injection is OWASP #1. No vendor has solved it at the model level." OpenClaw is the lightning rod because it is open source and auditable; closed competitors have equivalent flaws that stay hidden.
  - **Real implementation bugs**: scope escalation, TOCTOU races, `.env` injection, "All fixed within days. 0 known unfixed CVEs at any given time."
  - **Operators breaking the trust model**: the 135K "exposed instances" are people who ignored the docs; the default is loopback plus auth required.
  - What they can say: secure "when deployed inside the documented trust model" (local-first, single operator, dedicated host or VM, VPN for remote access), with a MITRE ATLAS threat model, TLA+/TLC formal verification and `openclaw security audit --deep` with 65+ checks. What they cannot say: "Most CVEs don't matter"; the pairing bugs, the `.env` injection and the localhost hijack broke real trust assumptions. "We should have had dedicated security resources from day one ... We needed security maturity at the speed of adoption. We didn't have it."
  - "The Microsoft paradox": the same week Microsoft Security said not to run it on a workstation, a Microsoft corporate VP published his personal OpenClaw smart-home deployment guide.

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-11-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-13-24.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-14-08.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-14-32.jpg]]

### The burden of maintaining AI infrastructure

- Most advisories are created with agents, "but you still have to use your brain to actually read it", because he cannot yet fully trust an agent to sort them; a tell: "anytime the report is too nice or like someone apologizes that's very likely AI because usually people in security don't apologize" (14:50) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Reports rarely come with a fix; when they do, "it's usually a very bad fix. If you rush it ... you will very certainly break your product" (15:26). More open-source projects complain or break under this, ffmpeg publicly ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Slide "What nobody tells you about maintaining AI infra" (16:06, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]):
  - The volunteer model is breaking: ~5,700 unbudgeted hours of security triage alone.
  - AI-generated reports look real: fabricated function names, fictional PoCs, polished write-ups; "You can't just auto-close them."
  - **"12–20% of early third-party skills were malicious.** Keyloggers, data exfiltration, prompt injection. The skill registry needed a security team from day one." See [[Agent Skills]].
  - Open-source governance at hyperspeed: audit, triage and quality systems built in weeks, not years.
  - "The pace is unsustainable. Top contributors burning through multiple Codex Pro accounts per day."

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-16-06.jpg]]

### OpenAI and the foundation

- "People say like OpenAI bought OpenClaw, that's not the truth"; OpenAI supports it because people who play with an agent at home "will ask why don't we have AI at work", and the project "cannot be under one company", so he is "building Switzerland" with the OpenClaw Foundation (16:12–17:00) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Slide "Building the foundation": working with Dave Morin on an independent foundation; tax-deductible donations to hire full-time maintainers; "open source forever, community-driven"; inspired by Ghostty's non-profit model. Shipping now: Dreaming ("REM backfill + diary UI for agent memory"), local model benchmarks with Prime Intellect and Tencent (38K feedback entries a week), a vLLM partnership with Red Hat's team for local serving, and the GitHub Secure Open Source Fund (17:08, slide) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- In the Q&A: OpenAI "wasn't always amazing with open source", but Codex is open source now and OpenAI released Symphony, "a really cool orchestration layer"; he could get many more OpenAI people on the project but brought in NVIDIA, Microsoft, Telegram, Salesforce/Slack, Tencent and ByteDance first so it would not look like a takeover, and is now adding a few from OpenAI (20:10–21:56) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[OpenAI]], [[Codex]].

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-17-08.jpg]]

### Q&A: local models and owning your data

- Part of the motivation: large companies connect to your Gmail and hold your data; "it's much more exciting to me if I have all my data actually under my control" and only some of it goes up when you need a top-tier model, with a hierarchy of fallback models ("I'm European at heart") (22:38–23:16) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- A startup needs half a year to get Gmail access, but a consumer's agent can click any website: "you can work around a lot of those silos" for automations large companies can never do (23:16–23:42) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).

### Q&A: coding workflow, dark factories and taste

- He once ran almost 10 sessions at once, especially with slow Codex models; with faster models and fast mode it is now five or six windows, because each loop is faster. Working on six things at once "is not natural ... it's basically a workaround until [tokens get] faster" (25:14–26:26) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Orchestration Engineering]].
- On the dark factory (no code review): "more and more doable", but it "also means I come up with everything I want to build in the beginning and I just don't think you can build good software in that way. The way to the mountain is usually never a straight line." Going dark would be "the waterfall model again"; he builds in steps, plays with it, and his prompts change. "You can definitely build pipelines for certain things", but not one that merges PRs, since contributors pull the product in all directions and the AI "will very unlikely know what's the right direction"; he tried guiding it with a vision document, "but the bottleneck is still [thinking] and like having taste" (26:53–28:26) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Dark Factory]].
- Taste: the lowest level "is if it doesn't stink like AI": writing style, personality and UI (swyx: the colored border on the left; earlier the purple gradient); "it's a smell". Higher up, automation frees time for "the little details", such as the start-up message that sometimes roasts the user, "delightful details ... you'll just not get if you prompt [at] a high level" (28:40–29:42) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Taste]].
- Personality: chat-era AI was a rebuilt Google with no need for personality, but on WhatsApp his Claude Code relay "doesn't feel quite right ... too wordy. It uses too many dots ... my friends text different", which started his work on the agent's soul file (30:40–31:30) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Agent Instruction Files]].
- He thinks OpenClaw "would not have come out of an American company" or a big lab: it "would have been killed in legal long before it would have been released because it just has some problems that we haven't really solved as an industry yet"; when he built it the worst case was that it exfiltrated his own tokens and emails, a risk he could live with, while "if your company is a different it requires a little different approach" (31:38–33:06) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).

### Q&A: ubiquitous agents, prompt injection, dreaming

- Wish list: talk to your agent from any room (Star Trek's "computer"); it knows where you are and projects onto the nearest display (he has iPads in every room using the canvas feature). Later, a personal "uppercase OpenClaw" and a work claw that talk to each other "in a way that both your company and you are comfortable with" (33:50–35:19) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Prompt injection: "Probably not [thought about] enough yet", but frontier models are "really quite good at detecting" injected website or email content when it is marked as untrusted; with unlimited access to bombard your claw "there's still a chance", but for one-off attempts "it's no longer the biggest problem". A 20-billion-parameter local model "that just does whatever you tell it" with a browser or email "would worry me", so OpenClaw warns when you use a small model: "you have to steer the regular user a little bit ... to make it harder for them to shoot themselves in the foot" (36:06–37:34) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Prompt Injection]].
- swyx mentions [[Simon Willison]]'s dual-LLM approach and a reputation-based trust system, where contributors with more trust get more privileged access, that OpenClaw also had to build; Steinberger: "That's part of the story" (37:46–38:19) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Dreaming: "a way to reconcile memories and ... create a little bit like a dream log, go through your session logs", modelled on sleep, where the brain "does like a garbage collect", moving some memories to long-term storage and dropping others; what shipped is "the first little step". swyx says the Anthropic source-code leak showed Anthropic works on dreaming too (38:33–39:28) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Offline Memory Consolidation]].
- Asked about [[Andrej Karpathy]]'s wiki idea: "wiki is more memory but like everything kind of blends a little bit together". OpenClaw went from "a big spaghetti codebase mess" to everything being a plugin, so you can replace memory or add the wiki or dreaming without a pull request, "more like Linux where you just can install your own parts" (39:38–40:04) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[LLM Wiki]].

### Q&A: the maintainer's job and skills to build

- His work shifted from coding to "a lot more talking and steering people"; part of his OpenAI role is helping it avoid mistakes OpenClaw already made, and OpenClaw's role is to try new things and let companies "build their own claw without having to fork away" (40:54–41:21) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- Skills for engineers: taste; system design ("if you don't think about that, you will eventually [paint] yourself into a corner"), because "everything is in the clanker but you still need to ask the right questions"; and saying no, "because even the wildest idea is just a prompt away", and the problem is never one idea but how many fit together (41:38–42:48) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]).
- "We're still bottlenecked on [thinking] ... big picture [thinking]": the agent is thrown into a codebase with maybe an outdated `AGENTS.md` and, told to add user profiles, connects them to the two things it sees without seeing the whole system, which produces localized solutions. "It's our job to like help the agent do its best work by like providing them with like hints. Hey, you want to consider this? You want to look there?" (42:48–43:26) ([[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]). See [[Theory of Constraints]].

![[raw/assets/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger/00-20-10.jpg]]

## Entities

- [[Peter Steinberger]] (speaker), [[OpenClaw]], [[OpenAI]], [[Codex]] (Codex Security, Codex Pro accounts), [[Simon Willison]] (lethal trifecta post on a slide; dual-LLM approach), [[Andrej Karpathy]] (wiki idea).
- Passing mentions: swyx (moderator), NVIDIA and NemoClaw, Microsoft, Red Hat, vLLM, Tencent, ByteDance, Telegram, Salesforce and Slack, Alibaba, MiniMax, Kimi, Prime Intellect, Dave Morin, Ghostty, GitHub Secure Open Source Fund, Claude Opus 4.6, Symphony, gpt-oss, curl, the Linux kernel, ffmpeg, Axios, Belgium CNCERT, Hunt.io, MITRE ATLAS, TLA+, OWASP, Vincent (the next speaker, an OpenClaw maintainer), Mikhail Parakhin (Bing's Sydney), "Ryan" (swyx pairs Steinberger's talk with his on token maxing).

## Concepts

- [[Lethal Trifecta]], [[Prompt Injection]], [[Agent Sandboxing]], [[Agent Permissions]], [[Agent Skills]], [[AI Slop]], [[Dark Factory]], [[Taste]], [[Offline Memory Consolidation]], [[LLM Wiki]], [[Orchestration Engineering]], [[Agent Instruction Files]], [[Theory of Constraints]].

## Notable Quotes

- "The more dramatic the claim, the less likely it's valid." (05:18, slide)
- "If you build a permission system, finish it. Half-built auth boundaries are worse than no boundaries." (08:06, slide)
- "Exec approvals are guardrails, not authorization boundaries." (09:56, slide)
- "AI agents are both the product and the attack vector." (10:18, slide)
- "That's not anything special to OpenClaw. It's like any ... power[ful] agent system has [this] problem." (14:08)
- "Anytime the report is too nice or like someone apologizes, that's very likely AI, because usually people in security don't apologize." (14:50)
- "The way to the mountain is usually never a straight line." (27:08)
- "Even the wildest idea is just a prompt away." (42:31)

## Transcript Corrections

- 00:15 onward "Open Claw", "open claw", 36:58 "OpenClow" → "OpenClaw" (description, VOCABULARY.md)
- 01:19 "stripper pole gross" → "stripper pole growth" (context: the straight-line star graph)
- 02:36 "Open Cloud Foundation", 17:00 "open glove foundation" → "OpenClaw Foundation" (chapter title)
- 02:36 "who does comets" → "who does commits" (context: bus factor)
- 03:24 "Biteance", 21:21 "Bite Dance" → "ByteDance"; 21:21 "Tensent" → "Tencent" (slide)
- 03:54 "Nemo claw", 05:44 "Neimoclaw" → "NemoClaw" (browser tab "NVIDIA/Nem…", context)
- 04:08 "dodoed by security advisories" → "DDoSed" (slide "The Security DDoS")
- 06:11 "unnerved model" → "unnerfed model" (Inference: context, a model less restricted on cyber)
- 06:38 "pass traversal" → "path traversal" (context)
- 07:04 "Gshjp" → "GHSA-4jpw" (slide)
- 09:04 "NBN package" → "npm package"; "XIS" → "Axios" (context)
- 11:48 "pseudo mode", "pudo mode" → "sudo mode" (slide "Unrestricted shell + sudo")
- 12:09 "give them cloud" → "give them clout" (Inference: context)
- 13:24, 31:05 "cloud code" → "Claude Code" (VOCABULARY.md)
- 13:49 "legal trifecta" → "lethal trifecta" (browser tab "The lethal trifecta", wiki page)
- 16:12 "soul.md" → `SOUL.md` (Inference: the file name convention on [[Orca]] and [[Hermes Agent]] pages)
- 17:00 "Dave" → "Dave Morin" (slide); 17:08 "Ghosti" → "Ghostty" (slide)
- 19:22 "Swiss", "Swix" → "swyx" (description, VOCABULARY.md)
- 19:53 "open air", 24:20 "open" → "OpenAI" (context)
- 20:10 "Symfony" → "Symphony" (wiki page [[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]], context: OpenAI orchestration layer)
- 21:21 "Miniax" → "MiniMax" (context: model providers)
- 24:09 "GBTOSS" → "gpt-oss" (context)
- 27:58 "sinking", 42:48 "syncing" → "thinking" (context)
- 30:07 "Mikuel Parakin" → "Mikhail Parakhin" (Inference: context, led Bing when Sydney emerged)
- 30:32 "chat GBD" → "ChatGPT" (context)
- 35:19 "Andre Karpathy", 39:28 "Andre" → "Andrej Karpathy" (wiki page)
- 36:06 "front end models" → "frontier models" (context)
- 37:34 "problem injection" → "prompt injection" (context)
- 37:46 "Simon Willis" → "Simon Willison" (VOCABULARY.md)
- 38:58 "enthropic" → "Anthropic" (context)
- 39:38 "wicki" → "wiki" (context)
- 42:05 "swipe yourself into a corner" → "paint yourself into a corner" (Inference: context)
- 42:48 "agent.md" → `AGENTS.md` (wiki page [[Agent Instruction Files]])

## Open Questions

- "GhostClaw" [?] (09:04, heard "ghost claw"): the name of the likely North Korean look-alike-package campaign; no slide shows it.
- "Toby Luca" [?] (37:46): swyx says OpenClaw built "the same trust system that Toby Luca had to implement"; the person or project is unclear.
- "Maran Dre" [?] (35:19): a podcast guest who runs OpenClaw for his house, alongside Karpathy; Inference: possibly Marc Andreessen, not confirmed.
- "Ryan" (26:26): swyx pairs Steinberger with Ryan on token maxing; Inference: probably Ryan Lopopolo of OpenAI ([[2026-02-11 OpenAI Harness Engineering]]), not confirmed.
- "Codex with 50 51" (25:14) as heard: probably the GPT-5 and GPT-5.1 Codex models, which he calls slow; unclear.
- The security numbers and the "Agents of Chaos" critique come from the maintainer under attack; the paper is not ingested, and its update ("one-liner acknowledging guardrails were disabled") is reported only by his slide.
- Prompt injection: Steinberger (April 2026) says frontier models now catch most one-off injections and it is "no longer the biggest problem", while his own slide says "No vendor has solved it at the model level", and the research notes report about 0.1% single-attempt but 5-6% adaptive success for Claude Opus 4.7 plus Willison's "95% is a failing grade" ([[2026-11-30 Harness Engineering Research]]). Not a contradiction in the data (he concedes repeated attacks still work), but a difference in emphasis. See [[Prompt Injection#Open Questions]].
- Stability: [[Kyle Mistele]] (July 2026) says OpenClaw "notoriously has stability issues" ([[2026-07-25 Loop Engineering from First Principles]]); Steinberger himself says many releases broke in February to April 2026 while he handled security (04:08). The two agree.
- Dark factory: his "waterfall" objection (iteration needs a human who changes his mind) is a further critique next to [[Dex Horthy]], [[Charlie Holtz]] and [[Patrick Debois]], against poteto's overnight self-merging ([[2026-10-13 Michelin Kitchen Not Software Factory]]). See [[Dark Factory#Open Questions]].
- Possible tangent for another line: personal agents for the home (agents in every room, smart-home control, owning your data, consumer agents bypassing API silos) is outside the software-factories line.
