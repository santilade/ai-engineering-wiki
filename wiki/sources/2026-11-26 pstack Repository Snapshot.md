---
type: source
created: 2026-11-30
updated: 2026-12-29
confidence: high
status: current
sources: ["[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]"]
related: ["[[pstack]]", "[[poteto]]", "[[Cursor]]", "[[Claude Code]]", "[[Grok Bot]]", "[[Benny]]", "[[TLA+]]", "[[Agent Skills]]", "[[Encode Lessons in Structure]]", "[[Agent Verification]]", "[[Feature Map]]", "[[Formal Verification]]", "[[AI Slop]]", "[[Orchestration Engineering]]", "[[Code Review Agents]]", "[[Test-Driven Development]]", "[[Spec-Driven Development]]", "[[Retrospective Loop]]", "[[Skill Evals]]", "[[Progressive Autonomy]]", "[[Context Engineering]]", "[[One-Way and Two-Way Doors]]", "[[Decision Log]]", "[[Deterministic Agent Guardrails]]", "[[Inner Loop and Outer Loop]]", "[[Trust Ladder]]", "[[Dark Factory]]", "[[Architecture Decision Records]]", "[[Issue Triage]]", "[[Worktree Isolation]]", "[[Organic Architecture]]", "[[Prototyping]]", "[[Reward Hacking]]", "[[Definition of Done]]", "[[Software Factory]]", "[[Build the Lever]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[Spec Frameworks Compared]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[Agent Conflict Resolution]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, cursor, claude-code, verification, multi-agent, coding-agents]
---

Snapshot of pstack ("poteto stack"), the Cursor plugin in which [[poteto]] packages the skills, principles and playbooks they use daily to ship code at [[Cursor]]. Copied from https://github.com/cursor/plugins/tree/main/pstack at commit b7b93c3 (2026-11-26); the snapshot holds the markdown files only (149 files), so helper scripts that the skills call are not included ([[raw/software-factories/repos/SNAPSHOT]]).

## Summary

- [[pstack]] answers the claim that AI writes too much slop code: the goal is "less, but higher quality code", not more lines, and "fearless parallelism" comes from trusting one deep agent to write verifiable code before running many ([[raw/software-factories/repos/pstack/README]]).
- The plugin has one entry point, `/poteto-mode`, which matches a task to one of 22 playbooks, copies the playbook's steps into the todo list, and calls the other skills as the steps need them ([[raw/software-factories/repos/pstack/README]]).
- Contents: 35 skills (including the mode skill), 24 one-rule principle skills, 22 playbooks, 2 subagent definitions, a 10-page guide, a [[Claude Code]] adapter, and a dormant automation pack called [[Benny]] ([[raw/software-factories/repos/pstack/README]]).
- License: MIT. Install in Cursor with `/add-plugin pstack`; in Claude Code with `/plugin marketplace add cursor/plugins` then `/plugin install pstack@cursor-plugins`, where commands take a `pstack:` prefix ([[raw/software-factories/repos/pstack/README]]).
- The author: "i've worked with millions of lines of code at Meta, Netflix, and Cursor. i'm also on the react core team where i help build and maintain react compiler" ([[raw/software-factories/repos/pstack/README]]).

## Key Points

### How `/poteto-mode` works

- Non-negotiable triggers: restate the goal and the smallest change first; code starts by naming the data shape; a change across a function boundary runs `architect`; fan-out runs `swarm`; a bakeoff runs `arena`; a contested design runs `interrogate`; all prose runs `unslop`; docs and PR text run `technical-writing`; before commit run `/deslop`; before review run `no-comments`; a measured number runs `benchmark-checklist`; long or unattended work runs `show-me-your-work` ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]).
- The reply must name each principle that shaped a decision and the specific choice it changed, citing only principles whose skill file the agent read in that session ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]).
- Every spawned agent's kickoff starts with `Read <path>/worker.md before anything else.`; `worker.md` sets operator rules: the kickoff bar is the whole bar, never show a person a question, decide reversible calls, stop only for a deploy, deleted data, a force-push to a shared branch or an outside message, open PRs ready (not draft), title `type(scope): subject`, body at most 40 lines with `Why / What changed / Scope / Tradeoffs / Blast Radius / Verification` ([[raw/software-factories/repos/pstack/skills/poteto-mode/worker]]).
- Autonomy: "Just do it" for reversible work and external actions such as team chat and ticket updates; always pause for irreversible writes (force-push to shared branches, deploys, data deletion, customer messages); "going to bed" or "run until done" are session overrides; "No is an acceptable answer", candor over sycophancy ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]).
- Subagents: use `subagent_type: "poteto-agent"`, run in background, pass file pointers not inlined context, set an explicit model per role; prefer fresh subagents over resumed ones; "You own every subagent's work" ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]).
- Reply style: short declarative sentences, no long dash, no colon as connector, each claim with evidence or a label (measured, inferred, guess), "Never hand the human a check you could run" ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]).
- Keeping the mode on across turns: Option+Enter / Alt+Enter makes it a Cursor Custom Mode; plain Enter attaches it to one message only ([[raw/software-factories/repos/pstack/README]]).

