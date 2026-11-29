---
type: source
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/mattpocock-skills/CLAUDE]]", "[[raw/software-factories/repos/mattpocock-skills/SCOPE]]", "[[raw/software-factories/repos/mattpocock-skills/GLOSSARY]]", "[[raw/software-factories/repos/mattpocock-skills/CONTRIBUTING]]", "[[raw/software-factories/repos/mattpocock-skills/CHANGELOG]]", "[[raw/software-factories/repos/mattpocock-skills/dot-agents/invocation]]", "[[raw/software-factories/repos/mattpocock-skills/dot-agents/install-block]]", "[[raw/software-factories/repos/mattpocock-skills/dot-agents/writing-docs]]", "[[raw/software-factories/repos/mattpocock-skills/dot-agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies]]", "[[raw/software-factories/repos/mattpocock-skills/dot-agents/adr/0002-ship-as-a-claude-code-plugin]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/new-skills]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/native-question-tool]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/question-limits]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/mainstream-issue-trackers-only]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/subagent-recursion]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/harness-name-collisions]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/frozen-misc-skills]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/setup-skill-verify-mode]]", "[[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/lazy-load-writing-for-agents]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/PHASE-BOUNDARIES]]", "[[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/EXAMPLE-TASKS]]", "[[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/RUNNERS]]", "[[raw/software-factories/repos/mattpocock-skills/skills/in-progress/chief-of-staff/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/to-spec/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/to-tickets/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/implement/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/implement-spec/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/code-review/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/triage/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/wayfinder/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/retro/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/tdd/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/domain-modeling/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/codebase-design/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/productivity/grilling/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL-MECHANICS]]", "[[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement-spec]]", "[[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement]]", "[[raw/software-factories/repos/mattpocock-skills/docs/engineering/code-review]]", "[[raw/software-factories/repos/mattpocock-skills/docs/engineering/to-spec]]", "[[raw/software-factories/repos/mattpocock-skills/docs/engineering/retro]]", "[[raw/software-factories/repos/mattpocock-skills/docs/productivity/wait-what]]", "[[raw/software-factories/repos/mattpocock-skills/AGENTS]]", "[[raw/software-factories/repos/mattpocock-skills/docs/engineering/resolving-merge-conflicts]]", "[[raw/software-factories/repos/mattpocock-skills/docs/engineering/setup-matt-pocock-skills]]", "[[raw/software-factories/repos/mattpocock-skills/skills/deprecated/README]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/README]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/grill-with-docs/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/in-progress/README]]", "[[raw/software-factories/repos/mattpocock-skills/skills/misc/README]]", "[[raw/software-factories/repos/mattpocock-skills/skills/productivity/README]]", "[[raw/software-factories/repos/mattpocock-skills/skills/productivity/grill-me/SKILL]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/pr/CREDITS]]", "[[raw/software-factories/repos/mattpocock-skills/skills/engineering/pr/SKILL]]"]
related: ["[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[Claude Code]]", "[[Agent Skills]]", "[[Software Factory]]", "[[Spec-Driven Development]]", "[[Code Review Agents]]", "[[Context Engineering]]", "[[Agent Loop]]", "[[Grilling]]", "[[Ubiquitous Language]]", "[[Deep Modules]]", "[[Tracer Bullets]]", "[[LLM Wiki]]", "[[Gardening Loops]]", "[[Harness Engineering]]", "[[Loop Contracts]]", "[[Ontology Engineering]]", "[[Pathfinder]]", "[[Progressive Autonomy]]", "[[Retrospective Loop]]", "[[Run Record]]", "[[Skill Libraries Compared]]", "[[Dex Horthy]]", "[[HumanLayer]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, coding-agents, spec-driven-development, context-engineering]
---
Snapshot of [[Matt Pocock]]'s public skill set (github.com/mattpocock/skills, commit bbadaa6, 2026-11-27): 39 small, composable [[Agent Skills]] for coding agents that encode classic engineering practice (alignment by interview, shared domain language, TDD, deep modules, two-axis review) into one main flow from idea to shipped code ([[raw/software-factories/repos/SNAPSHOT]], [[raw/software-factories/repos/mattpocock-skills/README]]).

## Summary

The repo is "Skills For Real Engineers": skills Pocock uses every day, positioned against process-owning frameworks such as GSD, BMAD and Spec-Kit ([[raw/software-factories/repos/mattpocock-skills/README]]). The skills form a main flow (grill, spec, tickets, implement with TDD, two-axis review, retro), with on-ramps for triage, hard bugs and huge foggy efforts ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/SKILL]]). The repo also carries strong conventions for writing documents agents read, a curated scope with a recorded list of rejected ideas, and an in-progress `software-factory` skill that defines a vocabulary for designing a [[Software Factory]] ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL]]).

