---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-03-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-03-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-04-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-04-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-05-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-06-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-06-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-07-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-10-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-11-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-12-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-14-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-15-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-16-00.jpg]]"]
related: ["[[Maggie Appleton]]", "[[GitHub Ace]]", "[[Concurrent Delivery]]", "[[Theory of Constraints]]", "[[Spec-Driven Development]]", "[[Context Engineering]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Worktree Isolation]]", "[[Cognitive Debt]]", "[[Taste]]", "[[AI Slop]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Patrick Debois]]", "[[Geoffrey Litt]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, multiplayer, collaboration, agent-sandboxing]
aliases: [One Developer Two Dozen Agents Zero Alignment, Collaborative AI Engineering Maggie Appleton, Maggie Appleton Ace Talk]
---

A 17-minute talk by [[Maggie Appleton]] (staff research engineer at GitHub Next, GitHub's labs team) at AI Engineer Europe 2026 (posted 26 April 2026), "One developer, two dozen agents, zero alignment". Her case: coding agents are single-player tools that scale one person, but software is a team sport, and once implementation is cheap the bottleneck is agreeing on what to build. She demos [[GitHub Ace]], a multiplayer research prototype where teammates and a coding agent share chat sessions, a cloud microVM per session, collaboratively edited plans and an agent-written team summary ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). Video: https://www.youtube.com/watch?v=ClWD8OEYgp8

## Key Points

### Single-player tools, team-sport software

- The popular picture of peak productivity is "a wall of terminal-based coding agents all running in parallel on one person's machine", which she calls "the one man, two dozen [Claudes] theory of the future": one person with a fleet of agents doing the work of a team (00:34–01:08) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- Its flaw: it assumes software is made by one person. "All of these tools are single-player interfaces" that scale the individual, but software "is a team sport and everyone building it needs to agree on what they're building and why". Believing individual output makes great software is "nine women make a baby in one month logic"; more individual output makes communication and coordination problems worse ([01:16](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=76s)) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- "Implementation is rapidly becoming a solved problem": code is fast, cheaper and better. "The hard question is no longer how to build it, it's should we build it? Agreeing on what to build is the new bottleneck" (slide: "wait, alignment is the bottleneck?"). "When production is cheap, opportunity cost becomes the real cost" ([01:53](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=113s)–02:20) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). See [[Theory of Constraints]].
- Alignment always was a bottleneck, "but agents have made the cost of not being aligned as a team much, much higher" (02:34) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

### Coordination tools from another era

- GitHub, Slack, Jira and Linear "are not designed for the agentic development world"; we funnel agent output into platforms built for an older way of working. Speaking as a GitHub employee: "There are very few people internally who believe that the PR and the issue are the future of software development" ([02:44](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=164s)) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-03-18.jpg]]

- The old process (slide: plan, build, review on a timeline, with chat threads and issues during planning and PRs at review) was slow enough for alignment touchpoints all along it: Slack and Zoom discussion, comments on issues and draft PRs, advice from seniors, course correction. By merge, the whole team had seen the work (03:18–03:44) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-03-58.jpg]]

- Now the implementation window has collapsed (slide: planning and build squeezed into a few dots, review stretched out). Because building is cheap "we think we don't need to plan as much", so the early touchpoints disappear, while "the review time for generated code [has] actually increased": more alignment points, "but they're actually on the wrong side of the implementation" (03:44–04:14) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- An issue becomes an agent's PR in a couple of minutes, "so cheap that we don't properly stop to think before we prompt it". Coding agents' plan mode is local and "completely unshared with other people" (slide: "local, unshared plans"), so the team never weighs in on the plan. All alignment lands on the PR, after implementation, "when it's too late", which PRs were never designed for ([04:14](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=254s)–04:54) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). See [[Spec-Driven Development]].

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-04-54.jpg]]

- Two costs (slide): **wasted work**, "building the wrong thing" (features nobody asked for; critical feedback after you finish, so the work gets tossed), and **coordination debt**, "cleanup cost of unaligned efforts" (hairy merge conflicts from agents touching the same files, two developers duplicating a task, and "giant stacks of PRs to review that nobody has any context for") (05:06–05:32) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-05-32.jpg]]

### Align before the agents start

- "We need tools that help everyone on the team align before the agents start working, not after", and alignment must run constantly alongside implementation: "Planning and building are no longer separate phases, they are now a cycle" (slide: plan, build, plan, build, plan, build). Future tools should put planning, context gathering, decision-making and development "underneath one roof" ([05:38](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=338s)) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-06-00.jpg]]

