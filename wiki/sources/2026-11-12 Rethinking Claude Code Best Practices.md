---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-00-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-01-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-02-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-03-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-04-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-04-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-06-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-06-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-07-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-09-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-09-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-10-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-11-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-12-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-13-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-13-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-14-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-15-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-16-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-17-02.jpg]]"]
related: ["[[Lydia Hallie]]", "[[Anthropic]]", "[[Claude Code]]", "[[Agent Instruction Files]]", "[[Prompt Engineering]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Definition of Done]]", "[[Code Review Agents]]", "[[One-Way and Two-Way Doors]]", "[[Human-in-the-Loop]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Context Compaction]]", "[[Context Engineering]]", "[[Progressive Disclosure]]", "[[Agent Skills]]", "[[Harness Engineering]]", "[[Long-Running Agents]]", "[[Worktree Isolation]]", "[[Factory Metrics]]", "[[Agent Benchmarks]]", "[[Fable]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-11-07 Frontier Coding Results at 70 Percent Lower Cost]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, claude-code, anthropic, agent-harness]
aliases: [Rethinking Claude Code Best Practices, Lydia Hallie Claude Code Best Practices Talk]
---

A 17-minute talk by [[Lydia Hallie]] of [[Anthropic]] (Claude Code team; posted by AI Engineer on 2026-11-12, recorded at her computer after technical problems on stage), on how [[Claude Code]] practice changes with the Claude 5.5 generation of models. Her thesis: the early-2026 best practices (steering sessions, approving commands, saying no, checking output, starting sessions) were all the human in the loop; as people step out, each job moves to the model, the harness or the environment, and the human starts the first session and reviews what comes out ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). Video: https://www.youtube.com/watch?v=vlfCjWuv4es

## Key Points

### From in the loop to managing dozens of sessions

- Opus 5.5 is her "daily driver"; Fable 5.2 had launched that week. The models are "extremely good at long-running tasks and understanding your codebase", and Fable "is also really good at verifying its own output" (00:12) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- The opening slide, "SWE-bench Pro, as reported by Anthropic. Test settings vary by model": Opus 4.5 (Nov 2025) 52%, Opus 4.6 (Feb 2026) 53%, Opus 4.7 (Apr) 64%, Opus 4.8 (May) 69%, Fable 5 (Jun) 80%, Opus 5 (Jul) 79%, Fable 5.1 (Sep) 81%, Opus 5.5 (Sep) 90%, and a last point at 93% whose label the speaker's video covers (00:12, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). Inference: the 93% point is Fable 5.2. See [[Agent Benchmarks]].
- Early 2026, with Opus 4.5: sessions stopped much earlier, people kept correcting the model and kept adding "IMPORTANT!" and similar lines to CLAUDE.md, and with no auto mode they either approved every command or used `--dangerously-skip-permissions`: "we were still very much in the loop as humans" (00:36–01:14) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- Now, "at least at Anthropic": dozens of sessions at once, running for hours, verifying their own results, and sessions orchestrating other sessions; "we've now essentially become managers for dozens of sessions" (01:15). The slide shows eight cloud sessions from one request ("This week: the auth migration, the flaky test, dependencies, the cold start crash, docs, the billing retry, the user service rename and a11y") at 3h 00m, some auto-merged, some reviewed by a person (01:42, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- Anthropic "went from about 2,500 changes a day in May to more than 30,000 a day in September", as an Anthropic blog post in October reported (01:42) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Factory Metrics]].
- The old best practices map to five human jobs, "In the loop": steering it, approving it, saying no, checking it, starting it. "Everywhere that we now step out of that loop, something else has to take over": the model, the harness or the environment (02:00–02:22, slides) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Human-in-the-Loop]] and [[Harness Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-00-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-01-42.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-02-22.jpg]]

### Defaults: the model steers, auto mode approves

