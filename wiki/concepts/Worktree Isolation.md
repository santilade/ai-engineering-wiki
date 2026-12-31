---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]", "[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]"]
related: ["[[Orca]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Agent Sandboxing]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[OpenAI]]", "[[Claude Code]]", "[[Agent Verification]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Concurrent Delivery]]", "[[Agent Conflict Resolution]]", "[[Patrick Debois]]", "[[Merge Queue]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[Abhishek Bhardwaj]]", "[[Sandbox Persistence]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Memory Engineering]]", "[[2026-09-14 Agents Without Code]]", "[[2026-10-06 Cooking with Codex]]", "[[Gabriel Chua]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Charlie Holtz]]", "[[Conductor]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Kilo Code]]", "[[2026-04-26 Collaborative AI Engineering]]", "[[GitHub Ace]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-agents, git, multi-agent]
aliases: [Git Worktrees for Agents, Parallel Worktrees, Git Worktree, Worktrees]
---

Worktree isolation runs each agent task in its own git worktree: a separate on-disk checkout on its own branch, so parallel agents do not touch each other's files ([[2026-11-30 Orca Repo]]). It is the common way coding-agent setups make parallel work safe, but it is not a security sandbox ([[2026-11-30 Orca Repo]]).

## Explanation

- [[Orca]]: "every task gets its own on-disk copy of the repo via git worktree. This is what makes parallel agents safe: they never step on each other's files" ([[2026-11-30 Orca Repo]]).
- Orca's model: a repo base ref (usually `origin/main`), a per-worktree start-from ref, its own branch and agent terminals; deleting a worktree removes the directory and the branch ([[2026-11-30 Orca Repo]]).
- New worktrees lack gitignored state. Orca restores it through shared paths: `worktree.sharedDirectories` in `orca.yaml` (linked) and `.worktreeinclude` (copied, for example `.env`) ([[2026-11-30 Orca Repo]]).
- Limit: "A worktree is an isolated checkout, not a security sandbox: the agent can still access files and network resources available to its process." For stronger isolation Orca offers a disposable VM, sandbox or container per worktree ([[2026-11-30 Orca Repo]]).
- Orca's orchestration rule: workers that edit the same files at once need separate workspaces ([[2026-11-30 Orca Repo]]).
- [[pstack]] principle "Separate Before Serializing Shared State": give each agent its own worktree, file or key, because "Instructions are not concurrency control" ([[2026-11-26 pstack Repository Snapshot]]). "Parallel agents in one worktree" is one of its 14 named pitfalls ([[2026-11-26 pstack Repository Snapshot]]).

- [[Ignacio Martinez]] ([[Oracle]], 2026) frames worktrees as "a workaround against not having transactional consistency" in files: when several agents need the same file, each works in its own worktree and merges to main afterwards; the room gave "work trees" as the answer at once ([18:30](https://www.youtube.com/watch?v=xs-ob87TTzg&t=1110s)) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). He argues a database solves the same problem with ACID.

## Examples

- Racing: Orca sends one prompt to three agents in three worktrees and the user picks the winner ([[2026-11-30 Orca Repo]]); pstack's `/arena` runs candidates on the same brief in separate worktrees ([[2026-11-26 pstack Repository Snapshot]]).
- pstack's overnight contract includes a fresh worktree, and its PR playbook starts from a worktree off trunk ([[2026-11-26 pstack Repository Snapshot]]). Its Claude Code adapter maps Cursor's cloud environment to `isolation: "worktree"` ([[2026-11-26 pstack Repository Snapshot]]).
- [[Matt Pocock Skills]]: `implement-spec` runs a fresh implementer subagent per ticket in its own worktree and merges each into an integration branch ([[2026-11-27 Matt Pocock Skills Repository]]). Its docs warn that worktrees can silently skip tests that need gitignored material ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Addy Osmani Agent Skills]]: `git-workflow-and-versioning` covers worktrees for parallel agents ([[2026-11-18 Agent Skills Philosophies and Tips]]); [[Superpowers]] also uses worktrees ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[OpenAI]]'s harness-engineering team boots the app per git worktree, with an ephemeral per-worktree observability stack so the agent can reproduce bugs and validate fixes ([[2026-02-11 OpenAI Harness Engineering]]).
- [[Claude Code]] auto memory is per repository and shared across worktrees ([[2026-11-30 Memory Engineering Research]]).
- The Modern AI Engineering Workbook puts fresh-context implementation with worktree isolation in week 3 of building a skills repo, before any swarm ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Sandcastle]]: each run creates a worktree, sandboxes it in a Docker container and runs a prompt; the worktree's branch is merged later by a merger agent ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

