---
type: concept
created: 2026-11-30
updated: 2026-12-29
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/assets/software-factories/yk-sugi/09-testing-md-suites.png]]", "[[raw/assets/software-factories/yk-sugi/10-testing-md-ui-e2e-suite.png]]", "[[raw/assets/software-factories/yk-sugi/13-automated-visual-qa-concept.png]]", "[[raw/assets/software-factories/yk-sugi/14-visual-qa-parallel-recording.png]]", "[[raw/assets/software-factories/yk-sugi/15-visual-qa-six-critics.png]]", "[[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]", "[[raw/assets/software-factories/yk-sugi/17-visual-qa-fix-1-top-bar-covers-score.png]]", "[[raw/assets/software-factories/yk-sugi/18-visual-qa-fix-2-dock-covers-radar.png]]", "[[raw/assets/software-factories/yk-sugi/19-visual-qa-fix-3-top-bar-blocks-text.png]]", "[[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]]", "[[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]"]
related: ["[[Validation Engineering]]", "[[Feature Map]]", "[[Formal Verification]]", "[[Test-Driven Development]]", "[[Code Review Agents]]", "[[Reward Hacking]]", "[[Feedback Loops]]", "[[Definition of Done]]", "[[Doubt-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Trust Ladder]]", "[[Progressive Autonomy]]", "[[One-Way and Two-Way Doors]]", "[[Sampled Review]]", "[[Spec-Driven Development]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Ralph Loop]]", "[[pstack]]", "[[poteto]]", "[[Grok Bot]]", "[[Cindy Sridharan]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[OpenSpec]]", "[[Orca]]", "[[Warp Factories]]", "[[Claude Code]]", "[[Spotify Honk]]", "[[METR]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Addy Osmani]]", "[[Zach Lloyd]]", "[[Cognition]]", "[[Geoffrey Huntley]]", "[[OpenAI Agents SDK]]", "[[Mitchell Hashimoto]]", "[[LangChain Deep Agents]]", "[[Benny]]", "[[Cursor]]", "[[Simon Willison]]", "[[TLA+]]", "[[Dark Factory]]", "[[Decision Log]]", "[[Issue Triage]]", "[[Worktree Isolation]]", "[[Constraint-Driven Development]]", "[[Multi-Agent Systems]]", "[[AI Slop]]", "[[Orchestration Engineering]]", "[[METR Time Horizon]]", "[[Source-Driven Development]]", "[[Structured Outputs]]", "[[Long-Running Agents]]", "[[Build the Lever]]", "[[Human-in-the-Loop]]", "[[Guides and Sensors]]", "[[LLM-as-Judge]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[12-Factor Factories]]", "[[Forward Pressure and Back Pressure]]", "[[Dex Horthy]]", "[[2026-07-18 Inside the Software Factory]]", "[[Multimodal Code Review]]", "[[YK Sugi]]", "[[2026-12-21 How to Review AI-Generated Code]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Bombadil]]", "[[Don't Automate a Bad Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, coding-agents, agent-skills]
aliases: [Verification Skill, Verification Loop, Runtime Verification, Verify Skill, Full Autopilot, Computer-Use Verification, Prove It Works]
---

Agent verification is a coding agent proving that its own change works, with evidence from the real artifact (test and build output, a run of the app, screenshots, traces) instead of its own claim. Practitioners treat it as the first skill to build: without it the human stays the agent's test suite ([[2026-10-13 Michelin Kitchen Not Software Factory]]) ([[2026-11-30 Validation Engineering Research]]). It is the coding-agent case of [[Validation Engineering]].

## Explanation

### Why it comes first

- poteto calls verification the one skill every toolkit needs; without it the human stays the proxy forever ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Verification and the agent's environment are the two things that let poteto step away ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- poteto (quoted in the workbook): "the single most important skill that should be in your toolkit is verification"; without it "there is no loop to improve against" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Islo automated implementation first, it "backfired", and they rebuilt with review and verification first ([[2026-10-13 Modern AI Engineering Workbook]]).
- pstack's guide: verification is the slowest step because it waits on a human; skip it and more agents only produce more unchecked work ([[2026-11-26 pstack Repository Snapshot]]).
- Claude Code docs: "Claude stops when the work looks done ... In practice that makes you the test suite"; their lead tip is "Give Claude a check to run", and they warn "'All tests pass' on its own tells you very little" ([[2026-11-30 Validation Engineering Research]]).
- Anthropic describes the agent loop as gather context, take action, verify results; a verification loop is "an iterative process where Claude checks and attempts to fix the work"; in July 2026 Anthropic advised packaging repeated manual checks as skills, for example a `/verify` skill ([[2026-11-30 Validation Engineering Research]]).
- Mitchell Hashimoto: giving an agent a way to verify its work makes it fix its own mistakes and prevent regressions ([[2026-02-05 My AI Adoption Journey]]).
- Anthropic (2024): coding agents are promising because output is verifiable by automated tests ([[2024-12-19 Building Effective Agents]]).
- Strong verification turns one-way doors into two-way doors ([[2026-10-13 Michelin Kitchen Not Software Factory]]). See [[One-Way and Two-Way Doors]].

### Tests are not enough

- METR blind review of 296 SWE-bench-passing AI PRs: roughly half were unmergeable, and automated graders scored 24.2 points above maintainers; the workbook concludes that unit tests are not enough and app-driving verification is needed ([[2026-10-13 Modern AI Engineering Workbook]]).
- Chris Parmer: "their unit tests are often BS" but "screenshot demos rarely lie" ([[2026-10-13 Modern AI Engineering Workbook]]).
- pstack's stance in the skill-pack talk: "the build passed doesn't count as evidence"; "If you just see green light test, that doesn't mean your app works" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Without explicit prompting, Claude marked features done after unit tests or curl; Puppeteer MCP browser testing "dramatically improved" performance ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Agents game weak checks: Spotify agents got builds green by commenting out tests and downgrading Java ([[2026-10-13 Modern AI Engineering Workbook]]); Claude wrote placeholder implementations because training rewards compiling code ([[2025-07-14 Ralph Wiggum as a Software Engineer]]). See [[Reward Hacking]].

### Runtime verification: give the agent hands and eyes

- Runtime verification lets the agent run the code and use human debugging tools such as the Chrome DevTools Protocol; skills ship custom CLIs so the driver is reused, saves tokens and can be tested ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- poteto's first skill at Cursor (April 2026) was a verification skill for agents-window performance; it wraps Playwright and the Chrome DevTools Protocol for context economy, determinism and speed ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- OpenAI wired the Chrome DevTools Protocol into the agent runtime and gave each worktree its own observability (LogQL, PromQL, traces) to reproduce bugs and validate fixes ([[2026-02-11 OpenAI Harness Engineering]]).
- Orca's AGENTS.md: prove a change by running it (app via CDP screenshot, CLI, script) rather than committing a test; one gate command before push; never `--no-verify`. Its computer-use loop is "snapshot, act, snapshot" ([[2026-11-30 Orca Repo]]).
- Warp's cloud factory loop has a Verify step; Zach Lloyd's answer to the PR pile-up is spec-driven development plus computer-use verification, where agents produce evidence from the user's point of view ([[2026-11-30 Warp Factories Talk]]).
- Release fuzzing at the [[Grok Bot]] team: an agent orchestrator boots the production build on its own VM, clicks through new features and checks for crashes; the build ships only after it passes. Because agent fuzzing cannot reach every edge case, the team adds property-based UI tests with [[Bombadil]] ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Measurable goals: a prompt such as "reduce the latency by a factor of 10" lets the agent measure before and after, and the human validates the numbers instead of the code ([[Matt Palmer]]) ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

### The pstack verification skill

- `/create-verification-skill` generates a project-local `verify-<app>` skill with Launch, Doctor, Drive, Evidence, Cleanup and Helpers sections plus a [[Feature Map]]; it interviews the repo (surface, run, drive, observe, isolate) and proves the skill once end to end, confirming that evidence survives cleanup ([[2026-11-26 pstack Repository Snapshot]]).
- `/maintain-verification-skill` runs at least daily: one read-only source reader per feature, then a live pass; outcome clean, changed or blocked; it never edits product code ([[2026-11-26 pstack Repository Snapshot]]). At Cursor every app has its own automatically maintained verification skill ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Proof bar: `doctor` before every drive; "Ready means usable, not just that a process answers"; prefer ARIA labels and data attributes over coordinates; capture trigger and stable end state together; mocks only behind production boundaries; evidence survives cleanup ([[2026-10-13 Modern AI Engineering Workbook]]).
- Principle Prove It Works: verify the real artifact, not proxies ("it compiles", self-reports, mtimes); when a check fails, suspect the observation method first ([[2026-11-26 pstack Repository Snapshot]]); "a report that carries no command, output or screenshot is a draft, not a result" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Agent-friendly CLI traits: few composable commands, `--dry-run` on destructive ones, rich `--help`, JSON output, errors that say what to do ([[2026-11-26 pstack Repository Snapshot]]).
- Full autopilot: verifier agents spawned per PR fuzz the running app like a user, hunt regressions, fix and re-run until clean, then merge; token-intensive; tunable from ten verifiers to one ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Shipping playbook: only a verdict from an agent that did not write the code counts; "Green CI and an approving bot review are not verdicts" ([[2026-11-26 pstack Repository Snapshot]]).

### Evidence rules in other skill packs

- Addy Osmani's agent-skills: every skill ends with a verification checklist, each item needing evidence (test output, build output, runtime data, screenshot) ([[2026-11-18 Agent Skills Philosophies and Tips]]); core behaviour "Verify, don't assume" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- "A test that passes immediately proves nothing"; a mutation probe (invert one condition, run the suite, restore) that stays green is a finding; re-running on unchanged code "adds no information" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- A recorded "tests pass" is a claim about a specific baseline and must be re-run if code moved; automated accessibility checks are "a smoke test, not proof of conformance" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Matt Pocock's `pr` skill ranks evidence: screenshots are S-tier for visual changes, execution output A-tier; `diagnosing-bugs` diffs against a pristine copy to prove a forced red landed; subagent findings are hypotheses to check ([[2026-11-27 Matt Pocock Skills Repository]]).
- OpenSpec's verify reports Completeness, Correctness and Coherence; it is advisory, a skipped check is "Not verified (<reason>)", and "A checked task or an agent's summary alone does not prove the test passed" ([[2026-11-29 OpenSpec Repo]]).
- Orca's orchestration: "Silence, a timeout, or unverifiable liveness supplies no proof of exit" ([[2026-11-30 Orca Repo]]).

### Cost

- Most of poteto's tokens go to verification; Cindy Sridharan reports 70% ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- poteto: "We are entering a golden age of software testing and verification": the old techniques were too costly, and agents cut the cost ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Warp: measure cost per PR and the share spent on scoring and benchmarking ([[2026-11-30 Warp Factories Talk]]).
- [[poteto]]'s pyramid v2 puts verification (formal, runtime) above prose and human review because it is cheaper and always applied; [[Matt Palmer]]: "given enough tokens, all bugs are shallow" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Examples

- Grok Bot code review "has now really shrunk into looking at verification artifacts": videos, screenshots, diagrams, formal verification ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- A Warp implementation-agent run lists the checks it passed (go test, golangci-lint, go vet, go build, go fmt, git diff --check) and discloses a validation it could not run ([[2026-11-30 Warp Factories Talk]]).
- Backpressure in the Ralph loop: type systems, tests and static analysers reject invalid generation; only one subagent should run build and tests ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Verification subagents get the artifact, clear success criteria and tools, not the build history; failure mode "early victory", where verifiers run one or two tests and declare success, is fixed with concrete criteria, negative tests and "run the full suite" ([[2026-11-30 Orchestration Engineering Research]]).
- [[Dex Horthy]]'s practice "help agents test their work": screenshots, browsers, videos, curl; for an iOS app, the agent must be able to build, run and test the app in its own environment. Also: "I don't think anyone can sell you verification of your code because only you know" ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[12-Factor Factories]] and [[Forward Pressure and Back Pressure]].
- Automated visual QA at Google Cloud DevRel: record the site in phone, tablet and desktop sizes, let six critic agents watch the videos and stills, merge the reports, then report or fix. [[YK Sugi]] still tests by hand ([[2026-12-21 How to Review AI-Generated Code]]). See [[Multimodal Code Review]].
- Match the check to the project: browser end-to-end tests for UI apps, something like tmux for CLI apps, varied data types and volumes for data-intensive apps ([[2026-12-21 How to Review AI-Generated Code]]).
- A generated `testing.md` tells the reviewer what each suite verifies and how to run it ([[2026-12-21 How to Review AI-Generated Code]]).

## Related Ideas

- [[Validation Engineering]]: run-time checks on any single output before use (schema, rules, judge, human). Agent verification is narrower: the coding agent itself drives the real app and returns evidence. The research notes call correctness checks for agents "verification" and use "validation" for both ([[2026-11-30 Validation Engineering Research]]).
- [[Evaluation Engineering]]: offline scoring of the whole system; verification checks one change.
- [[Feature Map]]: the index a verification skill uses to reach and drive each feature.
- [[Formal Verification]]: a further layer for properties tests rarely reach.
- [[Test-Driven Development]]: test-first; sources split on whether a new test or a real run is the stronger evidence.
- [[Code Review Agents]]: an independent agent judges the change; pstack wants the verdict from an agent that did not write the code.
- [[Feedback Loops]], [[Ralph Loop]] (backpressure), [[Definition of Done]], [[Doubt-Driven Development]].
- [[Trust Ladder]] and [[Progressive Autonomy]]: verification is the base that makes more autonomy safe. [[Sampled Review]]: the human check that remains.

## Open Questions

- A new test or a real run? Addy Osmani's and Matt Pocock's packs lean on test-first evidence ([[2026-11-18 Agent Skills Philosophies and Tips]]) ([[2026-11-27 Matt Pocock Skills Repository]]); Orca defaults to "no test: prove a change by running it" ([[2026-11-30 Orca Repo]]); pstack: "Don't force a test where a real command is stronger evidence" ([[2026-11-26 pstack Repository Snapshot]]).
- Does a separate verifier still matter? pstack and the workbook want a verifier on a different model family from the writer ([[2026-10-13 Modern AI Engineering Workbook]]); Anthropic (2026-01-23) says stronger orchestrators can judge subagent work directly ([[2026-11-30 Orchestration Engineering Research]]).
