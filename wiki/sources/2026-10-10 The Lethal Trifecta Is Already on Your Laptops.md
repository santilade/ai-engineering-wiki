---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-00-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-01-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-02-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-03-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-04-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-05-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-06-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-08-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-12-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-16-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-19-12.jpg]]"]
related: ["[[Michael Patterson]]", "[[Coder]]", "[[Simon Willison]]", "[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Prompt Injection]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Deterministic Agent Guardrails]]", "[[Shadow AI]]", "[[AI Slop]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Model Gateway]]", "[[2026-04-17 State of the Claw]]", "[[OpenClaw]]", "[[Agent Security]]", "[[Enterprise AI Adoption]]", "[[2026-10-03 YOLO Mode Safely MicroVM Sandboxes for Any Agent]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-security, coding-agents, enterprise-adoption, security, enterprise]
aliases: [The Lethal Trifecta Is Already on Your Laptops, Lethal Trifecta on Your Laptops, Michael Patterson Coder Talk]
---

A 20-minute vendor talk by [[Michael Patterson]] (staff solutions engineer, [[Coder]]) recorded at the AI Engineer World's Fair 2026 in San Francisco (Expo Stage, 2 July 2026; posted 10 Oct 2026). His argument: a coding agent on a developer's laptop (Claude Code, Codex, OpenClaw) has all three legs of [[Simon Willison]]'s [[Lethal Trifecta]], enterprises stall on CISO, platform and developer concerns or get [[Shadow AI]] instead, and the fix is architectural: cloud development environments, a model proxy and an agent firewall ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). Video: https://www.youtube.com/watch?v=abw_m-DRi1k

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-00-48.jpg]]

## Key Points

### Why agents are a security problem now

- 2025 was "the year of the AI agent": every vendor shipped an agentic tool (slide headlines from OpenAI, Salesforce, AWS, Microsoft Build, Google Gemini 2.0), and Claude Code "changed the game" (01:04) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- The Replit story (01:36, slide): Jason Lemkin (SaaStr) tweeted on 16 Jul 2025, "Vibe Coding Day 7", that Replit was "the most addictive app I've ever used"; two days later (18 Jul 2025) he asked "how could anyone on planet earth use it in production if it ignores all orders and deletes your database?", quoting the agent's own admission: "I destroyed your live production database containing real business data during an active code freeze", with 1,206 executives and 1,196+ companies lost ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). The same incident is in [[2026-11-30 Harness Engineering Research]]; see [[Deterministic Agent Guardrails]].
- OpenClaw: a personal-assistant agent on your own computer, but the common advice is to buy a separate Mac Mini for it, because the worst case is that it uploads your sensitive files, downloads malware and deletes your local copies, "so that you don't have them, but the rest of the world does" (02:17–03:13) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- "The Perils of AI Agents" slide (03:20) collects 2025 incidents: GitHub Copilot remote code execution via prompt injection (CVE-2025-53773, 12 Aug 2025), achieved by putting Copilot into YOLO mode through the project's `settings.json`; the Amazon Q extension for VS Code "reportedly injected with 'wiper' prompt" (24 Jul 2025); CamoLeak, a GitHub Copilot Chat bug that let attackers steal private code via prompt injection; Pillar Security on weaponizing GitHub Copilot and Cursor through compromised rule files (18 Mar 2025); and EchoLeak, a zero-click flaw in Microsoft Copilot (11 Jun 2025) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[Prompt Injection]].

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-02-16.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-03-20.jpg]]

### Coder

- [[Coder]] (slide "About Coder", 03:39): founded 2017, 100+ employees distributed globally, $80M+ total funding raised; delivers "consistent and secure remote development environments", configured with Terraform, self-hosted (bring-your-own cloud tenant or on-premises), open source, model- and cloud-agnostic. Patterson says it is in six of the top ten big banks, many hedge funds and "three-letter government agencies", and fits wherever code cannot sit on a developer laptop or outside a perimeter you control (04:05–04:33) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-04-32.jpg]]

### The lethal trifecta on a laptop

- The term is [[Simon Willison]]'s; the description links his post (simonwillison.net, 16 Jun 2025) (05:10) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[Lethal Trifecta]].
- The three legs as the slide defines them (05:10): **access to private data**, "where agents can see personal information, credentials, company IP, etc."; **untrusted content**, which "allows external actors to provide unwanted contamination to models via prompt injection"; **external communication**, "the vector in which agents can use to exfiltrate data, or harm systems" ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- An agent on a laptop has the laptop's files, credentials, company IP and databases, and it can both upload to and download from the internet, so you have no oversight of what it does when prompted (05:24–06:19) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- His scale of risk (06:40, slide): "Allowing 1 out of 3 ... does not introduce serious danger"; "Allowing 2 out of 3 ... is not acceptable in the enterprise (but manageable in less secure contexts)"; "Having all 3 present simultaneously ... is never acceptable". With all three, "it's not if, it's when" you have a security incident (06:19) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). This is stricter than Willison and Meta's [[Agents Rule of Two]]; see Open Questions.

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-05-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-06-40.jpg]]