## Key Points

### Philosophy

- The skills are meant to be small, easy to adapt and composable, to work with any model, and to rest on "decades of engineering experience". Frameworks that own the process "take away your control and make bugs in the process hard to resolve" ([[raw/software-factories/repos/mattpocock-skills/README]]).
- The README names four failure modes of coding agents and a fix for each ([[raw/software-factories/repos/mattpocock-skills/README#Why These Skills Exist]]):
  1. Misalignment ("the agent didn't do what I want"): fix with a grilling session (`/grill-me`, `/grill-with-docs`), the most popular skills, to use "every time you want to make a change".
  2. Verbosity: fix with a shared language (a glossary file, `GLOSSARY.md`) so agents stop using "20 words where 1 will do"; Pocock calls this "the single coolest technique in this repo". Example: "the materialization cascade" replaces a long description.
  3. Code that does not work: fix with feedback loops (static types, browser access, automated tests), above all a red-green-refactor loop (`/tdd`) and a gated debugging loop (`/diagnosing-bugs`).
  4. A ball of mud: agents accelerate software entropy, so the fix is "caring about the design of the code": deep modules, with `/improve-codebase-architecture` run "once every few days".
- Closing claim: "Software engineering fundamentals matter more than ever" ([[raw/software-factories/repos/mattpocock-skills/README#Summary]]).
- The quoted sources are The Pragmatic Programmer, Eric Evans' Domain-Driven Design, Kent Beck's Extreme Programming Explained and John Ousterhout's A Philosophy of Software Design ([[raw/software-factories/repos/mattpocock-skills/README#Why These Skills Exist]]).

### Structure and invocation

- Skills sit in bucket folders: `engineering/` (daily code work), `productivity/` (daily non-code), `misc/` (kept, rarely used, frozen), `in-progress/` (beta, public, not in the plugin), `deprecated/` (empty: retired skills are deleted) ([[raw/software-factories/repos/mattpocock-skills/CLAUDE]], [[raw/software-factories/repos/mattpocock-skills/skills/deprecated/README]]).
- Only `engineering/` and `productivity/` are "promoted": they ship in the Claude Code plugin manifest, are listed in the README, and get a human-facing docs page published at aihero.dev/skills-<name> ([[raw/software-factories/repos/mattpocock-skills/CLAUDE]]).
- The one axis that splits skills is invocation. **User-invoked** skills (`disable-model-invocation: true`) can only be typed by the human; their job is to orchestrate. **Model-invoked** skills keep a model-facing description with trigger phrasing and hold reusable discipline. A user-invoked skill may call model-invoked skills, never another user-invoked one ([[raw/software-factories/repos/mattpocock-skills/dot-agents/invocation]]).
- The test for staying model-invoked: "could the model usefully reach for this autonomously?" Reuse is the reason to extract a skill, not the test ([[raw/software-factories/repos/mattpocock-skills/dot-agents/invocation]]).
- Skills call each other with an explicit "Call the Skill tool with X" instruction, not a bare `/skill` mention or a cross-folder file link; naming the tool "gets a higher hit rate" and stays harness-neutral. One skill per call ([[raw/software-factories/repos/mattpocock-skills/dot-agents/invocation#Dependencies between them]]).
- Every skill that dispatches a subagent says to start it with a fresh context window, because some harnesses (Codex) fork the parent conversation by default ([[raw/software-factories/repos/mattpocock-skills/CLAUDE]]).
- `/setup-matt-pocock-skills` is run once per repo and writes `docs/agents/` files for the issue tracker (GitHub, GitLab, local markdown under `.scratch/`, or "other" as prose), the triage label mapping and the domain-doc layout. The skills are identical everywhere and read these files at run time ([[raw/software-factories/repos/mattpocock-skills/README]], [[raw/software-factories/repos/mattpocock-skills/docs/engineering/setup-matt-pocock-skills]]).
- ADR 0001: only hard-dependency skills (`to-tickets`, `to-spec`, `triage`) carry an explicit "run `/setup-matt-pocock-skills` if not" pointer; soft-dependency skills (`tdd`, `diagnosing-bugs`, `improve-codebase-architecture`) mention the glossary and ADRs vaguely and degrade gracefully ([[raw/software-factories/repos/mattpocock-skills/dot-agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies]]).
- Distribution: a Claude Code plugin in the official `claude-plugins-official` marketplace (accepted 2026-08-05), the repo's own marketplace for Codex, Copilot and VS Code, and skills.sh for editable copies. Plugin and skills.sh are exclusive: install both and you get every skill twice ([[raw/software-factories/repos/mattpocock-skills/dot-agents/adr/0002-ship-as-a-claude-code-plugin]], [[raw/software-factories/repos/mattpocock-skills/dot-agents/install-block#The two routes are exclusive]]).
- Version at the snapshot: 1.3.2 ([[raw/software-factories/repos/mattpocock-skills/CHANGELOG]]).

### The main flow: idea to ship

- `ask-matt` is a user-invoked router over the flows. It recommends the next thing to type and stops; it must read a skill's SKILL.md before stating what it does ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/SKILL]]).
- Main flow ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/SKILL]], [[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement-spec]]):
  1. `/grill-with-docs`: interview to sharpen the idea, writing `GLOSSARY.md` and ADRs inline (use `/grill-me` with no repo).
  2. Optional detour: if a question needs a runnable answer, `/handoff` out, `/prototype`, `/handoff` back.
  3. Multi-session build: `/to-spec`, then `/to-tickets` (tracer-bullet tickets with blocking edges), then either `/implement` per ticket with `/clear` between tickets, or `/implement-spec` for the whole spec in one orchestrated run. Single-session build: `/implement` in the same context.
  4. Building drives `/tdd`; work closes with `/code-review`; `/pr` shapes the PR body.
  5. `/retro` closes the loop by changing the agent's environment, not the code.
  Compact form: `grill-with-docs → to-spec → to-tickets → implement-spec → retro`.
- Context hygiene: keep grilling, spec and tickets in one unbroken context window; each `/implement` starts fresh from its ticket. The limit is the "smart zone", about 150k tokens on current models, inside which the model still reasons sharply ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/SKILL#Context hygiene]]).
- On-ramps: `/triage` for incoming issues you did not create (never for `/to-tickets` output); `/diagnosing-bugs` for hard bugs; `/wayfinder` for a huge, foggy effort, which charts decisions and then hands off to `/to-spec` ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/SKILL#On-ramps]]).
- Phase boundaries: at the gap between two phases, pick one of five moves in order: Continue, `/clear`, `/handoff` (only for a new harness, new directory, colleague, or mid-phase fork), subagent (if the task can run AFK), else `/compact`. `/compact` is "the default, not the first reach". Every move except Continue turns a primary source into a lossy secondary source ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/PHASE-BOUNDARIES#The tree]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/ask-matt/PHASE-BOUNDARIES#Primary and secondary sources]]).

### How the workflow skills work

- **Grilling** maps the subject as a design tree and asks in rounds. Each round asks the whole frontier (every decision whose prerequisites are settled), numbered, with a recommended answer, worded so "yes" accepts it. Facts are the agent's job (look them up with a fresh subagent); decisions are the user's. The session ends when the frontier is empty ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/grilling/SKILL]]).
- `grill-me` is one line ("Call the Skill tool with grilling"); `grill-with-docs` calls `grilling` and `domain-modeling` ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/grill-me/SKILL]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/grill-with-docs/SKILL]]).
- `domain-modeling` writes glossary terms the moment they settle and offers an ADR only when a decision is hard to reverse, surprising without context, and the result of a real trade-off ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/domain-modeling/SKILL#Offer ADRs sparingly]]).
- **to-spec** does not interview; it synthesizes the conversation. It agrees test seams with the user first ("the ideal number is one"), then publishes a spec with Problem Statement, Solution, a long list of user stories, Implementation Decisions, Testing Decisions, Out of Scope and Further Notes, labelled `ready-for-agent`. No file paths or code snippets, except decision-rich snippets from a prototype ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/to-spec/SKILL#Process]]).
- The spec is worth its step only for multi-session work: "the tickets are disposable and the spec is not". After the work ships the spec is a stale snapshot; `GLOSSARY.md` and ADRs are the files meant to last ([[raw/software-factories/repos/mattpocock-skills/docs/engineering/to-spec]]).
- **to-tickets** splits work into tracer-bullet vertical slices (a narrow but complete path through schema, API, UI and tests, demoable alone, sized for one fresh context window), prefactoring first, each with blocking edges. Wide refactors are the exception: sequence them as expand, migrate in batches, contract. The user approves the breakdown before publishing ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/to-tickets/SKILL]]).
- **implement** is short: fetch the ticket, call `tdd` at pre-agreed seams, typecheck often, run the full suite once at the end, call `code-review`, commit. It never reopens the plan ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/implement/SKILL]], [[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement]]).
- A ticket that uses more than 100k tokens is normal; if one keeps going over, split it in `to-tickets`. Several `/implement` sessions in one checkout collide (shared index, HEAD and `refs/stash`) ([[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement]]).
- **implement-spec** reads tickets as a task graph and runs a fresh implementer subagent per ticket on the ready frontier, each in its own worktree and branch, in the background. A merger subagent merges each into one integration branch; one `code-review` runs at the end; one fresh implementer fixes all findings. Communication goes through context pointers, not pasted summaries ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/implement-spec/SKILL#Steps]]).
- Known problems with implement-spec: review run mid-build makes every unbuilt ticket look like a failure (one review-and-fix loop took about four hours); parallel implementers collide on shared files and names; GitHub's blocked-by count only drops when a blocker closes, so the orchestrator must track merges itself; gitignored fixtures can make tests skip in a worktree ([[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement-spec#Common questions]]).
- For truly AFK work, a deterministic loop (Pocock's Sandcastle, a shell script, a CI job) is "faster, cheaper, and more reliable" than agent orchestration ([[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement-spec#Common questions]]).
- **tdd**: tests verify behaviour through public interfaces, only at seams agreed with the user. Anti-patterns: implementation-coupled, tautological, horizontal slicing. Refactoring belongs to review, not the red-green loop ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/tdd/SKILL#Anti-patterns]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/tdd/SKILL#Rules of the loop]]).
- **code-review** reviews `git diff <fixed-point>...HEAD` on two axes in parallel fresh subagents: Standards (repo standards files plus a baseline of 12 Fowler code smells, always judgement calls, repo rules override) and Spec (missing requirements, scope creep, wrong implementations). Reports are never merged or re-ranked, so one axis cannot mask the other ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/code-review/SKILL#Process]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/code-review/SKILL#Why two axes]]).
- Run review from a fresh session where possible; treat findings as hypotheses and check each citation ([[raw/software-factories/repos/mattpocock-skills/docs/engineering/code-review#Common questions]]).
- **triage** moves issues (and external PRs, "an issue with attached code") through two category roles (`bug`, `enhancement`) and five state roles (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). It checks for redundancy and prior rejection, verifies the claim (reproduces the bug), grills if needed, then posts an agent brief, triage notes, or a close. Every AI comment starts with a disclaimer ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/triage/SKILL#Roles]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/triage/SKILL#Triage a specific issue or PR]]).
- **wayfinder** plans, it does not build: a `wayfinder:map` issue is an index of decisions; child "decision tickets" are typed research (AFK), prototype, grilling (HITL) or task. Fog of war (a "Not yet specified" section) graduates into tickets as decisions land. At most one ticket per session, except research tickets ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/wayfinder/SKILL#The Map]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/wayfinder/SKILL#Ticket Types]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/wayfinder/SKILL#Fog of war]]).
- **retro** looks for environment fixes in seven categories (navigation, automated checks, coding standards, global AGENTS.md, tool economy, no-ops, information access) and ranks them by severity. Mechanical mistakes become deterministic checks; judgement calls go in `CODING_STANDARDS.md`, which the reviewer reads, because the review agent has the least context pressure. `CLAUDE.md`/`AGENTS.md` are for navigation pointers and little else ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/retro/SKILL#Steps]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/retro/SKILL#Implementation vs Review]], [[raw/software-factories/repos/mattpocock-skills/docs/engineering/retro]]).

### Software factory vocabulary (in-progress skill)

- A software factory is "a system of agents that turns tickets, PRs and schedules into merged code, deployed on remote infrastructure the user chooses" ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL]]).
- Terms: **task** (a kind of work defined once, run many times: review, explore, implement, ratchet), **trigger**, **run** (one execution on one runner; it never waits for a human, it ends and a later human change triggers a new run), **runner** (disposable; memory lives only in the ticket tracker, git host and orchestrator) ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Tasks and runs]]).
- Service slots: **ticket tracker** (the factory's human interface), **ticket source** (feedback button, monitor, error tracker), **git host**, **orchestrator**, optional **observability platform**. One product can fill several slots ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Services]], [[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Fill every slot]]).
- "Start slow": every trigger is an accelerator; the brakes are automated checks, automated review and human review. Add one trigger at a time, throttled, with human review on every PR, and cap every loop at a few tries before a human ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Start slow]]).
- "Buy the services and build the tasks"; favour an off-the-shelf ticket tracker. Each task answers five questions: trigger, what it reads and writes, what it triggers next, where a human re-enters, what stops two runs doing the same work ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Fill every slot]], [[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Question every task]]).
- Example tasks, by problem: explore (untriaged tickets), implementer, automated review, rework (capped fails), decompose, ratchet (one file off a lint exception list per day), fix (failed factory runs; fixes never chain), architecture (nightly scan), retro (1 in 10 merged PRs, proposes changes to the factory's own instructions) ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/EXAMPLE-TASKS]]).
- Runner types: CI runner, microVM API, bundled agent platform, bring-your-own worker, own VPS or containers; they differ in who owns the agent loop and the machine. Runner choice can differ per task (surveyed 2026-10) ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/RUNNERS]]).

