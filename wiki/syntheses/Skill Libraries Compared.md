---
type: synthesis
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]"]
related: ["[[Agent Skills]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[Orca]]", "[[Skill Evals]]", "[[Spec-Driven Development]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Orchestration Engineering]]", "[[Grilling]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[TLA+]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, skill-libraries]
aliases: [Skill Packs Compared, Skill Library Comparison]
---

The agent skill libraries in the wiki answer different questions: [[Matt Pocock Skills]] asks "Do we agree on what we're building?", [[pstack]] asks "Can you prove it works?", and [[Addy Osmani Agent Skills]] asks "Did we follow the whole process?" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). [[Superpowers]] is one strict brainstorm, plan, execute, review loop, known in the wiki only through other projects' descriptions ([[2026-11-23 Addy Osmani Agent Skills Repo]]). [[Orca]]'s skills are thin stubs that teach agents to use the Orca CLI, so they are a different kind of library ([[2026-11-30 Orca Repo]]).

## Question

How do the agent skill libraries in the wiki compare, and when would you pick each? Dimensions: philosophy, lifecycle coverage, planning versus "the code is the spec", verification, review, orchestration and subagents, skill evals, host support, size.

## Analysis

### At a glance

| Dimension | Matt Pocock Skills | pstack | Addy Osmani Agent Skills | Superpowers (second-hand) | Orca skills |
| --- | --- | --- | --- | --- | --- |
| Philosophy | Agree first; small, composable, hackable; against frameworks that own the process | "Less, but higher quality code"; go deep first, then parallel | Force a senior engineer's discipline; full SDLC with gates | One strict loop with subagent-driven development | Use the running CLI; "do not invent flags from memory" |
| Lifecycle | Grill to spec to tickets to implement to review to PR to retro; thin after Build | Investigation, fixes, features, perf, shipping, autopilot (22 playbooks) | Define, Plan, Build, Verify, Review, Ship, including CI/CD, observability, deprecation | Brainstorm, plan, execute, review; deep on the inner build loop | Not a lifecycle: CLI, orchestration, computer use, emulators, plugins |
| Planning | Grilling, `to-spec`, `to-tickets` | No planning skill: "the best spec is code"; plan only on request | Spec first: "Code without a spec is guessing" | Socratic brainstorm to a dated spec, then a plan | Not covered |
| Verification | Feedback loops, `tdd`, `diagnosing-bugs` | Prove It Works, generated verify skills, formal verification | Evidence checklist in every skill; TDD; browser testing | TDD (described as a strength) | Repo rule: prove by running, tests are the exception |
| Review | `code-review`: two parallel subagents (Standards, Spec) | `/interrogate`, fresh verifier per PR, cross-model panels | `/review`, `/ship` personas to GO/NO-GO | Per-task reviewer, whole-branch review | Human review tools: Annotate AI Diff, Attribution |
| Orchestration | `implement-spec`: worktree subagents plus merger | `/poteto-mode` drives; `/arena`, `/swarm`, autopilot | The person is the orchestrator; depth at most 1 | Fresh subagent per task, worktrees | Runs, Tasks, Dispatches; up to about 4 workers |
| Skill evals | None in repo | Blinded Eval playbook | Three tiers, CI floor 95% rank-1 | TDD for skills, pressure tests; suite in a separate repo | Not stated |
| Host | Claude Code first; Codex, Copilot, Gemini CLI, skills.sh | Cursor first; Claude Code adapter | `npx skills` (70+ agents) plus about ten native hosts | Session-start hook router | `npx skills add`; Orca runs any CLI agent |
| Size | 39 SKILL.md (27 engineering and productivity) | 35 skills, 24 principles, 22 playbooks | 26 skills, 5 personas, 10 commands | About 14 skills | 8 stubs |

Sources for the table: ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]) ([[2026-11-27 Matt Pocock Skills Repository]]) ([[2026-11-26 pstack Repository Snapshot]]) ([[2026-11-23 Addy Osmani Agent Skills Repo]]) ([[2026-11-18 Agent Skills Philosophies and Tips]]) ([[2026-10-13 Modern AI Engineering Workbook]]) ([[2026-11-30 Orca Repo]]). Each row is cited in detail below.

### Philosophy

