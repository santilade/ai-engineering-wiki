---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-10-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-16-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-17-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-29-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-32-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-33-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-37-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-43-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-44-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-46-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-56-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-57-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-06-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-07-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-18-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-30-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-32-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-33-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-34-10.jpg]]"]
related: ["[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Sandcastle]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Claude Code]]", "[[Steve Yegge]]", "[[Grilling]]", "[[Spec-Driven Development]]", "[[Tracer Bullets]]", "[[Deep Modules]]", "[[Phase Boundaries]]", "[[Context Rot]]", "[[Context Compaction]]", "[[Ralph Loop]]", "[[Human-in-the-Loop]]", "[[Test-Driven Development]]", "[[Feedback Loops]]", "[[Code Review Agents]]", "[[Progressive Disclosure]]", "[[Agent Instruction Files]]", "[[Prototyping]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Worktree Isolation]]", "[[Agent Sandboxing]]", "[[Definition of Done]]", "[[AI Slop]]", "[[Multimodal Code Review]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[Taste]]", "[[2026-10-18 Stop Telling Agents How]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Long Context]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-skills, planning, workshop]
aliases: [Full Walkthrough Workflow for AI Coding, Matt Pocock AI Engineer Workshop, Pocock Workshop April 2026]
---

A hands-on workshop of about 1 h 36 min by [[Matt Pocock]] at AI Engineer Europe (posted 24 Apr 2026 by the AI Engineer channel; the on-screen clock shows the demo on 8 Apr 2026). He walks one feature from a client's Slack message to committed code: grill the idea, write a PRD as the "destination", slice it into a Kanban board of tracer-bullet issues, let an AFK agent implement them with TDD in a Ralph-style loop, then QA by hand. His thesis is that software-engineering fundamentals that work with humans also work with AI, and that the two constraints to design around are the smart/dumb zone and the agent's Memento-like amnesia ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). Video: https://www.youtube.com/watch?v=-QFHIoCo-Ko

Apart from his 18-minute [[2026-04-23 Software Fundamentals Matter More Than Ever|talk at the same conference the day before]], which covers the same thesis in short (and adds the ubiquitous-language skill and "outrunning your headlights"), this is the earliest Pocock source in the wiki. It shows his workflow about seven months before the [[2026-11-27 Matt Pocock Skills Repository|skills repository snapshot]], with older skill names (`grill-me`, `write-a-prd`, `prd-to-issues`, `tdd`, `improve-codebase-architecture`) and some numbers that the repository later changed.

## Key Points

### Two constraints of LLMs

- **Smart zone and dumb zone**, an idea he credits to [[Dex Horthy]] of [[HumanLayer]]: a fresh conversation is where the model does its best work, because "the attention relationships are the least strained". Each added token adds attention relationships the way each team added to a football league adds matches, so the cost grows quadratically (03:12–03:40) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). [Check at the source](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=192s).
- Where the dumb zone starts: "around 40%", or "around 100K is kind of my new marker", whether the window is 1 million or 200K tokens (04:02). The diagram reads "LLMs have a smart zone (the early part of the context window) and a dumb zone (the later part)", with "40%?" over the split (frame 00:37:44) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Phase Boundaries]] and [[Context Rot]].
- So tasks must be sized to stay in the smart zone: "Don't bite off more than you can chew", old advice from Martin Fowler's *Refactoring* and *The Pragmatic Programmer* (04:20–04:46) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- On the 1M-token window: "They shipped a lot more dumb zone to you". It helps retrieval over very large inputs but "less good for coding"; he puts the smart zone at about 100k "at the moment", and expects it to grow (37:24–38:16) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- **The Memento constraint**: LLMs "just continually forget". Every session goes through the same stages: system prompt (always in context; keep it "tiny", since people who put 250K tokens there go "straight into the dumb zone"), exploration, implementation, testing with feedback loops. Clearing goes back to the system prompt (07:14–08:46) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- A token-count status line is "essential information on every coding session", so you know how close you are to the dumb zone; he points to an article on AI Hero for the setup (09:16–09:47) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- He dislikes compacting: it turns the session into a written history, and the sediment builds up. He prefers to clear, because the cleared state "is always the same every time you do it", and optimizes for that (10:15–10:51) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Context Compaction]].

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-37-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-10-26.jpg]]