### Model roles (as of commit b7b93c3)

- Defaults: code, prose and judgment on `claude-opus-5-5-xhigh-fast`; trivial mechanical edits and verification on `claude-opus-5-5-high-fast`; review and design panels with one runner each on `claude-fable-5-2-high`, `claude-opus-5-5-high-fast` and `gemini-4-neon-xhigh` ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]).
- No role runs above xhigh. Fable 5.2 runs outside a panel only when the user names it or after two Opus 5.5 runs of the same brief fail their check; "Difficulty alone never qualifies" ([[raw/software-factories/repos/pstack/skills/poteto-mode/SKILL]]).
- `/setup-pstack` detects available models, asks for a budget (`large` = xhigh, `medium` = high, `small` = medium), and writes `~/.cursor/rules/pstack-models.mdc` (or `~/.claude/rules/pstack-models.md` in Claude Code) with one line per role; `auto` or `inherit-parent` runs a role on the parent chat model ([[raw/software-factories/repos/pstack/skills/setup-pstack/SKILL]], [[raw/software-factories/repos/pstack/docs/guide/01-setup]]).
- Several skills use multi-model workflows on purpose: "every frontier model has its strengths and weaknesses" ([[raw/software-factories/repos/pstack/README]]).

### The 22 playbooks

- **Investigation**: read-only question; output Overview / Key Concepts / How It Works / Where Things Live / Gotchas, or a recommendation with a trade-offs table ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/investigation]]).
- **Bug fix**: reproduce on the real surface, binary-search the cause with runtime evidence, `architect` if the fix crosses a function boundary, failing repro committed before the fix; "Belt-and-suspenders that 'might help' is a hypothesis, not a fix" ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/bug-fix]]).
- **Perf issue**: baseline trace first, then seven performance mantras in order: don't do it, don't do it again, do it less, do it later, do it when they're not looking, do it concurrently, do it cheaper ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/perf-issue]]).
- **Hillclimb**: one metric, a frozen and vetted measurement harness, one hypothesis per iteration, keep or revert, one commit per accepted win, `decision.tsv` log, a stop predicate with a target and a floor on attempts ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/hillclimb]]).
- **Runtime forensics**: diagnose a live symptom (leak, idle CPU spin, glitch) by instrumenting the running process; diagnosis only ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/runtime-forensics]]).
- **Trace forensics**: diagnose a captured artifact (cpuprofile, trace, spindump, heap snapshot) by loading it into sqlite and walking to the hot frame ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/trace-forensics]]).
- **Feature**: trace, `architect`, a four-item throughput checkpoint (blocking first steps, independent workstreams, shared mutable state, smallest safe decomposition), delegate code with a named data shape, verify on the matching surface ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/feature]]).
- **Refactoring**: pin behavior first with a characterization test or equivalence harness ("Type check and lint are not a pin"), subtract before adding, no compatibility shims, revert if reader load does not drop ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/refactoring]]).
- **Prototype**: throwaway sketches in a scratch dir, variants behind one switcher, decide from screenshots or observed timing; the one playbook where speed beats polish ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/prototype]]).
- **Visual parity**: pixel-exact equivalence by image diff against a frozen baseline; no harness or baseline edits ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/visual-parity]]).
- **Authoring a skill**: use Cursor's built-in `create-skill`, validate frontmatter and links, "When in doubt, delete. Keep only prose that changes a decision" ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/authoring-a-skill]]).
- **Eval**: blinded test of a skill or prompt change; candidates never see words like "eval", "judge" or "benchmark", one judge on another model family, chain-following graded from transcripts not self-report ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/eval]]).
- **Babysit**: drive a PR to merge-ready in order conflicts, threads, CI; never rebase or force-push; skeptical Bugbot triage per a fix / dismiss / ask rubric; never merges ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/babysit]], [[raw/software-factories/repos/pstack/skills/poteto-mode/references/bugbot-triage]]).
- **Shipping**: one fresh verifier agent per PR posts `PASS`, `PASS+NOTES` or `FAIL`; land only the contiguous verified run from the bottom; `git patch-id` decides whether an old verdict still covers a rebased head; "Green CI and an approving bot review are not verdicts" ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/shipping]]).
- **Autonomous run**: state a checkable exit predicate, wake with Cursor's `/loop`, smallest change per iteration, log each iteration, "A plateau is not a stop", never relax the predicate ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autonomous-run]]).
- **Autopilot-full**: a queue of independent PRs, one owner agent per PR (a Cursor cloud agent) from build to merge, a swarm of fresh verifiers at the code-ready head, an hourly `/loop` audit that replaces stuck agents ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autopilot-full]]).
- **Autopilot-stack**: Autopilot-full without the merge; stops at verified PRs for the operator to land ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/autopilot-stack]]).
- **Session pickup**: resume another agent's work; the prior trail is authoritative, do not redo finished work ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/session-pickup]]).
- **Pause safely**: finish or back out of the current step, commit a `wip:` checkpoint, write a resume note ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/pause-safely]]).
- **Multi-phase plan**: the plan is the deliverable; one section per PR with unit, live and perf verification boxes; "Tests alone are not sufficient verification"; execution waits for an explicit go ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/multi-phase-plan]]).
- **Worktree cleanup**: audit worktrees and iOS simulators with a script, cross-check pinned chats, pause before deleting uncommitted work ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/worktree-cleanup]]).
- **Opening a PR**: run at the end of every other playbook; worktree off trunk, small ordered commits, `/deslop`, conventional-commits title, briefing body under 40 lines, open ready ([[raw/software-factories/repos/pstack/skills/poteto-mode/playbooks/opening-a-pr]]).

