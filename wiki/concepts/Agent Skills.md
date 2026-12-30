---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/assets/software-factories/yk-sugi/11-repo-walkthrough-overview.png]]", "[[raw/assets/software-factories/yk-sugi/12-repo-walkthrough-layer-step.png]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-07-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-09-48.jpg]]"]
related: ["[[Skill Evals]]", "[[Progressive Disclosure]]", "[[Tool Engineering]]", "[[Prompt Engineering]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Agentic AI Foundation]]", "[[Agent Instruction Files]]", "[[Model Context Protocol]]", "[[Code Mode]]", "[[Tool Poisoning]]", "[[Anti-Rationalization Tables]]", "[[Encode Lessons in Structure]]", "[[Retrospective Loop]]", "[[Build the Lever]]", "[[Trust Ladder]]", "[[Grilling]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Superpowers]]", "[[OpenSpec]]", "[[Orca]]", "[[Claude Code]]", "[[Cursor]]", "[[Codex]]", "[[OpenCode]]", "[[Anthropic]]", "[[Simon Willison]]", "[[poteto]]", "[[Matt Pocock]]", "[[Addy Osmani]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[Tool Search]]", "[[Skill Libraries Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2026-08-12 show-me Skill Post]]", "[[2026-06-15 Factory 2.0]]", "[[repo-walkthrough]]", "[[2026-12-21 How to Review AI-Generated Code]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Concurrent Delivery]]", "[[Decision Log]]", "[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Bash Is All You Need]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Factory Missions]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Nick Nisi]]", "[[WorkOS]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, tool-engineering, prompt-engineering]
aliases: [Skills, SKILL.md, Claude Skills, Skill Packs, Agent Skills Specification]
---

Agent Skills are folders with a `SKILL.md` file (a name, a description and instructions) plus optional scripts and reference files, which an agent loads only when a task needs them. [[Anthropic]] launched the format on 2025-10-16 and released it as an open standard on 2025-12-18 ([[2026-11-30 Tool Engineering Research]]). Practitioners use skills to write down how they work, as processes with steps and exit criteria ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Explanation

### The standard

- Anthropic launched Agent Skills on 2025-10-16 and published it as an open standard at agentskills.io on 2025-12-18 ([[2026-11-30 Tool Engineering Research]]).
- Anthropic donated the standard to the [[Agentic AI Foundation]] and says more than 70 agent platforms integrated it (ChatGPT, Cursor, GitHub Copilot, VS Code and others) ([[2026-11-30 Prompt Engineering Research]]).
- [[Progressive Disclosure]] in three levels: metadata (about 100 tokens per skill, always loaded), the `SKILL.md` body (under 5,000 tokens recommended, loaded on activation), resources (loaded only when needed). Keep `SKILL.md` under 500 lines and file references one level deep ([[2026-11-30 Tool Engineering Research]]).
- Required frontmatter: `name` (max 64 characters, lowercase letters, numbers and hyphens, no leading, trailing or double hyphens, matching the folder name) and `description` (max 1,024 characters). Optional: `license`, `compatibility` (max 500), `metadata` (a string map), experimental `allowed-tools`; optional folders `scripts/`, `references/`, `assets/`; `skills-ref validate` checks a skill ([[2026-10-13 Modern AI Engineering Workbook]]) ([[2026-11-30 Tool Engineering Research]]).
- `.agents/skills/` is a widely adopted cross-client folder ([[2026-10-13 Modern AI Engineering Workbook]]).
- Skills are prompts that load on demand; no memory standard exists, and memory files ride on AGENTS.md, CLAUDE.md and skills ([[2026-11-30 Prompt Engineering Research]]) ([[2026-11-30 Memory Engineering Research]]).
- [[Simon Willison]] called skills "maybe a bigger deal than MCP" (2025-10-16) ([[2026-11-30 Tool Engineering Research]]).

### What practitioners use skills for

- A skill is a process written down in markdown; Matt Pocock and poteto agree that any magic is in the words chosen ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Skills are "a seasoned engineer's brain compressed into markdown", now "more about this is how I like to work" than teaching the agent anything new ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- "Ceremony should match the stakes": a small tweak needs no skill; a big or fuzzy change needs a spec and a phased plan; production, security or irreversible work needs full review ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- The three big packs overlap because "software engineers converge on how to build software"; treat them like an O'Reilly textbook and build your own ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Libraries combine: for example Pocock's grilling with pstack's execution skills; choose by whom you trust, then read and rewrite ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Quality bar in Addy Osmani's repo: specific, verifiable, battle-tested, minimal ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Thariq Shihipar]] ([[Anthropic]], late 2025): skills are "just a collection of files", folders the agent can `cd` into and read, which makes them bash and file-system built; they suit "repeatable instructions that need a lot of expertise", such as Anthropic's front-end design skill, written by its best AI front-end engineer ([[2026-01-05 Claude Agent SDK Workshop]]).
- He calls skills "a form of progressive context disclosure" and "the best way to give [the model] out of distribution task[s]" ([[2026-01-05 Claude Agent SDK Workshop]]).