### From multi-phase plans to a loop to a board

- Until December 2025 he used multi-phase plans: split a large task into phases, each done in the smart zone with a cleared context. The diagram: "HITL Multi-Phase Plans: Multi-phase plans split the task into lots of small tasks, clearing the context each time" (05:41–06:04; frame 00:29:00) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- "Any developer worth their salt will look at this and go, this is a loop": phase N instead of phases one to four. That is the [[Ralph Loop]]: write a PRD for the end of the journey and tell the agent to make a small change that gets closer. "Ralph works okay, but I prefer a little bit more structure" (06:04–07:14) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The structure he prefers is a Kanban board: tickets with blocking relationships, which form a directed acyclic graph. Independent tickets can be grabbed by parallel agents; a numbered sequential plan "can really only be picked up by one agent" (40:01, 49:25–51:38) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Orchestration Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-29-00.jpg]]

### The workflow

- The overview diagram (frame 01:34:10): **Idea** ("Have some kind of idea for an app, feature or refactor"); **Research** (optional: "If execution would involve difficult 'explore' phases, create a research.md asset to cache them"); **Prototype** (optional: "Hash out ideas in code to get early feedback. Provide assets that can later be used in the implementation"); **PRD** ("Create a markdown file to describe the destination, with user stories and implementation notes"); **Kanban** ("Turn the PRD into individual tickets with blocking relationships"); **Implementation** ("In a loop, run a coding agent to execute all of the tickets on the kanban board"); **QA / Code Review** ("Create a QA plan for a human to QA the completed work") ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- Everything up to the Kanban board is human-reviewed; at implementation "the human leaves the loop". "This is the day shift for the human", planning and queuing work; then "we kick it over to the night shift" and the AI works AFK (52:37–53:30) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Human-in-the-Loop]].
- Two kinds of task in the AI age: human-in-the-loop and AFK. "Implementation, as we'll see, can be turned into an AFK task. But planning, this alignment phase, has to be human in the loop" (26:28–26:54) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- In a team, everything up to the PRD is team work: grilling questions you cannot answer go to colleagues or domain experts, prototypes give them something to "fiddle with", research may pick a third-party service, and the loop bounces between phases until the destination is clear; only then the Kanban implementation starts (01:01:00–01:01:57) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- QA feeds the board: QA creates more issues, even while implementation runs, and the board takes new blocking issues "infinitely". When the work is good, share it with the team for a full review (01:34:36–01:35:01) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- "Of course all of this can be customized by you. This is just something that I have found works" (01:35:01) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-34-10.jpg]]

### Phase 1: grilling, against "specs to code"

