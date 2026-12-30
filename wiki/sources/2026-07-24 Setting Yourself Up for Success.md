---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-00-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-01-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-07-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-09-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-16-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-18-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-24-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-30-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-43-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-50-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-52-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-56-00.jpg]]"]
related: ["[[Jason Liu]]", "[[OpenAI]]", "[[Codex]]", "[[Computer Use]]", "[[Context Compaction]]", "[[Orchestration Engineering]]", "[[Loop Engineering]]", "[[Long-Running Agents]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Self-Improvement Loop]]", "[[Memory Engineering]]", "[[LLM Wiki]]", "[[Obsidian]]", "[[Agent Permissions]]", "[[Agent Instruction Files]]", "[[Model Routing]]", "[[Prompt Engineering]]", "[[Taste]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Thariq Shihipar]]", "[[Matt Pocock]]", "[[Philipp Schmid]]", "[[Hermes Agent]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Token Efficiency]]", "[[Bash Is All You Need]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-10-06 Cooking with Codex]]", "[[Charlie Guo]]", "[[Gabriel Chua]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Conductor]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, openai, personal-agents, agent-skills, context-engineering]
aliases: [Setting Yourself Up for Success, Jason Liu Codex Workshop, Full Workshop Setting Yourself Up for Success]
---

A 75-minute workshop by [[Jason Liu]] ([[OpenAI]], Developer Experience) at AI Engineer World's Fair (Workshops Day 2, 30 June 2026; posted 24 July 2026) on using the [[Codex]] desktop app as a general tool for running your computer and your knowledge work, not just code. His frame is three acts: bring context in (voice, plugins, Appshots, skills), work on it (pinned threads as teammates, heartbeats, `/goal`, compaction), and take actions out (drafts, artifacts, [[Computer Use]]). His central claim is that "compaction works really, really well", so a long-lived pinned thread can act as a teammate, and threads that message each other can act as managers ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). Video: https://www.youtube.com/watch?v=il1c1a2FufU

Most of the evidence is Liu's own practice at OpenAI, with unlimited tokens, so treat it as one heavy user's report, not a measured result.

## Key Points

### Why: many jobs, one context problem

- Slide "Six jobs, one context problem": prototypes and demos, running evals, launch videos, developer partnerships, education, and operations ("data processing, outreach, grants, comms, and a lot of email"), all done in the Codex app; the slides themselves are served on localhost in Codex's in-app browser and edited with its annotate tool (01:04–01:52) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- The problem is tracking, not doing: without AI, ten teammates means ten things to track; when everyone runs ten projects, "I now have to keep track of like 200 things and I don't know what's important" ([03:00](https://www.youtube.com/watch?v=il1c1a2FufU&t=180s)) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Five takeaways (03:24–06:46): compaction works; talk to your computer; use Appshots; invest in personal memory, then skills for yourself and plugins for your team; pinned threads with automations "feel like teammates", and because threads can list, rename and message each other you can "start having managers": from an IC with an IDE, to pinned threads where you manage, to manager threads over IC threads ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-01-52.jpg]]

### Compaction makes long threads work

- "I have threads now that are like five weeks old that have, you know, 400 [subagents] in them and they generally just know what they need to do" ([03:24](https://www.youtube.com/watch?v=il1c1a2FufU&t=204s)) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- The old advice (start a new thread after about 20 messages, one conversation per feature, a fresh session for code review) "basically [isn't] true anymore", mostly because of compaction. Instead: pin the thread, rename it to the project, let it delegate to subagents and create threads, write to the memory vault, and wake it with automations ([06:46](https://www.youtube.com/watch?v=il1c1a2FufU&t=406s)) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Context Compaction]].
- Asked about long-context degradation, he says he has "never experienced it" and would rather improve the model's writing tone than its ability to search its context; he suspects Codex memories help (01:01:24) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-30-48.jpg]]

The slide "Pin Workstreams" lists his pinned threads (Chief of Staff, Agents SDK, OpenAI CLI, Codex for OSS, Twitter monitor) beside "Compaction: Compress old turns. Keep the thread alive. Your Chief of Staff thread can create, name, and pin new threads, local or remote."

### Act 1: bring context in

- **Voice.** Slide: 153 WPM speaking vs 52 WPM typing ("Ruan et al., Stanford University and Baidu Research, 2016"). Dictation lets you give the AI "the messy version" of what you think, including tangents ("I'm pretty sure I had a meeting with Charlie sometime last week about the Agents SDK") that it resolves by reading meeting notes. He uses a foot pedal with transcribe and enter buttons (03:49, 07:49) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- **Plugins and skills.** Slide: a plugin "connects Codex to an app or workflow"; a skill is "reusable instructions for a job you repeat". A skill is "just a couple of files and some scripts"; a plugin is a library of them. Codex has a plugin directory (Slack, Gmail, Teams; he also uses Notion, Linear, [[Obsidian]]), a skill-installer skill that lists OpenAI-curated skills (GitHub, Playwright, Remotion), and skills.sh for third-party ones such as a React best-practices skill (08:57–13:58) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Agent Skills]].
- **Appshots** (his favourite feature): instead of a screenshot that the model must OCR and then resolve through several lookups, an Appshot sends the image plus the app's whole accessibility tree, so an Appshot of a Slack channel carries the channel ID and every member's user ID and "do some research and reply" is one function call. He has not filled a form in two weeks; Codex uses the Chrome extension in Chrome and computer use elsewhere (16:02–17:39) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Computer Use]].
- **Ask vague questions.** With connectors tagged, the agent no longer does one search: it checks email for loose threads, Slack and meetings, and who people are. Day one you tag everything; later "what has changed about the launch" works because of long history, pinned threads and memories, "the same thing with an employee" (11:29–12:39) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-07-48.jpg]]

