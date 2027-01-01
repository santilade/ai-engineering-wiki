---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]"]
related: ["[[Cursor]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Agent Readiness]]", "[[Agent Verification]]", "[[Computer Use]]", "[[Agent Instruction Files]]", "[[Retrospective Loop]]", "[[Continual Learning]]", "[[Code Review Agents]]", "[[Sampled Review]]", "[[Issue Triage]]", "[[Worktree Isolation]]", "[[Agent Sandboxing]]", "[[Human-in-the-Loop]]", "[[Agent Observability]]", "[[Feedback Loops]]", "[[2026-04-30 Replacing 12K LoC With a 200 LoC Skill]]", "[[Linear]]", "[[2026-06-02 How Lovable Self-Improves Every Hour]]", "[[Lovable]]", "[[2026-11-09 What Your Coding Agent Can't See in the Code]]", "[[Deterministic Agent Guardrails]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cursor, cloud-agents, automations, agent-readiness]
---

An 84-minute workshop by Eric Zakariasson ([[Cursor]], developer experience and product) at AI Engineer Europe 2026 (posted 28 April 2026), half talk, half Q&A. He says Cursor is not a software factory yet, only parts run "fairly autonomously". His recipe: make the codebase runnable, accessible and verifiable for agents; move from worker to manager and from sync to async; give each agent its own cloud VM; automate whatever a human still copies by hand (daily review, merged-PR comments, agentic code owners, continual-learning rules); keep humans on important decisions; "let the agents be free" ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). Video: https://www.youtube.com/watch?v=rnDm57Py54A

## Key Points

### Levels and why build a factory

- Slide "The evolution of AI-assisted software development" (Dan Shapiro's post, early 2026): Spicy Autocomplete (Level 0), Coding Intern (1), Junior Developer (2), Developer (3), Senior Developer (4), Software Factory (5). Most adopters sit between 2 and 3; Zakariasson puts himself at 4 for most projects, delegating as much as possible and reviewing outputs before code; Level 5 is Shapiro's "dark factory", a black box where the human gives only intent (01:26–03:22) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Dark Factory]].

![[raw/assets/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor/00-02-56.jpg]]

- Why: throughput (agents run 24/7), consistency (assembly lines give consistent output; random agent behavior "is probably a sign that you need to build more guardrails", and depends on model capability), and taste (more of your creativity gets out) (03:34–04:50) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).

### Building the factory

- Primitives and patterns: modular, co-located code so an agent listing one folder finds everything ("if you have an easy time onboarding yourself... an agent probably will too"); usage patterns (auth services, start scripts, test boilerplate) the agent can copy (04:59–06:04) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Agent Readiness]].
- Guardrails: hooks that keep agents out of the most sensitive code (encryption, auth); rules "probably the most misunderstood concept since we launched Cursor rules": not installed wholesale per stack, but emerging when agents go off the rails, like an SOP; tests so the agent can verify itself (06:04–08:09) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Deterministic Agent Guardrails]].
- Enablers: skills and MCPs for external context and capabilities, e.g. a feature-flag skill so an autonomous agent can flag its change, merge, and tell you to turn the flag on or revert (08:09–08:58) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Checklist: **Runnable** (can an agent start your environment?), **Accessible** (can it reach external context such as Linear, Notion, Datadog, Slack, relevant to intent?), **Verifiable** (can it verify its own changes?), which he thinks deserves the most time; UI verification is harder than backend contracts (08:58–10:47) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor/00-09-08.jpg]]

- Demo in Cursor 3 ("a complete rewrite... no VS Code anymore", agent-first): a music-app project he never coded by hand; the agent finds the start script in `package.json` ("so in distribution"), an AGENTS.md holds learned user preferences and workspace facts, Playwright end-to-end tests check that the play button still works; review via self-review or Bugbot (10:47–15:16) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Agent Instruction Files]].

![[raw/assets/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor/00-13-12.jpg]]

- Cloud agents (updated weeks before): each agent gets its own VM and a computer-use tool to test its work, returning a video of itself driving the UI with the keyboard, "context for me as a human to verify the work" (15:26–16:36) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Computer Use]].

### Running the factory