- The exercise: a Slack message from "Sarah Chen" asking for gamification (points, levels or ranks, streaks, quizzes, no leaderboards, private to each student) in Cadence, a course platform (frame 00:16:16). The repo's skills sit in `.agents/skills/`: grill-me, better-sqlite3-rebuild, improve-codebase-architecture, write-a-prd, prd-to-issues (and tdd) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- He argues against the "specs to code" movement: write a document, turn it into code with AI, and when the code is wrong, edit the spec, not the code. "This is kind of like vibe coding by another name ... I tried this. I really tried it. And it sucks", because "the code is your battleground" (12:45–13:47) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Spec-Driven Development]].
- The grill-me skill text shown on screen: "Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the decision tree resolving dependencies one by one. For each question provide your recommended answer. Ask the questions one at a time" (16:16) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Grilling]].
- Why: plan mode "would really eagerly try to produce a plan". He names the missing thing with Frederick P. Brooks's "design concept" from *The Design of Design*, the idea shared by all participants: "I didn't need a plan, I needed to be on the same wavelength as the AI" (16:45–17:18) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- "This is virtually how I start every piece of work with AI": clear the context, invoke `/grill-me` with the brief (15:41–16:08) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The agent first explored the codebase with an explore subagent that used 93.7k tokens on Opus, while the main session's count barely rose: a subagent is a delegation to an LLM with an isolated context window that reports a summary back (17:47–18:18) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Multi-Agent Systems]].
- The questions come with a recommendation, and "often ... the AI's recommendations are really good". The example questions: the points economy (recommendation: two point sources; he skips video-watch events as "noisy and gameable"), whether points are retroactive ("a really nasty question" that neither he nor the client had considered), level curve, streaks, where the UI lives (18:44–23:13) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- Sessions can run 40, 80 or 100 questions, "literally you're sat there for an hour". The resulting conversation history is "an asset of the design concept". A meeting transcript with a domain expert can also be fed into a grilling session to grill the assumptions you did not have (20:59–21:34) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- He usually dictates his answers rather than types them (19:12) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- Who should be grilled: pair programming with AI adds "a third person in the room who will relentlessly quiz you". For product questions it should be you, the domain expert and the AI; for implementation, you, a fellow developer and the AI; for crucial decisions "you actually need a lot of humans", "like a kind of mob programming with AI" (25:08–26:01) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- Too many questions? "You can tune them": if the agent hammers you, change the skill to pull back or add stop points (47:26) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- He does not use Claude Code's AskUserQuestion UI for grilling: "very pleasing when you first encounter it", but "broken in a ton of different ways" (27:31–28:24) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- His demo session ended at 25k tokens, "and loads of that stuff is gold"; it went straight into the PRD without clearing (29:53–30:20) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-16-16.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-17-50.jpg]]

### Own your planning stack

- Asked about Spec Kit, OpenSpec or Taskmaster instead of grill-me: when "there's no clear winner ... you need to own as much of your planning stack as you possibly can". Students who overuse someone else's stack lack "observability over the whole thing" and conclude "this sucks"; with control you at least know how to fix it. "Even though I'm sort of giving you a stack basically, I believe in inversion of control" (23:13–24:32) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- On Steve Yegge's Beads (Inference: "the BEADS framework from Steve"): "another way to manage Kanban boards and issues"; he has not tried it (01:25:07) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- On Claude Code: "democracy is the worst way to run a country apart from all the other ways ... That's how I feel about Claude Code"; the method works with any harness (27:57, 36:17) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

### Phase 2: the PRD as destination document

- Two documents are needed: one for the destination (what it looks like in user stories, a definition of done) and one for the journey (how it splits) (29:00–29:53) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The PRD's shape "sort of doesn't matter", use your company's; "All we're really doing is summarizing the design concept that we have so far" (30:45) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- `write-a-prd`: ask for a long description of the problem, explore the repo, interview the user relentlessly, then fill a template: problem statement, solution, a long numbered list of user stories ("As an <actor>, I want a <feature>, so that <benefit>"), implementation decisions (modules to build or modify and their interfaces, technical clarifications, architectural decisions, schema changes, API contracts) and testing decisions; "Do NOT include specific file paths or code snippets" (31:10–32:35; frames 00:32:08, 00:33:26) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The skill proposes the modules to modify before writing, because "this is not specs to code ... We actually keep the code in mind throughout the whole process". In the demo it recommended tests only for the gamification service, "the only deep module with meaningful logic" (32:35–33:54) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- An out-of-scope section at the bottom records what was decided against, "very important for giving a definition of done" (58:14–58:41) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Definition of Done]].
- He does not read the PRD: with a shared design concept, reading it would only test "the LLM's ability to summarize", and LLMs are good at that (35:06–35:50). Nor does he optimize it with a deep-think model: "the journey is really just sort of a hint", and the work belongs in QA (01:26:36–01:27:31) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- He dropped his earlier tip "sacrifice grammar for the sake of concision" (in CLAUDE.md, for readable plans): once he stopped reading plans, they no longer needed to be concise (47:55–49:00) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). He says he "really [doesn't] use [CLAUDE.md] very much" (48:15). See [[Agent Instruction Files]].
- In his own work the PRDs and issues are GitHub issues; his `course-video-manager` repo, used to record about a thousand videos, had 744 closed issues (33:54–34:40; frame 00:34:14) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- After implementation he deletes PRDs rather than keep them in the repo, because of "doc rot": a month later the agent finds the old PRD and trusts it, though names, file structure and even requirements have changed. On GitHub he closes the issue, which the agent can still fetch but is visibly done (01:23:28–01:25:07) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-32-08.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-33-26.jpg]]