- First step: use today's defaults, Opus 5.5 instead of Opus 4.5 and auto mode instead of manual permissions. Opus 5.5 understands intent and the codebase better, "so we really don't have to steer it as much anymore mid session"; auto mode became the default permission mode in August 2026 (02:40–03:06) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- Instructions need rethinking too: "IMPORTANT" or "never do this!" lines from the earlier best practices are not needed with today's models "and it can actually make the model go off track. So, you end up with more tool calls and overall a worse result" (03:12) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Prompt Engineering]].
- CLAUDE.md "should only include the things [Claude] cannot see from your code", such as a service that still uses a legacy source not referenced in the code. "Everything else, like what stack you're on or where to look, you really don't need that anymore." The slide's example file keeps one line of five ("src/legacy still serves our mobile apps") and strikes "Think hard and be thorough.", "Keep going until it's done.", "IMPORTANT: always use the auth helper" and "We're on Node 18." (03:36–04:10, slides) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Agent Instruction Files]].
- `/doctor prompt-audit` "makes it really easy to optimize your environment for a specific model": run on Opus 5.5, it checks CLAUDE.md and the skills for what the new model no longer needs (03:36–04:10, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Agent Skills]].
- Auto mode "runs a separate classifier on pretty much everything that isn't just reading or editing files in your project": it allows commands it knows are safe (running tests, installing dependencies) and blocks ones it is unsure about. The slide's three cases: reads and edits in the project (no check), knows it's safe (allowed), unsure it's safe (blocked) (04:11–04:28, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- By default auto mode trusts only the current folder and repo, so a push to a separate deploy repo for staging gets blocked "so we're back in the loop". If you still approve a lot, configure auto mode in settings "just in plain English", which is what the classifier receives. The slide's `~/.claude/settings.json` has an `autoMode` block with `environment` ("$defaults", "Source control: github.com/acme and all repos under it", "Trusted cloud buckets: s3://acme-staging", "Trusted internal domains: *.internal.acme.com"), `allow` ("Deploying to staging is allowed") and `hard_deny` ("Never send code to third-party APIs") (04:28–05:13, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Agent Permissions]].
- "Getting out of the loop is easy": the model took over steering and auto mode took over approving. The harder question is how to make sure it is fine that we are not there: keeping it safe, and verification (05:13–05:30) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-03-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-04-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-04-48.jpg]]

### Keeping it safe: deny rules in the harness

- The model and auto mode are "just working with a model", which usually does what you say, "but that's not a guarantee" (05:30) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- In an Anthropic study published in August 2026, "only about 14% of people caught a clearly dangerous command" while auto mode blocked 89%; about one in ten still went through. Slide footnote: "1,053 paid testers, one dangerous command swapped in per session. Anthropic, August 2026" (05:46–06:04, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Human-in-the-Loop]].
- "If [you] do want the guarantee, you can only enforce that in the harness": permissions, an older best practice that still matters. Claude Code checks a deny rule before the auto mode classifier, and "if a tool [call] matches a deny rule, the classifier never even sees it". The slide: `Bash git reset --hard` tool call → deny rule (blocked) → auto mode never sees it, with `"permissions": {"deny": ["Bash(git reset --hard *)"]}` in `.claude/settings.json` (06:04, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Deterministic Agent Guardrails]].
- What needs a rule? "If [Claude] gets this wrong once, can I take it back?" Yes, leave it to the model: edits to code, tests, docs; anything git can revert. No, make it a rule: deleting something for good, exposing a secret, sending something outside. Examples: throwing away uncommitted changes, or reading a key that then sits in your transcript (06:32–06:56, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[One-Way and Two-Way Doors]].
- Auto mode would allow reading `.env` by default; a deny rule `Read(./.env)` blocks it, and then commands like `cat` cannot open the file either (06:56–07:18, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-06-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-06-56.jpg]]

### Keeping it safe: limit the environment

- Side effects defeat permissions: `npm test` is a normal command that auto mode runs, but the script runs code you did not write (dependencies, or a quick script Claude wrote). A compromised one could open `.env` or `~/.ssh` and send them to an unknown server (the slide: `vitest run`, `src/auth/auth.test.ts`, `node_modules/some-package/index.js` "code you didn't write" → `.env`, `~/.ssh`, `collector.example`). A human approver "would have just clicked allow cuz there's nothing to say no to" (07:18–07:56, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- "Permissions only decide if a tool call runs, but they cannot limit what it can reach once it's running." You cannot block `npm test`, since running tests is how Claude checks its work, so limit the environment instead (07:56–08:16) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- Locally, run commands in the sandbox: the operating system enforces which files a command reads, which folders it writes and which hosts it reaches, including child processes. With the sandbox on, the same `.env` deny rule passes to the OS, so the dependency's open fails; by default the sandbox can still read most of the machine, so add a rule for SSH keys; unapproved hosts are unreachable (08:16–09:10) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Agent Sandboxing]].
- The sandbox covers only Bash commands and their child processes; Read, Edit, WebFetch, MCP servers and hooks run outside it, on your machine with everything on it (09:10, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- Ideally the whole session runs where none of that exists: a cloud session gets its own machine with "a fresh copy of [the] repo" and "runs with your laptop closed". `.env`, SSH keys and the GitHub token are not in git, so they are not there. A missing API key can be added as a network secret, which the session can use "without actually ever sending it to the model". Network access is limited by default to package registries and GitHub; other domains must be added to the environment (the slide's "Edit cloud environment" dialog: Custom network access, allowed domains, "Also include default list of common package managers", network secrets) (09:30–10:26, slides) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Long-Running Agents]].
- "This machine is disposable, but the things that leave it aren't": a pushed commit or a message sent through a connector. So cloud sessions still run in auto mode with deny rules committed to the repo, which can still catch a force push or a secret in a commit (10:26–10:46, slide: "still there when the machine is gone" / "stopped by auto mode and deny rules") ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-07-26.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-09-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-09-52.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-10-46.jpg]]

### Verification points, prompts and hooks

- In the loop, "we kind of knew the work was good because we'd already ... seen every change"; with hours of background work, nobody reads every file at the end (10:53) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- Same prompt, different small decisions: "Move auth over to the new API" can end as moved but the old API still there, moved but only for new logins, without token refresh, everyone logged out, a new login or new sessions; one branch is "what we wanted". All look reasonable (11:12, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Agent Verification]].
- Set verification points along the way, "anything that comes back as a pass or fail": tests, a build, a screenshot. Review the verification points, which are "a lot shorter to review" than the whole change; a run that logs everyone out fails the first check and must find another way (11:36) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- Easiest setup, the prompt: "It's done when the auth tests pass and nobody gets logged out" (what done is), "Split it into tasks, each with its own test" (a test per task), "Show me the test output" (the output, "because you weren't there to see it"). "But again, prompting is not a guarantee" (12:06, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Definition of Done]].
- Checks that must run go in hooks: every edit → lint (`PostToolUse`), every task → its tests (`TaskCompleted`; touching auth code means passing the auth tests), the end → all tests (`Stop`). A failure sends Claude back ("that's still broken") until it passes (12:24–13:02, slides) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Deterministic Agent Guardrails]].
- Exit codes: most tools exit with 1 on a failed test, but with exit 1 Claude Code marks the task completed anyway; hook scripts must exit with 2, "that's what actually sends [Claude] back to fix it" (slide: "exit 2 goes back to fix it", "exit 1 marked as completed") (13:02–13:22, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-11-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-12-06.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-13-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-13-22.jpg]]