### Chief of staff (in-progress skill)

- `chief-of-staff` delegates the work to fresh background subagents briefed with context pointers and keeps the user conversation in the main session ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/chief-of-staff/SKILL#Delegate]]).
- It remembers in a wiki of interlinked markdown pages with `index.md` and ingest, query and lint operations, which is the [[LLM Wiki]] pattern; the changelog calls it "an LLM wiki" ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/chief-of-staff/SKILL#Remember]], [[raw/software-factories/repos/mattpocock-skills/CHANGELOG]]).
- The wiki is "a historical record": every claim is dated, claims about code cite a commit, and changes add a new claim and mark the old superseded ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/chief-of-staff/SKILL#Write history, not the present]]).
- It runs `retro` on about one in five subagent sessions and uses `to-spec`, `to-tickets` and `implement-spec` for large work ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/chief-of-staff/SKILL#Procedures]]).

### Writing for agents

- A **context pointer** is a reference in context that names out-of-context material and the condition for reaching it (a skill description, an `AGENTS.md` line). Its wording decides when the agent reaches the material ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL#Context pointers]]).
- Two budgets: **context load** (always-loaded tokens on the agent) and **cognitive load** (the human as the index of which documents exist) ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL#The two loads]]).
- Information hierarchy: in-file steps, in-file reference, disclosed reference behind a pointer. Progressive disclosure protects the hierarchy; co-location keeps a concept's rules together; sprawl is the failure mode ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL#Information hierarchy]]).
- Every step needs a clear, demanding completion criterion, or the agent completes prematurely ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL#Steps and completion criteria]]).
- **Leading words**: compact pretrained concepts (tracer bullets, fog of war, tight, red) that anchor behaviour in few tokens. Prompt the positive; negation makes the forbidden behaviour more available ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL#Leading words]]).
- Pruning: one source of truth per meaning; the environment (config, `--help`) is a source of truth, and restating it is a cache; delete **no-ops** (instructions the model already obeys) whole; avoid sediment ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL#Pruning]]).
- A router skill cures the cognitive load of many user-invoked skills ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/writing-for-agents/SKILL-MECHANICS#Router skills]]).
- `wait-what` is three lines long on purpose: a long concision skill leaves the model verbose "because the model copies the length of the skill" ([[raw/software-factories/repos/mattpocock-skills/docs/productivity/wait-what]]).
- Repo prose has no em-dashes ([[raw/software-factories/repos/mattpocock-skills/CLAUDE]]).