### Phase 3: tracer bullets into a Kanban board

- Reviewing the proposed issues is "really cheap to do" and catches problems at once, so he stays in the loop here (41:07–41:37) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The technique is tracer bullets, "from the Pragmatic Programmer". "AI loves to code horizontally", layer by layer (database, then API, then front end), so it gets no feedback on the integrated system until the last phase. Thin vertical slices across all layers give feedback during phase one (41:37–43:50) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Tracer Bullets]].
- The image: an anti-aircraft gunner at night cannot see where normal bullets go; tracer rounds glow, so "every sixth bullet or something you actually see a line in the sky", and "without that the AI is kind of coding blind" (44:34–44:59) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). The diagram: "Use Tracer Bullets: The tracer bullets approach encourages vertical slices. Integrate early. Seek feedback often." (frame 00:43:50).
- `prd-to-issues` on screen: "Break the PRD into **tracer bullet** issues. Each issue is a thin vertical slice that cuts through ALL integration layers end-to-end, NOT a horizontal slice of one layer." "Slices may be 'HITL' or 'AFK' ... Prefer AFK over HITL where possible." Vertical-slice rules: each slice delivers "a narrow but COMPLETE path through every layer (schema, API, UI, tests)", is "demoable or verifiable on its own", and "Prefer many thin slices over few thick ones" (frame 00:44:34) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- Even with that skill the agent proposed the gamification service alone as the first issue, which he called horizontal; he wants schema changes, a new service and a minimal front-end view in the first slice. He replied only "The first slice is too horizontal", and it proposed "award points for lesson completion visible on dashboard": "a beautiful vertical slice" (45:33–46:35; frame 00:46:10) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- Old books are "an absolute gold mine if you want to throw that into prompts", because they already put good software practice into English (46:10–46:35) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The demo board: schema plus gamification service (blocked by nothing, type AFK), streak tracking, wiring points and streaks into lesson and quiz completion (blocked by 1 and 2), retroactive backfill (blocked by 1), and a dashboard stats card blocked by all (40:42–41:07) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-43-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-44-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-46-10.jpg]]

### Phase 4: the AFK implementer (Ralph)

- `once.sh` is a bash script: cat all issue markdown files into a variable, take the last five commits, load the prompt, and run Claude Code with `--permission-mode acceptEdits`. Running it once is the human-in-the-loop version; "running this again and again is essential", to watch what the agent does and tune the prompt. The AFK version loops and runs in a Docker sandbox (54:06–56:03) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Ralph Loop]].
- The prompt (`ralph/prompt.md`, frames 00:56:12, 00:57:26): issues are provided at the start of context; "You will work on the AFK issues only, not the HITL ones"; review the last few commits; "If all AFK tasks are complete, output <promise>NO MORE TASKS</promise>". Task selection in priority order: critical bugfixes, development infrastructure ("Getting development infrastructure like tests and types and dev scripts ready is an important precursor to building features"), tracer bullets for new features, polish and quick wins, refactors. Then explore the repo, "Use /tdd to complete the task", run the feedback loops (`npm run test`, `npm run typecheck`) before committing, and commit with key decisions, files changed, and blockers or notes for the next iteration ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- In the demo the agent picked issue 02 itself, wrote a migration, worked red-green, hit one type error and fixed it, and ended with a commit and a summary; the repo then had 284 tests (01:05:05, 01:08:57–01:10:44) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- He considers the sequential loop a way to "get your feet wet"; parallel runs come with [[Sandcastle]] (56:38–57:03) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-56-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/00-57-26.jpg]]

### TDD and feedback loops