- Matt Pocock Skills target four failure modes (misalignment, verbosity, broken code, ball of mud) with small composable skills that work with any model and are meant to be hacked ([[2026-11-27 Matt Pocock Skills Repository]]). The README positions the pack against GSD, BMAD and Spec-Kit, which "take away your control" ([[2026-11-27 Matt Pocock Skills Repository]]).
- pstack aims for "less, but higher quality code" and "fearless parallelism": trust one deep agent to write verifiable code, then run many ([[2026-11-26 pstack Repository Snapshot]]). Its 24 one-rule principle skills let users steer by name ("apply prove it works") ([[2026-11-26 pstack Repository Snapshot]]).
- Addy Osmani Agent Skills starts from the claim that agents take the shortest path and skip specs, tests and security reviews, so skills must force a senior engineer's discipline ([[2026-11-23 Addy Osmani Agent Skills Repo]]). It has eleven core philosophies, including "the person is the orchestrator" and "measure the skills" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Superpowers is a skill pack and development method by Jesse Vincent (obra) built around one strict loop ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The skill-pack talk lists it with BMAD as a spec-driven approach ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Invocation divides Pocock and Superpowers: Pocock calls Superpowers "primarily model invoked" and keeps his own skills mostly user-invoked, trading context load on the agent for cognitive load on the user and avoiding the unpredictability of model routing ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Orca is a desktop agent IDE; its eight skills are "hybrid discovery stubs" that load a version-matched guide from the running CLI ([[2026-11-30 Orca Repo]]). Inference: Orca's skills teach a tool, not a way of building software, so they complement a methodology pack rather than compete with one.

### Lifecycle coverage

- Pocock's `ask-matt` router recommends a main flow: `grill-with-docs`, an optional prototype detour, `to-spec`, `to-tickets`, `implement` or `implement-spec` with `tdd` inside, `code-review`, `pr`, then `retro`; on-ramps are `triage`, `diagnosing-bugs` and `wayfinder` ([[2026-11-27 Matt Pocock Skills Repository]]). Addy Osmani's comparison calls its lifecycle coverage thin after Build ([[Matt Pocock Skills]]).
- pstack has 22 playbooks, from Investigation, Bug fix and Perf issue to Shipping, Autonomous run and Autopilot-full; the Opening a PR playbook runs at the end of every other one ([[2026-11-26 pstack Repository Snapshot]]).
- Addy Osmani Agent Skills covers Define, Plan, Build, Verify, Review and Ship ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The talk says it is the only one of the three packs it compares that covers CI/CD, observability, deprecation and shipping ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Superpowers is deep on the inner build loop: TDD, debugging, planning, review and skill authoring ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Orca's skills cover `orca-cli`, `orchestration`, `orca-computer-use`, `orca-linear`, two emulators, `orca-per-workspace-env` and `orca-plugin-authoring` ([[2026-11-30 Orca Repo]]).

### Planning versus "the code is the spec"

- Pocock puts effort up front: [[Grilling]], a glossary, ADRs, specs and tickets ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). `to-spec` records decisions already made and asks no new questions; `to-tickets` splits the plan into vertical-slice tickets sized to one fresh context window ([[2026-11-27 Matt Pocock Skills Repository]]).
- pstack has no planning skill by design: "i don't believe in planning. the best spec is code"; the Multi-phase plan playbook writes a plan only on request and waits for an explicit go ([[2026-11-26 pstack Repository Snapshot]]). pstack plans through code: prototypes answer open questions, and adversarial review of an abstract plan "invents risks that will never happen" ([[Spec-Driven Development]]).
- Addy Osmani's pack says "Code without a spec is guessing" and never writes spec and plan in the same turn; a two-line spec is fine for small tasks ([[Spec-Driven Development]]). `/build auto` needs a spec, a plan and one unambiguous approval ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Superpowers turns Socratic brainstorming into a dated spec, then writes plans for "an enthusiastic junior engineer with poor taste and no context" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The talk's middle ground: "ceremony should match the stakes"; only a big or fuzzy feature needs a spec and a phased plan ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

### Verification

- pstack puts the most weight here: "the build passed doesn't count as evidence" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). `/create-verification-skill` generates a project-local verify skill with a feature map, and pstack ships skills for [[TLA+]]-based formal verification ([[2026-11-26 pstack Repository Snapshot]]). See [[Agent Verification]].
- Addy Osmani's skills end with a verification checklist where each item needs evidence (test output, build output, runtime data, screenshot) ([[Agent Verification]]).
- Pocock routes "the code doesn't work" to feedback loops, `tdd` and `diagnosing-bugs`; the `pr` skill ranks evidence, with screenshots top for visual changes ([[2026-11-27 Matt Pocock Skills Repository]]) ([[Agent Verification]]).
- Orca's own repo instructions say "Tests are the exception. Prove a change by running it" ([[2026-11-30 Orca Repo]]).
- TDD differs: Pocock's `tdd` keeps refactoring out of the red-green loop and tests only at seams agreed with the user ([[2026-11-27 Matt Pocock Skills Repository]]); Addy's `test-driven-development` runs RED, GREEN, REFACTOR ([[2026-11-18 Agent Skills Philosophies and Tips]]); pstack's `/tdd` applies only when a cheap local test path exists: "Prefer no new test over a bad test" ([[2026-11-26 pstack Repository Snapshot]]).