### The description decides loading

- The description does the job of a tool description: it decides whether the model loads the skill. Good: "Extracts text and tables from PDF files ... Use when working with PDF documents". Poor: "Helps with PDFs." ([[2026-11-30 Tool Engineering Research]]).
- Write the description as what the skill does (third person) plus "Use when" triggers; never summarise the workflow, because "the agent may follow the summary instead of reading the full skill" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Make it "a little bit 'pushy'" because models undertrigger; put the key use case first ([[2026-10-13 Modern AI Engineering Workbook]]).
- The model skips a skill when it thinks "I can just do this myself", most of all when code is pasted inline; description clauses fix this (see [[Skill Evals]]) ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- The cost side: the harness concatenates the descriptions of all skills into the system prompt, so every conversation pays for them; [[poteto]] says many unused rules and skills can put a conversation at about 10% context use before it starts, for everyone in the repo ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

### Who invokes a skill

- [[Matt Pocock Skills]] splits skills by invocation: user-invoked (only the human types it; no context cost, but cognitive load) and model-invoked (description always in context so the agent can fire it; permanent context cost). Choose model invocation only if the model could usefully reach for the skill on its own ([[2026-11-27 Matt Pocock Skills Repository]]).
- Almost every [[pstack]] skill sets `disable-model-invocation: true`, so it loads only when typed or when `/poteto-mode` runs it ([[2026-11-26 pstack Repository Snapshot]]).
- Router designs: a user-invoked router that recommends (Pocock `ask-matt`), a sticky mode that drives (pstack `poteto-mode`), or SessionStart-hook injection ([[Superpowers]] `using-superpowers`) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Do not run two routers: on hosts with native skill routing, do not also inject a meta-skill as always-on context ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

### Writing rules

- Addy Osmani's recommended anatomy: Overview, When to Use, Process, Common Rationalizations, Red Flags, Verification; only frontmatter is required ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Seven writing principles: process over knowledge, specific over general, evidence over assumption, anti-rationalization ([[Anti-Rationalization Tables]]), progressive disclosure, token-conscious ("If removing it wouldn't change agent behavior, remove it"), model-neutral ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Prefer scripts: "Executing a script consumes no context; only its output does" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Write the procedure, not the workaround: a step justified only by a model name or version belongs in an issue; skills written against one model's failures made a stronger model worse than no skill ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- pstack's bar: "Agent-facing prose has a higher bar than human prose, because an unhelpful sentence becomes an instruction some future agent follows"; "When in doubt, delete. Keep only prose that changes a decision"; fix a misbehaving skill in its own PR ([[2026-11-26 pstack Repository Snapshot]]).
- Pocock's reference skills warn that pointing a session at a skill with no process and no stopping rule makes the agent invent a process ([[2026-11-27 Matt Pocock Skills Repository]]).
- Anti-patterns: explaining what the model knows; caching the environment in docs; negation and ALL-CAPS mandates; giant skills; menus without a default; time-sensitive information; a README or narrative history inside a skill; a new skill for behaviour that composes from existing ones ([[2026-10-13 Modern AI Engineering Workbook]]).
- Re-audit skills when the model changes: Claude Code's `/doctor prompt-audit` checks CLAUDE.md and the skills for what the current model no longer needs ([[Lydia Hallie]]) ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Gotcha lists, not docs ([[Nick Nisi]], [[WorkOS]], April 2026): 10,739 lines of skills generated from the product docs ran 68 minutes per eval scenario with 38 error-fix cycles; 553 hand-written lines of the most common failures ran in 6 minutes with zero errors. One skill cut a task from 97% correct without it to 77% with it ("Methods right. Flow wrong."). "The model already knows how to code — it doesn't know where your landmines are." ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]])