### The 35 skills

- `/poteto-mode`: default entry point for any non-trivial task ([[raw/software-factories/repos/pstack/README]]).
- `/poteto-help`: answers questions about pstack, hands back a prompt to send, does not start the work because "a pstack run spends real tokens" ([[raw/software-factories/repos/pstack/skills/poteto-help/SKILL]]).
- `/setup-pstack`: per-role model and budget config; then offers once each to generate a verification skill and a formal verification skill ([[raw/software-factories/repos/pstack/skills/setup-pstack/SKILL]]).
- `/in-your-own-words`: agent restates the user's goal and problem before starting ([[raw/software-factories/repos/pstack/skills/in-your-own-words/SKILL]]).
- `/sharpen`: rewrites a prompt "deeper, not bigger": what a top professional would add, the rawest material, their methods and tools, and an outside check of correctness ([[raw/software-factories/repos/pstack/skills/sharpen/SKILL]]).
- `/reframe`: gives 8 to 12 expert terms ranked by impact, each with a checked link to a real project, plus terms from 2 or 3 neighboring fields, then rewrites the user's description ([[raw/software-factories/repos/pstack/skills/reframe/SKILL]]).
- `/how`: one read-only subagent writes an architectural explanation for a senior engineer ([[raw/software-factories/repos/pstack/skills/how/SKILL]]).
- `/why`: answers from the record (commits, PR discussions), marks inferences, says what the record does not answer ([[raw/software-factories/repos/pstack/skills/why/SKILL]]).
- `/teach`: runs `how` and `why` and builds one plain explanation diagram by diagram ([[raw/software-factories/repos/pstack/skills/teach/SKILL]]).
- `/recall`: rebuilds recent context from the user's own chat transcripts plus the shared record (issues, reverted fixes, live errors) into a capsule with status-tagged threads ([[raw/software-factories/repos/pstack/skills/recall/SKILL]]).
- `/ketchup`: read-only catch-up on what changed in the chat since the user's last message, with every decision waiting on the user ([[raw/software-factories/repos/pstack/skills/ketchup/SKILL]]).
- `/ketchup-video`: the same catch-up as a short subtitled slide video ([[raw/software-factories/repos/pstack/skills/ketchup-video/SKILL]]).
- `/blast-radius`: finds what a change breaks outside the diff and proves the one fact the change is safe because of, ranking evidence from "You said so" (worthless) to "You reproduced it in the running app" ([[raw/software-factories/repos/pstack/skills/blast-radius/SKILL]]).
- `/architect`: trace the systems, sketch two shapes, pick the one where each piece of state has one owner and callers need to know least ([[raw/software-factories/repos/pstack/skills/architect/SKILL]]).
- `/arena`: N parallel candidates on one brief, a read-only cross-judge from another vendor, pick a base, graft the best parts by hand, verify ([[raw/software-factories/repos/pstack/skills/arena/SKILL]]).
- `/swarm`: N cloud workers across slices or race arms, each reporting `PASS`, `ISSUES` or `BLOCKED`, one aggregated report ([[raw/software-factories/repos/pstack/skills/swarm/SKILL]]).
- `/interrogate`: adversaries on different models try to break a diff; a finding survives only if rerunning its command shows a failure that breaks the intent; reports, applies nothing ([[raw/software-factories/repos/pstack/skills/interrogate/SKILL]]).
- `/automate-me`: mines the user's transcripts and drafts a personal `<name>-mode` skill ([[raw/software-factories/repos/pstack/skills/automate-me/SKILL]]).
- `/make-bot-ui`: builds a local page whose buttons wake a [[Grok Bot]] over a webhook routine, keeping the sender key server-side, optionally on Tailscale ([[raw/software-factories/repos/pstack/skills/make-bot-ui/SKILL]]).
- `/reflect`: mines the transcript for durable lessons and proposes skill edits as Accepted / Rejected / Backlog, waiting for approval ([[raw/software-factories/repos/pstack/skills/reflect/SKILL]]).
- `/correct`: finds mistake classes agents repeat (a class counts once it has happened twice) and fixes each at the highest level that works: architecture, then types or a lint whose error names the fix, then tests, docs last; proves each check fails on a real past mistake; keeps a rule-to-enforcer table ([[raw/software-factories/repos/pstack/skills/correct/SKILL]]).
- `/tdd`: failing test first then the fix, only when a cheap local test path exists; "Prefer no new test over a bad test" ([[raw/software-factories/repos/pstack/skills/tdd/SKILL]]).
- `/benchmark-checklist`: seven questions before trusting a number: why not double, was it tuned, did it break physical limits, did it error, does it reproduce (5+ alternating runs, median and range), does it matter end to end, did the work happen in the timed region ([[raw/software-factories/repos/pstack/skills/benchmark-checklist/SKILL]]).
- `/no-comments`: spawns Comment Sicko, fixes accepted flags at the root cause, offers to encode claimed constraints as a type, test or lint ([[raw/software-factories/repos/pstack/skills/no-comments/SKILL]]).
- `/typescript-best-practices`: discriminated unions, branded types, `unknown` over `any`, no `as` casts, exhaustiveness via `never`, schema-derived types, boundary parsing ([[raw/software-factories/repos/pstack/skills/typescript-best-practices/SKILL]]).
- `/figure-it-out`: designs an auditable playbook when none fits: falsifiable done predicate, rigor level biased high, riskiest unknown first, verification harness before the work, VERIFIED / NOT VERIFIED / INCONCLUSIVE verdicts ([[raw/software-factories/repos/pstack/skills/figure-it-out/SKILL]]).
- `/show-me-your-work`: append-only TSV decision log (`ts, phase, decision, why, evidence, result`), audited against the transcript and reviewed by a model from another vendor before hand-back ([[raw/software-factories/repos/pstack/skills/show-me-your-work/SKILL]]).
- `/create-verification-skill`: generates `.cursor/skills/verify-<app>/` with Launch, Doctor, Drive, Evidence, Cleanup and Helpers sections and a feature map, and proves it once end to end before hand-over ([[raw/software-factories/repos/pstack/skills/create-verification-skill/SKILL]]).
- `/maintain-verification-skill`: one read-only source reader per feature plus one live pass; outcome `clean`, `changed` (one PR of proven corrections) or `blocked`; never edits product code ([[raw/software-factories/repos/pstack/skills/maintain-verification-skill/SKILL]]).
- `/create-formal-verification-skill`: picks the property where a bug costs most and tests reach least, picks the tool (TLA+ by default for event-order questions), shows the property failing on a broken variant, and writes a project skill with a coverage record and sync commit ([[raw/software-factories/repos/pstack/skills/create-formal-verification-skill/SKILL]]).
- `/maintain-formal-verification-skill`: re-aligns a formal check after code changes and classifies each result as in sync, updated, bug or blocked ([[raw/software-factories/repos/pstack/skills/maintain-formal-verification-skill/SKILL]]).
- `/statechart`: checks a TLA+ model with TLC and draws a Mermaid statechart in the reader's words, marking states that break a rule and giving the shortest path to each; 33 test-corpus reports (Counter variants, DieHard, Login, MediaPlayer, TwoPhase and others) ship with it ([[raw/software-factories/repos/pstack/skills/statechart/SKILL]], [[raw/software-factories/repos/pstack/skills/statechart/scripts/test/corpus/DieHard/report]]).
- `/unslop`: a numbered catalog of AI tells to cut (AI vocabulary, em dashes, "not just X but Y", forced triads, filler, abstract metaphor nouns) ([[raw/software-factories/repos/pstack/skills/unslop/SKILL]]).
- `/bro`: restate the last message in plain words, no jargon ([[raw/software-factories/repos/pstack/skills/bro/SKILL]]).
- `/technical-writing`: layered standard of Diátaxis modes, Google developer style, STE rules and Global English ([[raw/software-factories/repos/pstack/skills/technical-writing/SKILL]]).

