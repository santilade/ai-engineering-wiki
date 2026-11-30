# Harness engineering: leveraging Codex in an agent-first world

- URL: https://openai.com/index/harness-engineering/
- Author / org: Ryan Lopopolo, Member of the Technical Staff, OpenAI (Engineering); acknowledgements thank Victor Zhu and Zach Brock
- Published: 2026-02-11
- Fetched: 2026-11-29

## Key points
- Five-month internal experiment: build and ship an internal beta product with 0 lines of manually written code. Codex wrote everything (application logic, tests, CI, docs, observability, internal tooling), in an estimated 1/10th the time of hand coding.
- The engineering team's job shifts from writing code to designing environments, specifying intent and building feedback loops so Codex agents do reliable work; the scarce resource is human time and attention.
- First commit in late August 2025; Codex CLI with GPT-5 generated the scaffold and even the first AGENTS.md. Five months later: about a million lines, roughly 1,500 merged PRs, 3.5 PRs per engineer per day with three engineers, throughput rising as the team grew to seven.
- Early progress was slow because the environment was underspecified, not because Codex was incapable. When something failed, engineers asked what capability was missing and how to make it legible and enforceable for the agent, rather than "try harder".
- Codex reviews its own changes, requests other agent reviews, responds to feedback and iterates in a loop until agent reviewers are satisfied (described as effectively a Ralph Wiggum Loop). Human review is optional; review moved mostly agent-to-agent.
- Application legibility: the app boots per git worktree; Chrome DevTools Protocol is wired into the agent runtime so Codex can reproduce bugs and validate fixes; an ephemeral per-worktree observability stack exposes logs (LogQL), metrics (PromQL) and traces. Single runs regularly work for over six hours.
- Repository knowledge is the system of record: "one big AGENTS.md" failed (crowds out context, everything-important means nothing is, rots, hard to verify). A short AGENTS.md (about 100 lines) is a table of contents into a structured `docs/` directory, enabling progressive disclosure.
- Linters and CI validate the knowledge base; a recurring "doc-gardening" agent opens fix-up PRs for stale docs. Execution plans with progress and decision logs are checked into the repo.
- Agent legibility is the goal: anything not accessible in-context (Google Docs, chat, people's heads) effectively does not exist for the agent, so context gets pushed into the repo. "Boring", composable, stable technologies are easier for agents; sometimes the agent reimplements small utilities instead of using opaque libraries.
- Architecture and taste are enforced mechanically: a rigid layered domain model (Types → Config → Repo → Service → Runtime → UI, cross-cutting concerns via Providers) checked by custom linters and structural tests. Enforce invariants, not implementations. Custom lint error messages inject remediation instructions into agent context.
- Human taste is fed back continuously: review comments, refactors and bugs become doc updates or tooling; when docs fall short, the rule is promoted into code.
- High throughput changes merge philosophy: minimal blocking gates, short-lived PRs, test flakes handled by follow-up runs; corrections are cheap and waiting is expensive. The author says this would be irresponsible in a low-throughput environment.
- Humans prioritize work, write acceptance criteria and validate outcomes. When the agent struggles, that is a signal to add missing tools, guardrails or docs, always written by Codex.
- With the loop encoded (testing, validation, review, feedback, recovery), Codex can drive a feature end to end from one prompt, escalating to a human only when judgment is needed. This depends on this repo's tooling and should not be assumed to generalize.
- Entropy: Codex replicates existing patterns, including bad ones. Weekly manual "AI slop" cleanup (every Friday, 20% of the week) did not scale; "golden principles" are encoded as mechanical rules and background Codex tasks open small refactoring PRs, like garbage collection.
- Still unknown: how architectural coherence evolves over years, where human judgment adds most leverage, and how the system changes as models improve. Discipline shows up more in the scaffolding than the code.

## Quotes
- "Humans steer. Agents execute."
- "what capability is missing, and how do we make it both legible and enforceable for the agent?"
- "give Codex a map, not a 1,000-page instruction manual."
- "From the agent’s point of view, anything it can’t access in-context while running effectively doesn’t exist."
- "By enforcing invariants, not micromanaging implementations, we let agents ship fast without undermining the foundation."
- "In a system where agent throughput far exceeds human attention, corrections are cheap, and waiting is expensive."
- "Codex replicates patterns that already exist in the repository—even uneven or suboptimal ones."
- "building software still demands discipline, but the discipline shows up more in the scaffolding rather than the code."
