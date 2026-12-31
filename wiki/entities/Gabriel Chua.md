---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]"]
related: ["[[2026-10-06 Cooking with Codex]]", "[[Charlie Guo]]", "[[OpenAI]]", "[[Codex]]", "[[Long-Running Agents]]", "[[Computer Use]]", "[[Self-Improvement Loop]]", "[[Prompt Engineering]]", "[[Issue Triage]]", "[[Jason Liu]]", "[[2026-10-09 Building on the Codex Harness]]", "[[Codex App Server]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Agent Instruction Files]]", "[[OpenAI Agents SDK]]", "[[Agent Permissions]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Context Compaction]]", "[[Definition of Done]]", "[[Human-in-the-Loop]]", "[[Leading Words]]", "[[Loop Engineering]]", "[[Memory Engineering]]", "[[Orchestration Engineering]]", "[[Software Factory]]", "[[Worktree Isolation]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, openai]
aliases: [Gabe Chua, gabrielchua]
---

Gabriel Chua is on the developer experience team at [[OpenAI]], based in Singapore, and co-presented the "Cooking with Codex" workshop at AI Engineer World's Fair (June 2026) with [[Charlie Guo]]. He ran most of the demos: an Appshot of a Slack thread turned into a macOS app, computer use and the Chrome extension, three overnight `/goal` projects with a `GOALS.md`, progress dashboard and audit threads, and automations that triage Slack feedback into worktree PRs ([[2026-10-06 Cooking with Codex]]).

## Details

- Links from the talk description: x.com/gabrielchua, github.com/gabrielchua, gabrielchua.me. He calls himself "a data scientist by training" who had never built a macOS app ([[2026-10-06 Cooking with Codex]]).
- His long-run setup (June 2026): a main thread that only orchestrates, the Define Goal skill and a milestone `GOALS.md` with one active milestone, `progress-dashboard.html`, goal-audit and code-review threads at milestones, a remote thread that delegates browser QA to a local thread, and Slack status updates listing blockers ([[2026-10-06 Cooking with Codex]]). See [[Long-Running Agents]].
- On prompts: clear instructions still matter, but "magic phrase" prompt engineering does not; he dictates prompts and has Codex polish them ([[2026-10-06 Cooking with Codex]]). See [[Prompt Engineering]].
- Automation ideas: a weekly review of threads to improve, add or remove skills and `AGENTS.md` rules; an email-draft automation checked against the replies actually sent ([[2026-10-06 Cooking with Codex]]). See [[Self-Improvement Loop]].
- Before OpenAI he worked in "a large organization" where much enterprise software had no API, his motivating case for [[Computer Use]] ([[2026-10-06 Cooking with Codex]]).

## Relationships

- Co-presenter: [[Charlie Guo]]; colleague of [[Jason Liu]] ([[2026-10-06 Cooking with Codex]]).
- See also: [[2026-07-24 Setting Yourself Up for Success]], [[Agent Instruction Files]], [[OpenAI Agents SDK]], [[Agent Permissions]], [[Agent Skills]], [[Code Review Agents]], [[Context Compaction]], [[Definition of Done]], [[Human-in-the-Loop]], [[Leading Words]], [[Loop Engineering]], [[Memory Engineering]], [[Orchestration Engineering]], [[Software Factory]], [[Worktree Isolation]].
