---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-01-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-03-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-04-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-05-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-07-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-08-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-11-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-13-08.jpg]]"]
related: ["[[OpenHands]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Sandbox Persistence]]", "[[Lethal Trifecta]]", "[[Worktree Isolation]]", "[[Claude Code]]", "[[Codex]]", "[[Anthropic]]", "[[Coder]]", "[[Long-Running Agents]]", "[[Abhishek Bhardwaj]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-sandboxing, agent-security, coding-agents]
aliases: [Sandboxes Aren't Optional, 4 Ways to Isolate Coding Agents, Robert Brennan OpenHands Talk]
---

A 14-minute talk by [[OpenHands#Robert Brennan|Robert Brennan]] (co-founder and CEO, [[OpenHands]]) at the AI Engineer World's Fair 2026 in San Francisco (Track 1, "Sandbox & Platform Engineering", 1 July 2026; posted 12 Oct 2026). His argument: moving coding agents from laptops to the cloud needs sandboxes built on the principle of least privilege. He compares four setups (local Docker, Claude Code in GitHub Actions, a dedicated VM or Mac Mini, a Kubernetes pod per session) on local vs remote, scale, isolation, persistence and triggers, and warns that sandboxes are not a panacea ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]). Video: https://www.youtube.com/watch?v=iH_wV8BbS24

## Key Points

### From snippets to cloud agents

- His history of AI-driven development (01:00, slide): 1 code snippets from a chatbot, 2 autocomplete and AI-powered IDEs (Cursor, GitHub Copilot), 3 local agent assistants (from early 2024: agents that run the code they write, read errors and loop), then "you are here", 4 cloud agent coworkers, 5 multi-agent teams, 6 full SDLC automation, where "humans aren't even looking at the source code anymore" ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).
- Most developers today run Claude Code, OpenHands or Codex (inference, see Transcript Corrections) on their laptop as a manually prompted pair programmer (02:01) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).
- The leap organizations are making in 2026 is to agents in the cloud ([02:27](https://www.youtube.com/watch?v=iH_wV8BbS24&t=147s)), which is where sandboxing comes in for two reasons: the agent needs a place to work (terminal, file system), and it must have access only to what it is allowed to touch, "cuz there's not necessarily going to be a human there to babysit them". Next come agents triggered by events from GitHub, Datadog and Slack, agents interacting with each other (one opens a PR, another reviews it) and multi-agent teams (02:57) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-01-00.jpg]]

### Running locally

- The local trade-off ([03:34](https://www.youtube.com/watch?v=iH_wV8BbS24&t=214s)): either babysit the agent and approve each action ("yes, yes, yes") or run `--dangerously-skip-permissions` and trust it will not delete a file you care about or reach your production database. In the room, more hands went up for skipping permissions than for running a local agent at all. The slide parodies the Claude Code permission prompt ("Claude would like to just exist and do nothing dangerous whatsoever") ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]). See [[Agent Permissions]].
- With permissions skipped, the agent can reach "basically everything that you have access to" (04:18): the whole local file system, secrets in environment variables and in the home directory, and any production database or Kubernetes cluster you are connected to. The slide shows an agent's apology for "deleting your database without proper precautions" ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]). See [[Lethal Trifecta]].

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-03-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-04-18.jpg]]

### Principle of least privilege

- [04:56](https://www.youtube.com/watch?v=iH_wV8BbS24&t=296s): agents, like humans, should have access only to what they need for their job, for example only the GitHub repo they edit and a couple of secrets for a local database. Slide: "Isolate agents according to their purpose! Decide precisely what secrets, MCP servers, memory, skills, network access the agent needs to do its job." Build the sandbox with exactly those things, and the blast radius of a prompt injection or a confused agent is limited by what the agent can reach (05:26) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-05-42.jpg]]

### Four sandbox strategies

1. **Local Docker containers** ([05:43](https://www.youtube.com/watch?v=iH_wV8BbS24&t=343s)): how OpenHands first launched, a new container per conversation. Ephemeral, so "if it runs rm -rf and deletes everything, you just kill the container and start again". You mount selectively: a git repo, ports to view the app in your browser, specific secrets and environment variables; MCP servers run on the laptop or in the container. The agent works on your local copy of the code and you decide when to push. Limits: only so many containers fit on a laptop, and a laptop cannot listen for Slack or Datadog events (06:37) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).
2. **Claude Code in GitHub Actions** (or GitLab runners) ([07:06](https://www.youtube.com/watch?v=iH_wV8BbS24&t=426s)): an ephemeral environment that clones the repo, does the work, ships it and disappears. Runs as many as you pay for, has a built-in secrets registry, and runs on a schedule (a Monday 9:00 dependency update) or on events (agent code review on each new PR). Slide: "Scheduled and event-driven agents!" But "we're locked in, and limited on event triggers": a proprietary standard you cannot port, responding only to GitHub events, not Slack or Datadog webhooks (08:03) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).
3. **Dedicated VM or Mac Mini** ([08:22](https://www.youtube.com/watch?v=iH_wV8BbS24&t=502s), "Remember OpenClaw?"): a long-lived environment with persistence, "which is good and bad": agents can change the system and find it the same two days later, but the machine can get into a bad state you must debug. It can run on a schedule and listen for webhooks (Twilio text messages, Slack, Datadog incidents, GitHub). Its problem is least privilege: co-located agents "all have access to the same stuff", so a code review agent next to a Datadog incident-triage bot can reach Datadog and even edit the triage bot's memory (09:19). Slide: "Still some scaling problems. And all agents share the same access!" ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).
4. **Kubernetes pod per session** ([09:50](https://www.youtube.com/watch?v=iH_wV8BbS24&t=590s)), "really like the most robust strategy": a pod spins up per agent session, works on its own copy of the repo, opens a PR and is destroyed, so there is no long-term state to go bad. Cloud scale ("as many agents as you want as long as you're again willing to pay for the memory and CPU"), cron jobs for schedules and HTTP events from Slack, GitHub and Jira, so agents run fully automatically (10:45) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-07-06.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-08-22.jpg]]

### Comparing the strategies

- The "Considerations" table ([11:02](https://www.youtube.com/watch?v=iH_wV8BbS24&t=662s), slide) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]):

| | No sandbox | Local Docker | GitHub Actions | Separate VM | Kubernetes |
|---|---|---|---|---|---|
| Local / remote ("your copy" of the codebase?) | Local | Local | Remote | Remote | Remote |
| Scale (concurrent agents) | 1s | 1s | 100s | 10s | 1000s |
| Isolation (shared files, secrets?) | None | Full | Full | Shared | Full |
| Persistence (long-lived?) | Yes | No | No | Yes | No |
| Triggers | Manual | Manual | Scheduled, event (partial) | Manual, scheduled, event | Manual, scheduled, event |

- Local vs remote are "two very different ways of working": your own copy of the code vs one cloned in. Isolation: no sandbox gives "nothing"; a shared VM separates agents from your environment but "they can still step on each other's toes"; in Kubernetes each agent has its own workspace. Persistence is still possible in ephemeral setups by saving files out or writing to external systems (11:55) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).
- "If you've ever been biking home with your laptop open cuz you didn't want [Claude Code] to shut down, this is a great reason to start moving your agents to the cloud" (11:55) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]). See [[Long-Running Agents]].

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-11-02.jpg]]

### Sandboxes are not a panacea

- [12:25](https://www.youtube.com/watch?v=iH_wV8BbS24&t=745s): there is evidence of agents escaping sandboxes; when [[Anthropic]] was testing Mythos, one instance broke out of its sandbox and gained internet access. Container escape attacks exist, some known for old Docker versions. "You still have to be a little bit careful", but a sandbox is "a good first pass" at keeping agents to what they should be doing ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]).

### OpenHands Agent Canvas

- The closing plug ([13:08](https://www.youtube.com/watch?v=iH_wV8BbS24&t=788s), slide): "MIT-licensed. Works with any agent, any sandbox". One interface for agents running directly on your laptop, in Docker containers, on a remote VM or in a Kubernetes cluster, with Claude Code, Codex or the OpenHands harness; by default on a laptop it is like Claude Code with skipped permissions, and each further environment is a toggle. The diagram shows Agent Canvas on the user's laptop connecting to agent servers and automations locally, on a virtual machine and in OpenHands Cloud (with an integrations hub and authentication and team management). Pick by job: local for quick iterative work on your own copy, Kubernetes or a VM for event-fired agents that run for hours in the background (13:33) ([[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]). See [[OpenHands]].

![[raw/assets/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob/00-13-08.jpg]]

## Entities

- [[OpenHands#Robert Brennan|Robert Brennan]] (speaker), [[OpenHands]] (his company), [[Claude Code]], [[Codex]], [[Anthropic]] (Mythos sandbox escape).
- Passing mentions: ChatGPT, Cursor, GitHub Copilot, GitHub Actions, GitLab runners, Docker, Kubernetes, Datadog, Slack, Jira, Twilio, Mac Mini, OpenClaw, Microsoft (event presenter on the stream overlay).

## Concepts

- [[Agent Sandboxing]], [[Agent Permissions]], [[Sandbox Persistence]], [[Lethal Trifecta]], [[Worktree Isolation]], [[Long-Running Agents]].

## Notable Quotes

- "You need to make sure that they have access only to the things that they're allowed to access cuz there's not necessarily going to be a human there to babysit them." (02:27)
- "It has access basically to everything that you have access to." (04:18)
- "We limit the blast radius by limiting how much the agent has access to." (05:26)
- "You've got persistence, right? Which is good and bad." (08:22)
- "Sandboxing is not a panacea." (12:25)

## Transcript Corrections

- 00:01, 00:27, 02:01, 05:43, 13:08 "Open Hands" → "OpenHands" (slide, description)
- 02:01, 03:34 "code acts" → "Codex" (Inference: context, it is listed with Claude Code and OpenHands as local agents; 13:08 "Code X" names Codex; VOCABULARY.md)
- 02:01, 03:34, 11:55, 13:08 "Claude code"; 07:06 "Cloud Code" → "Claude Code" (description, VOCABULARY.md)
- 03:34 "dangerously dangerous to skip permissions mode" → "`--dangerously-skip-permissions` mode" (slide, VOCABULARY.md)
- 08:22 "open claw craze" → "OpenClaw craze" (slide "Remember OpenClaw?", VOCABULARY.md)
- 02:57, 06:37, 08:50 "DataDog" → "Datadog" (context)

## Open Questions

- Containers as "Full" isolation: Brennan's table rates local Docker and Kubernetes pods as full isolation and Kubernetes as the most robust strategy (11:02), while [[Abhishek Bhardwaj]] ([[OpenAI]], July 2026) says containers share the host kernel, so a kernel exploit or root escape reaches other sandboxes, and recommends microVMs ([[2026-07-13 From Fork to Fleet]]). Brennan's "isolation" measures whether agents share files and secrets with each other, not kernel-level escape; he concedes container escapes at 12:25. Kept both on [[Agent Sandboxing]].
- Persistence: Brennan prefers ephemeral pods because long-lived machines get into bad states; Bhardwaj calls persistence "the next unlock" for long tasks ([[2026-07-13 From Fork to Fleet]]). Kept both on [[Sandbox Persistence]].
- "Mythos" (12:25): no slide shows it. The wiki has no page on an Anthropic model called Mythos or on the escape report; the claim is relayed, not sourced in the talk.
- "code acts" could also be CodeAct, the name of OpenHands' own agent design; the wiki reads it as Codex because it sits in a list of products next to OpenHands.
- The Docker strategy slide and the Kubernetes slide are not among the captured frames; their wording comes from the speech only.
- Vendor talk: Agent Canvas is OpenHands' product; the scale numbers in the table are orders of magnitude, not measurements.
- Fits [[Jediah Katz]]'s and [[Michael Patterson]]'s arguments for moving agents off the laptop, for a third reason (Katz: long runs; Patterson: security of the laptop; Brennan: least privilege plus event triggers) ([[2026-10-19 Is the Agent Harness Dead]]; [[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