### Skills, plugins and the "plugin hero"

- Team plugins beat personal token counts: "if you're rewarded by how often the plugins you've built are being used by your teammates, that's a huge win". One of OpenAI's most-used internal skills finalizes Codex app changes: anyone opening a pull request runs it before review, and it catches style-guide violations (04:57–05:25) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Reviewer skills cloned from people: "review my code like Charlie", built from a year of a colleague's PR review comments; "review my code like Dominic" (05:25–05:52) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Code Review Agents]].
- His developer-experience triage skill documents which Slack channels take feedback, which engineers own what, and rules such as asking for a feedback ID on regressions; other skills cover comms and outages (who needs to hear, starting the SEV, which Statsig gates to check) (14:26–15:52) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Making skills: a plugin-creator and skill-creator skill interviews you; or do the task once, document it, and tell Codex to make a skill from what you learned. "Every time you run this skill, you're allowed to edit yourself", so skills improve over time (14:26–14:59) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Self-Improvement Loop]].
- "Write like me": read six months of your emails and Slack messages and write a style guide; afterwards it adapts tone per recipient (20:27) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Slide "Build your own plugin": `developer-experience/` with `.codex-plugin/plugin.json`, `skills/triage/SKILL.md`, `skills/delegate/SKILL.md` and `.app.json`; steps "Repeat it manually" (learn the judgment calls and approval boundaries), "Write the skill", "Connect the systems", "Package the plugin" (16:02, slide) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- No evals for personal skills: he goes "yolo one shot" because his skills self-improve and correct on every mistake; skills for the team get more thought ("does the triage plugin know who is working on what feature?"), and after about two months of use he feels safe sharing. "Most of my skills connect to so many other plugins and connectors that I just don't know how to eval because I can't like snapshot my Slack" (24:02–24:30) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Skill Evals]].

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-16-02.jpg]]

### The personal monorepo (memory vault)