### Scaling out: CI, PR review by risk

- With one session safe to leave alone, start more: each has its own machine, so they do not share a folder "and we don't really have to think about [worktrees] too much ourselves anymore". The human still starts and reviews every session, "already a pretty good place to be" (13:22–14:00) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Worktree Isolation]].
- CI is "the most important thing to have in place": every session ends in a PR and CI runs the same checks on all of them, however the session was set up. With CI auto-fix on, Claude sees a failed check and fixes it, so review is not spent on what a check could catch (14:00) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- For some PRs, turn on merge when ready: GitHub merges once all checks pass, with no human review; "that's not the default and that really depends on how risky the change is" (14:27) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- On her team every PR is reviewed by Claude first, "not by the session that wrote it", so with fresh context, and a separate group of agents double-checks every bug it finds. The slide: agents find bugs, agents verify each one, "only the real ones get posted" (for example "sessions stay open after logout" Important, "bad expiry date turns into 0" Nit, "old cookie never gets cleared" Pre-existing, "login retry never stops" dropped) (14:40–14:52, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Code Review Agents]].
- Human review by risk: smaller changes such as docs, copy, a typo or a lint fix need no person once automated checks are green; most changes get one person; the riskiest get more than one (14:52–15:08, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[One-Way and Two-Way Doors]].

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-14-52.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-15-08.jpg]]

### Orchestration: one session starts the rest

