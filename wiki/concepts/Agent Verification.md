---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/factory-repo/templates/project.yaml]]"]
related: ["[[Agent Loop]]", "[[Agent Evaluation]]", "[[Deterministic Agent Guardrails]]", "[[Code Review Agents]]", "[[Spec-Driven Development]]", "[[Sampled Review]]", "[[Project Readiness]]", "[[Factory Benchmarks]]", "[[Progressive Autonomy]]", "[[One-Way and Two-Way Doors]]", "[[Software Factory]]", "[[AI Engineering Disciplines]]", "[[Agent Skills]]", "[[Test-Driven Development]]", "[[Doubt-Driven Development]]", "[[pstack]]", "[[poteto]]", "[[Factory Project]]", "[[Warp Factories]]", "[[Addy Osmani Agent Skills]]", "[[Cursor]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[Andrej Karpathy]]", "[[Assistance vs Automation]]", "[[Benny]]", "[[Constraint-Driven Development]]", "[[Dark Factory]]", "[[Kitchen Project]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[ai-code-review]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, agents, testing]
aliases: [Verification Skill, Computer Use Verification, Validation Engineering, Verification Levels, verify-app, verification-first, visual proof]
---
Proof, with evidence, that an agent's change does what it should, produced by someone other than the author agent and kept separate from checks and code review. Every source in the software-factories line treats it as the base that agent trust is built on; they differ in whether it is a skill that drives the app, a set of levels in a factory, or an exit criterion in every skill.

## Explanation

### Why verification comes first

- poteto calls the verification skill the one skill every toolkit needs: it gives the agent hands and eyes, and it was the first skill built at [[Cursor]] ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]). The vault owner's CTO deck repeats this as "the most important skill" ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- Tests alone are a weak oracle: METR found that about half of test-passing AI PRs would not be merged by maintainers, which is the reason for verification that drives the real app ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]], [[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- On the trust ladder, verification is rung 3, where the agent first sees its own work; everything above it compounds on it ([[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]]). As a correction layer it is orthogonal to the others: it proves correctness, not quality ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]).
- Verification takes most of the tokens. Cindy Sridharan reports about 70% of her daily tokens go to it, poteto says the same of her own tokens, and the vault owner's factory POC designs (2026-11-14, 2026-11-22) plan for about 70% ([[2026-11-28 Poteto Slop Into Gold Talk#Verification]], [[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]], [[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).

### The verifier is not the author

All sources agree on this rule, each in its own words:

- pstack: "no agent merges on its own verdict; a fresh verifier decides" ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]); only a verdict from an agent that did not write the code counts, and green CI or bot approvals are not verdicts ([[2026-11-26 pstack Repo#Workflow from understanding to shipping]]).
- The vault owner's factory POC (Stage 3 design 2026-11-14, docs snapshot 2026-11-22): the verifier has a clean context, a different model if possible, and may answer "not verified" ([[2026-11-14 Stage 3 Factory Design#Verification]], [[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).
- Addy Osmani's pack: every skill ends with evidence-based exit criteria, and "seems right" is never sufficient ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). pstack, as the comparison video puts it: "the build passed doesn't count as evidence" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Convergence and the presenter's advice]]).

### Three framings

1. **A skill that drives the app** (poteto, pstack). A committed project skill plus a deterministic CLI and a feature map lets the agent launch, drive and capture evidence from the real app. The CLI is glue around Playwright and the Chrome DevTools Protocol, for context savings, determinism and consistency across agents ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]). pstack's `/create-verification-skill` writes `.cursor/skills/verify-<app>/` with Launch, Doctor, Drive, Evidence, Cleanup and Helpers sections; the skill must prove itself end to end once, and evidence must survive cleanup ([[2026-11-26 pstack Repo#Review and verification skills]]). `/maintain-verification-skill` keeps it honest daily and never edits product code ([[2026-11-26 pstack Repo#Review and verification skills]], [[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]).
2. **Levels in a factory** (the vault owner's factory POC, as of 2026-11-22). Four levels: build/lint/types, tests, spec check (evidence per acceptance criterion), behaviour (run the app and record what happens). The report per criterion is passed, failed, not verified, unstable or not applicable ([[2026-11-14 Stage 3 Factory Design#Verification]], [[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]). The Stage 3 design (2026-11-14) has the factory fix the levels and report contract; each project owns its commands and its `verify-<app>` skill ([[2026-11-14 Stage 3 Factory Design#Verification]]). The earlier kitchen POC operating model (2026-10-16) places the App verifier (skill, driver CLI, feature map) per project, generated by a chain skill at onboarding ([[2026-10-16 AI Kitchen Operating Model#Roles]], [[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
3. **Layered gates and evidence for the user** (decks, Warp). The AI Engineering Disciplines deck orders validation gates cheapest first: schema, unit tests, business rules, a second model as judge, human review; on failure reject, retry or escalate ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]). [[Warp Factories]] has a verify stage in which agents use computer use and attach video and images, so the evidence is from the user's point of view and code review gets lighter ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]], [[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]], [[2026-11-28 Warp Cloud Software Factories Talk#Q&A]]).