### Glossary conventions

- The repo's own `GLOSSARY.md` has Language, Relationships and Flagged ambiguities sections, with an _Avoid_ list per term. Example: "issue tracker" is canonical; "backlog", "backlog manager" are retired ([[raw/software-factories/repos/mattpocock-skills/GLOSSARY#Language]], [[raw/software-factories/repos/mattpocock-skills/GLOSSARY#Flagged ambiguities]]).
- `codebase-design` fixes the deep-module vocabulary: module, interface, implementation, depth, seam (Michael Feathers), adapter, leverage, locality; it bans "component", "service", "API", "boundary" as substitutes ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/codebase-design/SKILL]]).

### Scope and what is out of scope

- An issue stays open only with an observed failure from a real session and a fit with the philosophy; config options, harness-specific branches and personal tweaks belong in your own `CLAUDE.md` or a fork. Size and +1s do not count ([[raw/software-factories/repos/mattpocock-skills/SCOPE#The bar]]).
- No new skills are accepted: "if you can compose the behaviour from existing skills, it doesn't get a new skill"; every skill is permanent maintenance surface ([[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/new-skills#Why this is out of scope]]).
- No harness question tool (e.g. `AskUserQuestion`) for grilling: skills stay harness-neutral, and structured pickers push towards multiple-choice answers ([[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/native-question-tool#Why this is out of scope]]).
- No cap on grilling questions; the user steers in natural language ([[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/question-limits#Why this is out of scope]]).
- Issue trackers: only GitHub, GitLab and local markdown are first-class; each backend hard-codes a CLI shape and is permanent maintenance; Jira and Linear go through the "Other" prose option ([[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/mainstream-issue-trackers-only#Why this is out of scope]]).
- No subagent-recursion guards in skills: the harness owns nesting limits ([[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/subagent-recursion#Why this is out of scope]]).
- Other rejections: no renames to dodge harness built-in names (use `/mattpocock-skills:<name>`), `misc/` is frozen, no verify mode for setup, `retro` always loads `writing-for-agents` ([[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/harness-name-collisions#Why this is out of scope]], [[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/frozen-misc-skills#Why this is out of scope]], [[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/setup-skill-verify-mode#Why this is out of scope]], [[raw/software-factories/repos/mattpocock-skills/dot-out-of-scope/lazy-load-writing-for-agents#Why this is out of scope]]).
- Issues written with AI: one problem per issue, short, repro first, no pasted specs ([[raw/software-factories/repos/mattpocock-skills/CONTRIBUTING#Issues written with AI]]).

### Skill table

User = user-invoked, Model = model-invoked. Purposes from the README and bucket READMEs ([[raw/software-factories/repos/mattpocock-skills/README#Reference]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/README]], [[raw/software-factories/repos/mattpocock-skills/skills/productivity/README]], [[raw/software-factories/repos/mattpocock-skills/skills/in-progress/README]], [[raw/software-factories/repos/mattpocock-skills/skills/misc/README]]).

| Skill | Bucket | Invocation | Purpose |
| --- | --- | --- | --- |
| ask-matt | engineering | User | Router: which skill or flow fits your situation |
| grill-with-docs | engineering | User | Grilling that also updates `GLOSSARY.md` and ADRs inline |
| triage | engineering | User | Move incoming issues and external PRs through triage roles |
| improve-codebase-architecture | engineering | User | Survey for deepening opportunities, HTML report, grill one |
| setup-matt-pocock-skills | engineering | User | Per-repo config: issue tracker, triage labels, doc layout |
| to-spec | engineering | User | Turn the conversation into a spec on the tracker, no interview |
| to-tickets | engineering | User | Split work into tracer-bullet tickets with blocking edges |
| implement | engineering | User | Build a spec or ticket with `tdd`, close with `code-review` |
| implement-spec | engineering | User | Whole spec on one integration branch via parallel subagents |
| wayfinder | engineering | User | Plan a huge effort as a map of decision tickets |
| retro | engineering | User | Suggest environment improvements after a session |
| prototype | engineering | Model | Throwaway code (logic HTML or UI variants) to answer a design question |
| diagnosing-bugs | engineering | Model | Gated loop: red feedback loop, minimise, hypothesise, instrument, fix, regression test |
| research | engineering | Model | Background agent reads primary sources, writes a cited markdown file |
| tdd | engineering | Model | Red-green loop, one vertical slice at a time |
| domain-modeling | engineering | Model | Actively sharpen domain terms, update glossary and ADRs |
| codebase-design | engineering | Model | Deep-module vocabulary and principles |
| code-review | engineering | Model | Two-axis review (Standards, Spec) in parallel subagents |
| pr | engineering | Model | PR body shape: smallest visual, evidence, merge-danger call |
| wizard | engineering | Model | Generate a bash wizard for steps only a human can do |
| grill-me | productivity | User | Stateless relentless interview about a plan |
| handoff | productivity | User | Compact the conversation into a portable handoff file |
| teach | productivity | User | Multi-session teaching in a stateful workspace |
| to-questionnaire | productivity | User | Questionnaire for the one person who holds the answer |
| wait-what | productivity | User | Re-pitch the last message in plain English with glossary terms |
| grilling | productivity | Model | The interview primitive behind all grilling skills |
| writing-for-agents | productivity | Model | How to write skills, AGENTS.md/CLAUDE.md, pointed-at docs |
| loop-me | in-progress | User | Grill yourself into workflow specs over sessions |
| writing-beats | in-progress | User | Shape an article as a journey of beats |
| writing-fragments | in-progress | User | Grill for raw writing fragments into one document |
| writing-shape | in-progress | User | Shape raw material into an article paragraph by paragraph |
| claude-handoff | in-progress | User | Hand off to a fresh background agent via `claude --bg` |
| setup-ts-deep-modules | in-progress | User | dependency-cruiser rules that make TS packages deep modules |
| software-factory | in-progress | User | Shared language for designing a software factory |
| chief-of-staff | in-progress | User | Delegate to fresh subagents, remember in a dated wiki |
| git-guardrails-claude-code | misc | Model | Claude Code hooks that block dangerous git commands |
| migrate-to-shoehorn | misc | Model | Replace `as` assertions in tests with shoehorn |
| scaffold-exercises | misc | Model | Scaffold course exercise directories |
| setup-pre-commit | misc | Model | Husky, lint-staged, Prettier, typecheck and test hooks |

The `pr` skill's Summary section (menu of visuals: pseudocode, call trees, component trees, file trees, Mermaid, diffs, with placement guidance) is copied almost word for word from [[Dex Horthy]]'s `show-me` skill at [[HumanLayer]], aimed at a diff instead of a conversation; it is copied, not depended on, so standalone installs keep working ([[raw/software-factories/repos/mattpocock-skills/skills/engineering/pr/CREDITS]], [[raw/software-factories/repos/mattpocock-skills/skills/engineering/pr/SKILL]]).

A docs page also exists for `resolving-merge-conflicts`, marked archived (removed in v1.3.0, no replacement) ([[raw/software-factories/repos/mattpocock-skills/docs/engineering/resolving-merge-conflicts]]).

## Entities

- [[Matt Pocock]]: author and maintainer.
- [[Matt Pocock Skills]]: the repo itself.
- [[Claude Code]]: primary harness; the skills ship as a Claude Code plugin.
- [[Dex Horthy]] and [[HumanLayer]]: source of the `pr` skill's visual menu (`show-me`).

## Concepts

- [[Agent Skills]]
- [[Software Factory]]
- [[Spec-Driven Development]]
- [[Code Review Agents]]
- [[Context Engineering]]
- [[Agent Loop]]
- [[Grilling]]
- [[Ubiquitous Language]]
- [[Deep Modules]]
- [[Tracer Bullets]]
- [[LLM Wiki]]

## Notable Quotes

- "My agent skills that I use every day to do real engineering - not vibe coding." ([[raw/software-factories/repos/mattpocock-skills/README]])
- "Every trigger is an accelerator. Accelerators without brakes make a slop cannon." ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Start slow]])
- "Buy the services and build the tasks: the tasks carry the user's design, the services are generic." ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/software-factory/SKILL#Fill every slot]])
- "Same context reviewing itself isn't review, it's confirmation bias with a slash command." (a reader, quoted in [[raw/software-factories/repos/mattpocock-skills/docs/engineering/code-review]])
- "Finding facts is your job, never the user's." ([[raw/software-factories/repos/mattpocock-skills/skills/productivity/grilling/SKILL]])
- "a new skill it never mentions, or a stale one it still routes to, is a router that lies." ([[raw/software-factories/repos/mattpocock-skills/CLAUDE]])

## Open Questions

- `software-factory` and `chief-of-staff` are in-progress (beta, not in the plugin) and "can change or disappear without warning" ([[raw/software-factories/repos/mattpocock-skills/skills/in-progress/README]]).
- ADR 0001 names a soft-dependency skill `diagnose`; the skill is now `diagnosing-bugs` ([[raw/software-factories/repos/mattpocock-skills/dot-agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies]]).
- The repo's `CLAUDE.md` and `AGENTS.md` have the same content; it is not stated which one is the source ([[raw/software-factories/repos/mattpocock-skills/CLAUDE]], [[raw/software-factories/repos/mattpocock-skills/AGENTS]]).
- `implement-spec` does not say when to stop after its single fix pass ([[raw/software-factories/repos/mattpocock-skills/docs/engineering/implement-spec#Common questions]]).
- Inference: the `software-factory` "run never waits for a human" rule and the main flow's interactive human gates (seam agreement, ticket approval) describe two different operating modes; the repo does not say how the interactive skills map onto factory tasks.