### Review

- Pocock's `code-review` runs two parallel fresh subagents, Standards and Spec, reported side by side and never reranked; subagent output "is a hypothesis, not evidence" ([[Code Review Agents]]).
- pstack's `/interrogate` keeps a finding only if rerunning its command shows a failure; the Shipping playbook counts only a verdict from a fresh verifier that did not write the code; "Green CI and an approving bot review are not verdicts" ([[2026-11-26 pstack Repository Snapshot]]). Review panels mix model vendors ([[pstack]]).
- Addy Osmani's `/ship` fans out code-reviewer, security-auditor and test-engineer personas in one turn and outputs `Ship Decision: GO | NO-GO` with a rollback plan ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Doubt-driven development adds a fresh-context doubter during the build, not only at the end ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Superpowers has a task reviewer that checks spec compliance and code quality per task and a whole-branch review on the most capable model; it consolidated to a single task reviewer for about twice the speed and half the tokens ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Orca supports human review: Annotate AI Diff sends line comments back as one batch, and Attribution marks AI-written lines ([[2026-11-30 Orca Repo]]).

### Orchestration and subagents

- Router styles differ: Pocock's `ask-matt` recommends, pstack's `/poteto-mode` drives as a sticky mode, and Superpowers injects `using-superpowers` with a SessionStart hook ([[2026-10-13 Modern AI Engineering Workbook]]). Addy's pack injects its meta-skill only on hosts without native routing, to avoid two routers ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Pocock: `implement-spec` runs fresh implementer subagents in their own worktrees and a merger subagent; every skill that dispatches subagents starts them with a fresh context ([[2026-11-27 Matt Pocock Skills Repository]]). Subagent recursion guards are out of scope: the harness should stop infinite loops ([[2026-11-27 Matt Pocock Skills Repository]]).
- pstack: `/arena` races candidates with a cross-vendor judge, `/swarm` partitions work across cloud workers, and Autopilot-full gives one owner agent per PR with a swarm of fresh verifiers ([[2026-11-26 pstack Repository Snapshot]]).
- Addy: "The user (or a slash command) is the orchestrator. Personas do not invoke other personas"; a full-lifecycle orchestrator agent loses detail at each hand-off and uses about twice the tokens ([[2026-11-23 Addy Osmani Agent Skills Repo]]) ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Superpowers: a fresh subagent implements each task, and git worktrees isolate parallel work ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Orca: Runs, Tasks, Dispatches, Messages and Decision gates; the orchestration skill starts up to about four workers, then ends the turn ([[2026-11-30 Orca Repo]]). See [[Orchestration Engineering]].

### Skill evals

- Addy Osmani's pack has the most built-out [[Skill Evals]]: structural and trigger tiers in CI (95% rank-1 floor) and an on-demand behavioural tier, with an eval file per skill ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- pstack's Eval playbook is blinded: candidates never see eval words, and a judge on another model family sees sanitized labels ([[2026-11-26 pstack Repository Snapshot]]).
- Superpowers applies TDD to skills: no skill ships without a failing pressure test first; its eval suite moved to a separate repo ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Addy's behavioural runner follows Superpowers' bash plus `claude -p` pattern ([[Skill Evals]]).
- Matt Pocock Skills has no in-repo evals, per Addy Osmani's comparison ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Its governance keeps an issue open only with an observed failure in a real session ([[2026-11-27 Matt Pocock Skills Repository]]).
- The wiki has no information on evals for Orca's skills.

### Host support

- Matt Pocock Skills: Claude Code plugin in the official marketplace; Codex and Copilot through the repo's marketplace; Gemini CLI by copying; other agents through skills.sh; plugin and skills.sh are exclusive ([[2026-11-27 Matt Pocock Skills Repository]]).
- pstack: Cursor first; Claude Code through an adapter that skips Cursor-only features; subagent spawning, Custom Modes and `/loop` are Cursor features; it depends on `cursor-team-kit` ([[2026-11-26 pstack Repository Snapshot]]).
- Addy Osmani Agent Skills: `npx skills add` for 70+ agents, plus native integrations for Claude Code, Cursor, Gemini CLI, OpenCode, Copilot, Kiro, Codex and others ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The talk calls it the most team-friendly and portable ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Superpowers: the wiki records only the SessionStart hook router and the `claude -p` eval runner ([[2026-10-13 Modern AI Engineering Workbook]]) ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Inference: Claude Code is at least one host; the wiki does not list others.
- Orca: skills install with `npx skills add` and update in place; Orca runs Claude Code, Codex, Cursor CLI, OpenCode and other CLI agents ([[2026-11-30 Orca Repo]]).