- "TDD I found is absolutely essential for getting the most out of agents": the tdd skill teaches red-green-refactor, writing one failing test first, then the implementation that passes (01:06:48–01:07:28; frame 01:07:28) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Test-Driven Development]].
- Agents write bad tests because they work in layers, the whole implementation and then the whole test layer, and "tend to try to cheat at the tests"; test first makes cheating "a lot harder" because the code is instrumented before it is written. "It's so good that I sort of warped my whole technique around getting TDD to work better" (01:07:58–01:08:23) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- "Without this, AI is totally coding blind ... If your code base doesn't have feedback loops, you're never ever ever going to get decent ... output out of AI." The quality of the feedback loops "is the ceiling" on how well the AI can code; bad output often means improving the loops (01:09:51–01:10:17) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Feedback Loops]].
- Front end is hard to test this way; the demo only tests the service (01:10:44) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-07-28.jpg]]

### Review and QA

- Automated review belongs in implementation: "tokens are pretty cheap and AI is actually really good at reviewing stuff", and a self-review catches "a ton of different bugs". But review in the same session runs in the dumb zone, making "the reviewer ... dumber than the thing that actually implemented it"; clear the context so the review runs in the smart zone (01:05:30–01:06:21; frame 01:06:20) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Code Review Agents]].
- For his own code review he reads the tests first, to check they test reasonable things, then the code (01:11:13) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- More code review is unavoidable: if implementation is the only AFK part, humans still QA and review, and a loop that implements four issues at once clashes with small, self-contained PRs. "I don't honestly know what the answer to this yet ... we just need to be ready to be doing more code review" (59:10–01:00:03) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- Manual QA is "how I then impose ... my taste". Teams that try to automate every step (the idea, research, prototype, QA) "end up with apps that I feel just lack taste and are bad": "without that, you just end up with slop" (01:12:30–01:13:37) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[AI Slop]].
- In the demo QA found a missing `point_events` table (a migration not run), which he would feed back as work (01:11:34–01:12:30) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- "Why not AI QA everything?" You can, and should have an automated review step, but human QA stays (01:04:36–01:05:30) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-06-20.jpg]]

### Front end and prototypes

- Front end "is really sensitive to human eyes" and multimodal; with tools such as agent-browser (Inference) or Playwright MCP the agent can look at screens, but "it's not very good at that yet and it can't create a nice front end in a mature code base" (01:02:23–01:03:16) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- What works: ask for three prototypes "that I can click between in a throwaway route", pick one, and feed that asset back into the grilling session. A prototype needs no PRD: "it's messy. It's supposed to give you feedback earlier" (01:02:23–01:03:43) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Prototyping]].

### Deep modules and codebase design

- "Bad code bases make bad agents. If you have a garbage code base, you're going to get garbage out of the agent", so understanding code deeply still makes you a better developer (36:27–36:56) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- After John Ousterhout's *A Philosophy of Software Design*: many small shallow modules with tangled dependencies are hard for the AI to navigate and hard to test (where do the test boundaries go? mock the neighbours?). Bad AI tests mostly wrap each tiny function in its own boundary and miss how modules call each other. Deep modules, a small simple interface over a lot of functionality, take one big test boundary that "catch[es] a lot of good stuff" (01:14:03–01:17:40) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Deep Modules]].
- "Unaided ... it's going to produce a code base that looks like this", the shallow one, so the PRD names the modules: the demo PRD lists the gamification service as "new, deep module" with its interface (`awardPointsForLesson`, `awardPointsForQuiz`, `getUserStats`, `updateStreak`, `backfillPoints`) and the progress service, lesson route and dashboard route as thin wiring; he keeps "that module map in my mind at all times" (01:17:40–01:18:45; frame 01:18:30) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The audience agreed they work harder than ever and know their codebase less well. His answer: "design the interface for these modules, but then delegate the implementation". Modules become "gray boxes": know their shape and behaviour, not every line inside, which keeps "my sense of the code base while preserving my sanity" (01:19:11–01:20:50) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- The `improve-codebase-architecture` skill scans the codebase for places to deepen modules. On the demo repo it returned "deepening candidates": a quiz-scoring plus gamification cluster (with why they are coupled, a dependency category "local-substitutable (SQLite with in-memory test DB)", and the gap that the quiz scoring service has zero tests) and reordering logic extraction (01:21:20, 01:33:04; frame 01:33:04) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- In course-video-manager it found a way, through a discriminated union, to wrap the browser video editor from front end to back end in one module testable from the outside, so the AI "could see the entire flow, could act on the entire flow, and test on the entire flow": "night and day". "If you take one thing away from today, just try running this skill on your repo" (01:22:10–01:23:01) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-18-30.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-33-04.jpg]]

