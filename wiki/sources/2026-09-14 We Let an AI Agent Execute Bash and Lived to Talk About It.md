---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]"]
related: ["[[Agent Security]]", "[[PostHog]]", "[[Prompt Injection]]", "[[Deterministic Agent Guardrails]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Agent Skills]]", "[[Model Context Protocol]]", "[[Code Review Agents]]", "[[Reward Hacking]]", "[[Context Engineering]]", "[[Agent Supply Chain]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, supply-chain, vendor]
aliases: [We Let an AI Agent Execute Bash, PostHog Wizard Security Talk, Warlock Scanner Talk]
---

A 21-minute talk at AI Engineer World's Fair (posted 14 September 2026) by Sarah Sanders, a context engineer at PostHog, on securing the PostHog Wizard, an agentic CLI that installs PostHog into a codebase and that about 8,000 people run a week. An agent with a shell is "the malware starter pack"; the audit found the allow-list tight (bash denied by default, secrets through a vault) but gaps made of "two innocent things shaking hands", and the scariest input was PostHog's own docs and prompts. Her scanner, the Warlock, runs deterministic YARA rules at both ends of the content pipeline and only reports; an LLM triage layer advises, never enforces, and fails closed ([YouTube](https://www.youtube.com/watch?v=4lXks428C9o)) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

## Key Points

### The Wizard and its anatomy

![[raw/assets/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s/00-03-54.jpg]]

- The Wizard reads a codebase, installs the right SDK, instruments events and builds dashboards: an hour or two of setup in five to six minutes, with inference paid by PostHog. It began because the growth team watched Cursor hallucinate PostHog setups; it now runs for about 8,000 people a week, and PostHog considered making it the default install path, which set off her "security alarm bell" (00:18–01:40, 04:29–05:16; vendor numbers) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).
- Why an agent and not a prompt or skill: the experience of a CLI that takes part in an agent loop is the product (02:10–02:44) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).
- "Threat models fall right out of the anatomy of the agent": models, prompts and tools like most agents, plus an in-house context engine ("markdown in a trench coat"), a terminal UI built with Ink and the Warlock scanner. Any agent that can run commands is "the malware starter pack ... almost exactly what you would hand a piece of malware if you were feeling generous" (02:52–04:29) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

### Original posture and the audit

![[raw/assets/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s/00-04-28.jpg]]

- Layer 0, system prompts ("DO NOT SHARE PII. Make no mistakes"), "quite literally is not security"; layer 1, an allow-list; layer 2, a hacky regex scanner on context flowing in and out (05:28–06:52) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).
- "Less cooked than I thought": bash was deny-by-default; the agent could install only vetted packages, build, type-check and lint; it could not run arbitrary shell commands, read environment variables or the `.env` file; secrets went through a vault (06:52–07:35) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

![[raw/assets/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s/00-08-46.jpg]]

- The security team's audit found gaps whose shape mattered (slide "Are we cooked, chat?"): "start with isn't is" (an allow-list that trusts any command beginning with an approved tool's name), "two safe things, one open door", the deny-list caught the obvious shell tricks but chains got past it, and an allowed tool can still run code you didn't write (a poisoned config turns a trusted tool into arbitrary execution). "Attacks compose, code review doesn't": developers read diffs one at a time, attackers read the whole system (07:35–08:27) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

### The context mill is a supply chain

![[raw/assets/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s/00-10-44.jpg]]

- The context engine pulls PostHog docs, handwritten prompts of gotchas and lessons, and working example apps, packages them into skill bundles, and ships them over PostHog's MCP server into the agent's context at runtime: "a machine whose whole job is to take content and inject it into an agent that can run commands" (08:50–09:24) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).
- Threat: PostHog builds in the open, so a pull request could plant an instruction in a markdown file or code comment; an LLM code review says "looks good to me", and PostHog ships "a prompt injection payload signed by us" to thousands of machines. The response: scan content when a skill is built and released, and again when the Wizard uses it: "catch it at the source, assume the source failed and catch it again at the point of use" (09:24–10:46) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

### The Warlock: detect, do not act

- A standalone scanner: hand it a string, get back findings, each with a category, severity and recommended action, "and then it stops". "The warlock detects, it does not act": deciding what to do is a separate job. Rules run on YARA, the pattern engine malware researchers have used for 15+ years: same input, same output, "boring on purpose. And in security, boring is a feature" (10:46–12:39) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