### The 24 principles

Each is a one-rule skill; `/poteto-mode` indexes them inline, and users steer with their names ("apply prove it works") ([[raw/software-factories/repos/pstack/README]], [[raw/software-factories/repos/pstack/docs/guide/08-principles]]).

- Core: **Laziness Protocol** (bias to deletion, smallest change); **Foundational Thinking** (data structures first); **Redesign from First Principles** (as if the requirement was there from day one); **Attack the Premise** (after two failed fixes with one premise, test the premise); **Subtract Before You Add**; **Minimize Reader Load** (can a reader answer "where does X come from?" in 30 seconds); **Outcome-Oriented Execution** (converge on target, no throwaway compatibility states); **Experience First**; **Exhaust the Design Space** (2-3 competing prototypes); **Build the Lever** (build the codemod, script or check instead of working by hand) ([[raw/software-factories/repos/pstack/README]]).
- Architecture: **Model the Domain**; **Boundary Discipline**; **Type System Discipline**; **Make Operations Idempotent**; **Migrate Callers Then Delete Legacy APIs**; **Separate Before Serializing Shared State** ("Instructions are not concurrency control") ([[raw/software-factories/repos/pstack/README]], [[raw/software-factories/repos/pstack/skills/principle-separate-before-serializing-shared-state/SKILL]]).
- Verification: **Prove It Works** (proxies such as "it compiles" do not count); **Fix Root Causes** (guards, retries and swallowed errors hide bugs); **Sequence Verifiable Units**; **Test Behavior, Not Implementation**; **Explain the Number** ([[raw/software-factories/repos/pstack/README]], [[raw/software-factories/repos/pstack/skills/principle-fix-root-causes/SKILL]]).
- Delegation: **Guard the Context Window** (route bulk to subagents, keep summaries); **Never Block on the Human** (proceed on reversible work, confirm irreversible) ([[raw/software-factories/repos/pstack/README]]).
- Meta: **Encode Lessons in Structure** ("Encode the rule as a lint, metadata flag, runtime check, or script instead of more text"; corollary: "If the fix is structural, only use the structural fix. The instruction is the symptom.") ([[raw/software-factories/repos/pstack/skills/principle-encode-lessons-in-structure/SKILL]]).