- Template: `jxnl/personal-monorepo-template` on GitHub, "basically just a directory tree and a bunch of skills". Slide steps: open it in Chrome, take an Appshot and tell Codex "Install this and set it up for me"; start each project in the vault even when its code lives elsewhere; add to `AGENTS.md` that all code lives in `~/dev`; start a thread and say `$onboard me` (17:52, 18:26 slide) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- One line in `AGENTS.md` ("don't save any of the code in the monorepo, save it in `~/dev`") routes every clone and project; his only sidebar project is the monorepo, and Codex works on files outside it. It sometimes breaks the sidebar's git review, so he reviews code on GitHub (18:30–19:26) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Agent Instruction Files]].
- Layout: a `projects/` folder with one directory per workstream (voice launch video, Agents SDK, Codex open-source grant program), each with its own README and `AGENTS.md`; a `people/` folder with one file per person who has messaged him (what they work on, emails, Slack handles, channels); loose notes, agent summaries and daily summaries; an agent-maintained to-do list. "Mostly it's just the projects and the people" (59:37–01:00:34) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Memory Engineering]].
- Small structure pays: after he put each project's Slack channel IDs in the project file's frontmatter, results improved, and the model now reads those channels without being told; "now I basically never tag things" (45:37–49:06) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- The vault is a git repo; after a couple of days he runs `git diff` to review what the model updated. He still uses [[Obsidian]] to keep track of everything. Codex drafts answers to colleagues' questions from the vault and asks permission to send. A gardening automation for the vault is possible but "has not been a big issue" (22:12–23:12) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Habit over setup: "remember this for next time, update the skill for next time, update the [AGENTS.md] for next time"; turn Codex memory on in settings. His `check-notes` skill shows about 150,000 uses although he has not mentioned it in two or three months. "I would be very surprised if you got good results in the first like day"; it is like onboarding an employee who must fail and write down what they learned (49:06–01:04:47) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Memory bleeding across projects (npm in one, pnpm in another) he cleans up in each project's `AGENTS.md`; he has no better answer (01:02:22) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Inference: the vault follows the [[LLM Wiki]] pattern (raw context in, curated project and people pages, an agent that maintains them).

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-18-26.jpg]]

### Act 2: pinned threads, heartbeats and goals

- Every pinned thread is a teammate: a Chief of Staff thread ("swyx prefers to call it the god thread"), an Agents SDK thread for implementation and docs with two subagents, and others for the CLI, the open-source program and Twitter (34:18) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Orchestration Engineering]].
- **Heartbeats.** "Keep an eye on this every 30 minutes" creates a heartbeat (thread) automation, "a way of scheduling a message back into the thread". Early automations created a new thread each run (a morning brief); "as these models got better, I think the right design is scheduling these messages into the same thread". His `loop` skill does the same: keep a PR mergeable, rebased and green, fixing feedback until it lands (34:49–35:40) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Loop Engineering]].
- Support example: an Appshot of a complaint triggers the DX triage skill, which posts in the right channel, DMs the owner, tells the user on Twitter it was escalated (by computer use), then checks hourly until the owner replies and closes the loop (36:08–36:47) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Chief of Staff (slides): "Create and pin a Chief of Staff thread. Every weekday at 8:30 AM, check Slack, Gmail, Calendar, and my project notes. Return one update: what changed, who is waiting, and what needs my decision. Draft replies; do not send" (GPT-5.5, High). Flow: on a schedule read context → return one update → keep it in one pinned thread → "grow only when needed" with a child thread, subagent or another heartbeat. "Start with one useful loop. Add complexity when it earns its keep." Variants: open a Chrome tab per email needing a reply so drafts wait after a meeting; check into flights and send the boarding pass by iMessage (37:16–43:50) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- **`/goal`** "defines a verification step": while it runs, check it; if not done, keep going. "As long as there's a verifier, it does really really well." He ported Python projects to Rust with "make sure all the unit tests pass", including the Rich terminal library, and reports 100% test coverage; "obviously you should not be doing this in your work" (40:16–40:52) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Long-Running Agents]].
- **Ultra Goal** (a skill in the template): the goal lives in a `goal.md` file, so you can add scope while it runs; a plan file and a `state.md` or work log track day-long runs, because "I'm never going to read this like 4 gigabyte ... session JSON object", but another model can summarize the log in a side chat (41:19) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Remote control: pair the iOS app by QR code to message and queue any thread, including remote ones; a computer-use setting lets commands run while the laptop is closed but plugged in (28:41, 42:12) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Prompting: have the model write the goal or prompt. His Chief of Staff text "is not the prompt for the chief of staff thread. This is the prompt so the model can make the [chief of staff] thread", and the model is better at choosing verbosity, cadence and connectors. He sends 10-minute voice memos and keeps his own taste for deciding the form: a goal, a new thread, a new skill, an HTML page or a Word doc (44:43–45:37) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Prompt Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-56-00.jpg]]