- Mindset: worker to manager, sync to async, then scope and parallelize; agents follow human-organization patterns, so you add managers and "a manager of the manager". One unit of work is one agent; avoid two tasks on the same code (merge conflicts); keep tribal knowledge of data flows and critical parts instead of outsourcing it (16:58–19:17) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Async needs front-loaded context (a plan or long spec) and feel for each model's strengths; "there's no shortcut... spawn a shitload of agents" behind safety guardrails, and don't let them push to prod (19:17–20:47) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Isolation (Q&A): worktrees on one machine still share databases, caches and user management, so he uses a VM per agent that runs the database, internal tooling and the Cursor app; more expensive to set up, but it scales to "100 or a thousand agents" and Cursor runs "probably multiple thousands a day" (20:47–22:12) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Worktree Isolation]] and [[Agent Sandboxing]].
- The manager's job: find where a human is still in the loop (copying Datadog logs, tweets, Notion specs) and automate it with skills, MCPs or automations; catch agents going off track (wrong schema naming, ugly UI) and turn each into a rule or design system: "the perfect flywheel for improving your factory" (22:12–23:54) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Feedback Loops]].

### Automations at Cursor

- Ask the agent to mine your chat history for repetitive tasks (demo found UI iteration, bugfix loops, compatibility audits, continual-learning housekeeping) (24:45–25:58) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Retrospective Loop]].

![[raw/assets/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor/00-25-58.jpg]]

- Scheduled daily review: reads Slack and GitHub and sends him a summary of what he did. "Read merged PR comments": on every merged PR in the main repo, extract human review comments ("high signal and high intent") and store them in memory so agents learn (26:18–27:34) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).

![[raw/assets/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor/00-27-06.jpg]]

- Agentic code owners (his X article): CODEOWNERS matched paths, not risk, and were right about 80% of the time; the other 20% blocked merges across time zones. The cloud-agent automation reads each PR and estimates risk; very low and low risk PRs are auto-approved, higher-risk PRs go to the reviewer who recently worked in that area (from git history), which also refreshes that person's context (27:40–29:21) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Sampled Review]] and [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor/00-27-52.jpg]]

- Continual learning plugin: reads past transcripts, extracts corrections ("use this component instead of that one") and stores them as rules, because he forgets to write rules himself. "True continual learning" would change model weights per team; this is the "hacky plugin" version (29:28–30:31, 42:47–43:54) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Continual Learning]].
- Linear integration: every new Linear ticket spawns a cloud agent; a feature flag at 100% for two weeks becomes a stale-flag issue that triggers an agent to remove it; Slack posts are triaged by a Linear or Cursor agent that looks for duplicates and starts easy fixes. Spawning a cloud agent for everything is good dogfooding but "can be quite costly" (01:09:13–01:11:00) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Issue Triage]].

### Takeaways

- Move up abstractions (an agent managing agents next); be clear about intent; don't outsource important decisions (safety, security, databases, payments, auth); build tools and systems; store context for later (transcripts, good artifacts), which "is more important than actually doing the work"; let the agents be free (30:48–33:21) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- A friend at Lovable gave an agent a "vent" tool posting to Slack; set up as a joke, its complaints (could not read images, then harness problems) turned out valuable and were fixed (32:20–33:21) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]). See [[Agent Observability]].

![[raw/assets/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor/00-31-52.jpg]]

### Q&A highlights