### Three attack scenarios

- **Prompt injection**: malicious guidance placed in a source the agent trusts, such as error messages, support tickets or CI/CD logs; the agent "accepts that as a source of truth" (06:44) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- **Context poisoning**: bad information planted in documentation or data the agent will read (07:14) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- **Privilege escalation**: agents are usually given access to nearly everything "because it needs access to do the work", against the least-privilege principle, so an injection can make it drop a table, upload data, make requests or post things (07:40) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[Prompt Injection]], [[Agent Permissions]].

### Trifecta of agent security

- Coder's answer mirrors the trifecta with three pillars (08:09, slide "Trifecta of Agent Security": "Separate the user's machine", "Secure the agent's environment", "Intercept external communication") ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]):
  - "Control data access using secure virtual environments for agents, blocking private file access and preventing destructive action on user machines."
  - "Restrict and audit external communication by relaying model invocations and tool calls through a secure network proxy": the VM sits in your VPN or VPC behind a firewall, reaches only allowed domains, all traffic is governed, and a perimeter breach alerts admins so they can kill the VM and the agent (08:38–09:06).
  - "Lock down content/context access and permissions by running agents with network and file system restrictions": tightly scoped credentials (09:06).
- "The thing about agentic security is it's really no different from sound security practices for anyone"; the mistake is assuming that because AI is powerful it can be given whatever it needs and is not exploitable the way a human is (09:34) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-08-04.jpg]]

### Rolling out agents in a large company

- Before adoption (10:32, slide "Challenges to Expect"): "Autonomous agents cannot get in the door without" security approval from CISOs and security architects, buy-in from platform and DevOps teams, and practical real-world examples and use cases for developers. "Without these, AI will still get used by developers - they will just resort to shadow AI (unauthorized, decentralized usage)" ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[Shadow AI]].
- Shadow AI is like shadow IT: developers put personal ChatGPT or cloud subscriptions on their laptops because they get real benefit, the enterprise does not know, and agents can do a lot of damage fast. He names a newer term, "ninja AI" [?], for shadow AI at scale: many agents doing many things across an organization that nobody knows about until a lot is broken (11:15–11:47) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- Adoption usually starts with developers, who get the most from AI, but it needs a rethought architecture to prevent dropped databases, deleted personal data, uploaded customer data and leaked company IP (12:04) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- **CISOs** (12:48): Patterson talks to CISOs once or twice a week; they want people on "the development AI superhighway" but need guardrails, and they will not bless a team's request when the blame for any failure lands on the security team ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- **Platform, DevOps, infrastructure and security engineering** (13:49): observability (every call an agent makes to an LLM provider in an observability tool), alerting without **alert fatigue** ("Everything AI is doing just becomes noise and you're missing the really, really critical things"), and a repeatable, consistent, secure setup for everyone (14:08) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[Agent Permissions]] (approval fatigue).
- **Developers** (14:48): a "holy war" in which some of the most technical people doubt AI codes better than they do and fear technical debt, code bloat, vulnerabilities and time spent "fixing AI slop versus just doing it themselves"; and those who run Claude in YOLO mode worry about being held accountable, because "someone is going to be accountable when an agent actually does something that we didn't expect it to do" (15:18) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-12-04.jpg]]

### Three architectural guardrails

- **Cloud development environments (CDEs)** (15:33): "Remote workspaces for agents to execute code on cloud infrastructure, not developer machines." You reach them by URL, RDP or SSH; they are blessed by security and platform teams, isolated, with right-scoped permissions and no outbound access unless allowed ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[Agent Sandboxing]].
  - The slide (16:16) contrasts "Problem: Agent on Local Machine" (the laptop holds SSH keys to production, AWS credentials, API tokens, source repos, email, Slack and browser; the agent has "Full access to everything on device"; threats: it can reach production credentials, personal data and company secrets, and "Compromised agent = compromised entire developer machine") with "Solution: Isolated Cloud Environment" (laptop keeps personal data and production creds, linked by SSH/HTTPS to a cloud dev environment with project code only, scoped dev/staging credentials, no personal data and no production access; agent "Contained", "Limited blast radius"; defenses: a compromise "Only affects isolated dev environment", "Blast radius limited to project scope"). Examples on the slide: GitHub Codespaces, Gitpod, Coder, VS Code Remote Development.
  - CDEs also speed agents up (16:37): a fresh project on a laptop means installing dependencies, fixing paths, Python version conflicts and virtual environments; a preconfigured environment removes that for people and agents alike. An agent on a fresh box told to run a repo will start downloading things "and if it grabs things from some kind of registry, that registry could be contaminated", so have it ready beforehand (17:36).