- Cloud sessions as an alternative: each [[Claude Code]] cloud session has its own machine, so parallel sessions do not share a folder "and we don't really have to think about [worktrees] too much ourselves anymore" ([[Lydia Hallie]]) ([[2026-11-12 Rethinking Claude Code Best Practices]]).

- [[Cursor]]'s hard-coded git-worktree orchestration (12,000–15,000 lines of TypeScript) was replaced by a 200-line skill, as relayed by [[Philipp Schmid]] ([[2026-09-14 Agents Without Code]]).
- [[Codex]] automations can open worktree threads: [[Gabriel Chua]]'s feedback-triage automation spins a new thread "in a work tree" for each bug or feature request, which fixes it and opens a PR ([[2026-10-06 Cooking with Codex]]).
- [[Conductor]] grew out of worktrees: its team cloned their repo five times, then "discovered work trees", then built Conductor on them; "up until basically this week [June 2026], every task in Conductor was built on a git worktree, but now they're in a cloud sandbox" ([[2026-09-27 Orchestras Not Factories]]). See [[Agent Sandboxing]].
- [[Kilo Code]]'s CLI parallel mode (April 2026): "You work here" in the main directory, "Kilo works here" in `.kilocode/worktrees/`, so manual edits are not overwritten; "Review Kilo's work as a separate PR", as you would a junior engineer's code ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).

## Related Ideas

- [[Orchestration Engineering]]: worktrees are how orchestrators give parallel writers separate state ([[2026-11-30 Orca Repo]]).
- [[Agent Sandboxing]]: the stronger isolation a worktree does not give ([[2026-11-30 Orca Repo]]).
- [[Multi-Agent Systems]]: Cognition's 2025 warning is that parallel subagents cannot see each other's work and make conflicting choices ([[2025-06-12 Don't Build Multi-Agents]]). Inference: worktrees stop file conflicts, not conflicting design decisions.
- [[Agent Conflict Resolution]]: [[Patrick Debois]]'s talk shows the solo factory as `git worktree list` with one agent per worktree, and then argues worktrees are not enough for a team: agents with opposing goals fight "turf wars", and a clean merge can still break intent, so merges must check what each agent read ([[2026-12-14 Multiplayer Software Factories]]).
- [[Sandbox Persistence]]: Inference: copy-on-write disk snapshots ([[Abhishek Bhardwaj]], [[2026-07-13 From Fork to Fleet]]) branch the whole machine the way a worktree branches the checkout.
- [[Agent Sandboxing]]: [[OpenHands#Robert Brennan|Robert Brennan]] splits sandbox setups by whether the agent edits "your copy" of the codebase (local Docker with the repo mounted, you decide when to push) or clones its own (GitHub Actions, a VM, a Kubernetes pod per session that ends in a PR), "two very different ways of working" ([[2026-10-12 Sandboxes Aren't Optional]]). Inference: a worktree per agent is the local middle ground, a separate checkout on your own machine.
- [[Merge Queue]]: where isolated work meets main again; in the solo factory the developer is the merge queue ([[2026-12-14 Multiplayer Software Factories]]).
- [[Agent Sandboxing]]: "A Git branch forks code. An agent forks a view of reality." Debois's isolation goes beyond the worktree: fork the machine from a snapshot, branch the database copy-on-write, twin the outside APIs, give test data and context to each agent, and return changes "only via review / PR"; "The code is the easy part." ([[2026-12-14 Multiplayer Software Factories]]).
- [[GitHub Ace]]: [[Maggie Appleton]] presents a cloud microVM per session, each on its own branch, as the way out of "wrestl[ing] with local [worktrees]": a teammate opens your session in a click, without stashing changes or pulling a branch ([[2026-04-26 Collaborative AI Engineering]]). Inference: per-session machines give the isolation of a worktree and also share it with the team.

## Open Questions

- Gitignored state: Orca copies or links it into each worktree; Pocock's docs warn tests can silently skip without it ([[2026-11-30 Orca Repo]]; [[2026-11-27 Matt Pocock Skills Repository]]). No source gives a general fix.