### Coding standards: push and pull

- Push is instructions sent every time (anything in CLAUDE.md, "talk like a pirate"); pull is information the agent may fetch when it wants, like a skill with a description header (01:28:10–01:28:38) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Progressive Disclosure]].
- His rule: the implementer gets coding standards by pull, to answer its own questions; the automated reviewer gets them by push, so it has both the code and the standards to compare (01:28:38–01:29:42, 01:32:11–01:32:30) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

### Sandcastle: parallel AFK loops

- [[Sandcastle]], which he built in "maybe a week or so" because he was unhappy with the options for running agents AFK, is a TypeScript library for these loops: a run function creates a git worktree, sandboxes it in a Docker container and runs a prompt inside; the worktree is a git branch to merge later (01:29:42–01:30:45) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- `.sandcastle/main.ts` in course-video-manager (frames 01:30:50, 01:32:30): an iteration loop (`MAX_ITERATIONS = 10`); a Planner (`claude-opus-4-6`, `plan-prompt.md`, no worktree) that reads the backlog and picks issues to run in parallel, returned in `<plan>` tags; for each issue a sandbox runs an implementer (`implement-prompt.md` with issue number, title and branch); if it made commits, a Reviewer (`claude-opus-4-6`, `review-prompt.md`) runs; then a merger agent merges the branches and fixes type and test failures (01:30:51–01:32:11) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- He uses Sonnet for implementation and Opus for review, "cuz I consider reviewing ... I need the smarts then"; this has been his flow "for quite a while now for working on most projects" (01:32:11–01:32:30) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]). See [[Orchestration Engineering]], [[Worktree Isolation]], [[Agent Sandboxing]].

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-30-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-32-30.jpg]]

### Closing advice