### Act 3: take actions out

- Slide "Choose the form": draft the email, draft the Slack update, make a one-pager, make a slide deck. Codex renders spreadsheets, Word documents, PDFs and slides, and much internal work at OpenAI is shared as apps rather than documents; project trackers are Google Sheets updated by loops (50:04–51:45) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Slide "Taking Actions: choose the surface": a structured plugin when a connected app exposes fields or actions; the in-app browser (owned by the thread) for public pages, local previews and routes without sign-in; [[Computer Use]] on your own computer for signed-in browser state or desktop GUI work "when structured tools cannot do it". Each card's exercise is read-only: verify one fact; "Do not edit, save, or send" (52:26, slide) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Computer use was "the first time in a long time I really sort of felt the AGI of being at work": in iMovie it taught him to export and placed sound effects at the right timestamps. It runs in the background without taking over the screen. He now tests native apps with computer use and websites with the in-app browser (10:03, 52:28–55:04) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Agent Verification]].
- Security: a "really determined" model blocked by a connector (the Slack connector cannot upload files, the Gmail connector cannot send) may open the app by computer use and click the button instead; "these are like real security issues". He relies on [[Agent Instruction Files|AGENTS.md]] rules and auto-review, and finds GPT-5.5 "pretty reluctant to take these like destructive actions"; most of the time he is the one pushing it to act (30:08–31:51, 53:53–54:32) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Agent Permissions]].
- Org controls: at OpenAI, admin settings stop an MCP server from emailing anyone outside the company or posting to external Slack channels (31:51) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-52-26.jpg]]

### Threads that manage threads

- Codex has a list-threads tool and a send-message-to-thread tool; you drive them by asking ("find that thread, rename it and pin it"). He split his slide deck into three acts, made a pinned thread per act to review each, then reviewed the whole (01:07:40–01:08:06) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Monitor threads: a single monitor thread spots support issues and creates a new thread per issue to do the triage; if someone complains again, the monitor recognizes the same issue and messages that downstream thread, and still reports to him ("it's been like the third day this issue has been live ... Should we do something?") (56:02–57:25) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Threads versus subagents: subagents are "shapeless entities floating in the background", while threads show up in the sidebar, which becomes "the hub of understanding ... what are the ongoing work streams". Threads wake because you messaged them, a heartbeat fired, or "another thread running somewhere else" woke them (57:51–58:44) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Orchestration Engineering]].
- A first exercise: tell one thread to read all pinned threads, rename them and colour-code readiness with an emoji. "This feature is like very new" (01:08:40) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Model upgrades: when GPT-5.5 shipped, his old automations were still on GPT-5.4; the fix was to tell a thread to update the other threads, and he now runs an automation that cleans up old threads by model ID (01:09:59–01:10:42) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).

### Cost and noise