- Architecture quality: models continue existing references, so give them good ones; otherwise let one-offs happen and have another agent refactor later, as humans do; "a lot more architectural review for humans" (33:39–35:44) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Per-engineer factories (silos of private rules): apply PR-review-like ceremony to the factory itself, a forum or "council" deciding what goes in; keep the factory spec as checked-in files (35:44–38:24, 01:03:05–01:04:35) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Mission-critical brownfield: spend compute and tokens before a human is involved; humans hand-write tests for critical parts and agents run them often; Cursor's security team runs a "security sentinel" automation, about 10 runs on PRs touching certain files, checking specific invariants, "almost red teaming" (38:50–40:19) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Best rule example: Cursor does not use foreign keys for performance, models always add them, and a Bugbot rule flags it; rules are "the gap between the human and the model" and should emerge over time (44:51–45:45) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- UI acceptance: cloud agents with computer use click through and return a recording, or screenshots of every page where a word appears; Playwright or Puppeteer when you want a deterministic, checked-in test. A demo run cost about $1 by his guess (46:18–52:35) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Cursor's own repo runs in a cloud VM through an internal CLI (`cursor dev tool backend start` / `frontend start`) that hides OrbStack, ClickHouse, Postgres, Redis and Electron; agents can start authenticated from a snapshot (51:05–52:08) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Handoffs from PMs: hand off a cloud-agent link or an HTML prototype as "minimum viable intent", then rewrite rather than migrate vibe-coded prototypes (53:07–57:47) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- His day: five to ten cloud agents running async, four repos or areas at once, plan synchronously and execute asynchronously; "there's going to be a lot of context switching" (01:00:23–01:02:10) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Cursor workers (launched the day before): the cloud-agent infrastructure and harness on any machine (`agent worker start`), reachable from Cursor cloud, Slack and web; computer use there was still early access (01:12:25–01:17:32) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).
- Stuck agents: Cursor instruments cloud agents for run time, whether files are touched and loop detection (01:21:14–01:22:20) ([[raw/software-factories/ai-engineer/2026-04-28-building-your-own-software-factory-eric-zakariasson-cursor]]).

## Entities

- [[Cursor]]. Eric Zakariasson, Dan Shapiro: no pages (Shapiro is covered on [[Dark Factory]]).

## Concepts

- [[Software Factory]], [[Dark Factory]], [[Agent Readiness]], [[Agent Verification]], [[Computer Use]], [[Agent Instruction Files]], [[Retrospective Loop]], [[Continual Learning]], [[Code Review Agents]], [[Sampled Review]], [[Issue Triage]], [[Worktree Isolation]], [[Agent Sandboxing]], [[Human-in-the-Loop]], [[Agent Observability]], [[Feedback Loops]], [[Deterministic Agent Guardrails]].

## Notable Quotes

- "Rules should just emerge dynamically" (07:20).
- "Storing the context and building the tools and keeping them up to date is more important than actually doing the work" (31:53).
- "Let the agents be free" (32:20).

## Transcript Corrections

- 01:30 "Carpathia" → "Karpathy" (context; VOCABULARY.md)
- 07:04 "cursor directory" → "cursor.directory" (context; Inference)
- 07:31 "SA SOP" → "SOP" (context)
- 12:52 "agents MD" → "AGENTS.md" (VOCABULARY.md)
- 13:48 "playright" → "Playwright" (context)
- 14:12 "V test" → "Vitest" (frame shows `vitest.config.ts`)
- 18:08 "paralyze" → "parallelize" (slide "Scope and parallelisation")
- 24:45 "AENT transcripts", 47:32 "Aiden", 01:11:27 "cloud aents" → "agent transcripts", "agent", "cloud agents" (context)
- 27:52 "code owners" → "CODEOWNERS" (article on screen)
- 46:48 "GPD54" → "GPT-5.4" (frame shows "GPT-5.4 High")
- 51:16 "orbstack, click house, postgress, reddis" → "OrbStack, ClickHouse, Postgres, Redis" (context)
- 55:28 "Torso", "Versel" → "Turso", "Vercel" (context; Inference)
- 01:08:36 "Gyra", "Jara" → "Jira" (context)

## Open Questions

- Shapiro's ladder: the wiki recorded it as a "five-level ladder" with Level 5 the dark factory, known only via relays ([[2026-10-13 Modern AI Engineering Workbook]]). Zakariasson's slide shows six stages, Level 0 (Spicy Autocomplete) to Level 5 (Software Factory), and he says "six different stages". Both agree the factory is Level 5; the count depends on whether Level 0 is included.
- Worktrees vs a VM per agent: Zakariasson prefers cloud VMs because worktrees share databases and caches, while his colleague David Gomes rebuilt local worktree support for power users ([[2026-04-30 Replacing 12K LoC With a 200 LoC Skill]]). Different use cases, not a conflict.
- "Multiple thousands" of cloud agents a day at Cursor is a guess, not a measurement.
- Tangents with substance for a possible org-design line: team roles at Cursor (PMs, designers who push to production 50/50 Figma and code, data team), monthly goals instead of scrum, "extreme ownership" (01:16:05–01:20:37).