- "This is not a spec to code compiler": keep the shape of the codebase in mind throughout, align hard in the grilling session, do not over-index on the PRD, turn it into parallelizable issues, then "QA and code review the hell out of it" (01:34:10–01:34:36) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).
- "If you take one thing away from this session": buy the old books (01:35:31) ([[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]).

## Entities

- [[Matt Pocock]]: speaker; teacher ("I suppose now I teach AI"); his keynote the next day covered the same thesis.
- [[Matt Pocock Skills]]: the workshop repo's skills are an early form of the library.
- [[Sandcastle]]: his TypeScript library for parallel AFK loops.
- [[Dex Horthy]] and [[HumanLayer]]: credited with the smart zone and dumb zone.
- [[Claude Code]]: the harness in the demo, which he uses without much love.
- [[Steve Yegge]]: Beads, mentioned in Q&A.
- Mentioned in passing: Frederick P. Brooks (*The Design of Design*), John Ousterhout (*A Philosophy of Software Design*), Martin Fowler (*Refactoring*), *The Pragmatic Programmer*, Spec Kit, OpenSpec, Taskmaster, Playwright MCP, Slido, tldraw (his diagrams).

## Concepts

- [[Phase Boundaries]] and [[Context Rot]]: the smart zone and dumb zone.
- [[Context Compaction]]: he prefers clearing to compacting.
- [[Grilling]]: the grill-me skill and the design concept.
- [[Spec-Driven Development]]: his case against "specs to code", the PRD as destination, doc rot.
- [[Tracer Bullets]]: vertical slices on a Kanban board.
- [[Human-in-the-Loop]]: HITL vs AFK tasks, day shift and night shift, QA as taste.
- [[Ralph Loop]]: once.sh and the AFK prompt.
- [[Test-Driven Development]] and [[Feedback Loops]].
- [[Code Review Agents]]: review in a fresh context, Opus for review, standards pushed to the reviewer.
- [[Deep Modules]]: gray boxes and improve-codebase-architecture.
- [[Progressive Disclosure]] and [[Agent Instruction Files]]: push vs pull.
- [[Prototyping]] and [[Multimodal Code Review]]: three throwaway front-end prototypes, since agents still judge screens poorly.
- [[Orchestration Engineering]], [[Multi-Agent Systems]], [[Worktree Isolation]], [[Agent Sandboxing]]: Sandcastle's planner, implementers, reviewer and merger.
- [[Definition of Done]]: the PRD's out-of-scope section.
- [[AI Slop]]: what full automation produces without human QA.

## Notable Quotes

- "Software engineering fundamentals, the stuff that's really crucial to working with humans, also works super well with AI." (01:07)
- "I tried this. I really tried it. And it sucks. It doesn't work. Because you need to keep a handle on the code ... because the code is your battleground." (13:20)
- "I didn't need a plan, I needed to be on the same wavelength as the AI." (17:18)
- "They shipped a lot more dumb zone to you." (37:44)
- "AI loves to code horizontally." (42:38)
- "This is the day shift for the human ... And then once we kick it over to the night shift, the AI can just work AFK." (53:03)
- "The quality of your feedback loops influences how good your AI can code ... That is the ceiling." (01:10:17)
- "Without that, you just end up with slop. And we are not producing slop here." (01:13:12)
- "Design the interface for these modules, but then delegate the implementation." (01:20:08)

## Transcript Corrections

- 03:12 "Dex Hardy" → "Dex Horthy" (wiki page, context: "runs a company called Human Layer")
- 03:12 "Human Layer" → "HumanLayer" (wiki page)
- 07:46 "TL draw" → "tldraw" (VOCABULARY.md; frame shows "Made with tldraw")
- 23:13 "Open Spec" → "OpenSpec" (wiki page)
- 27:57 "ask user questions UI", "ask user question tool" → "AskUserQuestion" tool (wiki page Grilling, context)
- 41:37 and later "traceable bullets", "trace bullets" → "tracer bullets" (frames 00:43:50 and 00:44:34)
- 54:41 "permission mode accept edits" → `--permission-mode acceptEdits` (context, Claude Code flag)
- 01:07:58 "NPX V test" → "npx vitest" (frame 01:07:28 shows vitest)
- 01:14:03 "The Philosophy of Software Design" → "A Philosophy of Software Design" (wiki page Matt Pocock)
- 01:25:07 "BEADS framework from Steve" → Beads by Steve Yegge (Inference: context only)
- 01:33:04 "SQL light" → "SQLite" (frame 01:33:04)
- 01:02:48 "agent browser" → agent-browser (Inference: context only; could be a generic phrase)
- 33:54 "course video manager" → "course-video-manager" (frame 00:34:14)
- 13:47 "cadence" → "Cadence" (frame 00:16:16)

## Open Questions

- Smart zone size: about 100k tokens here (April 2026), about 150k in the 2026-11-27 skills repository ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: Pocock raised his estimate as models improved, as he says he expects here; the two are seven months apart.
- Grilling format: the skill text here says "Ask the questions one at a time"; the 2026-11-27 repository asks the whole frontier in numbered rounds ([[2026-11-27 Matt Pocock Skills Repository]]). This supports the inference on [[Grilling]] that the one-at-a-time description is an earlier version.
- Refactor in TDD: here the tdd skill is described as red-green-refactor; the later repository's `tdd` moves refactoring to review ([[2026-11-27 Matt Pocock Skills Repository]]).
- Which model runs the implementer? He says Sonnet; the visible part of `main.ts` shows `claude-opus-4-6` for the planner and reviewer, and the implementer's model is off screen.
- The video description's chapter titles ("Phase 7: Deployment & Monitoring", "Phase 6: Human-in-the-Loop Review") do not match the content at those times (deep modules, automated review); they look auto-generated. This page follows the content.
- Off-topic in Q&A (not compiled): whether PMs and other non-developers should vibe-code (he left it unanswered), the convergence of PM and developer roles ("I'm not a pundit"), and whether to squash database migrations (no answer).
- Grill-me wording: the on-screen skill text here says "decision tree"; in the talk the day before he says "design tree" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). See [[Grilling#Open Questions]].