- Most of the context needed to build the right thing "is not in the code base. It's in people's heads" (slide: business context and financial resources, political dynamics, product vision, user research insights; she adds the organisation's history). "The agents can never discover this context on their own", so humans need a way to share it "early and naturally without adding process and overhead" ([06:01](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=361s)–06:42) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). See [[Context Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-06-20.jpg]]

### The Ace demo

- [[GitHub Ace]] ("Agent Collaboration Environment") is a GitHub Next research prototype, "not a primetime product yet", about to enter a technical preview with a few thousand people (06:46–07:08) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- It "looks a bit like Slack, GitHub, Copilot, and a bunch of cloud computers had a baby". Sessions (left sidebar: "My Sessions", "Other People's Sessions") are multiplayer chats like Slack channels, with teammates and coding agents in them; tabs for Chat, Plan and Terminal (07:08, screen) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- Each session "is also backed by a micro VM", a sandboxed cloud computer on its own Git branch, so parallel tasks are isolated and you switch between them instantly. To get a teammate's view "nobody has to stash their Git changes and like pull down a new branch or like wrestle with local [worktrees]": you open their session, including their whole prompting history with the agent ([07:36](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=456s)–08:07) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). See [[Agent Sandboxing]], [[Worktree Isolation]].

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-07-08.jpg]]

- Demo project: "Calm HN", a calmer Hacker News showing top stories from the last three months. She runs `bun install` and `bun dev` in the session terminal, a live preview opens, the agent recolours the theme, makes an automatic commit and shows diffs, "all kind of standard things you would expect" (08:07–08:42) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- A summary block (top right) tracks the latest changes in a session from anyone, so you can move between many parallel sessions "and always stay oriented" (09:02) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- Teammates join: because everyone works on the same cloud computer they all see the same preview, run terminal commands and see shared output; "No one is going to say this doesn't work on my machine". A teammate then prompts the agent himself ("@ace let's add a teal theme too") in a session she started: "this is truly multiplayer". The agent reads the whole conversation as input, so people can discuss first "and just say at Ace, do it" (09:28–10:18) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-10-04.jpg]]

- The chat interface brings in everyone who creates software, "not just developers, but designers and PMs and customer support people". Why not Slack? "Slack is never going to become a fully featured software development tool unless they sincerely pivot"; diffs and terminal commands are "not Slack's business". Ace is built for software development but "much more welcoming to other team members than your terminal" ([10:18](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=618s)–11:02) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- The PR is created from inside Ace and is "backwards compatible": a normal GitHub PR whose description links back to the Ace session (screen: "Created by GitHub Ace · View Session"), so only part of a team needs to use Ace (11:02–11:35) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-11-22.jpg]]

- Hand edits: the project opens in VS Code with real-time multiplayer editing, since everyone is on the same microVM ("agents are [bad] at CSS. They never do what I want"). She can close her laptop and the session keeps running; teammates keep prompting. A mobile interface is in progress, and the architecture means "I don't need to go buy a Mac Mini to keep things available. I just talk to my always-on agent in the cloud" ([11:35](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=695s)–12:14) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). See [[Sandbox Persistence]].
- Shared plans: for bigger features the agent writes a plan, and the team opens it together with live cursors and edits it collaboratively ("if it's any good at all, if it achieves our intent"); one teammate suggests a dropdown instead of a segmented control, another updates the requirements, then "at Ace, do this" in the chat ([12:14](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=734s)–13:07) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-12-40.jpg]]

### Proactive agents and social context

- Because planning and discussion that would happen in Slack, GitHub or Linear now happen in Ace sessions, Ace has rich context on work underway. Its dashboard greets her on Monday ("Ready to refine those focused hooks?") with what she left unfinished, one click to reopen the session for her unmerged PR, and her recently completed PRs and issues (13:08–13:52) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).
- A "Team pulse" panel summarises what each co-worker did in the last days (with PR numbers), next to a raw activity feed; she finds the summaries more useful. Co-workers "are now shipping five features a day instead of half of one", so keeping up is one of agentic development's biggest challenges ([13:52](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=832s)–14:06) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). See [[Cognitive Debt]].

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-14-02.jpg]]

- The dashboard is "our first pass at trying to make agents proactive". If all conversations around code are available to agents, they get "a social information fabric" and can orient you every morning, notify you of decisions, or pull you into a conversation when someone is about to extend a feature you built. The result is "no longer a bunch of solo disconnected terminal instances" but "a living, intelligent environment where everyone shares the same workspace and context" (14:06–15:02) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

### Reclaiming time for quality

- Everyone has shipped software they are not proud of because implementation took the time that user research, design details and architecture thinking needed. Agents give that time back (slide: the bar for "implementation" shrinks and "design, planning, quality" takes its place). The opportunity is not "a giant pile of the same crappy software" faster, but better software through more rigorous critical thinking and alignment in planning, more exploration and research ([15:02](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=902s)–16:01) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-15-28.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a/00-16-00.jpg]]