### Subagents

- `poteto-agent`: the delegate wrapper for subagents spawned during a run; reads `poteto-mode` in full before any work; substituting a general-purpose agent "skips that read and drifts" ([[raw/software-factories/repos/pstack/agents/poteto-agent]]).
- Comment Sicko (`comment-sicko`): a read-only comment reviewer written as "a deranged comment-hater"; keeps only license headers, external-dependency gotchas, `prettier-ignore`, public API doc comments, and issue or RFC links; marks our-code surprises `MUST KILL` for a rename, extract, type or redesign ([[raw/software-factories/repos/pstack/agents/comment-sicko]]).

### Automations: Benny

- [[Benny]] is a dormant pack of two Cursor automations for Slack issue reports: one triages each report into bug, performance, feature request, question or reroute and dedupes against the tracker; the other waits for the triage marker, reproduces the symptom twice through the real UI with screenshots and video, and may open a draft PR after a bounded root-cause fix ([[raw/software-factories/repos/pstack/automations/benny/README]], [[raw/software-factories/repos/pstack/automations/benny/FOR_AGENTS]]).
- Its three internal skills: `setup-benny`, `triage-issue-reports`, `reproduce-and-fix-issues`; they are not slash skills ([[raw/software-factories/repos/pstack/automations/benny/skills/setup-benny/SKILL]]).
- Safety rules: never post a root message in the source channel, delegated workers get no Slack write access, fail closed on missing config, draft PRs only, never merge or deploy ([[raw/software-factories/repos/pstack/automations/benny/FOR_AGENTS]]).