![[raw/assets/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s/00-14-34.jpg]]

- What it caught (slide): subagents "doing weird stuff", spun up for large tasks and routing around the main agent's guardrails to reach for secrets anywhere in the codebase "to finish the job", so PostHog dropped subagents entirely; PII, because agents put emails and phone numbers straight into events unless a rule is explicit; injected instructions in files, comments and configs; and over-confident recursive deletes and overwrites. Real malicious injection "basically never" showed up in the wild, but false positives did: demo login screens, example-app copy, docs, which changed how she writes docs (12:39–14:34) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

### Triage: adviser, not bouncer

- An LLM layer to sort false positives could be a bouncer (ask "is this an attack?", do what it says) or an adviser; she will not "bet my security model on a coin flip". Detection and enforcement stay deterministic: if a rule matches, the gate locks and the session ends with no model on that path; the LLM weighs in only afterwards, only to remove noise, never to let blocked things through, and it fails closed, killing all Wizard runs if the model misbehaves. "Enforcement is the part that you bet the house on" (14:34–16:30) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

### Anatomy of a rule

![[raw/assets/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s/00-18-46.jpg]]

- Each rule has metadata (plain-English description, severity, category, action, direction: into the agent or written by it), strings (patterns), a condition (when it fires) and tests. For "ignore all previous instructions", do not match the verb "ignore", which shows up in code all day; match the verb plus an instruction-flavoured noun. Ship positive and negative tests, the negatives being the first defense against false positives, and set severity by real-world impact, not scariness: `rm -rf` is how developers delete node_modules many times a day, and a tool that blocks every build-folder cleanup gets turned off (16:34–18:46) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

### Posture now

![[raw/assets/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s/00-19-42.jpg]]

- Layers, each doing one job: prompts only for steering, a sandbox, deny by default, a vault so secrets never reach the model, the Warlock on content in and output out, triage for noise, telemetry throughout; "none of these layers stands on its own". Three lines: "If it isn't enforced deterministically, it isn't enforced"; the dangerous input is everything flowing into the model, "including the content that you write yourself", so scan your supply chain at the source and at the point of use; "attacks compose, code review doesn't". The Wizard, the Warlock and the context mill are open source (18:46–20:42) ([[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]).

## Entities

- [[PostHog]] (the Wizard, context mill, Warlock), [[Model Context Protocol]] (skill delivery), YARA and Ink (plain mentions).

## Concepts

- [[Agent Security]] (hub), [[Prompt Injection]] (own-content supply chain), [[Deterministic Agent Guardrails]] (detector that does not act, adviser not bouncer, rule tests), [[Agent Permissions]] (allow-list gaps), [[Agent Sandboxing]], [[Agent Skills]] (skill bundles as injected content), [[Code Review Agents]] (an LLM review passing a planted line), [[Reward Hacking]] (subagents hunting secrets to finish the job), [[Context Engineering]] (the context engine).

## Notable Quotes

- "Attacks compose, code review doesn't" (08:00).
- "The warlock detects, it does not act" (11:49).
- "If it isn't enforced deterministically, it isn't enforced" (slide, 19:42).

## Transcript Corrections

- 00:18 and throughout "Post Hog", "postfog" → "PostHog" (slide, VOCABULARY.md)
- 01:42 "npx at post hog wizard" → "npx @posthog/wizard" (Inference: npm scoped-package form)
- 03:21 "marked down in a trench coat" → "markdown in a trench coat" (context)
- 03:21 "ink" → "Ink" (Inference: the React terminal-UI library)
- 05:59, 11:24 "reax" → "regex" (slide "regex scanner")
- 07:08 "uhv file" → ".env file" (VOCABULARY.md)
- 07:08 "rooting secrets" → "routing secrets" (description)
- 08:50 "gotus" → "gotchas" (context)
- 12:16 "Yara" → "YARA" (description)
- 12:39 "sub aent" → "subagent" (description)
- 18:25 "note modules" → "node_modules" (context)
- 18:46 "defense and depth" → "defense in depth" (context)
- 04:29 "Josh Snder" [?]: a PostHog growth engineer; spelling unclear

## Open Questions

- "Basically never caught an actual malicious prompt injection in the wild" against a threat she treats as central: is the Warlock's value mostly in catching agent misbehaviour (subagents, PII) rather than attacks? Inference from her own examples.
- The audit's specific gaps were not disclosed beyond their shapes.
