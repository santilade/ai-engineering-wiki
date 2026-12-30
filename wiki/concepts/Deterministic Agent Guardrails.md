---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]", "[[raw/software-factories/web/no-ai-slop-manifesto]]", "[[raw/software-factories/web/orlanski-slopcodebench-paper]]", "[[raw/software-factories/web/slopcodebench-site]]", "[[raw/software-factories/web/dmmulroy-anti-slop-readme]]", "[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-13-22.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-16-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-10-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-16-02.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]"]
related: ["[[Harness Engineering]]", "[[Encode Lessons in Structure]]", "[[Build the Lever]]", "[[Constraint-Driven Development]]", "[[Guides and Sensors]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Agent Verification]]", "[[Validation Engineering]]", "[[Loop Engineering]]", "[[Tool Engineering]]", "[[Retrospective Loop]]", "[[Trust Ladder]]", "[[Organic Architecture]]", "[[AI Slop]]", "[[Dune Framework]]", "[[Grok Bot]]", "[[Software Factory]]", "[[Claude Code]]", "[[Spotify Honk]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2024-12-19 Building Effective Agents]]", "[[poteto]]", "[[Agent Instruction Files]]", "[[Anti-Rationalization Tables]]", "[[Reward Hacking]]", "[[Definition of Done]]", "[[Source-Driven Development]]", "[[Deep Modules]]", "[[Evaluation Engineering]]", "[[Ratchet]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Factory AI]]", "[[SlopCodeBench]]", "[[12-Factor Factories]]", "[[Forward Pressure and Back Pressure]]", "[[Dex Horthy]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[Anti-Slop Manifesto]]", "[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Data Flywheel]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[Tejas Kumar]]", "[[2026-10-21 Does Code Quality Still Matter]]", "[[Disposable vs Durable Software]]", "[[Max Kanat-Alexander]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, agent-verification]
aliases: [Guardrails, Harness Hooks, Stop Hooks, Custom Linters, Structural Tests, Lint Rules for Agents, Automated Checks]
---

Deterministic agent guardrails are code-enforced checks and limits around an agent (lint rules, types, dependency rules, hooks, deny rules, CI gates, proxies) that hold whatever the model decides. Sources from vendor docs to practitioner skill packs agree: if a rule must hold every time, enforce it in the harness, not in a prompt or instruction file ([[2026-11-30 Validation Engineering Research]], [[2026-11-30 poteto Talk Turning Slop Into Gold]]).

## Explanation

- Claude Code docs split controls into "probabilistic" (prompt, CLAUDE.md) and "deterministic" (hooks, deny rules): "If something has to happen every time, make it a hook, a deny rule, or a managed setting. CLAUDE.md is for guidelines." ([[2026-11-30 Validation Engineering Research]])
- Only some hooks are deterministic: `prompt` and `agent` hooks ask another model; "For real enforcement, use a `command`, `http`, or `mcp_tool` hook" ([[2026-11-30 Validation Engineering Research]]).
- A `PreToolUse` hook can deny a tool call; "The hook can deny the call, but staying silent doesn't approve it." ([[2026-11-30 Harness Engineering Research]])
- Instructions alone fail: Replit's agent was told about a code freeze and still deleted production data; the real fix was automatic dev/prod database separation. Two major Anthropic incidents leaked data through permitted paths that the model layer could not detect ([[2026-11-30 Harness Engineering Research]]).
- "A mistake the agent keeps making is cheaper to forbid than to explain." Matt Pocock adds: what the agent reliably gets wrong should be made impossible in the environment, which keeps the instruction set small ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- poteto: deterministic checks beat AGENTS.md lines because they are "far more reproducible" and can be trusted more ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- OpenAI: "enforce invariants, not implementations"; custom lint messages carry remediation instructions into the agent's context ([[2026-02-11 OpenAI Harness Engineering]]).
- Inference: the deck's harness guardrails (token budget, timeouts, full action log) are the infrastructure-level counterpart of the code-level checks on this page ([[2026-11-03 AI Engineering Disciplines Deck]]).

- [[Lydia Hallie]] ([[Anthropic]]): "prompting is not a guarantee that a model will do it", and "if [you] do want the guarantee, you can only enforce that in the harness". Deny rules are checked before the auto mode classifier, so a matching call never reaches it ([[2026-11-12 Rethinking Claude Code Best Practices]]).

### Two meanings of "guardrail"

- In production LLM apps, guardrails are inline, fast, deterministic checks in the request path (regex, block-lists, schema validators, light classifiers) for clear-cut failures such as PII or malformed JSON; they can redact, refuse or regenerate. Evaluators run afterwards and do not block ([[2026-09-18 AI Evals FAQ]]).
- In coding-agent sources, guardrails are lint rules, types, hooks and CI gates on the code the agent writes ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-26 pstack Repository Snapshot]]).
- Anthropic's parallelization pattern uses a separate model instance to screen for guardrails ([[2024-12-19 Building Effective Agents]]); production multi-agent research pairs model adaptability with deterministic safeguards such as retry logic and checkpoints ([[2025-06-13 How We Built Our Multi-Agent Research System]]).