- "The biggest misconception here is that like [xhigh] will give me the best results"; get comfortable with low and medium reasoning ("low thinking on [5.5] is like still so much better than prior models"); his Chief of Staff runs at medium; "[xhigh] is not like [xhigh] results. It's just like think more" (01:11:45–01:14:39) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). He uses GPT-5.3-Codex-Spark only for simple computer-use tasks such as flight check-in (26:54) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Model Routing]].
- To quiet a thread: tell it to reply with one word ("no updates") when nothing changed, tune heartbeat frequency, and give it stopping criteria (an Amazon support queue checked every five minutes, then every minute under five minutes' wait). A heartbeat is "just edit a text file", so cadence can change by time of day. A "never stop, you're only allowed to sleep" goal on the Chief of Staff also worked (01:12:39–01:14:13) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- Token cost: an agent-maintained to-do list verified by subagents is "pretty token expensive"; the Chief of Staff thread ("9:00 a.m., tell me what's happening today") gives most of the value (01:00:34–01:00:59) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).

### What's left for the human

- "My job when I'm at work really is just when the AI is running, I should be talking to somebody", gathering the context the AI cannot get (26:00) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]).
- On building taste: "if you want to have good taste, you kind of have to eat": use more apps, notice frustration, and build the vocabulary "to complain about things that are bad"; "you can't really describe things that you don't really understand", as in cooking (01:05:18–01:06:18) ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]). See [[Taste]].

## Entities

- [[Jason Liu]] (speaker), [[OpenAI]], [[Codex]] (desktop app, CLI, iOS app), [[Obsidian]], Notion, [[Hermes Agent]] and OpenClaw (named by an audience member), Linear, Slack, Gmail, Google Drive, DocuSign, iMovie, [[Conductor]] (named as a competitor he has not tried).

## Concepts

- [[Computer Use]], [[Context Compaction]], [[Orchestration Engineering]], [[Loop Engineering]], [[Long-Running Agents]], [[Agent Skills]], [[Skill Evals]], [[Self-Improvement Loop]], [[Memory Engineering]], [[LLM Wiki]], [[Agent Permissions]], [[Agent Instruction Files]], [[Model Routing]], [[Prompt Engineering]], [[Agent Verification]], [[Taste]].

## Notable Quotes

- "Compaction works really, really well. Like I have threads now that are like five weeks old" (03:24).
- "Tony Stark is not texting Jarvis" (03:49).
- "With appshots, it takes not only the image but the entire accessibility tree of the app" (16:36).
- "Start with one useful loop. Add complexity when it earns its keep." (slide, 56:00)
- "This is not the prompt for the chief of staff thread. This is the prompt so the model can make the [chief of staff] thread" (45:37).
- "If you want to have good taste, you kind of have to eat" (01:05:18).
- "[xhigh] is not like [xhigh] results. It's just like think more" (01:14:39).

## Transcript Corrections

- passim "Codeex", "codecs", "Codus", "codec cli" → "Codex", "Codex CLI" (title, VOCABULARY.md)
- 04:26 "appshots", "app shots" → "Appshots" (slide "Take an Appshot")
- 06:18 "pin threads" → "pinned threads" (slide "My pinned threads")
- 03:24, 57:51 "sub aents" → "subagents" (context)
- 05:25 "poll requests", 56:02 "polar request" → "pull requests" (context)
- 17:52 "JXML/personal monorreo template" → "jxnl/personal-monorepo-template" (slide)
- passim "agents MD", "agent MD", "HSMD", "agent dot" → "AGENTS.md" (slide, VOCABULARY.md)
- 08:26, 34:18 "agents SDK", "agency SDK" → "Agents SDK" (slide "Pin Workstreams")
- 13:25 "playright" → "Playwright"; "reotion" → "Remotion" (context; Inference)
- 13:25 "skill set.sh", "Versel's" → "skills.sh", "Vercel's" (context; Inference)
- 14:26 "stat sig gates" → "Statsig gates" (context; Inference)
- 21:18 "palunt" → "Palantir" (context: a personal CRM; Inference)
- 25:28 "docuign" → "DocuSign" (context)
- 34:18 "Swix" → "swyx" (VOCABULARY.md)
- 37:16, 43:10, 45:37, 01:00:59 "cha staff", "Shiva staff" → "Chief of Staff" (slide)
- 26:54, 30:37, 01:09:59, 01:12:12 "55", "53 spark", "45 54", "five five" → "GPT-5.5", "GPT-5.3-Codex-Spark", "GPT-5.4", "5.5" (slide "GPT-5.5"; Codex page; Inference for Spark)
- 01:11:45 "X high" → "xhigh" (reasoning effort level; context; Inference)
- 40:16 "Rustgo" → "Rust or Go" (context; Inference)
- 46:58 "open claw", "Hermes agent" → "OpenClaw", "Hermes Agent" (VOCABULARY.md, wiki page)
- 50:04, 52:12 "chatbt", "Chad GBT" → "ChatGPT" (context)
- 01:02:47 "PMP" → "pnpm" (context; Inference)
- 01:11:08 "codeex maxing ... three x's" → a blog post titled with "Codex" and "maxxxing" [?] (see Open Questions)