### The guide (10 pages)

- Core habit: "Give the agent a goal and a way to check it, in your own words"; a prompt carries up to five things: goal, done check, proof wanted, what you know, real constraints; leave out the how and your theory of the cause ([[raw/software-factories/repos/pstack/docs/guide/README]], [[raw/software-factories/repos/pstack/docs/guide/02-poteto-mode]]).
- Design ladder: most changes need no design work; `/interrogate` for a small change you doubt, `/architect` for boundary-crossing work, `/arena` for a standalone decision, `/swarm` for coverage, a prototype for a question you can answer by running something ([[raw/software-factories/repos/pstack/docs/guide/04-design]]).
- No planning skill on purpose: "i don't believe in planning. the best spec is code" ([[raw/software-factories/repos/pstack/README]]).
- Verification is the slowest step because it usually waits on a human; "Make the agent able to do it, and you stop being the bottleneck" ([[raw/software-factories/repos/pstack/docs/guide/06-verify-and-ship]]).
- A CLI that agents use well has few composable commands, `--dry-run` on destructive ones, progressive subcommands, errors that say what to do, rich `--help`, and JSON output ([[raw/software-factories/repos/pstack/docs/guide/06-verify-and-ship]]).
- Four conditions before leaving a loop unattended: you did the task once by hand, the agent has your tools and signals, every stage proves its work and can stop the line, and you turned repeated failures from transcripts into tools or checks ([[raw/software-factories/repos/pstack/docs/guide/07-overnight]]).
- Overnight contract: goal, finish condition, permissions ("don't ask me before committing"), a fresh worktree, `/loop until done`, and an escape hatch ("if you're truly stuck after a few hours, stop and write up why"); "a duration is not a finish condition" ([[raw/software-factories/repos/pstack/docs/guide/07-overnight]]).
- Fix order for repeated mistakes: architecture, then types or a lint or CI check, then a test, then a doc or agent rule last; "Human review isn't on the list" ([[raw/software-factories/repos/pstack/docs/guide/09-make-it-yours]]).
- 14 named pitfalls, including enumerating skills in the prompt, a vague finish condition, taking the first design, parallel agents in one worktree, looping before trusting the loop, and reporting success off a green build ([[raw/software-factories/repos/pstack/docs/guide/10-recipes-and-pitfalls]]).