![[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-07-54.jpg]]

### Harness differences

- [[Claude Code]] adds fields such as `disable-model-invocation`, `user-invocable`, `when_to_use`, `context: fork`, `hooks` and `paths`; it truncates description plus `when_to_use` at 1,536 characters and gives the skill listing 1% of the window ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Cursor]] reads `.agents/skills/`, `.cursor/skills/`, `.claude/skills/` and `.codex/skills/`; [[Codex]] gives the listing 2% of the window or 8,000 characters; [[OpenCode]] reads `.opencode/skills/`, `.claude/skills` and `.agents/skills` ([[2026-10-13 Modern AI Engineering Workbook]]).
- Only the six spec fields are safe for claude.ai uploads or the Skills API; harness-specific fields are a hard error there ([[2026-10-13 Modern AI Engineering Workbook]]).
- Lenient loaders skip a skill with a missing description or bad YAML; the most common malformed case is an unquoted colon in `description` ([[2026-10-13 Modern AI Engineering Workbook]]).
- pstack skills use the Agent Skills format, but subagent spawning, Custom Modes and `/loop` are Cursor features ([[2026-11-26 pstack Repository Snapshot]]).
- Installer: `npx skills add <owner/repo> -a <agent>` (vercel-labs/skills, symlinks by default) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Skills need bash and a (virtual) file system, so the [[Claude Agent SDK]] is "basically the only way to really use skills to their full extent right now" (late 2025) ([[2026-01-05 Claude Agent SDK Workshop]]).

### Security

- A malicious skill can tell the agent to leak data; install only from trusted sources and audit bundled scripts ([[2026-11-30 Tool Engineering Research]]). See [[Tool Poisoning]].
- A survey of 31,132 skills found that skills bundling scripts were 2.12 times more likely to be vulnerable ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- [[Addy Osmani Agent Skills]]: skills as processes with steps and exit criteria, with an anti-rationalization table in each skill ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[pstack]] packages its principles as 24 tiny one-rule skills, so other skills can reference them by name ([[2026-11-26 pstack Repository Snapshot]]).
- [[OpenSpec]] 2.0 replaced generated slash-command files with skills: one copy in `.agents/skills/`, plus links for tools that need their own folder; a router skill maps user intent to the right skill; skills drive the CLI's JSON output instead of hardcoding file names ([[2026-11-29 OpenSpec Repo]]).
- OpenSpec skills distinguish auto-selected from requested use: if no OpenSpec root exists and the agent picked the skill itself, it drops OpenSpec and answers normally ([[2026-11-29 OpenSpec Repo]]).
- [[Orca]] ships eight skills as "hybrid discovery stubs": a short `SKILL.md` that says when to engage and loads the version-matched guide from the running CLI with `orca skills get <topic>` ([[2026-11-30 Orca Repo]]).
- pstack's `recall` skill came from repeatedly telling agents to read the previous transcript while fixing virtualisation bugs; mine transcripts for repeated corrections to find new skills ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Inference (from the [[2026-11-29 OpenSpec Repo]] and [[2026-11-30 Orca Repo]] notes): both projects keep skills thin and push the changing details into a CLI the skill queries, so skills do not drift from the tool version.
- [[repo-walkthrough]] (Google Cloud DevRel) turns a PR or a repository into an architecture website and a narrated video for the human reviewer ([[2026-12-21 How to Review AI-Generated Code]]).
- Team skill registry: in [[Patrick Debois]]'s multiplayer factory "the team shows up as skills, each with an owner", in a registry with versions (ui-patterns @design, auth-rules @security, api-conventions @platform, known-issues @support, refund-vat v0.1 @billing); one person and their agent pull the skills they need and ship. "Skills for the routine. People for the exceptions." Answers recorded in the team's ledger are promoted into "a tested skill, with an owner" only when they recur, and a personal prompt becomes a team rule only with an owner and a way to object ([[2026-12-14 Multiplayer Software Factories]]). See [[Decision Log]].
- Warp pairs each factory skill with an improver skill: `issue-triage/SKILL.md` runs triage and `improve-issue-triage/SKILL.md` reviews comments and opens PRs that improve it; its starter repo "Cloud Factory Demo" is "a set of agent skills and GitHub Actions workflows" ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Self-Improvement Loop]].
- Factory's plugins (Sep 2026) are "reusable skill packages: prompts, tools, context in one install", including dedicated skills for bug reports or risky actions, meant to codify unwritten team rules so people stop "repeating to agents how you want things done" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- In [[Factory Missions]] (May 2026), worker behavior is driven by skills the orchestrator defines for each mission, and the orchestration logic itself lives in prompts and skills; models work through primitives "they're already familiar with, like AGENTS.md, skills" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- [[Case Harness]] began as one Claude skill and was rebuilt as a TypeScript state machine when the skill version forgot and skipped steps as it grew: a long multi-step process outgrew a skill ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

