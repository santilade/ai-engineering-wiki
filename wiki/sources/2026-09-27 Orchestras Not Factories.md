---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-01-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-02-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-10-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-11-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-12-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-12-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-14-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-16-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-16-30.jpg]]"]
related: ["[[Charlie Holtz]]", "[[Conductor]]", "[[Software Orchestra]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Michelin Kitchen]]", "[[Software Atelier]]", "[[Human-in-the-Loop]]", "[[Taste]]", "[[Bitter Lesson]]", "[[Ralph Loop]]", "[[AI Slop]]", "[[Sampled Review]]", "[[Agent Instruction Files]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Long-Running Agents]]", "[[Agent Sandboxing]]", "[[Worktree Isolation]]", "[[Orchestration Engineering]]", "[[Frontier Development]]", "[[Claude Code]]", "[[Codex]]", "[[Orca]]", "[[2026-10-06 Cooking with Codex]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Charlie Guo]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-orchestration, developer-tools]
aliases: [Orchestras Not Factories, How the Fastest Builders Work, Charlie Holtz Conductor Talk]
---

An 18-minute talk by [[Charlie Holtz]], co-founder and CEO of [[Conductor]] (a desktop app for running many coding agents at once), at AI Engineer World's Fair (the demo clock reads Tue Jun 30, so 30 June 2026; posted 27 Sep 2026). He gives six principles he has seen in the fastest builders: stay near the frontier, don't try to beat the market, create slop-free zones, feed the beast, free-range agents, and orchestras, not factories. The last is a direct attack on the "software factory" framing of the track: "I honestly kind of hate the term" ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). Video: https://www.youtube.com/watch?v=TRfzFJCJ7ZE

## Summary

Holtz draws on watching Conductor's users up close. Two principles are about where to spend effort on your own workflow: try new tools the day they ship, but don't tune your workflow for a trend the labs will soon make the default unless you have "real alpha". One is about review: keep certain parts of the codebase (migrations, docs, CLAUDE.md and skills) under strict human review. One is about context: put every Slack message, bug report and meeting in one database the agents can query. One is about runtime: give agents cloud sandboxes that outlive your laptop. He demos a new cloud version of Conductor with real-time collaboration and agents started from a phone, and ends with his metaphor: a human conducting an orchestra of people and agents, not a line manager in a factory ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

## Key Points

### Conductor

- Conductor is "a desktop app for managing a team of coding agents all at the same time": instead of a terminal window per [[Claude Code]] or [[Codex]] session, one interface manages them all (01:05) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- The UI shown (01:54): repositories in a sidebar, each with workspaces (one per branch, showing lines changed and status such as "Ready to merge" or "Merge conflicts"), a chat with the agent in the middle, and changed files, PR status and a terminal on the right ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-01-54.jpg]]

### 1. Stay near the frontier

- Try the latest things "basically the day they come out" ("ultra code" [?], `/goal`) (02:02, [link](https://www.youtube.com/watch?v=TRfzFJCJ7ZE&t=122s)) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- For a startup it is where ideas come from. Conductor began as an internal tool: the team was building a different app, Chorus, but as heavy Claude Code users "back in February of last year" they cloned the repo five times, then discovered worktrees, and "bit by bit we had built Conductor as an internal tool" (02:33) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Worktree Isolation]].
- Inside a company, be the person who knows the latest workflows. Waiting for them to reach you through your social graph now leaves you "three to six months behind" (03:06) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-02-02.jpg]]

### 2. Don't try to beat the market

- The key word is *near*. At the frontier you risk "midwit meming": spending all your time on your workflow and not doing actual work (03:25) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- The heuristic: ask "why isn't this workflow the default?" His example: if [[Ralph Loop|Ralph loops]] work for everyone, don't spend a ton of time adapting your workflow to them; wait for Anthropic or OpenAI to build them into the default harness (04:02, [link](https://www.youtube.com/watch?v=TRfzFJCJ7ZE&t=242s)) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- It works like an efficient market hypothesis: unless you have "real alpha", information about your users or your codebase that the models might not know, don't over-optimize your workflow. Conductor's alpha: as a chat app it must render very long chats quickly, so it spends a lot of time optimizing its React queries and accepts trade-offs elsewhere in the codebase (04:29) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Bitter Lesson]], [[Taste]].
- "Don't be the person who has an amazing Emacs setup but doesn't actually get stuff done" (05:07) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

### 3. Create slop-free zones