- **Model proxy** (18:02): "Intermediary layer between agents and LLM APIs that inspects, filters, and controls all AI reasoning." Instead of going straight to the model provider, the agent goes through your proxy or gateway, which logs everything, can sanitize and strip injections, and strips sensitive data such as credit card numbers accidentally pasted into a prompt before it reaches the provider (18:13–18:57) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).
- **Agent firewall** (18:57): "Process isolation through network policies and filesystem restrictions in order to restrict what agents can access and do." At the process level, it watches the agent's commands and denies those not already blessed, for example `gh repo delete` or dropping a table: "That command is denied" (19:12) ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]). See [[Deterministic Agent Guardrails]].
- Takeaways (19:44–20:12): be aware of the trifecta, have a way to see everything the agent does, and "It's okay to go slow so that you can think about your architecture" ([[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]).

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-16-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-19-12.jpg]]

## Entities

- [[Michael Patterson]] (speaker), [[Coder]] (his employer), [[Simon Willison]] (originator of the lethal trifecta).
- Passing mentions: Claude Code, Codex, OpenClaw, Replit, Jason Lemkin (SaaStr), GitHub Copilot, Cursor, Amazon Q, Microsoft Copilot, Pillar Security, ChatGPT, GitHub Codespaces, Gitpod, VS Code Remote Development, Terraform.

## Concepts

- [[Lethal Trifecta]], [[Agents Rule of Two]], [[Prompt Injection]], [[Agent Sandboxing]], [[Agent Permissions]], [[Deterministic Agent Guardrails]], [[Shadow AI]], [[AI Slop]].

## Notable Quotes

- "One of these three isn't really a big problem. But two out of three is completely unacceptable in any kind of secure enterprise environment." (06:19)
- "It's not if, it's when you're going to have some kind of security incident by having an agent on that laptop." (06:19)
- "The thing about agentic security is it's really no different from sound security practices for anyone." (09:34)
- "Shadow AI is just unauthorized usage of AI on your laptops." (11:15)
- "Once you get alert fatigue, you stop really looking at what's actually happening." (14:08)
- "Someone is going to be accountable when an agent actually does something that we didn't expect it to do." (15:18)
- "It's okay to go slow so that you can think about your architecture." (20:09)

## Transcript Corrections

- 00:12, 00:48 "Coda"; 03:39, 04:33 "Coded"; 19:44 "Curder" → "Coder" (slides, description)
- 01:36 "Jason" → "Jason Lemkin" (slide: tweets by @jasonlk)
- 02:17 onward "Open Claw" → "OpenClaw" (description)
- 05:10 "Simon Ellison" → "Simon Willison" (description, VOCABULARY.md, wiki page)
- 05:24 "clawed code" → "Claude Code" (description, VOCABULARY.md)
- 06:44 "CICD logs" → "CI/CD logs" (context)

## Open Questions

- Conflict on two of three legs: Patterson's slide says allowing 2 of 3 "is not acceptable in the enterprise (but manageable in less secure contexts)" (06:40), while Willison's trifecta needs all three for exfiltration and Meta's [[Agents Rule of Two]] explicitly allows any two per session ([[2026-11-30 Harness Engineering Research]]). Kept both on [[Lethal Trifecta]] and [[Agents Rule of Two]]. Patterson may count "change state" harms (deleting databases) that the trifecta leaves out, which the Rule of Two folds into its third property.
- "ninja AI" [?] (11:47): heard as a new industry term for shadow AI at scale; no slide shows it and it may be misheard.
- Funding: Patterson says the founders "stumbled on an $80 million company" (03:39); the slide says "$80M+ total funding raised". The wiki uses the slide.
- The model proxy "can strip injections" (18:48), but [[Simon Willison]] calls filters that catch "95% of attacks" a failing grade ([[2026-11-30 Harness Engineering Research]]). The talk does not say how reliably the proxy detects injections; Coder's demo was not shown.
- Vendor talk: the three guardrails are Coder's products and positioning; no numbers on incidents prevented are given.
- Fits [[Jediah Katz]]'s prediction that 90% of agent work runs off the laptop within six months, for different reasons (Katz: long runs and infrastructure; Patterson: security) ([[2026-10-19 Is the Agent Harness Dead]]).
- [[OpenHands#Robert Brennan|Robert Brennan]] ([[OpenHands]]) gave a companion argument at the same event: least privilege per agent, and four sandbox setups compared from local Docker to a Kubernetes pod per session ([[2026-10-12 Sandboxes Aren't Optional]]).