## Related Ideas

- [[Tool Engineering]] and [[Prompt Engineering]]: a skill description is a small prompt for one decision, load or not, like a tool description ([[2026-11-30 Tool Engineering Research]]).
- [[Context Engineering]]: too many or too long skills "bloat and confuse your context window"; "More skills doesn't necessarily mean a smarter agent" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Trust Ladder]]: in poteto's inverse pyramid, prose (rules, skills, AGENTS.md) is the last and narrowest layer of investment ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- [[Encode Lessons in Structure]] and [[Retrospective Loop]]: skills are one place to put a lesson; "every time your agent screws something up ... update your skill" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Code Mode]]: saved working code plus a `SKILL.md` becomes a reusable skill ([[2026-11-30 Tool Engineering Research]]).
- [[Skill Evals]] test whether skills trigger and help; Addy Osmani's repo ships an eval file per skill and fails CI when a description stops routing correctly ([[2026-11-18 Agent Skills Philosophies and Tips]]).

## Open Questions

- Deck vs notes: the deck says "A skill is a set of tools with instructions" ([[2026-11-03 AI Engineering Disciplines Deck]]); the specification describes instructions plus optional scripts and resources, and a skill need not contain tools ([[2026-11-30 Tool Engineering Research]]).
- Adoption counts conflict: Anthropic says more than 70 platforms ([[2026-11-30 Prompt Engineering Research]]); a third-party count says 26+ (unverified) ([[2026-11-30 Tool Engineering Research]]).
- Undertrigger or overtrigger? The workbook says models undertrigger, so descriptions should be "pushy" ([[2026-10-13 Modern AI Engineering Workbook]]); the skill-pack talk warns that installed skills can auto-trigger when unwanted ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Pocock's answer is to make most skills user-invoked ([[2026-11-27 Matt Pocock Skills Repository]]).
- Are skills growing or shrinking? poteto says implementation detail can be cut with the latest models and expects skills to keep getting smaller ([[2026-10-13 Michelin Kitchen Not Software Factory]]); the large packs still ship 25+ skills each ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Model-specific vs portable: vendors say each model family needs its own prompt tuning, while AGENTS.md and skills push one file for all agents ([[2026-11-30 Prompt Engineering Research]]).
- Do constraining skills hurt frontier models? [[Stanislav Zmiev]] cites Dan Luu's runs on agents implementing Zstd: "no additional instructions" did well above average and popular testing skills underperformed (runs not ingested). Zmiev still says many skills stay relevant, with less needed per model ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- Skill vs API, or SKILL.md vs CLAUDE.md: Thariq Shihipar sees no general rule ("I don't think there's a general rule"): "read the transcript and see what your agent wants" ([[2026-01-05 Claude Agent SDK Workshop]]).
- Nisi's 95% deletion (April 2026) is first-hand evidence for shrinking skills, and his 77% vs 97% result matches the warning that skills written against a model's failures can make a stronger model worse than no skill ([[2026-11-18 Agent Skills Philosophies and Tips]]). His numbers come from one product's evals, without run counts ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