### Guarding against cheating

- In the Stage 3 design (2026-11-14), the factory POC verifier flags diffs that delete tests, loosen assertions, change CI config or add suppressions ([[2026-11-14 Stage 3 Factory Design#Verification]]). Osmani's constraint skill guards the same moves (see [[Constraint-Driven Development]]).
- Formal verification is the strongest form: poteto's team uses TLA+ for multi-device notification flows, Lean for a virtualization library and Bombadil property-based UI tests ([[2026-11-28 Poteto Slop Into Gold Talk#Verification]]). pstack's `/create-formal-verification-skill` checks one property (TLA+ by default) and must show the check failing on a broken variant ([[2026-11-26 pstack Repo#Review and verification skills]]).

## Examples

- Cursor: every app has an auto-maintained verification skill; full autopilot spawns per-PR verifier agents that fuzz the app ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]).
- Review shrinks to verification artifacts: videos, screenshots, diagrams, statecharts, formal proofs ([[2026-11-28 Poteto Slop Into Gold Talk#Verification]]).
- The vault owner's dashboard prototype (2026-11-28) has a Verify loop that writes a verification report on the MR and a "Verification evidence" judge per acceptance criterion; one sample finding says the verifier lacked a tool to attach command output ([[2026-11-28 Factory Dashboard Design#Scores]], [[2026-11-28 Factory Dashboard Design#Improvement inbox]]).
- Day 1 of building a skills repo, per the workbook: `verify-<app>` with a doctor command and one driven feature ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- POC lesson (kitchen and ai-code-review, 2026-10-30): an implementer called a GitLab endpoint that does not exist, and its test faked that URL, so the tests passed while the real fetch archived nothing; the kitchen architecture survey gained a `fake-drift` kind for fakes that no recorded real response backs ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]). See [[Test-Driven Development]].
- Factory POC (as of 2026-11-22): each project owns its verification config and commands; the factory ships no single verification tool, only a standard (config location, how a loop starts it, report shape), so each loop can find and use it ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).
- POC lesson (ai-code-review, 2026-11-18 to 2026-11-23): the verifier removes much of the reviewer noise (one run refuted 20 of 40 checked findings), wrong suggestions are tolerated because the job never blocks, and runnable proof in a sandbox was not built (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Verifier as the Noise Filter]]).
- POC lesson (ai-code-review, 2026-11-26, one seeded MR, 3 runs): verifier confirmations had read no file and confirmed false claims; a confirm with 0 tool calls now posts as minor, a refute is re-checked against its own reason, and cross-lane duplicates merge (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Verifier Confirmations Without Reading]]). See [[Code Review Agents]].

## Related Ideas

- [[Code Review Agents]]: review checks quality; verification checks that it works.
- [[Sampled Review]] and [[One-Way and Two-Way Doors]]: strong verification is what lets humans review only a sample.
- [[Spec-Driven Development]]: checkable acceptance criteria make level 3 possible.
- [[Deterministic Agent Guardrails]], [[Project Readiness]], [[Agent Evaluation]].

## Open Questions

- In the Factory Project snapshot the `verify` loop is disabled in the first version, so the levels are a POC design, not running code ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).
- The 70% token figure appears in several sources but traces back to one tweet (Cindy Sridharan) and poteto's own report; no measured factory data yet.