### Size

- Pocock: 39 SKILL.md files at commit bbadaa6: 27 in the engineering and productivity buckets, 8 in-progress (not in the plugin) and 4 frozen ([[Matt Pocock Skills]]); promoted skills averaged about 69 lines at an earlier commit, and some are 7 lines ([[2026-10-13 Modern AI Engineering Workbook]]).
- pstack: 35 skills, 24 principle skills of a few sentences each, 22 playbooks and 2 subagents ([[2026-11-26 pstack Repository Snapshot]]) ([[pstack]]).
- Addy Osmani: 26 skills, 5 personas, 10 commands, 7 checklists, 3 hooks ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Superpowers: about 14 skills ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Orca: 8 short stubs that load guides on demand ([[2026-11-30 Orca Repo]]).
- Size has a cost: too many or too long skills "bloat and confuse your context window" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

### Combining libraries

- Cherry-pick single skills across packs, but never run two as the active router ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- poteto and Pocock describe Pocock's grilling and wayfinder combined with pstack's execution skills ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- The talk: treat the packs "like an O'Reilly textbook", read them, steal what works and build your own ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Conclusion

No single library wins; each fits a different situation:

- Matt Pocock Skills fits a fuzzy problem or a codebase you will live with for years ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Tradeoff: strong on alignment and design, thin after Build, no in-repo evals ([[Matt Pocock Skills]]).
- pstack fits gnarly work: bugs you cannot reproduce, swarms and arenas, migrations, long-running or overnight agents ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Tradeoff: strongest on proof and parallelism, but Cursor-centred and tuned to multi-model budgets; poteto warns no skill library makes this easy on its own ([[2026-11-26 pstack Repository Snapshot]]) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Addy Osmani Agent Skills fits a team shipping to production that wants a predictable process ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Tradeoff: widest lifecycle, host support and eval coverage, with the most ceremony per phase ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Superpowers fits long, autonomous, reasoning-heavy work with few stops, and is the most process-heavy on small changes ([[Superpowers]]). Tradeoff: the wiki's evidence is second-hand.
- Orca's skills fit only if you run agents inside Orca. Inference: they pair with any methodology pack above.
- Across all of them: ceremony should match the stakes ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Open Questions

- Superpowers has no primary snapshot in the wiki; its counts and recent direction come from a competitor's comparison doc ([[Superpowers]]).
- Does Pocock reject Superpowers? The talk says Pocock thinks BMAD, Spec-Kit and Superpowers "take away your control" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]); the README names GSD, BMAD and Spec-Kit, not Superpowers ([[2026-11-27 Matt Pocock Skills Repository]]); OpenSpec maintainers group Pocock's skills with Superpowers as serving a similar purpose ([[2026-11-29 OpenSpec Repo]]).
- Counts disagree: Pocock's pack is 39 at bbadaa6, 38 at an earlier commit, and "about 30" in Addy's comparison ([[Matt Pocock Skills]]); Addy's pack is 26 skills and 5 personas in the repo but 25 and 4 in the talk ([[Addy Osmani Agent Skills]]).
- Is Pocock's pack SDLC-shaped or anti-framework? The talk says it "still falls in with the traditional SDLC"; the README frames it against process-owning frameworks ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Cross-session memory: Addy's comparison says none of its three packs solves it ([[2026-11-23 Addy Osmani Agent Skills Repo]]); Pocock's in-progress `chief-of-staff` keeps memory in an LLM Wiki ([[2026-11-27 Matt Pocock Skills Repository]]), and pstack's `/recall` rebuilds context from transcripts ([[2026-11-26 pstack Repository Snapshot]]). Neither is assessed by Addy's comparison.
- Who should orchestrate? Addy says the person, and warns that orchestrator agents lose detail ([[2026-11-18 Agent Skills Philosophies and Tips]]); pstack's `/poteto-mode` and Superpowers' loop let the agent drive ([[2026-10-13 Modern AI Engineering Workbook]]). The only head-to-head is one single-task experiment (Superpowers ~12 vs agent-skills ~8 minutes to code) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Tests as proof: Addy and Pocock center TDD, while pstack prefers no test over a bad one and Orca's repo makes tests the exception ([[2026-11-18 Agent Skills Philosophies and Tips]]) ([[2026-11-26 pstack Repository Snapshot]]) ([[2026-11-30 Orca Repo]]).
- Library contents change between snapshots, for example pstack had 23 playbooks at dbf4981 and 22 at b7b93c3 ([[pstack]]).