- "Quality is the new differentiator" (slide): craftsmanship sets you apart "from vibe-coded slop", but craft costs time and energy, so "you need to do fewer things better, which requires lots of strong alignment". "It's very easy to prompt your way to the wrong thing." Agentic tools should help teams "build a few exceptional things rather than a thousand crappy ones" ([16:01](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=961s)–16:55) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]). See [[Taste]], [[AI Slop]].
- Early access was promised "within a couple months at the very latest" via a form taking your GitHub username; more at githubnext.com and maggieappleton.com (17:03) ([[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]).

## Entities

- [[Maggie Appleton]] (speaker), [[GitHub Ace]] (the prototype demoed).
- Passing mentions: GitHub Next (her team, "more experimental, risky bets"), GitHub, Slack, Jira, Linear, Copilot, VS Code, Bun, Opus 4.6 and Sonnet 4.5 (models in the picker), teammates shown on screen as idan, iamnbutler, davidslater and terkelg.

## Concepts

- [[Theory of Constraints]] (alignment as the new bottleneck), [[Concurrent Delivery]] (the multiplayer level), [[Spec-Driven Development]] (shared plans against local plan mode), [[Context Engineering]] (context that lives in people's heads), [[Agent Sandboxing]] and [[Sandbox Persistence]] (a cloud microVM per session that outlives the laptop), [[Worktree Isolation]] (what the per-session VM replaces), [[Cognitive Debt]] (keeping up with teammates' agent output), [[Taste]] and [[AI Slop]] (quality as the differentiator).
- Related talk: [[Geoffrey Litt]]'s "shared spaces" for team understanding ([[2026-07-10 Understanding Is the New Bottleneck]]); [[Patrick Debois]]'s multiplayer factories ([[2026-12-14 Multiplayer Software Factories]]).

## Notable Quotes

- "All of these tools are single-player interfaces and they focus on scaling up the work of the individual." (01:16)
- "Agreeing on what to build is the new bottleneck." (01:53)
- "When production is cheap, opportunity cost becomes the real cost." (02:20)
- "There are very few people internally who believe that the PR and the issue are the future of software development." (02:44)
- "Planning and building are no longer separate phases, they are now a cycle." (05:38)
- "Most of the context that you need for alignment and to build the right thing is not in the code base. It's in people's heads." (06:01)
- "Quality becomes the new differentiator." (16:01)
- "Build a few exceptional things rather than a thousand crappy ones." (16:28)

## Transcript Corrections

- 00:34 "next is the Labs team", 06:42 "the next team" → "[GitHub] Next" (description: "GitHub Next"; end slide githubnext.com).
- 01:03 "two dozen Clods" → "two dozen [Claudes]" (slide shows Claude logos under "One man, two d..."; context).
- 05:06 "coordination debts" → "coordination debt" (slide).
- 06:46 "ACE" → "Ace" (slide "Ace, Agent collaboration environment"; PR footer "Created by GitHub Ace").
- 07:42 "local work trees" → "local [worktrees]" (VOCABULARY.md, wiki page Worktree Isolation).
- 07:36 "micro VM" → "microVM" (wiki page Agent Sandboxing).
- 09:40, 10:04, 12:48 "Nate and Dawn", "Edon" → teammates shown on screen as "iamnbutler" and "idan". Inference: "Edon" is Idan (screen name idan on the PR at 11:22); "Nate" may be the iamnbutler account; "Dawn" is unclear [?].
- 11:35 "agents are at CSS" → "agents are [bad] at CSS". Inference: context ("They never do what I want").
- 13:52 "team whole section" → "Team pulse" section (screen).

## Open Questions

- Which bottleneck? Appleton puts it at alignment, deciding what to build, and says implementation is "rapidly becoming a solved problem"; [[Laurie Voss]], [[Dex Horthy]] and Debois put it at review and the merge pipeline. She agrees review time grew, but treats review as the wrong place for alignment rather than as the constraint. See [[Theory of Constraints#Open Questions]].
- More planning or less? She wants more up-front, shared planning; [[poteto]] does not "believe in planning" and [[Stanislav Zmiev]] calls plan mode unnecessary on frontier models. See [[Spec-Driven Development#Open Questions]].
- Slack or a new tool? She argues Slack will never have the primitives for software work, while [[Tessl]] moved its work into Slack with agents in the room ([[2026-12-14 Multiplayer Software Factories]]). See [[Concurrent Delivery#Open Questions]].
- Model on screen: at 08:56 she says "obviously it's Opus 4.6", but the model picker in that frame reads "Sonnet 4.5" (later frames show Opus 4.6). Inference: the demo video was recorded at a different moment from the narration.
- No numbers: the talk gives no measurement of wasted work, coordination debt or Ace's effect; "five features a day instead of half of one" is an aside. The technical preview's results are not in raw/.
- 09:40: teammate "Dawn" [?] is not matched to a name on screen.