- A slop-free zone is "a part of the code base or a part of the app that requires really strict human review" (05:26) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[AI Slop]].
- Conductor is not "pure token maxers ... ripping through 30,000-line PRs": it is careful with some parts of the codebase and very loose with others. Not being careful cost them: "We've had to rewrite our whole app a couple of times because we weren't careful about slop-free zones" (05:51, [link](https://www.youtube.com/watch?v=TRfzFJCJ7ZE&t=351s)) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- Their zones (06:18): the migrations file (CI requires a human to review any change to it); Slack (anything written there is assumed written by a human, not AI); and all docs, CLAUDE.md files and skills, which get "a ton of time" ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Sampled Review]].
- The best builders he has watched "put an unusual amount of time into the CLAUDE.md or their skill files". His image: if you could whisper something in a new intern's ear every time they sat down to work, you would think hard about what to whisper; CLAUDE.md or AGENTS.md is that, "information that gets loaded into the agent's context every time they start working" (06:43–07:10) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Agent Instruction Files]].

### 4. Feed the beast

- Conductor's internal tool, the Conductor Internal Agent ("the CIA"), is "the centralized database of everything that's happening in the organization": every new Slack message is picked up and saved to a Postgres table; every bug report in Discord too; every meeting is recorded and goes in (07:25–07:50) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- Why: for agents to be effective in your company they need "as much information and as much context as they can have about the way you guys specifically work", and the best way is one central place for it (08:18) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Context Engineering]], [[Memory Engineering]].
- A tweet he showed (not captured in the frames) sums it up: "just put everything in a database and then give your agent a SQL tool and let it handle the rest" (08:25) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

### 5. Free-range agents

- Give agents room: a sandbox that won't get killed, where they can explore the codebase and work on hard tasks, and "they know that they're not going to get shut down when you close your laptop lid"; let them create more of themselves and collaborate with other agents and humans (08:40) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- Why now: models run much longer and there will be many more of them, so agents confined to your laptop are far less effective than free-roaming ones (09:06) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Long-Running Agents]], [[Agent Sandboxing]].
- Once the sandbox is off the laptop you can build on top of it: collaboration and self-spawning (09:34) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

### Demo: Conductor in the cloud

- A new version "coming out this week", centred on collaboration in the cloud. Each workspace has a cloud icon with information about the sandbox it runs in; close the laptop and agents keep running. "Up until basically this week, every task in Conductor was built on a git worktree, but now they're in a cloud sandbox" (10:00–10:25, [link](https://www.youtube.com/watch?v=TRfzFJCJ7ZE&t=600s)) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). The terminal pane in the frame says "Running in cloud" with a `vercel-sandbox` prompt, and the model picker shows "Opus 4.8 1M" (10:48, frame).
- Real-time collaboration (10:48): the sidebar lists workspaces by person in the Conductor org (Charlie Holtz, Kaden Hyatt, Jackson and others); he can click into a teammate's workspace and watch it live ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-10-48.jpg]]

- Why collaboration: "all great things are built with teams of people", and as models improve ("as we've seen with the two days of Fable") projects get more ambitious and need "more people and more agents" (11:14–11:24). He calls collaboration "one of the most important new concepts in these tools that no one is really talking about" and expects it to be one of the most important interface changes of the year ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Software Factory#Multiplayer factories]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-11-24.jpg]]

- He opens a teammate's workspace, reviews the changes and types into it "can we actually use tabs, not spaces?"; the teammate sees the message in real time and can chat in the same workspace (11:51–12:24). The point: "collaborative workspaces that are shared in real time with people on our team" ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-12-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-12-08.jpg]]

### Starting agents from your phone

- With cloud sandboxes, agents get APIs to spawn themselves (13:25). His OpenClaw assistant, "Lord Crandon", has access to a Conductor API, so from his phone, Telegram or Slack he can ask it to create a workspace ("makes all the buttons blue"); it creates the workspace and the agent works while he is out (13:28–14:29) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- The frame lists the API as the bot reports it: workspaces (list, create, rename, check status "sleeping/running/etc"), sessions ("the agent thread inside a workspace": create, rename, check status), messages (send a message into a session to kick off a task, read history) and projects (list, details); it cannot yet stop or pause a session, delete workspaces or push files (14:00, frame).

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-14-00.jpg]]

### 6. Orchestras, not factories

- "The whole talk track today is about software factories. And I honestly kind of hate the term. I think it's the wrong way of thinking about these new tools." A factory means automation, which has its merits, "but I don't want the future to be built around factories" (14:40–15:13, [link](https://www.youtube.com/watch?v=TRfzFJCJ7ZE&t=880s)) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Software Orchestra]].
- His alternative: to be in front of an orchestra waving a baton, so one team of agents starts and then "this intermingling of humans and agents" as he turns; zoom in on details when he wants, zoom out most of the time (15:13) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- Against: "managing swarms of agents" as "factory line managers pushing buttons getting the agents to pump out the next feature". "We tried this like 10 years ago with the term feature factories and it just doesn't work." He wants software to "feel human and crafted", with "a human at the center of it all", and says tool builders "have a responsibility to make the tools great for humans" (15:38) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- Words matter: use the ones that make people "feel excited", "capable", "in the flow and having fun" (16:09) ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]).
- Slides (16:22, 16:30): a Yu-Gi-Oh! card "Dark Factory of Mass Production" ("I don't want to be in my dark factory. I don't want to be a line manager"), then a photo of a conductor before an orchestra: "I want to feel like I'm Steve Jobs designing the Mac with a team of amazing humans and AI agents all in the same place" ([[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]). See [[Dark Factory]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-16-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-16-30.jpg]]

## Entities

- [[Charlie Holtz]] (speaker), [[Conductor]] (his company and product), [[Claude Code]] and [[Codex]] (the agents Conductor runs), Anthropic and OpenAI (as the labs that make workflows the default). Named in passing: OpenClaw, Vercel Sandbox (frame only), Postgres, Slack, Discord, Telegram, Emacs, Fable ("two days of Fable").
- Inference: [[Orca]] is a comparable worktree-per-task desktop tool already in the wiki.

## Concepts

- [[Software Orchestra]] (new), [[Software Factory]], [[Dark Factory]], [[Michelin Kitchen]], [[Software Atelier]], [[Human-in-the-Loop]], [[Taste]] (alpha), [[Bitter Lesson]] (don't beat the market), [[Ralph Loop]], [[AI Slop]] and [[Sampled Review]] (slop-free zones), [[Agent Instruction Files]], [[Context Engineering]] and [[Memory Engineering]] (feed the beast), [[Long-Running Agents]], [[Agent Sandboxing]], [[Worktree Isolation]], [[Orchestration Engineering]], [[Frontier Development]].

## Notable Quotes

- "I honestly kind of hate the term ['software factory']." (14:40)
- "If Ralph loops work for everyone ... then you probably should just wait for Anthropic or OpenAI [or whoever] to build the workflow into the default harness." (04:02)
- "We've had to rewrite our whole app a couple of times because we weren't careful about [slop]-free zones." (05:51)
- "Just put everything in a database and then give your agent a SQL tool and let it handle the rest." (08:25)
- "We tried this like 10 years ago with the term feature factories and it just doesn't work." (15:38)
- "I want my software to feel human and crafted. I want to feel like a human at the center of it all." (15:38)

## Transcript Corrections

- 01:16, 02:33 "Cloud Codes", "cloud code" → "Claude Code" (VOCABULARY.md)
- 01:16 "Code Accesses" → "Codexes" (Inference: context, listed with Claude Code as coding agents)
- 02:02 "slash go" → `/goal` (Inference: context, a newly shipped slash command; VOCABULARY.md)
- 02:33 "work trees", 10:25 "get work tree" → "worktrees", "git worktree" (VOCABULARY.md)
- 03:25 "mid-whip miming", 05:07 "midwit meme" → "midwit meming" (Inference: context, the "midwit" meme about over-engineering)
- 04:02 "Open AI or ever" → "OpenAI or whoever" (context)
- 05:51, 06:18 "slot free zones", "slot free" → "slop-free zones" (description, chapter title)
- 06:18, 06:43 "cloud MDs", "cloud MD" → "CLAUDE.md" (VOCABULARY.md)
- 07:10 "agent's MD" → "AGENTS.md" (VOCABULARY.md)
- 10:48, 11:51 "Cadence", "Caden" → "Kaden" (frame: "Kaden Hyatt" in the sidebar)
- 13:28 "open claw" → "OpenClaw" (VOCABULARY.md)
- 15:38 "feature feature factories" → "feature factories" (false start)
- Speaker surname "Holtz" (frame: "Charlie Holtz" in the sidebar; title)

## Open Questions

- "ultra code" [?] (02:02): a tool or feature he names as newly shipped; no frame shows it.
- "Stickfo" [?] (16:50): his acronym for the six principles as heard; the initials do not obviously spell it.
- Teammate names "Lewis" and "Tywan" (10:48) are as heard and not checked against a frame.
- Conflict with the factory framing: Holtz rejects "software factory" and "dark factory" as metaphors and says feature factories "just doesn't work", while [[Warp]], [[Matt Pocock]], [[Uber]] and [[Factory AI|Factory]] build and recommend factories, and [[Charlie Guo]] ([[OpenAI]], the same conference) closes on "How do I build the machine that builds the machine?" ([[2026-10-06 Cooking with Codex]]). Recorded on [[Software Factory#Open Questions]] and [[Dark Factory#Open Questions]]. Inference: much of his practice (slop-free zones, central context, cloud agents started by triggers) matches what factory sources build; the disagreement is mainly about where the human stands and what the work should feel like.
- Conflict on memory stores: Holtz puts all organisational context in a Postgres database behind a SQL tool, while other sources favour plain files plus search ([[2026-11-30 Memory Engineering Research]]; [[2026-09-14 Agents Without Code]]). Recorded on [[Memory Engineering#Open Questions]].
- Strict human review of migrations, docs and instruction files sits against [[StrongDM]]'s charter, where no human reviews code ([[2026-10-13 Modern AI Engineering Workbook]]). Recorded on [[AI Slop]].
- "Don't beat the market" agrees with [[Stanislav Zmiev]]'s bitter-lesson argument that the labs' defaults outrun custom workflows ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]), but Holtz keeps an exception for "real alpha"; [[Jediah Katz]] argues the harness still opens the next frontier ([[2026-10-19 Is the Agent Harness Dead]]).
- Vendor talk: Conductor's practices and demo are self-reported; no numbers are given.
- "ultra code" [?] (02:02): Anthropic's October 2026 workshop uses "ultra code" as the word you tell Claude Code to start a dynamic workflow ([[2026-10-16 Why One AI Agent Isn't Enough]]). Inference: the same feature (spelled "ultracode" in the wiki, unconfirmed).