## Open Questions

- Compaction: Liu says the advice to start new threads "basically [isn't] true anymore" and he has never seen long-context degradation in five-week threads ([[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]); Anthropic's May 2026 talk warns that compaction does not equal coherence, and [[Matt Pocock]] and [[Thariq Shihipar]] prefer clearing to compacting. Liu's evidence is anecdotal, on Codex's model-trained compaction. See [[Context Compaction#Open Questions]].
- Skill evals: Liu ships personal skills "yolo one shot" without evals and shares team skills after about two months of use, because connector-heavy skills cannot be snapshotted; [[Philipp Schmid]] (July 2026) argues skills for agents you build need evals. See [[Skill Evals#Open Questions]].
- Thread-to-thread messaging: Liu says other coding tools do not have it "yet", while the orchestration research notes describe Claude Code agent teams with mailboxes (experimental). See [[Orchestration Engineering#Open Questions]].
- He mentions a computer-use setting called "locked use" [?] that runs commands with the laptop closed but plugged in; the exact name is not on a slide.
- His blog post: "if you just Google 'Codex maxing' it's all there, three x's" [?]; the exact title and URL are not in the capture.
- The 153 vs 52 WPM figure is cited on the slide to Ruan et al. (Stanford and Baidu Research, 2016); the paper is not in the vault.
- The Rust ports (Rich, and something garbled as "UV and TypeScript" [?]) are a personal experiment with no repository given.
- Off-line tangents with possible substance for another line: AI as a personal assistant for life admin (flight check-in, faxing records, refunds by support queue, coupons) and the privacy question raised by the audience, which a colleague answered only in general terms about sandbox edges growing from single commands to the whole computer (32:19–33:52).
- Toolbox or computer: Liu adds surfaces (structured plugins first, then the in-app browser, then computer use "when structured tools cannot do it") and works with unlimited tokens; [[Philipp Schmid]] (November 2026) argues "give the model a computer, not a toolbox" and "measure tokens per solved task", with data showing extra tools cost turns and tokens at equal accuracy ([[2026-12-07 I Deleted 90 Percent of My Harness]]). Inference: Liu's work spans signed-in apps on a personal computer, Schmid's tasks run in a sandbox. See [[Bash Is All You Need#Open Questions]].
- Same practice, other OpenAI voices: [[Peter Steinberger]] runs a long-running manager thread kept alive by server-side compaction, and Paul Solt's pinned Chief of Staff runs every 10 minutes ([[2026-07-09 The Golden Age of AI Engineering]]); neither measures compaction loss either.
- Companion talk: [[Charlie Guo]] and [[Gabriel Chua]]'s workshop the day before covers the same app ([[2026-10-06 Cooking with Codex]]). Their recap slide sends signed-in browser state to the Chrome extension, while Liu's slide gives it to computer use; see [[Computer Use#Open Questions]].