### Claude Code adapter

- Skills use Cursor names; the adapter maps `Task` to `Agent`, `readonly: true` to the `Explore` agent, `environment: "cloud"` to `isolation: "worktree"`, Cursor model slugs to `model` plus `effort`, `.cursor/rules/*.mdc` to `CLAUDE.md`; Cursor-only features (Automations, Bugbot, cloud agents) are skipped with a one-line note ([[raw/software-factories/repos/pstack/docs/harness/claude-code]]).
- Skills follow the Agent Skills format, so other tools can read them, but subagent spawning, Custom Modes and `/loop` are Cursor features ([[raw/software-factories/repos/pstack/skills/poteto-help/SKILL]]).

### Dependencies outside pstack

- `/deslop`, `control-cli` and `control-ui` ship in the `cursor-team-kit` plugin; `/loop`, `/create-skill` and `/autopilot` are Cursor built-ins ([[raw/software-factories/repos/pstack/README]]).

## Entities

- [[pstack]]: the plugin itself.
- [[poteto]]: author.
- [[Cursor]]: host editor; plugin lives in the cursor/plugins repository.
- [[Claude Code]]: second supported harness through the adapter.
- [[Grok Bot]]: target of `/make-bot-ui` webhook routines.
- [[Benny]]: the bundled automation pack.
- [[TLA+]]: default model-checking language for `/statechart` and formal verification skills.

## Concepts

- [[Agent Skills]], [[Encode Lessons in Structure]], [[Deterministic Agent Guardrails]], [[Agent Verification]], [[Feature Map]], [[Formal Verification]], [[AI Slop]], [[Orchestration Engineering|Agent Orchestration Patterns]], [[Code Review Agents]], [[Test-Driven Development]], [[Spec-Driven Development]], [[Retrospective Loop]], [[Skill Evals]], [[Progressive Autonomy]], [[Context Engineering]], [[One-Way and Two-Way Doors]], [[Decision Log]], [[Inner Loop and Outer Loop]].

## Notable Quotes

- "if you want to go fast, go deep first." ([[raw/software-factories/repos/pstack/README]])
- "i don't believe in planning. the best spec is code." ([[raw/software-factories/repos/pstack/README]])
- "Nothing fails when an agent skips a rule, so this comes last." ([[raw/software-factories/repos/pstack/docs/guide/09-make-it-yours]])
- "A loop you don't trust just produces unchecked work faster" ([[raw/software-factories/repos/pstack/docs/guide/07-overnight]])
- "the agent that judges a change is never the one that wrote it" ([[raw/software-factories/repos/pstack/docs/guide/06-verify-and-ship]])

## Open Questions

- The snapshot copies markdown only; the helper scripts (`watch-pr`, `log.sh`, `worktree-audit.sh`, `statechart.ts`) are referenced but not present, so their behavior is known only from the skill text ([[raw/software-factories/repos/SNAPSHOT]]).
- Model names and defaults (Opus 5.5, Fable 5.2, Gemini 4 Neon) are tied to this commit; the setup skill already carries migration rules for older defaults, so they change often ([[raw/software-factories/repos/pstack/skills/setup-pstack/SKILL]]).
- The README says pstack ships code "at Cursor", while poteto's talk says they work on Grok Bot; see [[2026-11-30 poteto Talk Turning Slop Into Gold]].