## Examples

### Hooks

- Stop hook: exit code 2 sends Claude back to work with stderr as the reason (for example `pnpm tsc --noEmit 1>&2 || exit 2`); after eight blocked stops in a row the harness overrides ([[2026-11-30 Validation Engineering Research]]). The cap is `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`; hooks should check `stop_hook_active` ([[2026-11-30 Loop Engineering Research]]).
- Agent-team hooks `TaskCompleted` and `TeammateIdle` can reject completion and send feedback ([[2026-11-30 Orchestration Engineering Research]]).
- [[Spotify Honk]] runs verifiers through Claude Code's Stop hook before a PR opens, and later separated the agent runtime from the verification runtime (a service that wraps CI), which it calls a critical decision ([[2026-11-30 Validation Engineering Research]]).
- Matt Pocock's `git-guardrails-claude-code`: a `PreToolUse` hook that blocks `git push`, `reset --hard`, `clean -f`, `branch -D`, `checkout .` and `restore .`. Known issues: bypass via `git -C <dir> push`, and it fails open when `jq` is missing ([[2026-11-27 Matt Pocock Skills Repository]]).
- Addy Osmani's `simplify-ignore` hook replaces protected blocks with `BLOCK_<hash>` placeholders on `Read`, so the model never sees them, and restores them after `Edit`/`Write` and on `Stop` ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Claude Code]] read-before-write: writing a file that is not in the read cache returns "you haven't read this file yet. Try reading it first" ([[Thariq Shihipar]]) ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Claude Agent SDK]] hooks are "a way of doing deterministic verification in particular, or inserting context": re-verify a spreadsheet each time, or after every tool call insert the edits the user made meanwhile. When the model answers from memory instead of the data, a hook can check that a script was written and reply "please make sure you write a script" ([[2026-01-05 Claude Agent SDK Workshop]]).
- Demo hook: block `.js` and `.ts` writes outside `custom_scripts` with the message "Security policy: Script files can only be written to the custom_scripts directory" ([[2026-01-05 Claude Agent SDK Workshop]]).
- Hallie's three verification hooks: every edit → lint (`PostToolUse`), every task → its tests (`TaskCompleted`), the end → all tests (`Stop`). Most test tools exit 1 on failure, but then Claude Code marks the task completed anyway; the script must exit 2 to send Claude back ([[2026-11-12 Rethinking Claude Code Best Practices]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-13-22.jpg]]

### Lint, types and structure

- [[Grok Bot]] on the [[Dune Framework]] bans React `useEffect` in product code, because "anything that requires nuance to use well often leads to slop"; the problem is "categorically eliminated" from review ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Directory structure as context: top-level Electron renderer and main directories, with cross-imports banned by a dependency-graph analyzer and lint rules ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Grok Bot bans about 99% of code comments: they go stale, humans skip them, they give agents an escape hatch, and they cannot be enforced. pstack's `/no-comments` offers to encode a claimed constraint ("do not remove") as a type, test or lint ([[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-11-26 pstack Repository Snapshot]]).
- OpenAI enforces a fixed layer order (Types, Config, Repo, Service, Runtime, UI; Providers for cross-cutting concerns) with custom linters and structural tests ([[2026-02-11 OpenAI Harness Engineering]]).
- pstack `/correct`: design the repo assuming every contributor is an agent that "sees only the files it opened, copies the nearest example, and takes the shortest path that compiles"; if a pattern is already common, fail only when a change adds more; prove each new check fails on a real past mistake; exceptions go on the line with a reason, an expiry and human approval ([[2026-11-26 pstack Repository Snapshot]]).
- Start with a lint rule that stops new occurrences of an anti-pattern, then clean up the old ones ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). Pocock's [[Ratchet|ratchet]] task does the same: a stricter rule applies to passing files with an exception list, and a daily run removes one file from the list ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock's `setup-ts-deep-modules` folds dependency-cruiser boundary rules into the umbrella check command, proven by pass/fail/pass ([[2026-11-27 Matt Pocock Skills Repository]]).
- Anti-slop lint rule sets: a TypeScript "Anti Slop" repository of about 100 rules, an ESLint plugin from [[Factory AI|Factory]], and the Python code quality rules of [[SlopCodeBench]] (about 200 rules), which [[Dex Horthy]] suggests teams copy ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[Forward Pressure and Back Pressure]].
- `dmmulroy/anti-slop`: an Oxlint JS plugin with 18 generic rules and 5 opt-in Effect rules, syntactic only (no type checker), vendored and installed by an agent skill; its README says to prefer `cloudflare/oxlint-config`, which adopted most of the rules ([[2026-12-06 anti-slop Oxlint Rules README]]).
- Factory: AGENTS.md carries the "why" and examples, lint rules carry the guarantee; start with searchability rules (named exports, absolute imports, file conventions); use linters as a migration engine (warnings, then errors, autofix, batched agent PRs) ([[2025-09-05 Using Linters to Direct Agents]]).
- Limit: models can satisfy a rule and keep the defect, and rule-violation density stays flat while duplication grows ([[2026-11-12 Slop Is Moving Up the Stack]]; [[2026-03-25 SlopCodeBench Paper]]).
- Manifesto: "Anything a linter, type checker, or automated check can catch, we let it catch" ([[2026-12-06 No AI Slop Manifesto]]).
- Maximum strictness ([[Max Kanat-Alexander]], October 2026): set every lint rule to maximum and never compromise; it "eliminates a ton of conversations", and an occasional wrong lint result does not matter if false positives are rare and not catastrophic. Turning a linter on late in a million-line codebase means a 100,000-line change, so do it up front ([[2026-10-21 Does Code Quality Still Matter]]).
- In-workflow tooling: checks that "just occur", which nobody has to choose to run or understand; they must feel free, be fast and have few false positives, and then they can apply even to disposable software ([[2026-10-21 Does Code Quality Still Matter]]).