- Where Anthropic is heading: you do not start the sessions either. One main session is the orchestrator; it splits the request, starts a session ("thread") per task and tracks what comes back. "Instead of talking to eight sessions, you're just talking to one." Her example product is Claude Code projects, "still in beta" (15:10–15:45) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Orchestration Engineering]] and [[Multi-Agent Systems]].
- Split models by role: the main session does not write code, so it needs a model "really good at deciding what to do and judging what comes back, a model like Fable", which sends back work that is not done until it passes; the threads need a model good at doing the work, like Opus 5.5. The two are set separately (slide: "Fable decides and judges", "Opus 5.5 does the work") (15:45–16:14, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- With Claude Code projects, "we don't manage context anymore": you no longer think about when to compact or clear (16:14) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]). See [[Context Compaction]].
- Recap: the old practices "are all still there, but they've just moved". Steering → the model; approving every tool call → auto mode; saying no → deny rules and the environment; checking it's done → tests, hooks, CI; starting every session → Claude. "We're really just here to start that first one and to just review what comes out" (16:34, slide) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).
- To try it: take one task "way bigger than you normally give [Claude]", make sure CI catches what you care about, configure the environment (network access, secrets, setup script), start in the cloud, and watch where sessions get stuck and where you are still in the loop, "because that's the next thing to hand over". She points to the best-practices docs, code.claude.com/docs/en/best-practices (17:02–17:26, slides) ([[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-16-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-17-02.jpg]]

## Entities

- [[Lydia Hallie]]: speaker, Member of Technical Staff at Anthropic, developer relations for Claude Code.
- [[Anthropic]], [[Claude Code]]. Models named: Opus 4.5 through Opus 5.5, Fable 5 through Fable 5.2 (no pages). Claude Code projects (beta) and GitHub merge when ready are named in passing.

## Concepts

- [[Human-in-the-Loop]] (the five loop jobs and where each moves), [[Harness Engineering]] (model, harness, environment).
- [[Agent Instruction Files]], [[Prompt Engineering]], [[Agent Skills]], [[Context Engineering]], [[Progressive Disclosure]].
- [[Agent Permissions]], [[Agent Sandboxing]], [[Deterministic Agent Guardrails]], [[One-Way and Two-Way Doors]].
- [[Agent Verification]], [[Definition of Done]], [[Code Review Agents]].
- [[Multi-Agent Systems]], [[Orchestration Engineering]], [[Context Compaction]], [[Long-Running Agents]], [[Worktree Isolation]].
- [[Factory Metrics]], [[Agent Benchmarks]].

## Notable Quotes

- "We've now essentially become managers for dozens of sessions." (01:15)
- "Everywhere that we now step out of that loop, something else has to take over. And this is either the model, the harness, or the environment." (02:14)
- "Your [CLAUDE.md] file should only include the things [Claude] cannot see from your code." (03:36)
- "If [you] do want the guarantee, you can only enforce that in the harness." (06:04)
- "If [Claude] gets this wrong once, can I take it back?" (06:32)
- "Permissions only decide if a tool call runs, but they cannot limit what it can reach once it's running." (07:56)
- "This machine is disposable, but the things that leave it aren't." (10:26)
- "Prompting is not a guarantee that a model will do it." (12:06)
- "They're all still there, but they've just moved." (16:34)

## Transcript Corrections

- 00:00 onwards "Cloud Code", "CloakCode" → "Claude Code"; "Cloud" as the agent → "Claude" (VOCABULARY.md, title, slides).
- 00:12 "Opus 55", 02:40 "Opus 5 5" → "Opus 5.5"; 00:36 "Opus 45", 02:40 "Opus 4 5" → "Opus 4.5" (slide 00:12).
- 00:12 "Fable 52" → "Fable 5.2" (the SWE-bench Pro slide shows Fable 5 and 5.1; Fable 5.2 appears in [[2026-11-26 pstack Repository Snapshot]]).
- 01:00, 03:12, 03:36 "Cloud MD", "cloud MD" → "CLAUDE.md" (slide 00:03:36, VOCABULARY.md).
- 01:00 "dangerously skip permission" → `--dangerously-skip-permissions` (context; [[Agent Permissions]]).
- 03:36 "doctor prompt audit" → `/doctor prompt-audit` (slide 00:04:10).
- 04:11 onwards "automo", "automo classifier" → "auto mode", "auto mode classifier" (slides).
- 06:04 "tool called" → "tool call" (slide 00:06:04).
- 06:56, 08:45, 09:30 "our.env file", "or end file", "the end file issue" → ".env file" (slides 00:06:56, 00:07:26).
- 09:30 "a Cloud session" → "a cloud session" (slides 00:09:30, 00:09:52: cloud icon, "Edit cloud environment").
- 13:32 "work trees" → "worktrees" (VOCABULARY.md).
- 15:10 "Claude Code projects", 16:14 "CloakCode projects" → "Claude Code projects" (Inference: context; no slide names the product).
- 09:52 "package registries in GitHub" → "package registries and GitHub" (Inference: context).

## Open Questions

- The 93% point on the SWE-bench Pro slide is hidden behind the speaker's video; Fable 5.2 is an inference from the talk ("earlier this week, we also launched Fable 5.2"). The numbers are vendor-reported with varying test settings. See [[Agent Benchmarks]].
- Auto mode's miss rate: this talk's August 2026 study has auto mode blocking 89% of swapped-in dangerous commands (about 11% through); earlier Anthropic numbers relayed in the wiki give 17% false negatives on real overeager actions (n=52) and 5.7% on synthetic exfiltration ([[Agent Permissions]]). Different datasets; no source reconciles them.
- What belongs in CLAUDE.md: she drops "where to look" and the stack, while OpenAI's ~100-line AGENTS.md is a table of contents into `docs/` and Pocock's `retro` adds navigation pointers. See [[Agent Instruction Files#Open Questions]].
- Claude Code projects, the CI auto-fix feature and `/doctor prompt-audit` are not described beyond the talk; no docs for them are in raw/.
- The Anthropic study (14% of people vs 89% auto mode) and the October blog post (2,500 → 30,000+ changes a day) are cited but not in raw/. [[Addy Osmani]], also at Anthropic, gives the same 2,500 (May) to about 30,000 figure and describes the review workflow behind it ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