### CI and scripted gates

- Addy Osmani's agent-skills runs constraint checks as package scripts (`check:fast`, `check:task`, `check:full`) wired to post-edit hooks and CI, so they run without an agent; a floor-guard script checks the diff for suppressions, stubs, skipped tests and weakening of `CONSTRAINTS.md`, exiting 0, 1 or 2 ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- "CI/CD is the enforcement mechanism for every other skill": gates run lint, types, unit, build, integration, e2e, security audit, bundle size; "No gate can be skipped" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Pocock's `retro`: a repo with no pre-commit hook and no CI job running lint, typecheck and tests is itself a finding: "an un-linted repo is a standing missed opportunity" ([[2026-11-27 Matt Pocock Skills Repository]]).
- In Pocock's software-factory description, the brakes include "deterministic gates (types, lint, tests) that every run must pass"; the repo says the harness, not skills, should stop infinite subagent loops ([[2026-11-27 Matt Pocock Skills Repository]]).

### Shims that delete themselves

- [[Grok Bot]] calls its deterministic patches for model behaviour "shims", for example a nudge ("Hey, user's waiting on you") when the agent is slow to reply. [[Jediah Katz]]: "They're kind of like hacks", but better fixed now than waiting for the next model checkpoint ([[2026-10-19 Is the Agent Harness Dead]]).
- Every shim is tracked centrally and each firing is logged on a "Firings by shim" dashboard; a bot watches it and, when a shim stops firing, opens a PR to remove it ([[2026-10-19 Is the Agent Harness Dead]]). Inference: this answers, for one case, the open question on [[Harness Engineering#Open Questions]] about sensors that never fire: a guardrail that stops firing is treated as absorbed by the model.

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-16-24.jpg]]

### Hand-written harness code (Kumar)

- [[Tejas Kumar]]'s live build adds only code, never prompt changes: composable guardrail functions (`maxIterations`, `maxMessages`, joined by `combineGuardrails`, which returns the first failing check), a deterministic verify step over the tool-call trace ("I wrote this. This is deterministic. That's what I want to show you"), and a login handler that checks the URL each iteration and fills credentials itself ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- "The harness is literally harnessing the agent to something stable, something deterministic. That's what it's for" ([[2026-05-17 Harnesses in AI a Deep Dive]]).

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-10-50.jpg]]

## Related Ideas

- [[Encode Lessons in Structure]] is the habit (turn each repeated mistake into structure); guardrails are the structures it produces ([[2026-10-13 Michelin Kitchen Not Software Factory]], [[2026-11-26 pstack Repository Snapshot]]).
- [[Build the Lever]] scripts the mechanical part of a workflow as a tool the agent uses; guardrails block or reject output. Both come from poteto's split between determinism and judgement ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Constraint-Driven Development]] writes the quality bar as numbers and the commands that check them ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Guides and Sensors]]: guardrails are computational controls in Böckeler's terms ([[2026-11-30 Harness Engineering Research]]).
- [[Agent Permissions]] and [[Agent Sandboxing]] are the safety-side guardrails; this page is mostly about steering-side guardrails ([[2026-11-30 Harness Engineering Research]]).
- [[Validation Engineering]] and [[Agent Verification]]: guardrails are the run-time checks; verification adds evidence that the change does what was asked ([[2026-11-30 Validation Engineering Research]]).
- [[Disposable vs Durable Software]]: guardrails that are free and fast lower the cost of rigor, so the disposable/durable estimate matters less ([[2026-10-21 Does Code Quality Still Matter]]).

## Open Questions

- Guardrail scripts can be wrong too: Pocock's git hook has known bypasses and fails open ([[2026-11-27 Matt Pocock Skills Repository]]); custom proxy and allowlist code had the flaws in Anthropic's sandboxes ([[2026-11-30 Harness Engineering Research]]).
